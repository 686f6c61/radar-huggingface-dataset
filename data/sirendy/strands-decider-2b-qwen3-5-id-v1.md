# siRendy/strands-decider-2B-qwen3.5-id-v1

## Resumen

strands-decider-2B-qwen3.5-id-v1 es un ajuste fino bilingüe (indonesio e inglés) del modelo StrandsAgents/strands-decider-2B-qwen3.5-v1-2610, un modelo de decisión discriminativo de 2.000 millones de parámetros construido sobre Qwen3.5-2B-Base. Lo publica el usuario siRendy en Hugging Face como adaptador LoRA (PEFT). Su función no es generar texto libre, sino responder preguntas estructuradas sobre un estado dado (un documento, mensaje o contexto) devolviendo probabilidades o puntuaciones ordinales.

El modelo se enmarca en la categoría de "modelos de decisión System-1": codifica el estado una sola vez y evalúa múltiples preguntas contra esa representación, lo que resulta casi tan rápido como evaluar una sola pregunta. Cada respuesta adopta una de tres formas: `noul` (probabilidad 0-1 para clasificación binaria), `choice` (distribución de probabilidad sobre opciones con nombre) o `score` (puntuación ordinal con rúbrica). Esto lo hace adecuado para tareas de enrutamiento de intención, detección de spam, análisis de sentimiento o clasificación multietiqueta.

La relevancia de este checkpoint concreto radica en que añade capacidad en indonesio (con mejoras de hasta +15,8 puntos en tareas de elección) preservando en gran medida el rendimiento en inglés mediante replay de experiencias y regularización KL. La ventana de contexto es de 4.096 tokens y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-2B-Base) con cabeza pointer para scoring de opciones; adaptador LoRA sobre capas de atención y feed-forward |
| Parametros totales | 2B (modelo base); adaptador LoRA con rango 48 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (repo en safetensors, 0,2 GB) |
| Idiomas soportados | indonesio (id), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B-Base, un transformer decoder-only de 2.000 millones de parámetros, y se ajusta mediante LoRA (r=48, α=96) sobre todas las capas de proyección de atención y feed-forward. Incorpora una cabeza pointer de dimensión 768 que puntúa cada opción a partir de su propia representación de estado oculto. El entrenamiento se realizó en 2 GPUs Tesla T4 con DDP, 2 épocas, micro-batch de 8 y acumulación de gradiente de 4 (batch efectivo de 32), con una tasa de aprendizaje de 1e-4 para el torso y 5e-4 para la cabeza.

Para evitar el olvido catastrófico del inglés se aplicó regularización KL (peso 0,4) contra el modelo base congelado y replay de experiencias con 1.635 filas en inglés (545 por cada tipo de respuesta). Los datos de entrenamiento provienen del dataset decider-id-v6 (15.605 filas) y de los conjuntos afaji/indonli, jakartaresearch/google-play-review e indonlp/NusaX-senti. Se aplicó suavizado ordinal (0,1) y barajado de opciones para mejorar la robustez. Tras el entrenamiento se realizó un escalado de temperatura sobre una partición bilingüe de calibración (978 filas), fijando una temperatura global de 1,860 almacenada en `strands_decider_config.json`.

## Capacidades

- Clasificación binaria mediante respuestas `noul` (probabilidad 0-1): detección de spam, urgencia, sarcasmo, toxicidad, entailment.
- Clasificación multietiqueta mediante respuestas `choice` (distribución sobre opciones nombradas): enrutamiento de intención, clasificación temática, análisis de emociones.
- Puntuación ordinal mediante respuestas `score` con rúbrica: valoración de sentimiento, calidad, severidad de odio.
- Evaluación eficiente de múltiples preguntas sobre un mismo estado: la codificación del estado se reutiliza entre preguntas.
- Capacidad bilingüe indonesio-inglés, con especial refuerzo en indonesio.
- No genera texto libre: es un modelo discriminativo de decisión.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso con agentes.
- No dispone de modo de pensamiento (thinking mode) ni capacidades de visión o audio.

## Casos de uso

- Moderación de contenido en indonesio: clasificación binaria (`noul`) de toxicidad, spam o hate speech en mensajes y reseñas, aprovechando la mejora de +8,8 puntos en tareas `noul` en indonesio.
- Enrutamiento de intención en asistentes conversacionales: uso de respuestas `choice` para asignar un mensaje de usuario a una intención concreta entre un conjunto de opciones, con +15,8 puntos de mejora en tareas de elección en indonesio.
- Análisis de sentimiento y valoración de reseñas: puntuación ordinal (`score`) de reseñas de Google Play o de sentimiento en redes sociales, con mejora de +14,5 puntos en la tarea gplay_review.
- Clasificación de documentos con múltiples preguntas: al codificar el estado una sola vez, se pueden evaluar varias preguntas (¿es urgente?, ¿de qué tema trata?, ¿qué sentimiento tiene?) sobre un mismo documento con coste casi constante.
- Detección de entailment y respuesta a preguntas: clasificación binaria de si un pasaje implica una hipótesis o si una pregunta es respondible, con +9,6 puntos en indonli_entail y +8,5 en idk_mrc_answerable.
- Análisis de aspectos en reseñas (hoasa_aspect): identificación de aspectos y su polaridad, con una mejora de +29,9 puntos respecto al modelo base.
- Filtrado y priorización en pipelines de atención al cliente: detección de urgencia y clasificación temática de tickets entrantes en indonesio e inglés.

