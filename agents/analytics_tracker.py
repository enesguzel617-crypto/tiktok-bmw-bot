"""
Analytics Tracker Agent - Performans Takibi
Video performance, engagement ve growth metrikleri izler
"""

from datetime import datetime, timedelta
from typing import Dict, List
import json

class AnalyticsTracker:
    """TikTok video performansını takip eder"""
    
    def __init__(self):
        self.videos = []
        self.daily_stats = []
        self.growth_targets = {
            "daily_followers": 50,
            "weekly_followers": 350,
            "monthly_followers": 1500,
            "avg_views_per_video": 10000,
            "avg_engagement_rate": 8.5
        }
    
    def log_video(self, video_data: Dict) -> Dict:
        """
        Video verilerini kaydeder
        
        Args:
            video_data: Video bilgileri
        
        Returns:
            Logged video dict
        """
        video_record = {
            "id": len(self.videos) + 1,
            "title": video_data.get("title"),
            "posted_at": datetime.now().isoformat(),
            "views": 0,
            "likes": 0,
            "comments": 0,
            "shares": 0,
            "followers_gained": 0,
            "engagement_rate": 0.0,
            "status": "tracking"
        }
        
        self.videos.append(video_record)
        return video_record
    
    def update_metrics(self, video_id: int, metrics: Dict) -> Dict:
        """
        Video metriklerini günceller
        
        Args:
            video_id: Video ID
            metrics: Güncellenecek metrikler
        
        Returns:
            Updated video dict
        """
        if video_id <= len(self.videos):
            video = self.videos[video_id - 1]
            video.update(metrics)
            
            # Engagement rate hesapla
            total_engagements = video["likes"] + video["comments"] + video["shares"]
            video["engagement_rate"] = (total_engagements / max(video["views"], 1)) * 100
            
            return video
        return None
    
    def get_daily_stats(self) -> Dict:
        """Günlük istatistikleri hesaplar"""
        if not self.videos:
            return {}
        
        today = datetime.now().date()
        today_videos = [v for v in self.videos if datetime.fromisoformat(v["posted_at"]).date() == today]
        
        if not today_videos:
            return {"date": today, "videos": 0, "total_views": 0, "total_engagement": 0}
        
        total_views = sum(v["views"] for v in today_videos)
        total_engagement = sum(v["likes"] + v["comments"] + v["shares"] for v in today_videos)
        
        return {
            "date": today,
            "videos_posted": len(today_videos),
            "total_views": total_views,
            "total_engagement": total_engagement,
            "avg_engagement_rate": sum(v["engagement_rate"] for v in today_videos) / len(today_videos)
        }
    
    def get_weekly_report(self) -> Dict:
        """Haftalık rapor oluşturur"""
        today = datetime.now()
        week_ago = today - timedelta(days=7)
        
        week_videos = [v for v in self.videos 
                      if week_ago <= datetime.fromisoformat(v["posted_at"]) <= today]
        
        if not week_videos:
            return {}
        
        total_views = sum(v["views"] for v in week_videos)
        total_likes = sum(v["likes"] for v in week_videos)
        total_comments = sum(v["comments"] for v in week_videos)
        total_shares = sum(v["shares"] for v in week_videos)
        total_followers = sum(v["followers_gained"] for v in week_videos)
        
        return {
            "period": f"{week_ago.date()} to {today.date()}",
            "videos_posted": len(week_videos),
            "total_views": total_views,
            "total_likes": total_likes,
            "total_comments": total_comments,
            "total_shares": total_shares,
            "followers_gained": total_followers,
            "avg_views_per_video": total_views / len(week_videos) if week_videos else 0,
            "avg_engagement_rate": sum(v["engagement_rate"] for v in week_videos) / len(week_videos)
        }
    
    def get_best_performers(self, limit: int = 5) -> List[Dict]:
        """En iyi performans gösteren videoları döner"""
        sorted_videos = sorted(self.videos, key=lambda x: x["views"], reverse=True)
        return sorted_videos[:limit]
    
    def get_growth_report(self) -> Dict:
        """Büyüme raporunu hazırlar"""
        weekly_report = self.get_weekly_report()
        
        growth_analysis = {
            "targets": self.growth_targets,
            "actual": {
                "weekly_followers": weekly_report.get("followers_gained", 0),
                "avg_views_per_video": weekly_report.get("avg_views_per_video", 0),
                "avg_engagement_rate": weekly_report.get("avg_engagement_rate", 0)
            },
            "status": "tracking"
        }
        
        return growth_analysis


class EngagementOptimizer:
    """Engagement oranını optimize eder"""
    
    def __init__(self):
        self.engagement_patterns = {
            "posting_time": {
                "18:00": {"engagement": 9.2},
                "20:00": {"engagement": 8.8},
                "19:30": {"engagement": 8.5}
            },
            "content_type": {
                "tutorial": {"engagement": 9.1},
                "entertainment": {"engagement": 7.8},
                "tips": {"engagement": 8.5},
                "review": {"engagement": 7.2}
            },
            "duration": {
                "15s": {"engagement": 7.5},
                "30s": {"engagement": 8.9},
                "60s": {"engagement": 6.2}
            }
        }
    
    def recommend_optimizations(self, video_stats: Dict) -> List[str]:
        """
        Video performansı için öneriler sunar
        
        Args:
            video_stats: Video istatistikleri
        
        Returns:
            Recommendations list
        """
        recommendations = []
        engagement = video_stats.get("engagement_rate", 0)
        
        if engagement < 5:
            recommendations.append("⚠️ Engagement rate düşük - Hook'u güçlendir")
            recommendations.append("💡 Video başında daha çekici içerik kullan")
        
        if video_stats.get("shares", 0) < video_stats.get("likes", 0) * 0.1:
            recommendations.append("📢 Call-to-Action'ı güçlendir")
            recommendations.append("🔄 Share etmeye teşvik et")
        
        if video_stats.get("comments", 0) < video_stats.get("likes", 0) * 0.05:
            recommendations.append("💬 Soru sorarak comments artır")
            recommendations.append("👥 Community'ye katıl, yorumlara cevap ver")
        
        recommendations.append("✅ Consistency: Düzenli posting devam et")
        recommendations.append("🎯 Trending sounds ve hashtags kullan")
        
        return recommendations


# Test
if __name__ == "__main__":
    tracker = AnalyticsTracker()
    
    # Test video ekle
    video = tracker.log_video({"title": "BMW Modification Tutorial"})
    print("Video Logged:", video)
    
    # Metrikleri güncelle
    updated = tracker.update_metrics(1, {
        "views": 15000,
        "likes": 1200,
        "comments": 340,
        "shares": 180,
        "followers_gained": 45
    })
    print("\nUpdated Metrics:", updated)
    
    # Haftalık rapor
    print("\nWeekly Report:")
    print(json.dumps(tracker.get_weekly_report(), indent=2, default=str))
    
    # Engagement önerileri
    optimizer = EngagementOptimizer()
    recommendations = optimizer.recommend_optimizations(updated)
    print("\nRecommendations:")
    for rec in recommendations:
        print(f"  {rec}")
