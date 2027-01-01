# SLM-Records/OPENGCM__GTM-v2-base

## Resumen

GTM-v2-base es un modelo de lenguaje de tipo GPT decoder-only desarrollado por SLM-Records dentro del proyecto OpenGCM. Se trata de un modelo base (pretrained) de aproximadamente 120 millones de parametros, entrenado desde cero en una unica GPU RTX Pro 6000 sobre unos 4.160 millones de tokens procedentes de una mezcla de corpus abiertos de web, contenido educativo y matematicas. Su ventana de contexto es de 1024 tokens.

El modelo resuelve, en esencia, un problema de investigacion: servir como referencia reproducible de preentrenamiento de un modelo de lenguaje pequeno (SLM) en hardware de gama consumer/workstation, empleando un reparto hibrido de optimizadores Muon (matrices 2D) y AdamW (embeddings, layernorms y sesgos). Es relevante porque documenta de forma transparente el coste, los datos y los resultados de un entrenamiento from-scratch a escala de ~120M de parametros, con una licencia Apache 2.0 permisiva.

Es importante subrayar que no es un modelo instruido ni de chat: completa texto, no sigue instrucciones de forma fiable y no tiene ajuste para precision factual. El autor lo presenta explicitamente como un modelo de investigacion y hobby, no como un sistema de produccion; existe un plan de publicar una variante SFT (UltraChat) como lanzamiento posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo nanoGPT (14 capas, 8 cabezas de atencion, dimension de embedding 704) |
| Parametros totales | ~119,4 M en la model card; 154.875.776 segun metadatos del Hub (embedding y cabeza de salida con pesos atados) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en fp32 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,6 GB; pesos fp32) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de inspiracion nanoGPT con 14 capas, 8 cabezas de atencion y dimension de embedding 704, con pesos atados entre embedding y cabeza de salida, lo que da unos 119,4 millones de parametros. Emplea la atencion fusionada `scaled_dot_product_attention` de PyTorch (kernel de tipo flash-attention) y un tokenizador BPE de GPT-2 via `tiktoken` con vocabulario de 50.257 tokens, sin tokenizador propio. El entrenamiento se realizo con autocast en bf16 y los pesos liberados estan en fp32.

El optimizador es un esquema hibrido: Muon para las matrices de pesos 2D y AdamW para embeddings, layernorms y sesgos, siguiendo recetas recientes de preentrenamiento eficiente. Se procesaron ~4,16 mil millones de tokens (40.690 pasos con batch efectivo de 100 y contexto de 1024), transmitidos en streaming con `datasets` de Hugging Face y mezclados/tokenizados al vuelo sin copia local fija. La composicion del corpus fue: FineWeb-Edu (45%), Cosmopedia-v2 (30%), FineMath (15%) y FineWeb (10%). Los corpus de codigo (The Stack v2, StarCoderData, the-stack-smol) se excluyeron deliberadamente porque requiere aceptar terminos de uso en el Hub. No se documenta RLHF ni DPO; es un checkpoint base. Este modelo es la segunda iteracion de la serie, guiada por las decisiones de diseno de GTM-v1-base (~100M de parametros y ~3B de tokens).

## Capacidades

- Generacion y continuacion de texto en ingles (modelo base, no instruido).
- Razonamiento y comprension limitada evaluable mediante likelihood-scoring en tareas de opcion multiple (HellaSwag, ARC-Easy, ARC-Challenge).
- Capacidad matematica incipiente derivada de la inclusion de FineMath en el corpus.
- Capacidad de codigo practicamente nula: no se incluyeron datos de codigo; puede generar texto con forma de codigo pero no codigo funcionalmente correcto.
- Sin soporte de tool calling ni function calling.
- Sin capacidad de agentes ni razonamiento multi-paso estructurado.
- Sin capacidades de vision, audio ni modo thinking.
- Multilingue: no; solo ingles.

## Casos de uso

- Investigacion en preentrenamiento de SLM: reproduccion de recetas (Muon + AdamW, streaming de datos, presupuesto de tokens) para estudiar el efecto de la mezcla de corpus y del optimizador a escala de ~120M de parametros. Es adecuado por su documentacion transparente y su bajo coste computacional.
- Baseline interno para comparativas: servir como punto de referencia en benchmarks de opcion multiple (likelihood-scoring) frente a versiones posteriores o a GPT-2 (124M) en experimentos academicos.
- Experimentos de decodificacion y analisis generativo: estudio de tendencias de repeticion, plantillas estructurales y calidad de continuacion en modelos base con contexto de 1024 tokens.
- Pruebas de infraestructura de inferencia: validar pipelines con vLLM, llama.cpp u Ollama montando un modelo pequeno de ~120M antes de escalar a tamanos mayores.
- Educacion y formacion: material practico para explicar desde cero como se entrena un transformer decoder-only, con datos, pasos y resultados reales.
- Etapas intermedias de fine-tuning experimental: punto de partida para probar SFT o DPO en tareas acotadas en ingles antes de invertir en modelos mas grandes.
- Analisis de sesgos y comportamiento en corpus web/educativos: estudiar que patrones linguisticos se aprenden con una mezcla concreta y en un presupuesto de ~4B de tokens.

