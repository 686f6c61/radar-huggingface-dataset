# Sergei39/GigaChat3-10B-A1.8B

## Resumen

GigaChat3-10B-A1.8B es un modelo de lenguaje conversacional de la familia GigaChat, desarrollado originalmente por ai-sage (SberDevices) y redistribuido en este repositorio por el usuario Sergei39 en una version cuantizada a fp8. Se trata de un modelo Mixture-of-Experts (MoE) con 10.000 millones de parametros totales y 1.800 millones de parametros activos por token, orientado a inferencia de alta velocidad en entornos de produccion.

La arquitectura combina Multi-head Latent Attention (MLA), que comprime el cache KV en un vector latente para reducir el consumo de memoria, y Multi-Token Prediction (MTP), que permite predecir varios tokens por pasada y acelerar la generacion hasta un 40 % mediante tecnicas de generacion especulativa o paralela. El modelo fue entrenado sobre 20 billones de tokens, de los cuales unos 5,5 billones son datos sinteticos, y esta afinado con datos SFT de alta calidad sobre la version base GigaChat3-10B-A1.8B-base.

Su relevancia actual radica en el equilibrio entre tamano total y parametros activos: con 1.800 millones de parametros activos, su rendimiento en tareas en ruso (MMLU_RU_FIVE_SHOT 0,6833; RUBQ_ZERO_SHOT 0,6516) supera al de modelos densos de 1,7 a 4 mil millones de parametros, y su throughput con MTP alcanza 678,9 tokens totales por segundo con batch_size=1, por encima de Qwen3-4B y Qwen3-8B segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con Multi-head Latent Attention (MLA) y Multi-Token Prediction (MTP) |
| Parametros totales | 10B |
| Parametros activos | 1,8B |
| Longitud de contexto | no disponible (la model card muestra max_length=131072 en los comandos de evaluacion, pero no se confirma como ventana oficial) |
| Tipos de cuantizacion | fp8 (version de este repositorio); bf16 disponible en el modelo base |
| Idiomas soportados | ru, en |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE personalizada con 10B parametros totales y 1,8B activos. Dos innovaciones tecnicas destacan en la model card: Multi-head Latent Attention (MLA), que sustituye la atencion multi-cabeza estandar comprimiendo el cache KV en un vector latente para reducir memoria y acelerar el procesamiento; y Multi-Token Prediction (MTP), que entrena al modelo para predecir varios tokens en una sola pasada, lo que acelera la generacion hasta un 40 % al combinarse con decodificacion especulativa o paralela.

El entrenamiento se realizo sobre 20 billones de tokens con datos sometidos a deduplicacion, filtrado por idioma y controles automaticos de calidad mediante heuristicas y clasificadores. Se anadieron 10 idiomas (desde chino y arabe hasta uzbeco y kazajo) y se ampliaron fuentes como libros, datos academicos y conjuntos de codigo y matematicas. Aproximadamente 5,5 billones de tokens son sinteticos, incluidos pares pregunta-respuesta sobre textos, cadenas reverse-prompt, notas LLM con comentarios y millones de problemas sinteticos de matematicas y programacion olimpica con tests generados. Tras el pretraining, el modelo se afino con datos SFT de alta calidad sobre la version base.

## Capacidades

