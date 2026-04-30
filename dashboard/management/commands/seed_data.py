from django.core.management.base import BaseCommand
from django.utils import timezone
from dashboard.models import Review, InstagramPost, Competitor, MonthlyStats
from datetime import datetime, timedelta
import random


class Command(BaseCommand):
    help = 'Seed demo data for ITK Analytics dashboard'

    def handle(self, *args, **options):
        self.stdout.write('Clearing old data...')
        Review.objects.all().delete()
        InstagramPost.objects.all().delete()
        Competitor.objects.all().delete()
        MonthlyStats.objects.all().delete()

        # Monthly stats
        months_data = [
            ('Ноябрь', 2023, 1, 12, 5, 38000, 820, 6060),
            ('Декабрь', 2023, 2, 14, 8, 42000, 910, 6100),
            ('Январь', 2024, 3, 18, 10, 45000, 980, 6150),
            ('Февраль', 2024, 4, 22, 14, 51000, 1150, 6250),
            ('Март', 2024, 5, 25, 18, 48000, 1040, 6330),
            ('Апрель', 2024, 6, 28, 22, 48000, 1080, 6400),
        ]
        for m in months_data:
            MonthlyStats.objects.create(
                month=m[0], year=m[1], month_order=m[2],
                reviews_2gis=m[3], reviews_instagram=m[4],
                ig_reach=m[5], ig_likes=m[6], ig_followers=m[7]
            )

        # Reviews
        positive_reviews = [
            ('Айгерим М.', '2gis', 'positive', 5, 'Педагоги', True,
             'Отличный колледж! Преподаватели очень опытные и внимательные. Лабораторная база современная, всё работает. Рекомендую всем, кто хочет получить IT-специальность.', 30),
            ('Данияр К.', 'instagram', 'positive', 5, 'Практика', True,
             'Проходил практику в этом колледже — всё на высшем уровне. Есть реальные проекты, стажировки у партнёров. Сразу устроился после выпуска.', 45),
            ('Зарина А.', '2gis', 'positive', 4, 'Атмосфера', True,
             'Уютная атмосфера, хорошие одногруппники. Мероприятия организованы отлично. Педагоги всегда готовы помочь разобраться с материалом.', 60),
            ('Серик Б.', '2gis', 'positive', 5, 'Оборудование', True,
             'Современные компьютеры, лицензионное ПО, быстрый интернет. Для IT-специальности это очень важно. Доволен выбором колледжа.', 20),
            ('Мадина Т.', 'instagram', 'positive', 5, 'Педагоги', True,
             'Прекрасные преподаватели! Особенно нравится, что они практикующие специалисты. Учёба проходит интересно, много практики.', 15),
            ('Арман Н.', '2gis', 'positive', 4, 'Мероприятия', True,
             'Активная студенческая жизнь. Хакатоны, конкурсы, спортивные события. Не только учёба, но и развитие.', 10),
            ('Лейла И.', 'instagram', 'positive', 5, 'Педагоги', False,
             'ИТК — лучший выбор для тех, кто хочет стать программистом в Алматы. Уровень знаний реально высокий!', 5),
            ('Тимур Ж.', '2gis', 'positive', 5, 'Оборудование', True,
             'Хорошая инфраструктура, новое оборудование. Серьёзный подход к обучению.', 7),
            ('Камила Р.', '2gis', 'positive', 4, 'Атмосфера', True,
             'Приятная атмосфера, уважительные преподаватели. Очень рада выбору этого колледжа.', 3),
            ('Нуржан С.', 'vk', 'positive', 5, 'Практика', True,
             'Стажировка организована хорошо. После практики сразу предложили работу в компании-партнёре.', 2),
        ]

        negative_reviews = [
            ('Бекзат Т.', '2gis', 'negative', 2, 'Расписание', False,
             'Расписание меняют без предупреждения. Несколько раз приходил на пары, а их переносили. Хотелось бы нормальный чат или приложение.', 30),
            ('Малика С.', 'instagram', 'negative', 3, 'Деканат', False,
             'Сложно дозвониться до деканата. Документы делают очень долго. В остальном колледж хороший, но бюрократия убивает.', 25),
            ('Нурсулу И.', '2gis', 'negative', 3, 'Столовая', False,
             'Столовая работает только до 13:00, это неудобно для вечерников. Хочется более длительного графика работы.', 20),
            ('Асет К.', '2gis', 'negative', 2, 'Расписание', False,
             'Постоянные изменения в расписании, о которых узнаёшь в день занятий. Нет нормальной системы оповещения.', 15),
            ('Гульнара О.', '2gis', 'negative', 2, 'Документы', False,
             'Долго оформляют справки. Три раза ходила, постоянно переносили. Хотелось бы онлайн-сервис.', 10),
            ('Руслан В.', 'vk', 'negative', 3, 'Деканат', True,
             'С деканатом сложно договориться, не всегда идут навстречу студентам.', 8),
            ('Акмарал Д.', '2gis', 'negative', 1, 'Расписание', False,
             'Хаотичное расписание, кабинеты постоянно меняют. Теряется много времени.', 5),
        ]

        neutral_reviews = [
            ('Алибек М.', '2gis', 'neutral', 3, '', True,
             'Обычный колледж. Есть плюсы и минусы. В целом образование дают неплохое.', 20),
            ('Самал Е.', 'instagram', 'neutral', 3, '', False,
             'Средний уровень. Многое зависит от конкретного преподавателя.', 15),
            ('Дарья К.', '2gis', 'neutral', 3, '', True,
             'Неплохое место для учёбы. Ничего сверхъестественного, но базу дают.', 10),
        ]

        now = timezone.now()
        for data in positive_reviews:
            Review.objects.create(
                author=data[0], source=data[1], sentiment=data[2],
                rating=data[3], category=data[4], is_answered=data[5],
                text=data[6], created_at=now - timedelta(days=data[7])
            )

        for data in negative_reviews:
            Review.objects.create(
                author=data[0], source=data[1], sentiment=data[2],
                rating=data[3], category=data[4], is_answered=data[5],
                text=data[6], created_at=now - timedelta(days=data[7])
            )

        for data in neutral_reviews:
            Review.objects.create(
                author=data[0], source=data[1], sentiment=data[2],
                rating=data[3], category=data[4], is_answered=data[5],
                text=data[6], created_at=now - timedelta(days=data[7])
            )

        # Instagram posts
        posts = [
            ('Наши студенты заняли 1-е место на хакатоне DigiSkills 2024! Гордимся командой! 🏆', 412, 38, 4200, '🏆', '#fce7f3', 10),
            ('День открытых дверей — более 200 абитуриентов посетили наш колледж! 💻', 387, 24, 3800, '💻', '#dbeafe', 20),
            ('Выпуск 2024: 94% трудоустройства в первый год! Поздравляем выпускников! 🎓', 356, 51, 5100, '🎓', '#d1fae5', 30),
            ('Партнёрство с Kaspi Bank — новые стажировки для студентов уже этим летом! 🤝', 298, 19, 3200, '🤝', '#fef3c7', 40),
            ('Новые лаборатории программирования открылись сегодня! Современное оборудование 💡', 267, 33, 2900, '💡', '#ede9fe', 50),
            ('Студенты ИТК на международной конференции молодых IT-специалистов в Астане 🚀', 241, 27, 2600, '🚀', '#fce7f3', 60),
        ]
        for p in posts:
            InstagramPost.objects.create(
                caption=p[0], likes=p[1], comments=p[2], reach=p[3],
                emoji=p[4], bg_color=p[5],
                published_at=now - timedelta(days=p[6])
            )

        # Competitors
        competitors_data = [
            ('ИТК Алматы (мы)', 4.3, 145, 6400, True),
            ('Алматинский МКС', 4.5, 210, 11200, False),
            ('Политехнический к.', 4.0, 98, 3800, False),
            ('Бизнес-колледж', 3.7, 67, 2900, False),
            ('МедиаТех колледж', 3.5, 44, 1500, False),
        ]
        for c in competitors_data:
            Competitor.objects.create(
                name=c[0], rating_2gis=c[1], reviews_count=c[2],
                instagram_followers=c[3], is_us=c[4]
            )

        self.stdout.write(self.style.SUCCESS('✅ Demo data seeded successfully!'))
        self.stdout.write(f'  Reviews: {Review.objects.count()}')
        self.stdout.write(f'  Posts: {InstagramPost.objects.count()}')
        self.stdout.write(f'  Competitors: {Competitor.objects.count()}')
        self.stdout.write(f'  Monthly stats: {MonthlyStats.objects.count()}')
