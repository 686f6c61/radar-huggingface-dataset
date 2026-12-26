# prithivMLmods/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-GGUF

## Resumen
Uni-Merge-Qwen3.5-2B-DomainMix-16in1 es un checkpoint multimodal unificado de 2.000 millones de parametros en `bfloat16` publicado por InclusionAI. El modelo parte de Qwen/Qwen3.5-2B y fusiona 16 especialistas de codigo abierto bajo licencia Apache-2.0 (10 generalistas y 6 verticales, cubriendo tanto LLM como MLLM) mediante la tecnica ModuleFit, sin reentrenamiento adicional y sin penalizacion de latencia en inferencia.

La propuesta resulta relevante porque combina en un unico modelo capacidades muy dispares: razonamiento matematico, SQL, GUI grounding, parseo de documentos, OCR en tailandes y turco, traduccion multilingue, lenguas africanas, VQA clinico, razonamiento espacial encarnado y comercio electronico. La verificacion publicada reporta una retencion del 105,48 % en el conjunto Common-8 y una absorcion global del 91,47 % de especialistas en 14 benchmarks, con mejoras sustanciales en GSM8K (20,70 a 80,97) o MMLU (33,47 a 65,33).

Esta variante concreta, distribuida por prithivMLmods, ofrece los pesos en formato GGUF con cuantizaciones desde BF16/F16 (3,9 GB) hasta IQ3_XXS (976 MB), incluyendo soporte de Multi-Token Prediction (MTP) para decodificacion especulativa integrada en los propios pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (MLLM/VLM) derivada de Qwen3.5-2B, fusion modular ModuleFit de 16 especialistas; cabezal adicional MTP para prediccion multi-token |
| Parametros totales | 2B (segun nombre y model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 20.480 tokens en vLLM (`--max-model-len 20480`, BF16); no se detalla ventana nativa para GGUF |
| Tipos de cuantizacion | BF16, F16, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS (calibradas con importance matrix / imatrix) |
| Idiomas soportados | Ingles, chino (en, zh) y multilingue declarado; especialistas incluyen tailandes, turco y lenguas africanas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el checkpoint base en Transformers (`AutoModelForImageTextToText`/`AutoProcessor`) esta en bfloat16 |

Tamanos de archivo por cuantizacion:

| Cuantizacion | Tamano |
|---|---|
| BF16 / F16 | 3,9 GB |
| IQ4_NL | 1,28 GB |
| IQ4_XS | 1,24 GB |
| Q3_K_L | 1,21 GB |
| Q3_K_M | 1,14 GB |
| IQ3_M / IQ3_S | 1,1 GB |
| IQ3_XS | 1,07 GB |
| IQ3_XXS | 976 MB |

## Arquitectura y entrenamiento
El modelo resultante hereda la arquitectura de Qwen3.5-2B, un transformer multimodal con codificador visual integrado, y le anade la capacidad de genera predicciones multi-token mediante cabezales MTP, lo que permite decodificacion especulativa sin modelo draft separado. La fusion de los 16 especialistas se realiza con ModuleFit, un metodo de union modular que ajusta los modulos de cada especialista y los integra en el backbone sin reentrenamiento y sin coste computacional extra en inferencia.

La composicion de especialistas abarca diez modelos generales y seis verticales, construidos todos sobre Qwen3.5-2B y bajo Apache-2.0, con dominios que van del razonamiento formal y matematicas al OCR multilingue, la interpretacion de documentos, el conocimiento clinico y medico, el razonamiento espacial encarnado y el comercio electronico. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset original ni la existencia de etapas RLHF o DPO sobre el modelo fusionado.

## Capacidades
- Generacion de texto y conversacion multi-turno con contexto largo (hasta 20.480 tokens en vLLM BF16).
- Razonamiento logico y matematico: mejoras en BBH (37,78 a 42,67) y GSM8K (20,70 a 80,97), donde los especialistas de matematicas aportan buena parte del salto.
- Generacion de codigo, incluyendo mejoras en LiveCodeBench (1,71 a 13,71).
- Generacion y comprobacion de SQL.
- Vision-lenguaje: MMMU (36,00 a 43,44), MMBench-EN (82,30 a 84,90), MMStar (59,73 a 62,27).
- OCR en ingles, tailandes y turco: ThaiOCRBench (28,33 a 42,46), TurkishOCR-Bench (79,37 a 81,20), olmOCR-Bench (46,96 a 49,56).
- Parseo de documentos y comprension de pantallas (GUI grounding).
- Razonamiento clinico y VQA medico: VQA-RAD (49,67 a 56,32), PathVQA (32,50 a 39,00), MedMCQA (47,80 a 51,50).
- Razonamiento espacial encarnado (embodied AI): EmbSpatial (64,70 a 68,50).
- Traduccion multilingue, ademas de idiomas africanos.
- Conocimiento y QA en comercio electronico: Chinese-EcomQA (69,36 a 73,41).
- Anti-hallucination moderada: HallusionBench (68,03 a 68,66).
- Decodificacion especulativa mediante MTP integrado en GGUF.
- Tool calling y function calling: no se documenta explicitamente en la informacion disponible; debe validarse en inferencia. La model card solo declara que el checkpoint es compatible con `text-generation-inference`, `llama-cpp` y `llama-cli`.

## Casos de uso
- Atencion al cliente multilingue: el modelo puede gestionar conversaciones con usuarios en ingles, chino, tailandes, turco y otras lenguas declaradas, manteniendo contexto hasta 20.480 tokens, lo que permite almacenar historial, pedido y politicas de devolucion en una sola ventana.
- Procesamiento de facturas y documentos empresariales: los especialistas de document parsing y OCR (olmOCR-Bench 49,56, thaiOCR 42,46, turkishOCR 81,20) permiten extraer campos estructurados de facturas, DNI o partes medicos en pipelines ETL.
- Soporte a codigo y SQL en entornos locales: la mejora en LiveCodeBench y los especialistas de SQL facilitan asistencia de programacion en IDE o generacion automatica de consultas analiticas en un portatil con GPU consumer, donde el modelo cabe en cuantizacion IQ4_XS (1,24 GB).
- Triaje clinico asistido: VQA-RAD y PathVQA con mejoras de 6-7 puntos permiten clasificar imagenes medicas y responder preguntas sobre las mismas como primera capa de triaje; siempre con supervision humana.
- Robots y agentes encarnados con interfaz grafica: la mejora en EmbSpatial y la capacidad GUI grounding permiten que un agente interprete capturas de pantalla y planifique acciones en entornos simulados o control de escritorio.
- Analisis de catalogos de e-commerce: en tiendas online con mercado chino o multilingue, el modelo puede responder preguntas sobre productos, comparar especificaciones y resumir resenas (Chinese-EcomQA 73,41).
- Traduccion en escenarios de bajos recursos (lenguas africanas, turco): util en administraciones publicas o ONG que necesitan traduccion local sin depender de APIs en la nube, con un modelo de menos de 2 GB en cuantizacion IQ4_XS.

## Benchmarks y rendimiento
Resultados publicados en la model card (base Qwen3.5-2B frente al Uni-Merge fusionado):

| Benchmark | Base | Uni-Merge | Delta |
|---|---:|---:|---:|
| MMMU | 36,00 | 43,44 | +7,44 |
| BBH | 37,78 | 42,67 | +4,89 |
| C-Eval | 54,09 | 57,73 | +3,64 |
| MMBench-EN | 82,30 | 84,90 | +2,60 |
| MMStar | 59,73 | 62,27 | +2,54 |
| ARC-Challenge | 80,46 | 81,14 | +0,68 |
| HallusionBench | 68,03 | 68,66 | +0,63 |
| GSM8K | 20,70 | 80,97 | +60,27 |
| MATH-500 16K | 12,00 | 57,80 | +45,80 |
| MMLU | 33,47 | 65,33 | +31,86 |
| GPQA-Diamond | 4,55 | 21,21 | +16,66 |
| ThaiOCRBench | 28,33 | 42,46 | +14,13 |
| LiveCodeBench | 1,71 | 13,71 | +12,00 |
| VQA-RAD | 49,67 | 56,32 | +6,65 |
| PathVQA | 32,50 | 39,00 | +6,50 |
| Chinese-EcomQA | 69,36 | 73,41 | +4,05 |
| EmbSpatial | 64,70 | 68,50 | +3,80 |
| MedMCQA | 47,80 | 51,50 | +3,70 |
| olmOCR-Bench | 46,96 | 49,56 | +2,60 |
| TurkishOCR-Bench | 79,37 | 81,20 | +1,83 |

Retencion agregada: 105,48 % en Common-8 (media de 7 benchmarks) y absorcion global del 91,47 % en 14 benchmarks de especialista. No se publican mediciones de velocidad (tokens/s) ni latencia en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia: BF16/F16 completos ocupan 3,9 GB de pesos; con el codificador visual y estados KV para 20K de contexto, se recomienda minimo 8-10 GB de VRAM segun batch y longitud de prompt. En cuantizaciones de 4 bits (IQ4_XS/IQ4_NL, 1,24-1,28 GB) puede ejecutarse en 3-4 GB de VRAM.
- GPU de datacenter: A100 40 GB, H100, L40S, A10G sobran para BF16 y permiten mayor contexto o batching.
- GPU consumer: cabe holgadamente en RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070 o superiores; incluso el modelo BF16 cabe en tarjetas con 8 GB siempre que se limite el contexto. En cuantizacion IQ4_XS se puede cargar en portatiles con 4-6 GB de VRAM o 8 GB de RAM (CPU + llama.cpp).
- Opciones de despliegue: vLLM con BF16 y `--max-model-len 20480`, llama.cpp (`llama-cli`, `llama-server`), Hugging Face Transformers con `AutoModelForImageTextToText`/`AutoProcessor`, TGI (declarado en tags `text-generation-inference`).
- MTP y decodificacion especulativa: al incluir cabezales MTP en los GGUF, se obtiene aceleracion en llama.cpp sin cargar un modelo draft adicional; el factor de aceleracion no se detalla en la informacion disponible.
- Latencia y throughput: no se han publicado mediciones por el autor. Como referencia general para un 2B en GPU consumer moderna con MTP activo, es esperable un rango de decenas de tokens por segundo, pero debe medirse en el entorno concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perfil | Licencia | Notas |
|---|---:|---:|---|---|---|
| Uni-Merge-Qwen3.5-2B-DomainMix-16in1 (este) | ~2B | 20.480 | Multimodal fusion 16 dominios | Apache-2.0 | Incluye OCR tailandes/turco, embodied, clinico, GUI |
| Qwen3.5-2B base | 2B | no disponible | Multimodal generalista | Apache-2.0 | Punto de partida; sin especializaciones |
| Gemma-3-4B (orden de magnitud) | ~4B | no disponible | Multimodal general | Gemma license | No incluye fusiones verticales; tamano superior |
| Llama-3.2-3B | ~3B | no disponible | Texto | Llama license | Sin vision; relevant como comparativa textual |

No se han publicado comparativas directas de este modelo frente a otros 2B multimodales en la informacion disponible; la unica comparativa publicada es frente a su base Qwen3.5-2B en la tabla de benchmarks.

## Limitaciones y advertencias
- Herencia de sesgos de Qwen3.5-2B y de los 16 especialistas fusionados; no se ha auditado eticamente el checkpoint final.
- Aunque la fusion no introduce reentrenamiento, tambien puede arrastrar interferencias entre dominios; el propio autor reporta 91,47 % de absorcion, no 100 %, en algunos benchmarks hay perdidas relativas.
- El modelo tiene 2B de parametros: la capacidad de razonamiento complejo (GPQA-Diamond 21,21; MATH-500 57,80) queda lejos de modelos de decenas de miles de millones, por lo que conviene reservarlo para tareas acotadas y no como sustituto de un frontend generalista de alta calidad.
- El contexto de 20.480 tokens esta verificado en vLLM BF16; en GGUF cuantizado y llama.cpp el limite efectivo puede variar. No hay datos de calidad mas alla de 20K.
- Riesgo de alucinacion relevante en dominios clinicos y legales: las mejoras en VQA-RAD y PathVQA no sustituyen un dictamen profesional. Uso en salud debe ir acompanado de supervision humana.
- Los idiomas detallados en las evaluaciones (tailandes, turco, lenguas africanas) se refieren a especialistas concretos; no hay verificacion independiente de cobertura fuera de esos tests.
- Aunque la licencia del modelo es Apache-2.0, el pipeline y las dependencias (transformers, llama.cpp, codificador visual) deben cumplir sus propias licencias.
- El repositorio pesa 42 GB por incluir todas las cuantizaciones; hay que descargar unicamente el archivo deseado para evitar consumo innecesario.
- La model card menciona que MTP esta soportado y que hay decodificacion especulativa, pero no cuantifica aceleraciones ni el impacto de cuantizar demasiado agresivamente los cabezales MTP (IQ3_XXS puede degradar la calidad de especulacion).
- El alcance del recuento de parametros no esta verificado por el autor del repositorio GGUF, por lo que las cifras de VRAM o totales deben considerarse estimaciones basadas en 2B.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/prithivMLmods/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-GGUF
- Modelo base en Hugging Face: inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Articulo asociado: arXiv:2612.38977
- Archivos GGUF destacados: BF16 (`Uni-Merge-Qwen3.5-2B-DomainMix-16in1.BF16.gguf`), IQ4_XS (`Uni-Merge-Qwen3.5-2B-DomainMix-16in1.IQ4_XS.gguf`), Q3_K_M (`Uni-Merge-Qwen3.5-2B-DomainMix-16in1.Q3_K_M.gguf`) y IQ3_XXS (`Uni-Merge-Qwen3.5-2B-DomainMix-16in1.IQ3_XXS.gguf`), todos accesibles desde la pestana "Files" del repositorio.
- Toolkit Uni-merge: referenciado en la model card; no se facilita URL explicita en la informacion disponible.
