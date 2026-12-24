# roe-ai/difraud-deception-ensemble

## Resumen
DIFrauD deception ensemble es un sistema de clasificación de texto desarrollado por Roe AI que determina si un texto es engañoso en siete dominios distintos: correos de phishing, ofertas de empleo fraudulentas, SMS spam, reseñas falsas de productos, noticias falsas, declaraciones políticas falsas y rumores falsos en Twitter. El sistema combina tres modelos afinados —Qwen3.5-9B, wps-decision-1 v1.1 (también de 9B) y RoBERTa-large— cuyas probabilidades se promedian con igual peso.

El modelo alcanza un F1 medio de 0.865 sobre el conjunto de test de DIFrauD, superando el resultado publicado más alto que los autores conocen (PreXIA, LREC-COLING 2024, 0.8635), aunque la diferencia de 0.002 está dentro del intervalo de confianza bootstrap del 95 % (0.847–0.880), por lo que se trata de un empate estadístico. El conjunto de repositorio ocupa 58 GB en total, repartidos entre los seis checkpoints publicados (dos afinados de Qwen3.5-9B, uno de wps-decision-1 y tres semillas de RoBERTa-large) junto con el código de evaluación y entrenamiento.

El modelo es relevante porque demuestra que un ensamble de modelos heterogéneos con afinado ligero puede acercarse o igualar el estado del arte en detección de fraude textual, y publica todo el material necesario para reproducir la puntuación sin depender de GPU para verificar el número.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Ensamble de tres modelos: Qwen3.5-9B (transformer decoder, MoE según base), wps-decision-1 v1.1 (9B) y RoBERTa-large (encoder bidireccional) |
| Parametros totales | No disponible como cifra agregada; el repo pesa 58 GB e incluye 9B + 9B + ~355M (RoBERTa-large) |
| Parametros activos | No disponible |
| Longitud de contexto | 512 tokens para los miembros de 9B (corte según paper DIFrauD); 2.048 tokens en la variante `qwen-9b-jobs` para ofertas de empleo; no disponible para RoBERTa-large |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors bf16; cada 9B ocupa 18 GB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El ensamble promedia con igual peso las probabilidades de tres miembros, cada uno consultado en un formato propio. El miembro Qwen3.5-9B se consulta mediante plantilla de chat: el mensaje de sistema nombra el dominio y el usuario introduce el texto, y el modelo responde "yes" o "no" como primer token; la puntuación es la diferencia log P(yes) − log P(no) en un único forward pass, sin generación de texto. La variante `qwen-9b-jobs` es el mismo modelo entrenado una pasada adicional solo con ofertas fraudulentas de empleo y con 2.048 tokens de contexto, y responde únicamente para ese dominio. El miembro wps-decision-1 v1.1 emplea su formato de decisión (bloque `<state>` con el texto y pregunta con opciones A/B), con capas de atención completa bidireccional sobre el texto. RoBERTa-large se usa como clasificador de pares de frases (descripción del dominio + texto) y se afinaron tres semillas (`s42`, `s43`, `s44`) cuyas probabilidades se promedian en un único voto.

Todos los miembros se entrenaron sobre los 76.680 textos de entrenamiento de DIFrauD, replicando cuatro veces las ofertas de empleo fraudulentas y tres veces los tuits. Los modelos de 9B se ajustaron con LoRA; RoBERTa-large se afinó completo. La selección del ensamble se hizo únicamente sobre validación con una regla predefinida, y ninguna decisión se ajustó sobre el test. El propietario destaca que los errores de los miembros son distintos: RoBERTa aporta lectura bidireccional, útil en textos cortos como tuits, y el ensamble mejora sobre `qwen-9b` en reseñas de productos (+0.023) y declaraciones políticas (+0.010).

