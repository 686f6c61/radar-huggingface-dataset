# shimmyyyyyyy/SRI-LANKA-GPT-1.5B-LoRA

## Resumen
SRI-LANKA-GPT-1.5B-LoRA es un adaptador LoRA de QLoRA publicado por el usuario shimmyyyyyyy sobre el modelo base `unsloth/Qwen2.5-1.5B-unsloth-bnb-4bit`, una version cuantizada a 4 bits del Qwen2.5-1.5B de Alibaba. Su proposito es especializar un modelo de 1.500 millones de parametros en conocimiento sobre Sri Lanka (historia, geografia, gastronomia, cultura, festividades, religiones, patrimonio UNESCO, fauna, lenguas, sociedad, economia y gobernanza) de forma que responda exclusivamente desde sus pesos, sin tool calling ni busqueda web.

El adaptador se entrena en dos fases: preentrenamiento continuado con unos 2,16 millones de tokens procedentes de articulos de Wikipedia en ingles y cinco libros de dominio publico sobre Ceilan, y despues un ajuste supervisado en formato ChatML con ejemplos de Q&A especializados y un 12 % de datos generales de replay (`yahma/alpaca-cleaned`). Una cuarta ronda de pulido con 316 ejemplos verificados reduce la perdida de entrenamiento de 0,3336 a 0,0204.

Es relevante para desarrolladores interesados en adaptadores de bajo coste capaces de ejecutarse en GPUs de consumo con 4 GB de VRAM (unos 1,86 GB en 4 bits con adaptador en bfloat16), y para quienes necesitan un asistente de dominio acotado que funcione sin conexion. El modelo esta etiquetado solo en ingles y la licencia del adaptador es Apache 2.0, heredada del Qwen2.5 base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B) con adaptador LoRA/QLoRA |
| Parametros totales | 1.500 millones (modelo base); el adaptador LoRA anade un subconjunto de parametros entrenables con r=32 y alpha=64, cifra exacta no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B soporta hasta 32.768 tokens, dato no confirmado en la ficha del autor) |
| Tipos de cuantizacion | QLoRA 4 bits (bnb-4bit) en el modelo base; adaptador en bfloat16; compatibilidad con GGUF no disponible |
| Idiomas soportados | Ingles (etiqueta `en`); no se declara soporte de cingales ni tamil |
| Licencia | Apache 2.0 (adaptador y modelo base); corpus Wikipedia CC BY-SA 4.0; libros de dominio publico |
| Formato de pesos | safetensors (adaptador LoRA); el modelo base es `unsloth/Qwen2.5-1.5B-unsloth-bnb-4bit` |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA sobre Qwen2.5-1.5B en su variante cuantizada a 4 bits de Unsloth. El preentrenamiento continuado (Stage 1) se ejecuto en una Colab L4 con QLoRA de Unsloth usando `r=32`, `lora_alpha=64` y `use_rslora=True`, incluyendo tambien `embed_tokens` y `lm_head` en el entrenamiento. El corpus consta de 5.549 pasajes, 1.623.832 palabras y unos 2,16 millones de tokens distribuidos en diez pilares de conocimiento: 170 articulos curados de Wikipedia en ingles (CC BY-SA 4.0), 494 articulos adicionales obtenidos por rastreo de categorias de Wikipedia y cinco libros completos de dominio publico de Project Gutenberg (Robert Knox, 1681; Sir James Emerson Tennent, dos obras; Henry Parker; Sir Samuel White Baker).

La etapa de ajuste supervisado empleo formato ChatML con ejemplos de Q&A sobre Sri Lanka y un 12 % de datos generales de replay (`yahma/alpaca-cleaned`). Las rondas 2 y 4 de pulido se hicieron localmente en una RTX 3050 de 4 GB, con fine-tuning QLoRA ponderado sobre 316 ejemplos verificados y sin contaminacion del conjunto de evaluacion (0 % de filtracion); la perdida media por epoca fue de 0,0267 y la final de 0,0204. No se documenta uso de RLHF ni DPO.

## Capacidades
- Generacion de texto conversacional sobre temas de Sri Lanka en diez areas: historia, geografia, cocina, cultura, festivales, religiones, patrimonio UNESCO, fauna, lenguas, sociedad, economia y gobernanza.
- Respuestas factuales sin tool calling ni busqueda web: el conocimiento esta integrado en los pesos.
- Conversacion multi-turno mediante plantilla ChatML con mensaje de sistema.
- Continuidad con preguntas generales fuera del dominio: la model card indica que responde con normalidad a consultas no relacionadas con Sri Lanka, respaldado por el replay de alpaca.
- Funcionamiento en local y sin conexion (etiqueta `offline`).
- No se declara soporte de razonamiento en modo thinking, vision, audio, agente ni function calling especifico.

