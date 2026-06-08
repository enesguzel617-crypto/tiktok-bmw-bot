"""
TikTok BMW Bot - İçerik Üretim Ajanı
AI kullanarak BMW konularında viral video scriptleri oluşturur
"""

import random
import json
from datetime import datetime
from typing import List, Dict

class BMWContentGenerator:
    """BMW odaklı viral içerik oluşturan ajan"""
    
    def __init__(self):
        self.hooks = self._load_hooks()
        self.transitions = self._load_transitions()
        self.call_to_actions = self._load_ctas()
    
    def _load_hooks(self) -> List[str]:
        """Dikkat çekici başlangıçlar"""
        return [
            "BMW'nin bu özelliğini biliyor musun?",
            "Bu BMW hack hayatını değiştirecek! 🤯",
            "Mekanikler bunu görmek istemez 👀",
            "BMW sahipleri bunu HEMEN yapmalı!",
            "Tüm BMW sürücüleri buraya bakın ⚠️",
            "BMW'de GİZLİ özellik buldum! 🔓",
            "Bunu yapan sadece %1 BMW sahibi!",
            "BMW dealeri bu videoyu istemez! 🚫",
            "30 yıllık mekanik bunu öğretti! 🔧",
            "Bu BMW trickini hiç görmemiştim! 😱"
        ]
    
    def _load_transitions(self) -> List[str]:
        """Video geçişleri"""
        return [
            "Ama bekle, daha var!",
            "Ama işte işin ilginç kısım...",
            "Bundan sonrası çok önemli!",
            "Şimdi en iyi kısmı gelecek...",
            "Hazır mısın? Çünkü...",
            "Ama birkaç saniye bekle...",
            "Nerede olduğunu gördüğünü mü? İşte...",
            "Sonra ne oldu? Bak..."
        ]
    
    def _load_ctas(self) -> List[str]:
        """Call to Action (Harekete Geçir)"""
        return [
            "Bunu denemiş misin? Yorum yaz! 👇",
            "Senin BMW'de bunu yaptın mı? Söyle bana! 💬",
            "Kaç BMWci bunu biliyordu? Oy ver! 👍",
            "Bu tricki biliyorsan takip et! ⬇️",
            "Arkadaşlarına bunu göster! Paylaş! 📤",
            "Bunu kendi BMW'de dene ve sonucu yaz! 🚗",
            "Daha fazlası için takip et! 🔔",
            "Bu videoyu sevdiysen like + follow! ❤️"
        ]
    
    def generate_script(self, topic: str, video_length: int = 30) -> Dict:
        """
        Video scripti oluştur
        
        Args:
            topic: BMW konusu (örn: "Maintenance Tips")
            video_length: Video uzunluğu (saniye)
        
        Returns:
            Video scripti dictionary'si
        """
        script = {
            "topic": topic,
            "length": video_length,
            "created_at": datetime.now().isoformat(),
            "hook": random.choice(self.hooks),
            "main_content": self._generate_main_content(topic, video_length),
            "transition": random.choice(self.transitions),
            "bonus_tip": self._generate_bonus_tip(topic),
            "cta": random.choice(self.call_to_actions),
            "hashtags": self._generate_hashtags(topic),
            "captions": self._generate_captions(topic)
        }
        return script
    
    def _generate_main_content(self, topic: str, length: int) -> str:
        """Ana içerik oluştur"""
        content_templates = {
            "Maintenance Tips": [
                "BMW'de yağ değişimi öncesi bu kontrolleri yap!",
                "Filtre değişimi sırasında mekanikler bu hatayı yapıyor!",
                "BMW'nin ömrünü uzatmak için şunları bilmelisin!",
                "Periyodik bakımda dikkat etmen gereken 5 şey!"
            ],
            "Performance": [
                "Senin BMW'nin potansiyelini açarsan?",
                "Bu tuning değişimi BMW'nin gücünü 50 HP arttırıyor!",
                "BMW'de gizli sport mode'u etkinleştir!",
                "Hızlanma zamanını %30 iyileştir!"
            ],
            "Hidden Features": [
                "Çoğu BMW sahibi bu özelliği bilmiyor!",
                "BMW'deki gizli menü nasıl açılır?",
                "iDrive'da bunların hepsini yapabilirsin!",
                "BMW'nin ekstra özellikleri burada gizli!"
            ],
            "Comparison": [
                "BMW vs Mercedes: Açık ara kazanan?",
                "Audi vs BMW: Hangisi daha iyi?",
                "BMW vs Tesla: Elektrik vs Klasik!",
                "Yeni vs Eski BMW: Hangisini seçerdin?"
            ]
        }
        
        templates = content_templates.get(topic, content_templates["Maintenance Tips"])
        return random.choice(templates)
    
    def _generate_bonus_tip(self, topic: str) -> str:
        """Bonus tip oluştur"""
        tips = [
            "Profesyonel mekanik tavsiyesi: Bu hatadan kaçın!",
            "Bonus tip: BMW'de para kaybetme hatasını yapmayın!",
            "Sektir tavsiyesi: Bunu bilenler çok az!",
            "Gizli hint: BMW sahibiysen bunu mutlaka yap!",
            "Insider bilgisi: Dealerler bunu söylemez!"
        ]
        return random.choice(tips)
    
    def _generate_hashtags(self, topic: str) -> List[str]:
        """Hashtag'leri oluştur"""
        brand_tags = ["#BMW", "#BMWLife", "#BMWCommunity", "#BMWLove"]
        trending_tags = ["#FYP", "#ForYouPage", "#Viral", "#Trending"]
        topic_tags = {
            "Maintenance Tips": ["#CarMaintenance", "#BMW3Series", "#CarCare"],
            "Performance": ["#CarPerformance", "#Tuning", "#Horsepower"],
            "Hidden Features": ["#ProTips", "#CarHacks", "#BMWTricks"],
            "Comparison": ["#CarComparison", "#BMW", "#AutoReview"]
        }
        
        selected_tags = (
            random.sample(brand_tags, 2) +
            random.sample(trending_tags, 2) +
            random.sample(topic_tags.get(topic, ["#CarEnthusiast"]), 2)
        )
        
        return selected_tags
    
    def _generate_captions(self, topic: str) -> Dict:
        """Caption'ları oluştur"""
        return {
            "short": f"BMW {topic} 🔧 | Mekanikler bunu istemez!",
            "medium": f"Tüm BMW sürücüleri: {topic} hakkında bunu biliyorsunuz mu? 🚗 Yorum yapın! 👇",
            "long": f"BMW {topic}: Çoğu insanın bilmediği önemli bilgiler! 🤯 Eğer BMW sahibiysen MUTLAKA izle! 🔔 #BMW #CarTips #Tutorial"
        }
    
    def batch_generate(self, topics: List[str], count: int = 3) -> List[Dict]:
        """
        Toplu script oluştur (haftalık içerik)
        
        Args:
            topics: BMW konuları
            count: Kaç tane script oluştur
        
        Returns:
            Script listesi
        """
        scripts = []
        for i in range(count):
            topic = random.choice(topics)
            script = self.generate_script(topic, video_length=30)
            scripts.append(script)
        
        return scripts
    
    def export_to_json(self, script: Dict, filename: str = None) -> str:
        """Scripti JSON olarak kaydet"""
        if filename is None:
            filename = f"script_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        with open(f"data/scripts/{filename}", "w", encoding="utf-8") as f:
            json.dump(script, f, ensure_ascii=False, indent=2)
        
        return filename


# Test
if __name__ == "__main__":
    generator = BMWContentGenerator()
    
    print("=" * 60)
    print("🚗 TikTok BMW Bot - İçerik Üretim Testi")
    print("=" * 60)
    
    # Tek script oluştur
    script = generator.generate_script("Maintenance Tips", video_length=30)
    
    print("\n📝 SCRIPT:")
    print(f"\n🎬 Hook: {script['hook']}")
    print(f"\n📌 Main Content: {script['main_content']}")
    print(f"\n➡️ Transition: {script['transition']}")
    print(f"\n⭐ Bonus Tip: {script['bonus_tip']}")
    print(f"\n🎯 CTA: {script['cta']}")
    print(f"\n#️⃣ Hashtags: {' '.join(script['hashtags'])}")
    print(f"\n💬 Captions:")
    print(f"   Short: {script['captions']['short']}")
    print(f"   Medium: {script['captions']['medium']}")
    print(f"   Long: {script['captions']['long']}")
    
    print("\n" + "=" * 60)
    print("✅ Script başarıyla oluşturuldu!")
    print("=" * 60)
