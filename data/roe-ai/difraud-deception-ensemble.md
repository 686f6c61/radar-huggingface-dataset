# roe-ai/difraud-deception-ensemble

## Resumen

DIFrauD deception ensemble es un sistema de clasificación de texto desarrollado por Roe AI que determina si un texto es engañoso en siete dominios distintos: correos de phishing, ofertas de empleo fraudulentas, spam por SMS, reseñas falsas de productos, noticias falsas, declaraciones políticas falsas y rumores falsos en Twitter. El sistema combina mediante media aritmética de probabilidades tres modelos ajustados con fine-tuning: Qwen3.5-9B, Kingsoft wps-decision-1 (también 9B) y RoBERTa-large (con tres semillas).

El ensemble alcanza un F1 medio de 0,8652 en el conjunto de test de DIFrauD, ligeramente por encima del mejor resultado publicado conocido (PreXIA, 0,8635). El repositorio ocupa 58 GB e incluye los seis checkpoints, las puntuaciones por fila, el código de evaluación y el código de entrenamiento, lo que permite reproducir el resultado completo. La licencia es Apache-2.0 y el modelo está orientado a inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de tres modelos: Qwen3.5-9B (transformer decoder), Kingsoft wps-decision-1 (transformer 9B) y RoBERTa-large (encoder bidireccional) |
| Parametros totales | No disponible de forma agregada; componentes: 9B + 9B + ~355M por semilla de RoBERTa |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens para los miembros 9B; 2.048 tokens para la variante qwen-9b-jobs en job postings |
| Tipos de cuantizacion | No disponible (pesos en bf16 para los 9B; safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El ensemble combina tres familias de modelos con historiales de entrenamiento diferentes. Los dos miembros de 9B (Qwen3.5-9B y wps-decision-1 v1.1) se ajustaron con LoRA sobre los 76.680 textos de entrenamiento de DIFrauD, con las ofertas de empleo fraudulentas repetidas 4 veces y los tuits 3 veces. Ambos responden en un único forward pass leyendo los logits de los tokens "yes" y "no" en la última posición, sin generar texto; la puntuación es log P(yes) − log P(no). El miembro wps-decision-1 emplea su formato de decisión propio con un bloque de estado y capas de atención completa que leen el bloque de texto en ambas direcciones.

RoBERTa-large se ajustó completamente (full fine-tune) como clasificador de pares de frases (descripción del dominio más texto), con tres semillas cuyas probabilidades se promedian en un voto. La media final del ensemble es equiponderada y no tiene parámetros ajustados. La justificación de combinar modelos distintos es que cometen errores diferentes: los dos 9B comparten backbone pero tienen historiales distintos, y RoBERTa lee en ambas direcciones, lo que favorece textos cortos como tuits. En test, el ensemble mejora a qwen-9b solo sobre todo en reseñas de productos (+0,023) y declaraciones políticas (+0,010). Existe además una variante qwen-9b-jobs entrenada con una pasada adicional solo sobre ofertas de empleo fraudulentas, leyendo 2.048 tokens en lugar de 512, que solo responde para ese dominio.

## Capacidades

- Clasificación binaria de engaño (deceptivo / no deceptivo) con probabilidad calibrada.
- Cobertura de siete dominios: phishing, job scams, SMS, product reviews, fake news, political statements y twitter rumours.
- Procesamiento de textos en inglés de hasta 512 tokens (2.048 en la variante de job scams).
- Salida estructurada con `p_deceptive` y decisión booleana `deceptive` (umbral 0,5).
- Inferencia en un solo forward pass para los miembros 9B, sin generación de texto.
- Procesamiento por lotes mediante `predict.py` con entrada JSONL.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Filtrado de correos de phishing en pasarelas de correo: el dominio `phishing` obtiene F1 de 0,990, por lo que el ensemble puede integrarse como clasificador previo a la entrega para marcar mensajes sospechosos con una probabilidad calibrada.
- Moderación de spam en SMS: con F1 de 0,996 en el dominio `sms`, es adecuado para pasarelas de mensajería que necesitan filtrar spam y phishing por SMS antes de la entrega al usuario.
- Detección de noticias falsas en plataformas editoriales: el dominio `fake_news` alcanza F1 de 0,995, lo que permite priorizar contenidos para revisión humana en flujos de verificación.
- Control de reseñas falsas en marketplaces: con F1 de 0,757 en `product_reviews`, puede usarse como señal auxiliar en pipelines de confianza de vendedores, combinado con otras heurísticas.
- Detección de ofertas de empleo fraudulentas en portales de empleo: el dominio `job_scams` obtiene F1 de 0,692, y la variante `qwen-9b-jobs` con contexto de 2.048 tokens está pensada específicamente para este caso, donde las ofertas suelen ser más largas.
- Verificación de declaraciones políticas en redacciones o fact-checking: el dominio `political_statements` obtiene F1 de 0,796, útil como primera pasada para priorizar afirmaciones a verificar manualmente.
- Monitorización de rumores en redes sociales: el dominio `twitter_rumours` obtiene F1 de 0,829, y el miembro RoBERTa bidireccional aporta especialmente en textos cortos como tuits.
- Evaluación offline de datasets de fraude: el repositorio incluye puntuaciones por fila y código de reproducción, lo que permite auditar el rendimiento antes de desplegar en producción.

## Benchmarks y rendimiento

DIFrauD test split, F1 binario sobre la clase deceptiva por dominio (umbral 0,5, sin ajuste sobre test):

| Dominio | Textos de test (deceptivos) | Este ensemble | PreXIA |
|---|---|---|---|
| Political statements | 1.250 (805) | 0,796 | 0,788 |
| Fake news | 2.046 (883) | 0,995 | 0,988 |
| Job scams | 1.430 (60) | 0,692 | 0,735 |
| Product reviews | 2.098 (1.050) | 0,757 | 0,721 |
| Phishing | 1.528 (608) | 0,990 | 0,990 |
| Twitter rumours | 579 (197) | 0,829 | 0,851 |
| SMS | 658 (128) | 0,996 | 0,972 |
| **Media** | 9.589 | **0,8652** | 0,8635 |

Rendimiento de cada miembro por separado en el mismo test:

| Sistema | F1 medio | Tamano |
|---|---|---|
| Qwen3.5-9B fine-tune (`qwen-9b`) | 0,858 | 18 GB |
| wps-decision-1 fine-tune (`wps-9b`) | 0,852 | 18 GB |
| RoBERTa-large, media de tres semillas | 0,857 | 4,3 GB |
| **El ensemble** | **0,865** | 58 GB |

El intervalo de confianza bootstrap al 95 % de la puntuación del ensemble es 0,847–0,880. El autor advierte que las etiquetas de test de DIFrauD son públicas y no existe leaderboard, por lo que cada trabajo reporta su propia puntuación; en el proyecto se evaluaron cuatro sistemas distintos sobre test (0,848, 0,852, 0,858 y 0,865), de modo que la diferencia de 0,002 frente a PreXIA debe tratarse como ruido.

## Requisitos de hardware

- VRAM para los miembros 9B: 18 GB por miembro en bf16 (pesos). El script `predict.py` carga un miembro cada vez, puntúa todos los textos, lo libera y pasa al siguiente, por lo que el pico de VRAM corresponde a un solo miembro 9B más los buffers de activación.
- RoBERTa-large: 4,3 GB para las tres semillas, ejecutable en GPU consumer.
- GPU recomendadas: el autor probó el pipeline en una NVIDIA H100 80 GB. En GPUs menores, reducir `--batch-tokens`.
- Opción ligera: las tres semillas de RoBERTa solas alcanzan F1 de 0,857 con una décima parte del tamano (4,3 GB), lo que permite despliegue en GPUs consumer como RTX 4090 o incluso inferencia en CPU.
- Despliegue: el repositorio usa `transformers` y un script `predict.py` propio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 medio DIFrauD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DIFrauD deception ensemble (este) | 9B + 9B + 3×RoBERTa-large | 512 (2.048 en job scams) | 0,865 | Apache-2.0 | Hugging Face, 58 GB |
| PreXIA (LREC-COLING 2024) | No disponible | No disponible | 0,8635 | No disponible | Publicación académica |
| qwen-9b (miembro del ensemble) | 9B | 512 | 0,858 | Apache-2.0 (hereda) | Incluido en el repo |
| RoBERTa-large (3 semillas) | ~355M × 3 | 512 | 0,857 | Apache-2.0 (hereda) | Incluido en el repo |

## Limitaciones y advertencias

- Solo soporta inglés; no hay evaluación en otros idiomas.
- El dominio `job_scams` es el más débil (F1 0,692) y tiene un desbalance severo (60 deceptivos de 1.430 textos); para producción en ese dominio conviene usar la variante `qwen-9b-jobs` con contexto de 2.048 tokens.
- El conjunto de test de DIFrauD es público y sin leaderboard; la comparación con PreXIA no es estadísticamente significativa (diferencia de 0,002 dentro del intervalo bootstrap).
- El ensemble completo requiere 58 GB de disco y ~18 GB de VRAM en el pico por miembro; no es viable en GPUs consumer para la versión completa, solo para el subconjunto RoBERTa.
- Los miembros 9B truncan los textos a 512 tokens, lo que puede perder información en documentos largos (excepto en la variante de job scams).
- El umbral de decisión es fijo en 0,5; no se documenta calibración específica para cada dominio.
- Riesgo de alucinación no aplica directamente al ser un clasificador binario, pero sí existe riesgo de falsos positivos y negativos según el dominio.
- No se documentan sesgos demográficos ni análisis de equidad.
- La licencia Apache-2.0 permite uso comercial, pero los modelos base (Qwen3.5-9B, wps-decision-1, RoBERTa-large) tienen sus propias licencias que deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roe-ai/difraud-deception-ensemble
- Dataset DIFrauD: https://huggingface.co/datasets/difraud/difraud
- Roe AI: https://roe-ai.com
- Sous (entrenamiento con decisiones del equipo): https://www.roe-ai.com/build
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base wps-decision-1: https://huggingface.co/Kingsoft-Office/wps-decision-1
- Modelo base RoBERTa-large: https://huggingface.co/FacebookAI/roberta-large