## Casos de uso
- Asistente educativo sobre historia y cultura de Sri Lanka: util para responder consultas en ingles sobre festividades, religiones, monumentos UNESCO o fauna sin acceso a internet, aprovechando el ajuste sobre Wikipedia y libros historicos.
- Bot de atencion al viajero en local: desplegado en un portatil o mini-PC con GPU de 4 GB, responde preguntas sobre gastronomia, geografia y etiqueta local en escenarios sin conectividad.
- Integracion en aplicaciones de turismo: el adaptador se puede montar sobre el Qwen2.5-1.5B ya cuantizado y responder en tiempo real con baja huella de VRAM (unos 1,86 GB en 4 bits).
- Generacion de material divulgativo en ingles: redaccion de resumenes o fichas sobre patrimonio y cultura con una temperatura baja (0,3) como recomienda la model card.
- Base para investigacion de adaptadores de dominio: la receta publica (corpus, notebook de Colab y codigo en GitHub) sirve como plantilla para crear modelos expertos en regiones o temas concretos.
- Punto de partida para ajustes adicionales: la estructura LoRA permite anadir datos nuevos sin reentrenar el modelo base, util cuando el equipo solo dispone de una GPU de gama media.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: unos 1,86 GB en 4 bits con adaptador en bfloat16 segun la model card; rango recomendado de 3 a 4 GB de VRAM para inferencia holgada.
- GPU recomendadas: Colab L4 (usada para el preentrenamiento), RTX 3050 de 4 GB (usada en el pulido), cualquier GPU consumer con al menos 4 GB (RTX 4060, RTX 4050, MX/GTX compatibles con CUDA).
- Cabida en GPU consumer: si, el autor la valida explicitamente en una RTX 3050 de 4 GB.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado con `PeftModel.from_pretrained` y `dtype=torch.bfloat16`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que requeririan convertir el adaptador y el modelo base a un formato compatible.
- Latencia y throughput: no disponibles; la model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SRI-LANKA-GPT-1.5B-LoRA | 1,5 B (base) + adaptador LoRA | no disponible | Sri Lanka, ingles | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen2.5-1.5B Instruct | 1,5 B | 32.768 tokens (dato del modelo base) | proposito general, multilingue | Apache 2.0 | Hugging Face oficial |
| SmolLM2-1.7B | 1,7 B | 8.192 tokens (dato del modelo) | proposito general | Apache 2.0 | Hugging Face oficial |

La comparativa con modelos de dominio regional en ingles es no disponible: no se han identificado alternativas publicas de tamaño similar especializadas en Sri Lanka en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: el corpus proviene casi en su totalidad de Wikipedia en ingles y cinco libros historicos extranjeros de los siglos XVII-XIX, con sesgo colonial y poca perspectiva cingalesa o tamil; el autor no documenta una evaluacion de sesgos.
- Riesgo de alucinacion: el adaptador responde sin busqueda web ni verificacion, con lo cual puede fabricar fechas, nombres o datos cuando se le pregunta por temas fuera del corpus de 2,16 millones de tokens.
- Alcance del conocimiento: la model card indica expresamente que no realiza tool calling ni acceso a fuentes externas, lo que limita actualizaciones posteriores al cierre del corpus.
- Idioma: solo se declara ingles; no hay datos sobre cingales ni tamil, y las respuestas en esos idiomas seran previsiblemente deficientes.
- Restricciones de licencia: el adaptador es Apache 2.0 y permite uso comercial, pero el corpus de Wikipedia esta bajo CC BY-SA 4.0 y requiere atribucion si se redistribuye el entrenamiento; los libros de Gutenberg son de dominio publico.
- Trazabilidad: el repositorio tiene cero descargas y cero likes en la fecha de consulta; la receta de evaluacion no esta publicada, solo las metricas de perdida de entrenamiento.
- Formato de integracion: el adaptador exige cargar `unsloth/Qwen2.5-1.5B-unsloth-bnb-4bit` y forzar los parametros de coma flotante a bfloat16, tal como muestra el codigo del autor; saltarse ese paso puede provocar errores o degradacion.
- Produccion: no hay benchmarks publicados, por lo que cualquier despliegue comercial deberia acompanarse de una evaluacion propia de exactitud y seguridad.

## Enlaces
- Hugging Face: https://huggingface.co/shimmyyyyyyy/SRI-LANKA-GPT-1.5B-LoRA
- Código, dataset y notebook de Colab: https://github.com/Shimrith-Raj/SRI-LANKA-GPT
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-unsloth-bnb-4bit
- Dataset de replay: https://huggingface.co/datasets/yahma/alpaca-cleaned
