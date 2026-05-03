import pandas as pd
df = pd.read_csv('/diseases.csv')

class deases:
    def __init__(self, dataset_path):
       self.data = pd.read_csv('/diseases.csv')
    def get_deases_info(self, tag):
        deases = self.data[self.data['tag'].str.lower() == tag.lower()]
        if not deases.empty:
            return deases.to_dict(orient='records')[0]
        else:
            return None

    def respond_to_query(self, query):
        Tag = query.strip().lower()  # User input converted to lowercase and assigned to 'Tag'
        deases_info = self.get_deases_info(Tag) # Pass 'Tag' to get_deases_info instead of 'tag'
        if deases_info:
            return (f"**{deases_info['tag']}**:\n"
                    f"- bot: {deases_info['patterns__001']}\n"
                    f"- bot: {deases_info['patterns__002']}\n"
                    f"- bot: {deases_info['patterns__003']}\n"
                    f"- bot: {deases_info['patterns__004']}\n"
                    f"- bot: {deases_info['patterns__005']}\n"
                    f"- bot: {deases_info['patterns__006']}\n"
                    f"- bot: {deases_info['patterns__007']}\n"
                    f"- Solution-: {deases_info['responses__-']}\n")
                  
        else:
            return "Sorry, I don't have information about that deases."

# Load the chatbot
chatbot = deases('/diseases.csv')
# Sample interaction
   # Get unique values from the 'tag' column
unique_tags = df['tag'].unique()

# Print the unique tags
for tag in unique_tags:
    print(tag)
while True:
 
  user_input = input("Ask about a dieases(or type 'exit' to quit): ").lower()

  if user_input.lower() == 'exit':
      break
  response = chatbot.respond_to_query(user_input)
  print(response)