## Benchmarks y rendimiento

Evaluacion mediante likelihood-scoring con 200 ejemplos por benchmark, checkpoint final en el paso 40.690 (~4,16B de tokens):

| Benchmark | GTM-v2-base | GTM-v1-base | GPT-2 (124M) | Random baseline |
|---|---|---|---|---|
| HellaSwag | 33,0% | 32,0% | ~28-29% | 25% |
| ARC-Easy | 43,0% | 42,5% | ~39,2% | ~25% |
| ARC-Challenge | 24,0% | 26,0% | ~22,5% | ~25% |

Perplejidad por corpus (menor es mejor), sobre texto recien transmitido y no usado en entrenamiento:

| Fuente | Perplejidad |
|---|---|
| Cosmopedia-v2 | 11,80 |
| FineMath | 13,04 |
| FineWeb-Edu | 27,68 |
| FineWeb | 47,34 |
| Global | 21,19 (frente a 22,87 de GTM-v1-base) |

El autor advierte que estas cifras deben leerse como "supera una linea base de 2019 en unos pocos benchmarks de opcion multiple concretos" y no como paridad general con GPT-2, que fue entrenado con ~10 veces mas tokens y evaluado de forma mucho mas amplia.

## Requisitos de hardware

- VRAM estimada: en fp32 los ~120M de parametros ocupan aproximadamente 0,5 GB; en bf16 o fp16, alrededor de 0,25 GB; en cuantizacion de 8 bits o 4 bits seria considerablemente menor (no disponible en la informacion proporcionada para cuantizaciones).
- GPU recomendadas: el modelo se entreno en una unica RTX Pro 6000; para inferencia es suficiente practicamente cualquier GPU moderna con 2-4 GB de VRAM, incluidas RTX 3060, RTX 4090, A100 y H100.
- Cabe sin dificultad en GPU consumer, incluidos portatiles con GPU discretas de gama baja.
- Opciones de despliegue: al estar en safetensors y PyTorch, es compatible con pipelines de Hugging Face; el autor no documenta configuraciones especificas para vLLM, llama.cpp, Ollama o TGI (no disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada; dado el tamano, se espera inferencia muy rapida, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (HellaSwag / ARC-Easy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GTM-v2-base | ~119,4M (154.875.776 en metadatos) | 1024 | 33,0% / 43,0% | Apache 2.0 | Hugging Face (SLM-Records) |
| GTM-v1-base | ~100M | no disponible | 32,0% / 42,5% | no disponible | misma serie |
| GPT-2 (124M) | 124M | 1024 | ~28-29% / ~39,2% | MIT / OpenAI model license | Hugging Face (openai-community) |

Nota: las cifras de GPT-2 provienen de una reproduccion verificada por el autor y no de una comparativa independiente. No se indica que el modelo iguale a GPT-2 en generacion libre, fundamentacion factual ni otros formatos fuera de estos benchmarks.

## Limitaciones y advertencias

- Sin recuperacion fiable de hechos: el modelo no produce de forma consistente respuestas factuales ("La capital de Francia es" puede derivar en contenido inventado pero fluido).
- Sin capacidad de codigo: no se incluyeron datos de codigo; puede imitar la forma del codigo pero no generar codigo funcionalmente correcto.
- No instruido: no sigue instrucciones ni responde preguntas en estilo conversacional; solo continua texto. Existe una version SFT futura, pero este repositorio es unicamente el checkpoint base.
- Tendencia a la repeticion: con decodificacion greedy o muestreo a baja temperatura puede entrar en bucles o fijarse en plantillas estructurales (listas numeradas, formatos de rellenar huecos).
- Contexto limitado a 1024 tokens, restrictivo para tareas de razonamiento largo o documentos extensos.
- Solo ingles: no hay soporte multilingue.
- Sesgos: no se documentan sesgos especificos, pero el modelo se entreno con datos web; se infiere la presencia de sesgos propios de esas fuentes (no cuantificado en la informacion proporcionada).
- Licencia Apache 2.0 permisiva, sin restricciones conocidas mas alla de las obligaciones de la propia licencia (atribucion y aviso de cambios).
- No apto para produccion segun el propio autor; pensado para investigacion y uso experimental.
- Los metadatos del Hub (154.875.776 parametros) no coinciden exactamente con la cifra de la model card (~119,4M); esta discrepancia no se explica en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/OPENGCM__GTM-v2-base
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Cosmopedia-v2: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia-v2
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Imagen referenciada en la model card: https://cdn-uploads.huggingface.co/production/uploads/6a487897487a4a16ab1124f2/Wubj03NXiHQmgfrGzExNZ.png