- Generacion de texto y conversacion multi-turno en ruso e ingles, con un rendimiento especialmente fuerte en ruso.
- Razonamiento y conocimiento general medido en benchmarks como MMLU en ingles y ruso, RUBQ, BBH, SuperGPQA y GPQA.
- Matematicas: resolucion de problemas con MATH_500_FOUR_SHOT de 0,7000.
- Generacion de codigo: HUMAN_EVAL_PLUS_ZERO_SHOT de 0,6951 y LiveCodeBench_ZERO_SHOT de 0,2031.
- Prediccion multi-token (MTP) para decodificacion especulativa y paralela, con hasta un 40 % de aceleracion segun la model card.
- Inferencia de alto rendimiento optimizada para vLLM y SGLang, con soporte de endpoints compatibles (text-generation-inference, endpoints_compatible).
- Capacidades de tool calling y agentes: no disponibles en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Atencion al cliente en ruso: el modelo lidera MMLU_RU_FIVE_SHOT y RUBQ_ZERO_SHOT frente a alternativas de su tamano, lo que lo hace adecuado para conversaciones multi-turno en ese idioma con respuestas factuales.
- Asistentes conversacionales en entornos con poca GPU: con 1,8B parametros activos y version fp8, es viable desplegar un asistente de calidad conversacional en una unica GPU de gama media-alta.
- Generacion de codigo asistida: con HumanEval+ de 0,6951, puede utilizarse como copiloto en entornos donde la latencia de generacion es critica, apoyandose en MTP para paralelizar tokens.
- Sistemas de pregunta-respuesta sobre documentos en ingles y ruso: su rendimiento en MMLU_EN (0,7403) y MMLU_RU (0,6833) permite construir pipelines de QA sobre documentos tecnicos.
- Traduccion y localizacion ru-en: el modelo maneja ambos idiomas con calidad equilibrada, util para localizacion de contenido o atencion bilingue.
- Procesamiento de lotes de alto throughput: la model card acredita 678,9 tokens totales por segundo con batch_size=1 en MTP, por encima de Qwen3-4B y Qwen3-8B, lo que permite servir cargas concurrentes con menor coste por token.
- Fine-tuning ligero sobre dominio especifico: al ser un modelo MoE con 1,8B activos y licencia MIT, puede adaptarse con LoRA o tecnicas similares en hardware limitado.

## Benchmarks y rendimiento

Resultados de la model card (comparacion con Qwen3-1.7B-Instruct, Qwen3-4B-Instruct-2507 y SmolLM3):

| Metrica | GigaChat 3 Lightning | Qwen3-1.7B-Instruct | Qwen3-4B-Instruct-2507 | SmolLM3 |
|---|---:|---:|---:|---:|
| MMLU_RU_FIVE_SHOT | **0,6833** | 0,4876 | 0,5972 | 0,4998 |
| RUBQ_ZERO_SHOT | **0,6516** | 0,2557 | 0,3170 | 0,6363 |
| MMLU_PRO_EN_FIVE_SHOT | 0,6061 | 0,410 | **0,6849** | 0,5013 |
| MMLU_EN_FIVE_SHOT | **0,7403** | 0,60 | 0,7080 | 0,5992 |
| BBH_THREE_SHOT | 0,4525 | 0,3317 | **0,7165** | 0,4161 |
| SuperGPQA | 0,2731 | 0,2092 | **0,3745** | 0,2459 |
| MATH_500_FOUR_SHOT | 0,7000 | 0,7520 | **0,8880** | 0,8020 |
| GPQA_COT_ZERO_SHOT | 0,3502 | 0,2651 | **0,5370** | 0,3704 |
| LiveCodeBench_ZERO_SHOT | 0,2031 | 0,0794 | **0,3046** | 0,1656 |
| HUMAN_EVAL_PLUS_ZERO_SHOT | 0,6951 | 0,6280 | **0,8780** | 0,7012 |

La model card describe "GigaChat 3 Lightning" como el nombre coloquial en la tabla; los datos corresponden al modelo GigaChat3-10B-A1.8B-base y su variante MTP.

Ademas, la model card publica resultados de throughput medidos con vLLM v0.11.0, bf16 y batch_size=1 (extraidos de la model card original):

| Modelo | request_throughput | output_throughput | total_token_throughput | mean_ttft_ms |
|---|---:|---:|---:|---:|
| Qwen3-1.7B | 1,689 | 357,308 | 726,093 | 11,824 |
| **mtp-GigaChat3-10B-A1.8B-base** | 1,533 | 333,620 | 678,894 | 26,345 |
| **GigaChat3-10B-A1.8B-base** | 1,077 | 234,363 | 476,912 | 31,053 |
| Qwen3-4B | 0,978 | 206,849 | 420,341 | 14,947 |
| Qwen3-8B | 0,664 | 140,432 | 285,375 | 16,663 |
| YandexGPT-5-Lite-8B-pretrain | 0,641 | 147,305 | 300,269 | 16,711 |

## Requisitos de hardware

