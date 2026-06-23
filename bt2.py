from abc import ABC, abstractmethod

# ==========================================
# 1. CLASS DEFINITIONS & CORE OOP LOGIC
# ==========================================

class BaseLesson(ABC):
    """
    Abstract Base Class that serves as the foundation for all e-learning content.
    """
    # Class attributes
    platform_name = "Rikkei Academy LMS"
    base_completion_points = 10

    def __init__(self, lesson_code: str, title: str):
        # Validate format through static method before binding
        if not self.validate_lesson_code(lesson_code):
            raise ValueError("Invalid lesson code format!")
            
        self.lesson_code = lesson_code
        # Triggers property setter for normalization
        self.title = title
        # Encapsulated private attribute for lesson duration
        self.__duration_minutes = 0.0

    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, value: str):
        # Clean white spaces and convert into uppercase format
        self._title = " ".join(value.strip().split()).upper()

    @property
    def duration_minutes(self) -> float:
        """Read-only property. Strictly blocks external injection or distortion."""
        return self.__duration_minutes

    def set_duration(self, minutes: float):
        """Secure validation gateway to modify private duration attribute."""
        if minutes <= 0:
            raise ValueError("Duration minutes must be greater than 0.")
        self.__duration_minutes = minutes

    @abstractmethod
    def calculate_completion_score(self) -> float:
        """Abstract method to compute total experience points (XP) scored."""
        pass

    @abstractmethod
    def update_content(self, new_data):
        """Abstract method to poly-morphically update interior course metadata."""
        pass

    # Operator Overloading: Addition
    def __add__(self, other):
        if not isinstance(other, BaseLesson):
            return NotImplemented
        return self.duration_minutes + other.duration_minutes

    # Operator Overloading: Comparison (Less Than)
    def __lt__(self, other):
        if not isinstance(other, BaseLesson):
            return NotImplemented
        return self.duration_minutes < other.duration_minutes

    @staticmethod
    def validate_lesson_code(lesson_code: str) -> bool:
        """Ensures the entry starts with 'LMS' prefix and has exactly 10 characters."""
        return isinstance(lesson_code, str) and lesson_code.startswith("LMS") and len(lesson_code) == 10

    @classmethod
    def update_base_points(cls, new_points: int):
        """Allows administration to dynamically scale baseline platform XP points."""
        if new_points < 0:
            raise ValueError("Base completion points cannot be negative.")
        cls.base_completion_points = new_points


class VideoLesson(BaseLesson):
    """Subclass dedicated to Theory-based Video lectures."""
    
    def __init__(self, lesson_code: str, title: str):
        super().__init__(lesson_code, title)
        self.video_quality = "1080p"
        self.view_count = 0

    def calculate_completion_score(self) -> float:
        return self.base_completion_points + (self.duration_minutes * 0.5)

    def update_content(self, new_data):
        # Checks edge cases for negative duration inside a dict packet if supplied
        if isinstance(new_data, dict) and "duration" in new_data and new_data["duration"] <= 0:
            raise ValueError("Duration minutes must be greater than 0.")
            
        if isinstance(new_data, dict):
            if "video_quality" in new_data:
                self.video_quality = str(new_data["video_quality"])
            if "duration" in new_data:
                self.set_duration(new_data["duration"])
        print("[Video System]: Video lesson specifications updated successfully.")

    def play_video(self):
        """Simulates student engagement tracking by augmenting view counter metrics."""
        self.view_count += 1


class CodingChallenge(BaseLesson):
    """Subclass tracking automated coding practice challenges."""
    
    def __init__(self, lesson_code: str, title: str):
        super().__init__(lesson_code, title)
        self.number_of_testcases = 5
        self.difficulty_multiplier = 1.5

    def calculate_completion_score(self) -> float:
        return self.base_completion_points * self.number_of_testcases * self.difficulty_multiplier

    def update_content(self, new_data):
        if isinstance(new_data, int) or isinstance(new_data, float):
            if new_data <= 0:
                raise ValueError("Number of testcases must be greater than 0.")
            self.number_of_testcases = int(new_data)
        elif isinstance(new_data, dict) and "testcases" in new_data:
            if new_data["testcases"] <= 0:
                raise ValueError("Number of testcases must be greater than 0.")
            self.number_of_testcases = int(new_data["testcases"])
        print("[Coding Challenge System]: Core verification unit testcases modified.")


class HybridAssessment(VideoLesson, CodingChallenge):
    """
    Multiple Inheritance Class representing high-end supervised comprehensive final exams.
    Maintains systematic MRO tracking sequence.
    """
    def __init__(self, lesson_code: str, title: str):
        super().__init__(lesson_code, title)
        # Direct structural attributes initialization to prevent MRO alignment loss
        self.video_quality = "1080p"
        self.view_count = 0
        self.number_of_testcases = 5
        self.difficulty_multiplier = 1.5

    def calculate_completion_score(self) -> float:
        # Integrates custom score scaling logics from both structural lineages
        video_component = self.duration_minutes * 0.5
        coding_component = self.base_completion_points * self.number_of_testcases * self.difficulty_multiplier
        return video_component + coding_component

    def update_content(self, new_data):
        # Redirect parameters modification into coding branch architecture
        CodingChallenge.update_content(self, new_data)


