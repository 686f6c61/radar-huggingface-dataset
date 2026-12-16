# tencent/TiMiHOKGameTranslator

## Resumen

TiMiHOKGameTranslator es un proyecto de código abierto publicado por Tencent (concretamente el equipo del proyecto Honor of Kings del estudio TiMi L1) que agrupa una cadena de herramientas completa para la localización de videojuegos: traducción automática, captura de datos en tiempo de ejecución, reconstrucción visual en el editor y control de calidad lingüístico (LQA). No es un modelo de lenguaje aislado, sino un repositorio de 4,5 GB que integra plugins para Unity y Unreal Engine, una plataforma web de gestión de LQA y un conjunto de evaluación de traducción de 4500 entradas en 15 géneros de juego.

El objetivo es resolver tres problemas específicos del sector: desbordamiento de texto (texto que excede su caja), traducciones omitidas e inconsistencia de terminología propia del juego. La cadena de traducción está adaptada al modelo de traducción de Tencent, Hy-MT3, que soporta 33 idiomas y ofrece control de terminología y preservación de marcado estructurado (JSON, XML, etiquetas de texto enriquecido).

Su relevancia radica en que cubre el ciclo completo desde la traducción hasta la detección automática de defectos y la apertura de tickets en sistemas como Bugzilla o Zentao, lo que reduce la intervención humana antes de la revisión final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio es una cadena de herramientas, no un modelo único; el motor de traducción subyacente es Hy-MT3) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 33 idiomas en el motor de traducción Hy-MT3; 14 idiomas objetivo en el conjunto de evaluación (en, vi, th, id, zh-Hant, fr, de, ru, ja, pt-BR, ko, ar, es, tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de código y datos; tamaño total 4,5 GB) |

## Arquitectura y entrenamiento

El repositorio se organiza en ocho submódulos: la cadena de traducción (`TiMi_HOK_Game_Translator`), el conjunto de evaluación (`GameTrans_EvalSet`), plugins de captura y restauración para Unity y Unreal, una herramienta de subida de datos y la plataforma web `LQA_WMP` con su servicio de reconocimiento por IA. La arquitectura del sistema es de tipo «captura una vez, restaura en cualquier idioma»: la fase de captura registra el árbol de nodos UI, el texto, la clave de localización y una captura de pantalla; la fase de restauración reemplaza el texto por la traducción y vuelve a renderizar la escena en el editor, exponiendo desbordamientos, solapamientos y omisiones sin volver a ejecutar el juego en cada idioma.

La plataforma `LQA_WMP` está construida con Python 3.12, Django 5.1, Celery, MySQL 8 y Redis 7 en el backend, y Vue 3, Vite 5 y Element Plus en el frontend. El servicio de reconocimiento usa Flask y admite un adaptador OCR intercambiable con nueve implementaciones. El despliegue se realiza con Docker Compose.

No se han publicado detalles sobre el entrenamiento del modelo de traducción subyacente (Hy-MT3) en la información disponible. El conjunto de evaluación contiene 4500 entradas en chino distribuidas en 15 géneros (MOBA 410, MMO 324, terror 293, casual 333, lucha 315, carreras 290, mundo abierto 333, acción-aventura 309, sandbox 289, shooter 306, RPG 305, simulación 286, SLG 276, estilo chino 255, juegos de mesa 176), cada una con glosarios en 14 idiomas.

## Capacidades

- Traducción automática de texto de videojuegos con control de terminología y estilo.
- Preservación de marcado estructurado (JSON, XML, etiquetas de texto enriquecido) y de delimitadores.
- Captura en tiempo de ejecución de árboles de UI, texto, claves de localización y capturas de pantalla en Unity y Unreal Engine.
- Restauración de escenas en el editor con reemplazo de texto por idioma y detección de problemas visuales.
- Reconocimiento automático por IA de omisiones, errores de traducción, desbordamiento de texto, claves ausentes y solapamientos.
- Gestión de defectos con integración en Bugzilla 5.x y Zentao, con apertura individual, por lotes y automática, además de verificación de regresiones.
- Gestión de proyectos y roles (superadministrador, administrador de proyecto, probador, desarrollador) con tokens de acceso por API.
- Disparo de tareas de restauración mediante webhooks (Jenkins, GitLab CI o servicio propio).
- Evaluación de calidad de traducción con 4500 entradas y glosarios en 14 idiomas.

