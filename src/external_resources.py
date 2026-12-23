
MEDICAL_RESOURCES = {
    "diabetes": [
        {
            "name": "MedlinePlus - Diabetes",
            "url": "https://medlineplus.gov/diabetes.html"
        },
        {
            "name": "NIDDK - Diabetes",
            "url": "https://www.niddk.nih.gov/health-information/diabetes"
        },
        {
            "name": "WHO - Diabetes",
            "url": "https://www.who.int/health-topics/diabetes"
        }
    ],
    "heart disease": [
        {
            "name": "MedlinePlus - Heart Diseases",
            "url": "https://medlineplus.gov/heartdiseases.html"
        },
        {
            "name": "CDC - Heart Disease",
            "url": "https://www.cdc.gov/heart-disease/"
        }
    ],
    "cancer": [
        {
            "name": "MedlinePlus - Cancer",
            "url": "https://medlineplus.gov/cancer.html"
        },
        {
            "name": "National Cancer Institute",
            "url": "https://www.cancer.gov/about-cancer"
        }
    ]
}


def get_external_resources(question):
    question = question.lower()

    for topic, resources in MEDICAL_RESOURCES.items():
        if topic in question:
            return resources

    return []
