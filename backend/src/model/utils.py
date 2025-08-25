from transformers import pipeline, TextClassificationPipeline, TextGenerationPipeline
from model.schemas import EvaluateRequest, EvaluateResponse

# --- Pipelines ---
sentiment_pipeline: TextClassificationPipeline
recommendation_pipeline: TextGenerationPipeline

# --- Sentiment map ---
sentiment_map = {
    'negative': 'Негативный',
    'neutral': 'Нейтральный',
    'positive': 'Позитивный'
}


async def init_models() -> None:
    global sentiment_pipeline
    global recommendation_pipeline
    
    try:
        # Model for sentiment analysis
        sentiment_pipeline = pipeline(
            task='text-classification',
            model='cardiffnlp/twitter-roberta-base-sentiment-latest'
        )

        # Model for recommendation generation
        recommendation_pipeline = pipeline(
            task='text-generation',
            model='gpt2'
        )

    except Exception as e:
        print(f'Error when loading models: {e}')
        exit()


async def model_evaluate(request: EvaluateRequest) -> EvaluateResponse: 
    text = request.text
       
    sentiment_result = sentiment_pipeline(text)[0]
    sentiment_label = sentiment_result['label']
    sentiment = sentiment_map.get(sentiment_label.lower(), 'Неопределенный')
    
    prompt = f'''
        This is a customer service call transcript with a '{sentiment}' sentiment. 
        Based on the transcript, provide one single, concise recommendation for improvement. 
        The recommendation should be a complete sentence.\n\n
        Transcript: \'{text}\'\n\n
        Recommendation:
    '''
    recommendation_result = recommendation_pipeline(
        prompt,
        max_new_tokens=60,
        num_return_sequences=1,
        do_sample=True,
        top_k=50,
        top_p=0.95
    )[0]
    full_text = recommendation_result['generated_text']
    recommendation = full_text.split('Recommendation:')[1].strip()
    
    return EvaluateResponse(
        sentiment=sentiment,
        recommendation=recommendation
    )
