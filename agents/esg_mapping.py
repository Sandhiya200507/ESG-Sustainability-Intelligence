class ESGMappingAgent:

    def run(self, input_data):

        text = input_data.get("text", "")

        if not text.strip():
            raise ValueError("Document text is required")

        categories = {
            "environmental": [
                "carbon emissions",
                "greenhouse gas",
                "energy consumption",
                "water usage",
                "waste management",
                "renewable energy",
                "climate change",
                "biodiversity"
            ],

            "social": [
                "employee welfare",
                "employee safety",
                "diversity",
                "inclusion",
                "human rights",
                "health and safety",
                "community development",
                "employee training"
            ],

            "governance": [
                "board independence",
                "business ethics",
                "anti-corruption",
                "risk management",
                "transparency",
                "data privacy",
                "corporate governance",
                "code of conduct"
            ]
        }

        sentences = [
            sentence.strip()
            for sentence in text.replace("\n", " ").split(".")
            if sentence.strip()
        ]

        mapped_results = {}

        for category, keywords in categories.items():

            matched_keywords = []
            evidence = []

            for keyword in keywords:

                matching_sentences = [
                    sentence for sentence in sentences
                    if keyword in sentence.lower()
                ]

                if matching_sentences:
                    matched_keywords.append(keyword)

                    for sentence in matching_sentences[:3]:
                        if sentence not in evidence:
                            evidence.append(sentence)

            mapped_results[category] = {
                "matched_keywords": matched_keywords,
                "total_matches": len(matched_keywords),
                "evidence": evidence[:10]
            }

        return {
            "esg_mapping": mapped_results,
            "status": "completed"
        }