# ==========================================
# 2. DUCK TYPING INTERFACE CLOUD SERVICES
# ==========================================

class AWSS3StorageService:
    def upload_lesson(self, lesson: BaseLesson):
        print("[System AWS S3]: Initializing bucket streaming pipelines to LMS...")
        print("Duck Typing Verification Successful!")
        print(f"Cloud S3 uploaded all resources for {lesson.lesson_code} into secured servers.")


class GoogleCloudStorageService:
    def upload_lesson(self, lesson: BaseLesson):
        print("[System GCS Storage]: Resolving optimal routing nodes via secure API...")
        print("Duck Typing Verification Successful!")
        print(f"GCS successfully synced lesson bucket: {lesson.lesson_code} across replication zones.")


def sync_to_cloud(cloud_service, lesson: BaseLesson):
    """Global independent synchronization interface driven by dynamic Duck Typing."""
    try:
        cloud_service.upload_lesson(lesson)
    except AttributeError:
        print("\n[CRITICAL ERROR] Cloud storage service variant is invalid or lacks signed API certificates.")


# ==========================================
# 3. INTERACTIVE CLI MENU SYSTEM
# ==========================================

def main():
    lessons = []
    current_lesson = None

    while True:
        print("\n===== RIKKEI ACADEMY LMS SIMULATOR PRO =====")
        print("1. Initialize New Lesson")
        print("2. View Current Lesson Info & Check MRO")
        print("3. Update Duration & Content Metrics (Polymorphism)")
        print("4. View Complete Performance Experience Reward (XP)")
        print("5. Merge Durations & Compare Lengths (Overloading)")
        print("6. Synchronize Core Course into Cloud Engine (Duck Typing)")
        print("7. Exit Program")
        print("=============================================")
        
        choice = input("Select function (1-7): ").strip()

        if choice == "1":
            print("\n--- CHOOSE CONTENT TYPE ---")
            print("1. Video Lesson (Theory)")
            print("2. Coding Challenge (Practice)")
            print("3. Hybrid Assessment (Comprehensive Exam)")
            type_sel = input("Select content configuration (1-3): ").strip()
            
            code = input("Enter 10-character lesson code: ").strip()
            if not BaseLesson.validate_lesson_code(code):
                print("Invalid lesson code! Must be exactly 10 characters and start with 'LMS'.")
                continue
                
            title = input("Enter lesson title: ")
            
            try:
                if type_sel == "1":
                    new_lesson = VideoLesson(code, title)
                    print("Theory Video Lesson deployed successfully!")
                elif type_sel == "2":
                    new_lesson = CodingChallenge(code, title)
                    print("Coding Challenge content deployed successfully!")
                elif type_sel == "3":
                    new_lesson = HybridAssessment(code, title)
                    print("Hybrid Assessment content deployed successfully!")
                else:
                    print("Unidentified structural type.")
                    continue
                
                lessons.append(new_lesson)
                current_lesson = new_lesson
                print(f"Active Course Target: {current_lesson.title}")
                
            except Exception as e:
                print(f"Deployment registration blocked: {e}")

        elif choice == "2":
            if not current_lesson:
                print("No content selected. Please initialize a lesson entry first.")
                continue
                
            print("\n--- CURRENT ACTIVE LESSON PROFILE ---")
            print(f"Type Variant: {type(current_lesson).__name__}")
            print(f"Platform: {current_lesson.platform_name}")
            print(f"Code identifier: {current_lesson.lesson_code}")
            print(f"Normalized Title: {current_lesson.title}")
            print(f"Duration Log: {current_lesson.duration_minutes} minutes")
            
            if hasattr(current_lesson, 'video_quality'):
                print(f"Video Resolution Stream: {current_lesson.video_quality}")
                print(f"Total Organic Views: {current_lesson.view_count}")
            if hasattr(current_lesson, 'number_of_testcases'):
                print(f"Configured Testcase Matrix: {current_lesson.number_of_testcases} instances")
                
            print(f"\n[MRO Architecture Trace]: {[cls.__name__ for cls in type(current_lesson).__mro__]}")

        elif choice == "3":
            if not current_lesson:
                print("No operational asset target selected.")
                continue
                
            print("\n--- CONTENT & TIME PARAMETERS MODIFICATION ---")
            print("1. Simulate Student Viewing Engagement (Video/Hybrid Only)")
            print("2. Update Structural Lesson Metrics (Duration, Testcases...)")
            task = input("Select operation sub-task (1-2): ").strip()
            
            try:
                if task == "1":
                    if isinstance(current_lesson, VideoLesson):
                        current_lesson.play_video()
                        print("Execution successful! Student logged watching video content.")
                        print(f"Updated view counter: {current_lesson.view_count} views.")
                    else:
                        print("Operation rejected. Active asset type profile cannot run video codecs.")
                elif task == "2":
                    # Manage core duration tracking adjustments
                    min_input = float(input("Enter new core lesson baseline duration minutes: "))
                    if min_input <= 0:
                        print("Thời lượng bài học và thông số kiểm thử không được nhỏ hơn hoặc bằng 0")
                        continue
                    current_lesson.set_duration(min_input)
                    
                    # Handles sub-class metrics mapping via polymorphic methods
                    if isinstance(current_lesson, HybridAssessment) or isinstance(current_lesson, CodingChallenge):
                        tests = int(input("Enter new verification units testing count: "))
                        if tests <= 0:
                            print("Thời lượng bài học và thông số kiểm thử không được nhỏ hơn hoặc bằng 0")
                            continue
                        current_lesson.update_content(tests)
                    elif isinstance(current_lesson, VideoLesson):
                        qual = input("Enter stream definition tier (e.g. 1080p, 4K): ").strip()
                        current_lesson.update_content({"video_quality": qual})
                        
                    print("Polymorphic structural reconfiguration complete!")
            except ValueError:
                print("Error processing system configuration. Check inputs values.")

        elif choice == "4":
            if not current_lesson:
                print("No context entry found.")
                continue
                
            print("\n--- COMPLETION REWARD SCORE SCHEME ---")
            print(f"Lesson Object: {current_lesson.title} ({type(current_lesson).__name__})")
            print(f"Baseline Universal XP: {BaseLesson.base_completion_points} XP")
            print(f"Current Logged Duration: {current_lesson.duration_minutes} minutes")
            
            if hasattr(current_lesson, 'number_of_testcases'):
                print(f"Challenge Testcase Factor: {current_lesson.number_of_testcases} entries")
                
            xp_reward = current_lesson.calculate_completion_score()
            print(f"Total Experience Points Granted upon completion: {xp_reward:,.0f} XP")

        elif choice == "5":
            if not current_lesson or len(lessons) < 2:
                print("Cross comparison processing requires at least 2 distinct dataset entries.")
                continue
                
            print("\n--- OVERLOADED OPERATOR PERFORMANCE BALANCING ---")
            print(f"Asset Context A: {current_lesson.title} ({current_lesson.duration_minutes} mins)")
            print("Select comparative target context profile:")
            
            peer_list = [l for l in lessons if l.lesson_code != current_lesson.lesson_code]
            for index, item in enumerate(peer_list):
                print(f"{index + 1}. Code: {item.lesson_code} | Title: {item.title} | Duration: {item.duration_minutes} mins")
                
            try:
                target_sel = int(input("Enter target array sequence integer: ")) - 1
                if 0 <= target_sel < len(peer_list):
                    counterpart = peer_list[target_sel]
                    
                    # Testing __lt__ operator overload
                    is_shorter = current_lesson < counterpart
                    print(f"\n[Comparison (__lt__)]: Lesson Length A shorter than Lesson B? -> {is_shorter}")
                    
                    # Testing __add__ operator overload
                    total_time = current_lesson + counterpart
                    print(f"[Aggregation (__add__)]: Combined total learning block volume: {total_time} minutes.")
                else:
                    print("Array location mapping out of register bounds.")
            except ValueError:
                print("Numeric digits conversion error.")

        elif choice == "6":
            if not current_lesson:
                print("Active data registry baseline missing.")
                continue
                
            print("\n--- DISTRIBUTED CLOUD GATEWAYS ---")
            print("1. Amazon Web Services S3 Pipeline Service")
            print("2. Google Cloud Storage Engine API")
            cloud_choice = input("Select structural destination cloud channel (1-2): ").strip()
            
            if cloud_choice == "1":
                provider = AWSS3StorageService()
            elif cloud_choice == "2":
                provider = GoogleCloudStorageService()
            else:
                print("Target network handshakes dropped.")
                continue
                
            sync_to_cloud(provider, current_lesson)

        elif choice == "7":
            print("\nThank you for using Rikkei Academy LMS Simulator Pro! Session terminated safely.")
            break
        else:
            print("Menu action execution context ambiguous, retry.")

# Abstract Instantiation Block Protection Verification (Edge Case 1)
try:
    abstract_block_test = BaseLesson("LMS0000000", "Fallback")
except TypeError:
    print("[SYSTEM TRACE]: Abstract Base Class validation successful. Direct creation of BaseLesson blocked.")

if __name__ == "__main__":
    main()