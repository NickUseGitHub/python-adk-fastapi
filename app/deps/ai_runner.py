from agent import root_agent
from google.adk.sessions import InMemorySessionService
from google.genai import types
from google.adk.runners import Runner

session_service_stateful = InMemorySessionService()

APP_NAME = "MY_FIRST_AI"


class AiRunner:
    def __init__(self):
        print("AiRunner __init__ called!!")

        self._session_service_stateful = session_service_stateful
        self.runner = Runner(
            agent=root_agent,
            app_name=APP_NAME,
            session_service=self._session_service_stateful,
        )

        pass

    async def _get_session_state(self, session_id: str, user_id: str):
        print("=========== _get_session_state ===========")

        print("> 25")

        session_stateful = self._session_service_stateful.get_session(
            app_name=APP_NAME,
            user_id=user_id,
            session_id=session_id,
        )

        print(f"> 33 {session_stateful}")

        if session_stateful != None:
            await self._session_service_stateful.create_session(
                app_name=APP_NAME,
                user_id=user_id,
                session_id=session_id,
                state={},
            )

        print(f"> 43 {session_stateful}")

        return session_stateful

    async def talk_to_agent(self, session_id: str, user_id: str, q: str) -> str:
        new_message = types.Content(role="user", parts=[types.Part(text=q)])

        print("--- 42")

        await self._get_session_state(session_id=session_id, user_id=user_id)

        print("--- 46")

        text_response = None

        async for event in self.runner.run_async(
            user_id=user_id, session_id=session_id, new_message=new_message
        ):
            print("--- 53")

            if event.is_final_response():
                if event.content and event.content.parts:
                    text_response = event.content.parts[0].text

        return text_response
