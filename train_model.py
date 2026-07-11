import os
import re
import pickle
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import PassiveAggressiveClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

def clean_text(text):
    """
    Cleans text by converting to lowercase, removing non-alphabetic characters, 
    and removing excess whitespaces.
    """
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r'https?://\S+|www\.\S+', '', text)  # Remove URLs
    text = re.sub(r'<.*?>', '', text)  # Remove HTML tags
    text = re.sub(r'[^a-zA-Z\s]', '', text)  # Remove punctuation and numbers
    text = re.sub(r'\s+', ' ', text).strip()  # Remove excess whitespaces
    return text

def train_model():
    fake_path = 'Fake.csv'
    true_path = 'True.csv'
    
    model_file = 'model.pkl'
    vectorizer_file = 'vectorizer.pkl'
    
    print("=" * 60)
    print("      FAKE NEWS DETECTION MODEL TRAINING UTILITY")
    print("=" * 60)

    # Check if user has provided the Kaggle datasets
    if os.path.exists(fake_path) and os.path.exists(true_path):
        print("[INFO] Found True.csv and Fake.csv. Training on full datasets...")
        try:
            # Read files (limiting lines to keep memory usage low if needed, but standard is fine)
            df_fake = pd.read_csv(fake_path)
            df_true = pd.read_csv(true_path)
            
            # Label datasets
            df_fake['label'] = 0  # Fake
            df_true['label'] = 1  # Real
            
            # Combine datasets
            df = pd.concat([df_fake, df_true], ignore_index=True)
            print(f"[INFO] Dataset loaded successfully. Total records: {len(df)}")
            
            # Select relevant columns (text is the primary input, title can be combined if needed)
            # Combine Title and Text for better accuracy
            df['content'] = df['title'] + " " + df['text']
            
        except Exception as e:
            print(f"[ERROR] Failed to load True.csv/Fake.csv: {e}")
            print("[INFO] Falling back to synthetic dataset...")
            df = get_synthetic_dataset()
    else:
        print("[INFO] Fake.csv or True.csv not found in the workspace.")
        print("[INFO] Creating a synthetic news dataset for demonstration...")
        df = get_synthetic_dataset()
    
    # Preprocess text
    print("[INFO] Preprocessing text data...")
    df['clean_content'] = df['content'].apply(clean_text)
    
    # Split features and labels
    X = df['clean_content']
    y = df['label']
    
    # Split into train and test sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Initialize TF-IDF Vectorizer
    print("[INFO] Vectorizing text using TF-IDF...")
    # Using english stop words and max_df=0.7 to ignore words appearing in >70% of documents
    vectorizer = TfidfVectorizer(stop_words='english', max_df=0.7)
    X_train_vectorized = vectorizer.fit_transform(X_train)
    X_test_vectorized = vectorizer.transform(X_test)
    
    # Initialize Passive Aggressive Classifier
    print("[INFO] Training Passive Aggressive Classifier...")
    # C=1.0 is standard regularization parameter, max_iter=50 for quick convergence
    pac = PassiveAggressiveClassifier(max_iter=50, random_state=42)
    pac.fit(X_train_vectorized, y_train)
    
    # Evaluate model
    y_pred = pac.predict(X_test_vectorized)
    acc = accuracy_score(y_test, y_pred)
    print(f"[SUCCESS] Model training completed successfully!")
    print(f"[METRIC] Accuracy on test set: {acc * 100:.2f}%")
    
    # Save the vectorizer and the model
    print(f"[INFO] Saving vectorizer to '{vectorizer_file}'...")
    with open(vectorizer_file, 'wb') as f:
        pickle.dump(vectorizer, f)
        
    print(f"[INFO] Saving model to '{model_file}'...")
    with open(model_file, 'wb') as f:
        pickle.dump(pac, f)
        
    print("[INFO] All artifacts saved successfully.")
    print("=" * 60)

