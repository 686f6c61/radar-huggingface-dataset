# prithivMLmods/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-4B-DomainMix-16in1-GGUF es la distribucion en cuantizacion GGUF del checkpoint multimodal unificado Uni-Merge-Qwen3.5-4B-DomainMix-16in1, desarrollado por InclusionAI y empaquetado por el usuario prithivMLmods. Se trata de un modelo de 4.326 millones de parametros en precision completa (bfloat16) que fusiona 16 especialistas de codigo abierto (10 generales y 6 verticales, tanto LLM como MLLM) sobre la base Qwen/Qwen3.5-4B mediante la tecnica CADS-Flow, sin reentrenamiento y sin sobrecoste de inferencia.

El modelo cubre dominios muy dispersos: programacion 3D, matematicas, razonamiento, salida estructurada, uso de herramientas, OCR y extraccion de documentos, GUI grounding, razonamiento espacial, VQA clinica, lenguas africanas, QA academico en portugues, razonamiento espacial encarnado y comercio electronico. Este repositorio concreto ofrece los pesos cuantizados en formato GGUF, orientados a inferencia local con llama.cpp y llama-cli, e incluye variantes con Multi-Token Prediction (MTP) para decodificacion especulativa integrada en los propios pesos.

Su relevancia actual estriba en que demuestra que la fusion de especialistas puede ampliar competencias sin aumentar el numero de parametros: el autor reporta una retencion del 110,62% en el conjunto Common-8 y una absorcion global del 98,35% sobre 15 benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal unificada basada en Qwen/Qwen3.5-4B, fusionada con 16 especialistas via CADS-Flow; soporta Multi-Token Prediction (MTP) para decodificacion especulativa |
| Parametros totales | 4.326.350.848 (4,33B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 20480 tokens en vLLM BF16 segun la model card; resto de configuraciones no disponible |
| Tipos de cuantizacion | IQ3_M, IQ3_S, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q4_K_M, Q4_K_S, Q4_K_XL y siguientes variantes del repo |
| Idiomas soportados | Ingles, chino y multilingue (incluye especialistas en lenguas africanas y portugues) |
| Licencia | Apache-2.0 en metadatos del Hub; la model card del original cita "license: other" por restricciones de los especialistas upstream |
| Formato de pesos | GGUF (con extension MTP), modelos originales en safetensors/bfloat16 |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 41,8 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (arquitectura Qwen3.5 de 4B de parametros, multimodal) y aplica CADS-Flow, un metodo de fusion de modelos que combina 16 especialistas —10 generales y 6 verticales— sin reentrenamiento. El resultado es un checkpoint bfloat16 de 4,33B parametros que integra capacidades de LLM y MLLM en un solo conjunto de pesos, con un sobrecoste de inferencia nulo respecto al modelo base.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion exacta de los datasets ni el uso de RLHF o DPO: el proceso descrito es de fusion, no de entrenamiento adicional. La innovacion tecnica destacada es la integracion de cabeceras Multi-Token Prediction (MTP) directamente en los pesos GGUF, que actuan como mecanismo de decodificacion especulativa sin modelo draft separado. La cuantizacion se ha calibrado con importance matrix (imatrix), lo que mejora la retencion de calidad en bits bajos.

## Capacidades

- Generacion de texto y razonamiento general, con mejoras reportadas en BBH (48,89 → 62,81) y ARC-Challenge (90,78 → 92,75).
- Codigo y programacion, incluida programacion 3D y datos de LiveCodeBench (28,00 → 30,86).
- Matematicas y resolucion de problemas: MATH-500 16K (50,40 → 79,00) y GSM8K (75,36 → 94,01).
- Multimodal imagen-texto: MMMU (40,44 → 56,33), MMBench-EN (87,50 → 89,90), MMStar (65,87 → 68,07).
- OCR y parsing de documentos: olmOCR-Bench (44,51 → 47,89) y HR-Bench-4K (72,62 → 75,62).
- GUI grounding y comprension de interfaces visuales.
- Salida estructurada y SQL, con capacidades de tool calling y function calling segun los tags del modelo.
- Razonamiento espacial y embodied AI: EmbSpatial (68,60 → 79,60), ZoomBench (46,56 → 50,95).
- Dominio clinico/sanitario: VQA-RAD (54,77 → 56,32) y MedMCQA (65,90 → 66,20).
- Comercio electronico: Chinese-EcomQA (72,25 → 79,19).
- Traduccion y multilingue, con especialistas en lenguas africanas (AfriMMLU 38,80 → 44,00) y portugues (BLUEX 67,60 → 72,60).
- Decodificacion especulativa via MTP para acelerar inferencia local.

## Casos de uso

- Asistente multimodal local en portatil: con cuantizaciones IQ3_S (2,24 GB) o Q4_K_M (2,82 GB), el modelo cabe en GPU consumer y permite preguntas sobre imagenes y documentos sin depender de la nube.
- Procesamiento de documentos con OCR y extraccion estructurada: el modelo puede recibir imagenes de facturas o formularios y devolver campos en JSON, aprovechando la combinacion de OCR y salida estructurada.
- Atencion al cliente multilingue: con soporte de ingles, chino y multilingue, gestiona conversaciones multi-turno con una ventana de 20480 tokens.
- Automatizacion de agentes GUI: sus capacidades de grounding visual permiten localizar elementos en interfaces y generar acciones encadenadas.
- Analisis de imagenes medicas de apoyo: VQA-RAD (56,32) y MedMCQA (66,20) lo hacen util como asistente de triaje o formacion, siempre con supervision humana.
- Generacion de codigo en pipelines locales: LiveCodeBench (30,86) y soporte de tool calling permiten integrarlo en entornos de desarrollo offline.
- Resolucion de matematicas y razonamiento multi-paso: GSM8K (94,01) y MATH-500 (79,00) lo hacen apto para tutoria o validacion de ejercicios.
- Clasificacion y extraccion en comercio electronico: Chinese-EcomQA (79,19) permite analizar descripciones y atributos de producto en chino.
- Traduccion y QA academico en portugues o lenguas africanas: util para aplicaciones locales de bajo coste.

## Benchmarks y rendimiento

Datos reportados por la model card del modelo base (antes → despues de la fusion):

| Benchmark | Antes | Despues | Delta |
|---|---|---|---|
| MMMU | 40,44 | 56,33 | +15,89 |
| BBH | 48,89 | 62,81 | +13,92 |
| HallusionBench | 66,14 | 74,34 | +8,20 |
| C-Eval | 69,69 | 73,25 | +3,56 |
| MMBench-EN | 87,50 | 89,90 | +2,40 |
| MMStar | 65,87 | 68,07 | +2,20 |
| ARC-Challenge | 90,78 | 92,75 | +1,97 |
| MATH-500 16K | 50,40 | 79,00 | +28,60 |
| MMLU | 56,98 | 83,02 | +26,04 |
| GSM8K | 75,36 | 94,01 | +18,65 |
| EmbSpatial | 68,60 | 79,60 | +11,00 |
| Jev-Decisions | 56,00 | 65,60 | +9,60 |
| Chinese-EcomQA | 72,25 | 79,19 | +6,94 |
| AfriMMLU | 38,80 | 44,00 | +5,20 |
| BLUEX | 67,60 | 72,60 | +5,00 |
| ZoomBench | 46,56 | 50,95 | +4,39 |
| olmOCR-Bench | 44,51 | 47,89 | +3,38 |
| HR-Bench-4K | 72,62 | 75,62 | +3,00 |
| LiveCodeBench | 28,00 | 30,86 | +2,86 |
| VQA-RAD | 54,77 | 56,32 | +1,55 |
| vstar | 79,58 | 80,63 | +1,05 |
| MedMCQA | 65,90 | 66,20 | +0,30 |

Retencion agregada reportada: 110,62% en Common-8 (+6,88 promedio) y 98,35% de absorcion global en 15 benchmarks. No se han publicado resultados especificos de los ficheros GGUF cuantizados frente al BF16 original.

## Requisitos de hardware

- VRAM estimada para inferencia en GGUF: desde ~2,3 GB para IQ3_S/IQ3_M hasta ~3,25 GB para Q4_K_XL; el modelo original BF16 requiere aproximadamente 8,7 GB mas overhead de activaciones.
- GPU recomendadas: para cuantizaciones Q4/IQ4 basta una RTX 3060 6 GB, RTX 4060 8 GB o RTX 4090 24 GB; para BF16 se recomienda A100 40 GB, H100 o RTX 4090.
- Cabe en GPU consumer: si, en la practica totalidad de tarjetas con 6 GB o mas para cuantizaciones de 3-4 bits.
- Opciones de despliegue: llama.cpp y llama-cli (nativo para GGUF y MTP), Ollama, vLLM (BF16 con `--max-model-len 20480`), Transformers con `AutoModelForImageTextToText` / `AutoProcessor`, text-generation-inference.
- Latencia y throughput estimados: no disponible; la decodificacion especulativa via MTP reduce el tiempo de generacion respecto a la decodificacion autorregresiva clasica, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-4B-DomainMix-16in1-GGUF | 4,33B | 20480 | MMLU 83,02; GSM8K 94,01; MMMU 56,33 | Apache-2.0 (metadatos) / other upstream | Hub, GGUF |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | MMLU 56,98; GSM8K 75,36 | Apache-2.0 | Hub |
| inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1 (BF16) | 4,33B | 20480 | Igual al GGUF en precision completa | other upstream | Hub |

No se dispone de datos suficientes para comparar con otros modelos de 4B fusionados de la misma categoria.

## Limitaciones y advertencias

- Riesgo de alucinacion: como cualquier LLM multimodal, puede inventar contenido en OCR, extraccion de documentos o dominios clinicos; no debe usarse sin validacion en aplicaciones criticas.
- Sesgos: la fusion de especialistas puede heredar sesgos de cada componente, especialmente en dominios geograficos (lenguas africanas, portugues) y medicos.
- Restricciones de licencia: aunque los metadatos del Hub declaran apache-2.0, la model card del modelo base cita "license: other" por las condiciones de `llamaindex/OCRia-1` (Modified AI Pubs OpenRAIL-M con restricciones comerciales y de ingresos) y la atribucion CC-BY-4.0 de `McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1`; revisar antes de uso comercial.
- Cuantizaciones bajas (IQ3, Q3_K_M) degradan la calidad frente a Q4/IQ4; la model card recomienda IQ4_NL, IQ4_XS, Q4_K_M, Q4_K_S o Q4_K_XL.
- Contexto: los 20480 tokens se han verificado en vLLM BF16; el comportamiento en cuantizaciones GGUF no esta documentado.
- El pipeline principal es image-text-to-text; las tareas puramente de texto pueden no aprovechar todas las capacidades del modelo.
- Los datos de benchmarks provienen del original sin cuantizar; no hay validacion especifica de los GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-GGUF
- Modelo base (BF16): https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Paper citado: arXiv:2612.38977 (segun metadatos del Hub; URL no verificada)
- Modelo base Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-4B