## Capacidades
- Clasificación binaria de engaño (deceptivo / no deceptivo) en siete dominios: phishing, estafas de empleo, SMS, reseñas de productos, noticias falsas, declaraciones políticas y rumores en Twitter.
- Salida probabilística (`p_deceptive`) y decisión binaria con umbral fijo de 0,5.
- Inferencia en un único forward pass para los miembros de 9B: leen los logits de los tokens de respuesta sin generar texto.
- Soporte de proceso por lotes vía `predict.py --input texts.jsonl --out predictions.jsonl`.
- Modelo multimodal en cuanto a arquitectura (cada dominio se condiciona mediante prompt), pero sin capacidades de visión o audio.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- Multilingüe: no; solo inglés.

## Casos de uso
- Filtrado de phishing en pasarelas de correo: el miembro RoBERTa y los 9B puntúan cada correo entrante y el ensamble produce una probabilidad de engaño; el dominio `phishing` alcanzó F1 0.990 en test, lo que lo hace adecuado como capa de pre-clasificación antes de reglas más costosas.
- Moderación de reseñas de productos en marketplaces: el dominio `product_reviews` obtiene F1 0.757, la segunda puntuación más baja del conjunto; es el caso donde el ensamble aporta más sobre `qwen-9b` (+0.023), aunque conviene complementarlo con revisiones humanas por el margen de error.
- Detección de ofertas de empleo fraudulentas en portales: la variante `qwen-9b-jobs` con 2.048 tokens permite leer descripciones largas; el dominio `job_scams` obtiene F1 0.692, el más bajo, por lo que debe usarse como señal de triaje y no como decisión automática.
- Verificación de rumores y noticias en redes sociales: los dominios `twitter_rumours` (F1 0.829) y `fake_news` (F1 0.995) permiten puntuar publicaciones cortas y artículos, con RoBERTa aportando atención bidireccional específicamente útil en tuits.
- Detección de spam y smishing en pasarelas de SMS: el dominio `sms` alcanza F1 0.996, el más alto del conjunto, lo que justifica su uso en filtros en tiempo real con umbral 0,5.
- Análisis de declaraciones políticas y verificación factual: el dominio `political_statements` obtiene F1 0.796 y el ensamble mejora +0.010 sobre `qwen-9b` solo, lo que lo hace útil en redacciones de verificación como primera criba.
- Despliegue ligero en entornos con poca GPU: usar solo las tres semillas de RoBERTa-large (4,3 GB, F1 medio 0.857) como alternativa al ensamble completo de 58 GB cuando el presupuesto de memoria sea limitado.

## Benchmarks y rendimiento
Resultados en el split de test de DIFrauD, F1 binario sobre la clase deceptiva (umbral 0,5, sin ajuste en test):

| Dominio | Textos de test (deceptivos) | Este ensamble | PreXIA |
|---|---|---|---|
| Declaraciones políticas | 1.250 (805) | 0.796 | 0.788 |
| Noticias falsas | 2.046 (883) | 0.995 | 0.988 |
| Estafas de empleo | 1.430 (60) | 0.692 | 0.735 |
| Reseñas de productos | 2.098 (1.050) | 0.757 | 0.721 |
| Phishing | 1.528 (608) | 0.990 | 0.990 |
| Rumores en Twitter | 579 (197) | 0.829 | 0.851 |
| SMS | 658 (128) | 0.996 | 0.972 |
| Media | 9.589 | 0.8652 | 0.8635 |

Rendimiento de cada miembro sobre el mismo test:

| Sistema | F1 medio | Tamaño |
|---|---|---|
| Afinado de Qwen3.5-9B (`qwen-9b`) | 0.858 | 18 GB |
| Afinado de wps-decision-1 (`wps-9b`) | 0.852 | 18 GB |
| RoBERTa-large (media de tres semillas) | 0.857 | 4,3 GB |
| El ensamble | 0.865 | 58 GB |

El intervalo de confianza bootstrap al 95 % de la puntuación del ensamble es 0.847–0.880, por lo que la diferencia con PreXIA (0.8635) no es significativa. Los propios autores advierten que se puntuaron más de una docena de sistemas sobre test a lo largo del proyecto (0.848, 0.852, 0.858 y 0.865 en las últimas cuatro versiones), y que las etiquetas de test de DIFrauD son públicas sin leaderboard.