def get_synthetic_dataset():
    """Generates a rich, synthetic set of real and fake news articles."""
    data = []
    
    # --- REAL NEWS ARTICLES (Label: 1) ---
    real_news = [
        # Politics / Economics
        ("Senate Passes Bipartisan Infrastructure Bill with Broad Support", 
         "The Senate on Tuesday passed a massive bipartisan infrastructure bill, sending the legislation to the House of Representatives after months of intense negotiations. The package, which includes funding for roads, bridges, public transit, and clean water access, passed with a 69-30 vote. Proponents argue it represents a historic investment in the country's physical infrastructure."),
        ("Federal Reserve Holds Interest Rates Steady, Citing Economic Recovery", 
         "The Federal Reserve announced it will keep its benchmark interest rate near zero, stating that the economic recovery remains on track despite recent inflation concerns. In a press conference, the central bank chief indicated that while inflation is rising, it is likely transitory. Officials will continue to monitor unemployment figures before adjusting monetary policy."),
        ("Global Leaders Meet at UN Summit to Coordinate Climate Action", 
         "Heads of state from across the globe gathered in Geneva today for the annual United Nations Climate Change Summit. The focus of the conference is to establish firmer deadlines for achieving net-zero emissions and to secure financial support for developing countries heavily affected by rising temperatures. Leaders agreed to cooperate on reducing global methane emissions."),
        ("Supreme Court Rules in Favor of Student Free Speech on Social Media", 
         "In an 8-1 decision, the Supreme Court ruled that a public school district violated a student's First Amendment rights when they suspended her from the cheerleading squad for making vulgar comments on social media outside of school hours. The opinion emphasized that schools have limited authority to regulate off-campus, online speech."),
        
        # Science & Tech
        ("NASA Mars Rover Successfully Collects First Core Rock Sample", 
         "NASA's Perseverance rover has successfully gathered and stored its first rock sample from the surface of Mars. Mission controllers at the Jet Propulsion Laboratory confirmed that the sample tube was sealed after drilling into a flat rock inside the Jezero Crater. The sample will eventually be returned to Earth for analysis in a future joint mission."),
        ("Tech Giant Unveils New Next-Gen Quantum Computing Processor", 
         "A leading technology firm has announced the development of its latest quantum computer processor, boasting a record-breaking 127 quantum bits (qubits). Engineers state this processor represents a major milestone toward achieving quantum supremacy on practical tasks, including molecular modeling and optimization problems."),
        ("Astronomers Detect Earth-Sized Exoplanet in Orbit Around Nearby Star", 
         "Using data from the Transiting Exoplanet Survey Satellite, astrophysicists have discovered an Earth-sized planet orbiting a red dwarf star located just 40 light-years away. The planet, named Kepler-452b-variant, is located in the star's habitable zone, meaning liquid water could potentially exist on its surface."),
         
        # Health / Society
        ("New Study Finds Regular Exercise Reduces Risk of Heart Disease by 30%", 
         "A comprehensive study published in the New England Journal of Medicine shows that individuals who engage in at least 150 minutes of moderate exercise per week reduce their risk of cardiovascular disease by 30 percent. Researchers monitored over 50,000 participants over a ten-year period, adjusting for age, diet, and smoking habits."),
        ("World Health Organization Approves First Malaria Vaccine for Children", 
         "The World Health Organization (WHO) has officially approved the widespread use of the first malaria vaccine for children in Sub-Saharan Africa. The vaccine, which targeted the deadly Plasmodium falciparum parasite, was shown to reduce severe malaria cases in clinical trials, marking a major breakthrough in global public health."),
        ("National Library Restores Rare 15th-Century Manuscript to Public View", 
         "Conservators at the National Library have completed a meticulous five-year restoration of a rare 15th-century manuscript. The document, which contains early observations of astronomy and philosophy, is now on public display under controlled lighting. Digital scans of the pages have also been uploaded for academic researchers."),
         
        # Sports / Culture
        ("Underdog Team Wins Championship in Historic Double-Overtime Final", 
         "In one of the most thrilling finishes in tournament history, the underdog state university basketball team clinched the national championship tonight. The team defeated the top-seeded favorites in a double-overtime victory, led by a buzzer-beating three-pointer. Fans celebrated in the streets of the college town."),
        ("Renowned Art Museum Hosts Retrospective Exhibition of Avant-Garde Sculptures", 
         "The Metropolitan Museum of Art has launched a major retrospective exhibition highlighting three decades of works by an influential avant-garde sculptor. The show features over eighty sculptures made of steel, glass, and reclaimed wood. Critics have praised the exhibition as a profound reflection on urban industrial landscapes.")
    ]
    
    # --- FAKE NEWS ARTICLES (Label: 0) ---
    fake_news = [
        # Politics / Economics
        ("LEAKED MEMO: Government to Outlaw Cash Transactions by Next Month", 
         "A highly classified document leaked from the Department of Treasury reveals plans to completely ban the use of physical cash transactions starting next month. According to the document, all citizens will be forced to use government-monitored digital wallets. Anyone caught paying with paper currency will face immediate arrest and heavy fines."),
        ("BREAKING: Politician Caught Using Secret Subterranean Bunker for Meetings", 
         "An investigative report has revealed that a prominent federal official has built a massive secret bunker beneath their private residence. Sources claim the official has been hosting clandestine meetings with foreign lobbyists and corporate executives to rig upcoming trade laws. The government has blocked access to the area and refused to comment."),
        ("SHOCKING: Central Bank Implements 100% Tax on All Savings Accounts", 
         "In a surprise midnight announcement, the central bank has declared a 100% emergency tax on all personal bank savings over $5,000. Economists warn this move will wipe out the middle class overnight. High-level bank executives were seen leaving their headquarters with suitcases full of documents, sparking panic on Wall Street."),
        ("ALERT: President Suspends Constitution Indefinitely to Maintain Control", 
         "Inside sources report that the President has signed a secret executive order suspending the national Constitution indefinitely, citing an imminent cosmic threat. Martial law is expected to be declared in all major cities by midnight. Citizens are advised to stockpile food and remain indoors until further notice."),
         
        # Science & Tech / Paranormal
        ("SCIENTISTS AGREE: The Moon is Actually a Hollow Alien Spacecraft", 
         "A group of rogue NASA scientists has released a report claiming that the Moon is not a natural satellite, but a hollow, metal sphere constructed by an ancient extraterrestrial civilization. The report points to seismic data from the Apollo missions showing that the Moon 'rang like a bell' when struck, proving its metallic casing."),
        ("STUDY REVEALS: Wi-Fi Signals are Being Used to Control Human Thoughts", 
         "A secret laboratory study has leaked online showing that standard Wi-Fi routers transmit low-frequency electromagnetic waves designed to alter brain activity and control human behavior. The project, code-named 'MindNet', was reportedly funded by major technology corporations to make consumers more compliant with advertisements."),
        ("DISCOVERY: Alien City Uncovered Beneath the Antarctic Ice Sheet", 
         "Satellite thermal images have captured what appears to be a massive, sprawling city complete with towers and roads buried deep beneath the Antarctic ice. Researchers claim the structures are over two million years old and show signs of advanced geothermal technology. The military has locked down the area and declared a no-fly zone."),
         
        # Health / Consipiracies
        ("MIRACLE CURE: Common Garden Weed Instantly Cures All Types of Cancer", 
         "Big Pharma is panicking after independent researchers discovered that extract from a common backyard dandelion weed destroys 100% of cancer cells in less than 24 hours. The medical establishment has reportedly attempted to suppress the research to protect their multi-billion dollar chemotherapy industry. Read before this is deleted!"),
        ("WARNING: Popular Supermarket Vegetables Infused with Tracking Microchips", 
         "Whistleblowers have revealed that the nation's largest food distributors are inserting microscopic tracking chips into fresh vegetables. The chips, which are invisible to the naked eye, survive cooking and are designed to track citizens' locations. Supermarkets have denied the claims, but insiders urge citizens to grow their own food."),
        ("SCIENTIFIC BREAKTHROUGH: Water is Now Declared Toxic by Modern Doctors", 
         "A shocking new report from a mysterious health institute claims that drinking normal water causes accelerated cellular aging and contains hidden neurotoxins. The doctors recommend drinking a new, specially formulated chemical hydration fluid instead, which is conveniently sold exclusively by their parent organization."),
         
        # Sports / Culture
        ("SCANDAL: Sports Championship Rigged Using Subliminal Stadium Soundtracks", 
         "An anonymous engineer has confessed that the recent sports championship finals were rigged using subliminal audio messages played over the stadium's loudspeaker system. The signals allegedly made the home team's players more energetic while causing the visiting team to experience mild disorientation and fatigue."),
        ("CONFIRMED: Famous Historical Paintings Contain Hidden Maps to Secret Treasures", 
         "Art historians have discovered that several masterpieces hanging in the Louvre museum contain microscopic coordinates pointing to lost legendary treasures. Experts say the coordinates were hidden using a secret chemical paint that only becomes visible under ultraviolet light. A secret society has already attempted to steal the paintings.")
    ]
    
    # Construct DataFrame
    for title, text in real_news:
        data.append({
            'title': title,
            'text': text,
            'content': f"{title} {text}",
            'label': 1  # Real
        })
        
    for title, text in fake_news:
        data.append({
            'title': title,
            'text': text,
            'content': f"{title} {text}",
            'label': 0  # Fake
        })
        
    df = pd.DataFrame(data)
    # Duplicate to have a slightly larger training set for Scikit-Learn
    # Standard Scikit-learn models like to have a few samples to fit comfortably
    df = pd.concat([df] * 5, ignore_index=True)
    return df

if __name__ == '__main__':
    train_model()
