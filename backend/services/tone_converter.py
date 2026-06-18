import os
from dotenv import load_dotenv
from langchain_upstage import ChatUpstage
from langchain_core.prompts import ChatPromptTemplate
from backend.prompts.templates import PROMPTS

# API 키 로드
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "../../.env"))
load_dotenv()

class ToneConverter:
    def __init__(self):
        api_key = os.getenv("UPSTAGE_API_KEY")
        if not api_key:
            raise ValueError("UPSTAGE_API_KEY가 환경 변수에 설정되어 있지 않습니다.")
        
        # langchain-upstage의 ChatUpstage 사용
        self.llm = ChatUpstage(model="solar-pro", api_key=api_key)

    async def convert(self, text: str, target_audience: str) -> str:
        if target_audience not in PROMPTS:
            raise ValueError(f"지원하지 않는 수신 대상입니다: {target_audience}")
        
        system_prompt = PROMPTS[target_audience]
        
        # ChatPromptTemplate 작성
        prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("user", "다음 문장을 지정된 비즈니스 톤에 맞춰 어조만 바꾸어 자연스럽게 변환해주세요. 원문의 의미가 그대로 유지되도록 하되, 별도의 서론(예: '알겠습니다', '변환 결과입니다' 등)이나 설명 없이 오직 변환된 메시지 자체만 반환해주세요.\n\n원문: {original_text}")
        ])
        
        # LCEL chain 구성 및 호출
        chain = prompt | self.llm
        response = await chain.ainvoke({"original_text": text})
        
        return response.content.strip()
