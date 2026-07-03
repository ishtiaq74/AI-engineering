1. What happens when your script runs, end to end?
   - You type: python day01/firstcall.py
   - Python loads your script top to bottom
   - load_dotenv() reads your .env file → finds GEMINI_API_KEY
   - genai.Client(api_key=...) → creates a "connection object" to Google's servers
   - client.models.generate_content(...) → this is the actual network call:
   - Your prompt gets packaged into a JSON request
   - It travels over the internet to Google's servers
   - Google's AI model processes it and generates a reply
   - The reply comes back as JSON
   - response.text → Python pulls just the text part out of that JSON
   - print(...) → displays it in your terminal


2. What is a token and why does the API charge for it?
    A token is roughly a chunk of text — sometimes a whole word, sometimes part of a word, sometimes just punctuation. The model doesn't read letter-by-letter or even word-by-word — it breaks text into these chunks first.
    For example, "unbelievable" might get split into tokens like un + believ + able — three tokens for one word.
        Why does the API care?
    You pay per token — both input and output. More tokens = more cost.
    max_tokens limits the output length — that's why we set max_tokens=300 earlier. If the model wants to write more, it gets cut off.
    Every model has a token limit (a "context window") — the max amount of text it can handle in one go.

3. Why did the pirate prompt change style but not the math answer?
    The model itself didn't change — no new training happened, no new "brain." What changed was the instruction you gave it about how to respond.
    Think of it like asking a real person "What's 2+2?" versus "Pretend you're a pirate, what's 2+2?" — the person answering is the same, but you told them what role to play, so their style of answering changes completely while the actual math fact stays correct.
    The model is extremely good at pattern-matching to instructions. "You are a pirate" tells it: match the patterns of pirate speech I've seen in training data — slang, exclamations, "arr," etc.

4. What's a rate limit and why does it exist?
    Google's servers handle requests from millions of users simultaneously. If they let anyone send unlimited requests per second, a few users could overload their entire system — slowing things down for everyone, or even crashing servers.
    So they set a limit: e.g., "free tier users can only send X requests per minute." If you go over that, the server rejects your request with a 429 error until your quota resets.