## Benchmarks y rendimiento

Evaluación con test exacto de McNemar e intervalos de confianza bootstrap al 95%. El baseline es el modelo base sin modificar; ambos calibrados de forma independiente.

| Idioma | Conjunto | n | Base acc | FT acc | Δ | IC 95% | p |
|---|---|---|---|---|---|---|---|
| ID | Global | 1.749 | 0,720 | 0,836 | +11,6 | [+9,7, +13,6] | <0,001 |
| ID | noul | 583 | 0,840 | 0,928 | +8,8 | [+5,8, +11,8] | <0,001 |
| ID | choice | 583 | 0,662 | 0,820 | +15,8 | [+11,8, +19,7] | <0,001 |
| ID | score | 583 | 0,659 | 0,762 | +10,3 | [+6,9, +13,6] | <0,001 |
| EN | Global | 2.000 | 0,752 | 0,727 | -2,5 | [-3,8, -1,2] | <0,001 |
| EN | noul | 833 | 0,846 | 0,821 | -2,5 | [-4,2, -0,8] | 0,004 |
| EN | choice | 738 | 0,798 | 0,791 | -0,7 | [-2,7, +1,2] | 0,59 (n.s.) |
| EN | score | 429 | 0,487 | 0,434 | -5,4 | [-8,9, -1,9] | 0,004 |

Resultados por tarea en indonesio:

| Tarea | n | Base | FT | Δ |
|---|---|---|---|---|
| hoasa_aspect | 144 | 0,688 | 0,986 | +29,9 |
| gplay_review | 365 | 0,559 | 0,704 | +14,5 |
| emot_emotion | 439 | 0,654 | 0,765 | +11,2 |
| indonli_entail | 376 | 0,835 | 0,931 | +9,6 |
| idk_mrc_answerable | 130 | 0,838 | 0,923 | +8,5 |
| indolem_sentiment | 68 | 0,868 | 0,912 | +4,4 |
| smsa_sentiment | 205 | 0,829 | 0,859 | +2,9 |

Calibración (escalado de temperatura, T=1,860):

| Métrica | Antes | Después |
|---|---|---|
| ECE | 0,1203 | 0,0705 |
| NLL | 0,6503 | 0,5461 |
| Confianza media | 0,910 | 0,778 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 2B parámetros; en fp16 requiere aproximadamente 4-5 GB, y en cuantización de 4 bits podría reducirse a unos 1,5-2 GB (no se documentan cuantizaciones oficiales).
- GPU recomendadas: el entrenamiento se realizó en 2× Tesla T4, por lo que la inferencia cabe holgadamente en T4, RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 6 GB de VRAM en fp16.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen3.5-2B-Base, requiere cargar el modelo base y aplicar el adaptador; compatible con librerías PEFT de Hugging Face. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La model card destaca que evaluar muchas preguntas sobre un mismo estado es casi tan rápido como evaluar una sola.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strands-decider-2B-qwen3.5-id-v1 | 2B | 4.096 | Decisor discriminativo (LoRA) | Apache 2.0 | Hugging Face |
| StrandsAgents/strands-decider-2B-qwen3.5-v1-2610 | 2B | 4.096 | Decisor discriminativo (base en inglés) | no disponible | Hugging Face |
| Qwen3.5-2B-Base | 2B | no disponible | Transformer generativo | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables para establecer una comparación cuantitativa más allá de las cifras base incluidas en la sección de benchmarks.

## Limitaciones y advertencias

- El rendimiento en inglés empeora ligeramente respecto al modelo base: -2,5 puntos globales, con -5,4 puntos en tareas `score`. No es apto para sustituir al modelo base en inglés si la puntuación ordinal es crítica.
- La ventana de contexto es de 4.096 tokens; los estados superiores a unos 15.000 caracteres pueden truncar tokens de opciones y deben acortarse antes de la inferencia.
- El modelo no genera texto libre; solo produce probabilidades y puntuaciones estructuradas.
- Riesgo de alucinación estructuralmente bajo al ser discriminativo, pero las probabilidades pueden estar mal calibradas en distribuciones alejadas de los datos de entrenamiento.
- Sesgos potenciales heredados de los datasets de entrenamiento (reseñas de Google Play, NusaX, IndoNLI), no documentados explícitamente.
- Soporte limitado a indonesio e inglés; otros idiomas no están contemplados.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-2B-Base, cuyo dato no está disponible en la información proporcionada.
- El repositorio tiene 0 descargas y 1 like, por lo que no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/siRendy/strands-decider-2B-qwen3.5-id-v1
- Modelo base: https://huggingface.co/StrandsAgents/strands-decider-2B-qwen3.5-v1-2610
- Dataset decider-id-v6: https://www.kaggle.com/datasets/randyananda/decider-id-v6
- Dataset decider-id-v3: https://www.kaggle.com/datasets/randyananda/decider-id-v3
- Dataset IndoNLI: https://huggingface.co/datasets/afaji/indonli
- Dataset Google Play Review: https://huggingface.co/datasets/jakartaresearch/google-play-review
- Dataset NusaX-senti: https://huggingface.co/datasets/indonlp/NusaX-senti