- En fp8, el tamano del repositorio es de 12,3 GB, por lo que la VRAM minima para inferencia deberia rondar los 12-14 GB contando cache KV y overhead; en bf16 seria aproximadamente el doble (la model card publica una version bf16 separada).
- GPU recomendadas: no hay recomendaciones explicitas del autor. Por tamano, cabe en GPU de consumo como RTX 4090 (24 GB) en fp8; para bf16 serian necesarias A100/H100 de 40 GB o 80 GB.
- Opciones de despliegue: el autor documenta vLLM (>=0.11.0) y SGLang (>=0.5.5), con soporte de decodificacion especulativa EAGLE (speculative-algorithm EAGLE, speculative-num-steps 1, speculative-eagle-topk 1, speculative-num-draft-tokens 2). Tambien se puede cargar con `transformers` (AutoModelForCausalLM) usando `trust_remote_code`.
- Throughput medido en la model card con vLLM en bf16, batch_size=1: 678,9 tokens totales/s en MTP; TTFT medio de 26,345 ms. Con la cuantizacion fp8 de este repositorio no se publican datos de rendimiento.
- La cuantizacion fp8 reduce memoria y suele aumentar throughput, pero puede degradar ligeramente la calidad numerica frente a bf16; el autor no publica benchmarks de la version fp8.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | MMLU_EN | HumanEval+ | Licencia | Formato |
|---|---|---|---:|---:|---:|---|---|
| GigaChat3-10B-A1.8B (este) | 10B | 1,8B | no disponible | 0,7403 | 0,6951 | MIT | safetensors (fp8) |
| Qwen3-1.7B-Instruct | 1,7B | denso | no disponible | 0,60 | 0,6280 | Apache 2.0 | safetensors |
| Qwen3-4B-Instruct-2507 | 4B | denso | no disponible | 0,7080 | 0,8780 | Apache 2.0 | safetensors |
| SmolLM3 | no disponible | denso | no disponible | 0,5992 | 0,7012 | Apache 2.0 | safetensors |

GigaChat3-10B-A1.8B destaca en ruso (MMLU_RU, RUBQ) y en MMLU_EN, mientras que Qwen3-4B-Instruct-2507 lidera en BBH, SuperGPQA, MATH, GPQA, LiveCodeBench y HumanEval+. La ventaja de GigaChat3 radica en el throughput y en su rendimiento en ruso.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el autor no documenta sesgos especificos.
- Riesgo de alucinacion: el modelo esta afinado con SFT y no se documenta RLHF/DPO ni mitigaciones especificas anti-alucinacion; en tareas abiertas puede producir contenido inventado, como cualquier modelo de su escala.
- Idiomas: soporta ampliamente ruso (su idioma mas fuerte) e ingles; el resto de idiomas añadidos en el pretraining no estan verificados en benchmarks publicados.
- Longitud de contexto: la model card no declara oficialmente la ventana; aunque los comandos de evaluacion usan max_length=131072, no confirma soporte efectivo a esa longitud.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; sin restricciones adicionales documentadas. Conviene conservar el aviso de copyright.
- Cuantizacion fp8: este repositorio es una redistribucion de un tercero (Sergei39) del modelo ai-sage; no hay benchmarks publicados de la calidad fp8 frente a bf16. Validar calidad antes de usar en produccion.
- Repositorio con 0 descargas y 0 likes, creado el 2026-12-25; procedencia del artefacto fp8 no verificada por el autor original.
- Etiquetas think: la model card menciona la arquitectura y MTP, pero no documenta formato de etiquetas think.
- No se documenta soporte de tool calling ni agentes en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face (este modelo): https://huggingface.co/Sergei39/GigaChat3-10B-A1.8B
- Modelo base bf16 (ai-sage): https://huggingface.co/ai-sage/GigaChat3-10B-A1.8B-bf16
- Version base de pretraining: https://huggingface.co/ai-sage/GigaChat3-10B-A1.8B-base
- Articulo en Habr (SberDevices): https://habr.com/en/companies/sberdevices/articles/968904/
- Codigo de evaluacion de rendimiento (gist): https://gist.github.com/ajpqs/ce941aa6f0f48ef36a65cb87a2a1d726
