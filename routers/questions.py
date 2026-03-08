# from fastapi import APIRouter, HTTPException
# from pydantic import BaseModel

# from services.llm import generate_answer
# from services.retrieval import create_query_embedding, search_similar_chunks

# router = APIRouter()


# class QuestionIn(BaseModel):
#     question: str
#     top_k: int = 5


# @router.post("/asked_question")
# async def asked_question(payload: QuestionIn):
#     """Receive a question, retrieve top-k relevant chunks, and generate an answer.

#     This wires into the embeddings + vector DB retrieval and the LLM generator.
#     """
#     if not payload.question or not payload.question.strip():
#         raise HTTPException(status_code=400, detail="question must be a non-empty string")

#     try:
#         # 1) Create a query embedding for the incoming question
#         query_embedding = create_query_embedding(payload.question)

#         # 2) Search the vector DB for similar chunks
#         chunks = search_similar_chunks(query_embedding, top_k=payload.top_k)

#         # 3) Build a context string (simple concatenation; you can refine this)
#         context = " ".join(chunks)

#         # 4) Generate an answer using your LLM wrapper
#         answer = generate_answer(payload.question, context)

#         return {
#             "question": payload.question,
#             "answer": answer,
#             "retrieved_chunks": len(chunks)
#         }
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"Error processing question: {str(e)}")



from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from services.llm import generate_answer
from services.retrieval import create_query_embedding, search_similar_chunks

router = APIRouter()


class QuestionIn(BaseModel):
    question: str
    top_k: int = 5


@router.post("/asked_question")
async def asked_question(payload: QuestionIn):

    if not payload.question or not payload.question.strip():
        raise HTTPException(status_code=400, detail="question must be a non-empty string")

    try:
        # 1️⃣ Create query embedding
        query_embedding = create_query_embedding(payload.question)

        # 2️⃣ Retrieve chunks from vector DB
        chunks = search_similar_chunks(query_embedding, top_k=payload.top_k)

        if not chunks:
            raise HTTPException(
                status_code=404,
                detail="No relevant information found in the documents."
            )

        # 3️⃣ Build context
        context = "\n\n".join(chunks)

        # 4️⃣ Generate answer
        answer = generate_answer(payload.question, context)

        return {
            "question": payload.question,
            "answer": answer,
            "retrieved_chunks": len(chunks)
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing question: {str(e)}")