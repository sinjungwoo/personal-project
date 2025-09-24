erDiagram
    USER {
        int id PK
        varchar username
        varchar email
        varchar password
        boolean is_staff
        boolean is_superuser
    }

    ARTIST {
        int id PK
        varchar name
        date debut_date
        text description
    }

    SCHEDULE {
        int id PK
        varchar title
        datetime start_time
        datetime end_time
        varchar location
        varchar category
        int artist_id FK
        int created_by_id FK
    }

    FANSCHEDULE {
        int id PK
        int fan_id FK
        int schedule_id FK
        datetime joined_at
    }

    USER ||--o{ SCHEDULE : "creates"
    ARTIST ||--o{ SCHEDULE : "has"
    USER ||--o{ FANSCHEDULE : "attends"
    SCHEDULE ||--o{ FANSCHEDULE : "registered in"