## Casos de uso

- Localización de videojuegos en producción: la cadena de traducción genera tablas clave→traducción para 33 idiomas con control de terminología, lo que permite mantener consistencia de nombres propios y términos del juego entre versiones.
- Control de calidad visual automatizado: tras traducir, los plugins de restauración vuelven a renderizar las pantallas en el editor y el servicio de IA detecta desbordamientos y solapamientos antes de que lleguen a producción.
- Integración en pipelines de CI/CD: la plataforma expone webhooks que disparan tareas de restauración desde Jenkins o GitLab CI, de modo que cada compilación puede validar automáticamente las traducciones nuevas.
- Gestión de defectos de localización: los hallazgos de la IA se convierten en tickets en Bugzilla o Zentao con un clic, con seguimiento y verificación de regresiones posteriores.
- Evaluación comparativa de motores de traducción: `GameTrans_EvalSet` ofrece 4500 entradas con glosarios en 14 idiomas para medir la adherencia terminológica y la calidad de distintos motores en contextos de juego.
- Auditoría de textos en juegos ya publicados: la captura en tiempo de ejecución (botón flotante o F9 en Unity, `r.EnableLQATool 1` en Unreal) permite extraer el estado actual de la interfaz sin modificar el código del juego.
- Validación de textos de UI con texto enriquecido: la preservación de marcado estructurado permite traducir cadenas con etiquetas y placeholders sin romper el formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el modelo de traducción subyacente ni sus requisitos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: la plataforma `LQA_WMP` se despliega con Docker Compose; los plugins de Unity y Unreal se integran en el editor del motor correspondiente. No se indican opciones de servidor de inferencia como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 4,5 GB.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada proyectos comparables de localización de videojuegos con cadena completa de captura, restauración y LQA.

## Limitaciones y advertencias

- La información disponible no detalla el modelo de traducción subyacente (Hy-MT3): no se conocen sus parámetros, contexto ni requisitos de hardware.
- El repositorio es una cadena de herramientas, no un modelo listo para usar; requiere integración con Unity o Unreal Engine y despliegue de la plataforma web.
- La detección automática depende de OCR con adaptador intercambiable; la precisión real no está documentada en la información disponible.
- No se especifican sesgos conocidos ni tasas de alucinación del motor de traducción.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los submódulos y del modelo Hy-MT3 por separado.
- Los idiomas objetivo del conjunto de evaluación son 14, aunque el motor declara 33; no se detalla la cobertura completa.
- No se documentan limitaciones de longitud de contexto ni de idiomas concretos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tencent/TiMiHOKGameTranslator
- Colección Hy-MT3: https://huggingface.co/collections/tencent/hy-mt3
- Cadena de traducción: https://huggingface.co/tencent/TiMiHOKGameTranslator/tree/main/timi_hok_game_translator/TiMi_HOK_Game_Translator
- Conjunto de evaluación: https://huggingface.co/tencent/TiMiHOKGameTranslator/tree/main/timi_hok_game_translator/GameTrans_EvalSet
- Plugin de captura Unity: https://huggingface.co/tencent/TiMiHOKGameTranslator/tree/main/timi_hok_game_translator/Unity_LQATool_Plugin
- Plugin de restauración Unity: https://huggingface.co/tencent/TiMiHOKGameTranslator/tree/main/timi_hok_game_translator/Unity_LQARestore_Plugin
- Plugin de captura Unreal: https://huggingface.co/tencent/TiMiHOKGameTranslator/tree/main/timi_hok_game_translator/UE_LQATool_Plugin
- Herramienta de subida Unreal: https://huggingface.co/tencent/TiMiHOKGameTranslator/tree/main/timi_hok_game_translator/UE_LQAUpload_Tool
- Plugin de restauración Unreal: https://huggingface.co/tencent/TiMiHOKGameTranslator/tree/main/timi_hok_game_translator/UE_LQARestore_Plugin
- Plataforma LQA: https://huggingface.co/tencent/TiMiHOKGameTranslator/tree/main/timi_hok_game_translator/LQA_WMP