## Requisitos de hardware
- VRAM estimada para inferencia: cada miembro de 9B necesita 18 GB en bf16 (36 GB en total para los dos); RoBERTa-large ronda 4,3 GB entre las tres semillas. `predict.py` carga un miembro cada vez, puntúa todos los textos y libera la memoria antes de cargar el siguiente, por lo que el pico es de 18 GB más el coste del lote.
- GPU recomendadas: NVIDIA H100 80 GB es la configuración sobre la que los autores probaron `predict.py`.
- Cabe en GPU de consumo: no se confirma en la información proporcionada; con `--batch-tokens` reducido podría intentarse en GPUs de 24 GB para un miembro de 9B, pero el propietario no lo documenta. El subconjunto RoBERTa (4,3 GB) sí es viable en GPUs de consumo.
- Opciones de despliegue: el script `predict.py` incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El pipeline de Hugging Face es `text-classification` y el repo está marcado `endpoints_compatible`.
- Latencia y throughput: no disponible. Cada miembro de 9B responde en un único forward pass sin generación, lo que reduce el coste frente a modelos generativos.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | F1 medio en DIFrauD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DIFrauD deception ensemble (este) | 9B + 9B + RoBERTa-large (58 GB) | 512 tokens (2.048 en `qwen-9b-jobs`) | 0.865 | Apache-2.0 | Hugging Face, código y pesos publicados |
| PreXIA (LREC-COLING 2024) | No disponible | No disponible | 0.8635 | No disponible | Publicación, sin pesos publicados en la información disponible |
| Solo RoBERTa-large (tres semillas) | ~355M (4,3 GB) | No disponible | 0.857 | Apache-2.0 (base) | Incluido en el repo |
| Solo Qwen3.5-9B afinado | 9B (18 GB) | 512/2.048 tokens | 0.858 | Apache-2.0 (base) | Incluido en el repo |
| Solo wps-decision-1 afinado | 9B (18 GB) | 512 tokens | 0.852 | No disponible | Incluido en el repo |

## Limitaciones y advertencias
- La comparación con PreXIA no es concluyente: la diferencia media (0.8652 frente a 0.8635) cae dentro del intervalo bootstrap del 95 % (0.847–0.880).
- Riesgo de sobreajuste a las etiquetas públicas de test: los autores reconocen haber puntuado más de una docena de sistemas sobre test; las etiquetas son abiertas y no hay leaderboard.
- Dominios con rendimiento bajo: estafas de empleo (F1 0.692), reseñas de productos (0.757) y declaraciones políticas (0.796) muestran un margen de error considerable; no deben automatizarse decisiones de alto impacto solo con este modelo.
- Fuertemente desbalance de clases en varios dominios (por ejemplo, 60 deceptivos de 1.430 en estafas de empleo), lo que limita la fiabilidad del F1 en clases minoritarias.
- Solo inglés: no hay datos de rendimiento en español ni en otros idiomas.
- El corte a 512 tokens descarta el resto del texto; solo la variante `qwen-9b-jobs` amplía a 2.048 tokens y se limita al dominio de ofertas de empleo.
- El repositorio pesa 58 GB, lo que complica su despliegue en entornos con almacenamiento o ancho de banda limitados.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ) ni integración prevista con servidores de inferencia de alto rendimiento.
- No se documentan mecanismos de tool calling, agentes ni modo de pensamiento; el uso es estrictamente de clasificación.
- Las licencias de los modelos base (Qwen3.5-9B y wps-decision-1) deben verificarse antes de uso comercial; el propietario indica que base y datos se acreditan en la sección de licencia del repositorio, no en el extracto disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/roe-ai/difraud-deception-ensemble
- Conjunto de datos DIFrauD: https://huggingface.co/datasets/difraud/difraud
- Sitio de Roe AI: https://roe-ai.com
- Plataforma Sous (entrenar modelos propios): https://www.roe-ai.com/build
