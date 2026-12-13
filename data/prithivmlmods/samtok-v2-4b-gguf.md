# prithivMLmods/SAMTok-v2-4B-GGUF

## Resumen

SAMTok-v2-4B-GGUF es la cuantizacion en formato GGUF del modelo multimodal SAMTok-v2-4B, desarrollado por el Multimedia Semantic Analytics Lab de la Universidad de Pekin junto con investigadores colaboradores, y publicado en diciembre de 2026. El modelo pertenece a la familia SAMTok-v2, especializada en segmentacion de imagen a nivel de pixel, y se construye como un fine-tuning de Qwen/Qwen3.5-4B al que se acopla un tokenizador externo (SAMTok-v2-Tokenizer, un codec de 0,6B basado en SAM 2.1 Hiera-Large con un codebook de cuantizacion vectorial residual de 2 x 2048).

La innovacion central es que el modelo no incorpora cabezas de segmentacion externas: en su lugar, codifica indicaciones visuales (puntos, cajas o mascaras) en dos tokens discretos del vocabulario y genera tokens de mascara mediante prediccion estandar del siguiente token, que luego se decodifican a mascaras de pixel. Con aproximadamente 4,86B de parametros (unos 5B contando el codificador visual), unifica tareas de segmentacion referida, captioning denso con grounding, comprension de regiones con indicaciones flexibles y VQA general en un unico checkpoint.

Esta version GGUF, publicada por prithivMLmods, facilita la ejecucion local mediante llama.cpp y llama-cli, con un rango de cuantizaciones que va desde BF16 (9,74 GB) hasta IQ3_XS (2,4 GB). La licencia Apache 2.0 y la disponibilidad de variantes de 0,8B, 2B, 9B y 27B lo hacen relevante para desarrolladores que necesitan segmentacion y comprension visual de alta calidad en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B) con tokenizador de segmentacion SAMTok-v2 (SAM 2.1 Hiera-Large + RVQ) |
| Parametros totales | 4.861.188.096 (~4,86B; ~5B con codificador visual) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, IQ3_M, IQ3_S, IQ3_XS, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q4_0, Q4_1, Q4_K_M, Q4_K_S, Q4_K_XL, Q5_0, Q5_1, Q5_K_M, Q5_K_S |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible en safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B como backbone de lenguaje y vision, y se combina con el SAMTok-v2-Tokenizer, un codec de 0,6B construido sobre SAM 2.1 Hiera-Large que utiliza un codebook de cuantizacion vectorial residual de 2 x 2048. Las indicaciones visuales se codifican en dos tokens discretos del vocabulario (con etiquetas mt_start, mt_XXXX, mt_YYYY y mt_end) y las mascaras generadas se decodifican de vuelta a nivel de pixel mediante prediccion estandar del siguiente token, sin necesidad de cabezas de segmentacion externas.

El entrenamiento consta de una fase de mid-training sobre DenseWorld-v2 (11,2 millones de imagenes de SA-1B con captions densos de frase a mascara con grounding) y una consolidacion a partir de expertos especializados por tarea entrenados con RL (Dr. GRPO / CycleGRPO). Esta consolidacion se realiza mediante Cold-Start SFT y Multi-Teacher On-Policy Distillation (MOPD) con el dataset Honey-Data-1M. El resultado es un unico checkpoint que unifica segmentacion referida, segmentacion generalizada con y sin objetivo, captioning denso con grounding, comprension de regiones y VQA general. La model card indica explicitamente que no emplea decodificacion especulativa (MTP).

## Capacidades

- Segmentacion referida (referring segmentation): genera mascaras de pixel a partir de indicaciones de texto, puntos, cajas o mascaras.
- Segmentacion generalizada multi-objetivo y sin objetivo (GRES, MRRS).
- Captioning denso con grounding (dense grounded captioning): descripciones detalladas vinculadas a regiones de la imagen.
- Comprension de regiones con indicaciones flexibles (REGC): comprension de regiones especificas con distintos tipos de prompt visual.
- VQA general: capacidad de pregunta-respuesta visual heredada del backbone Qwen3.5-4B.
- Soporte multilingue en ingles, chino y otros idiomas.
- Ejecucion local via llama.cpp y llama-cli en formato GGUF.
- Compatible con Transformers (>=5.6) y el paquete de inferencia SAMTok-v2.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Anotacion automatica de datasets de segmentacion: el modelo puede generar mascaras de pixel a partir de indicaciones de texto o cajas, reduciendo el coste de etiquetado manual en pipelines de datos para vision por computador.
- Segmentacion interactiva en herramientas de edicion de imagen: un usuario senala un objeto con un punto o caja y el modelo devuelve la mascara correspondiente, gracias a la codificacion de indicaciones visuales en tokens discretos.
- Generacion de captions densos con grounding para accesibilidad: descripcion detallada de imagenes vinculada a regiones concretas, util para sistemas de descripcion de imagenes para personas con discapacidad visual.
- Analisis de imagenes medicas o satelitales: segmentacion referida de regiones de interes mediante indicaciones textuales, con la ventaja de ejecutarse localmente en cuantizaciones de 3-4 bits.
- Comprension de regiones en documentos tecnicos: identificar y describir partes especificas de diagramas, planos o esquemas mediante indicaciones flexibles (REGC).
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ4_XS (2,9 GB) y Q4_K_M (3,11 GB) permiten ejecutar el modelo en GPUs de consumo y estaciones de trabajo sin GPU dedicada de gama alta.
- Integracion en pipelines de VQA multimodal: el modelo mantiene la capacidad de VQA general del backbone (79,1 en la evaluacion reportada), por lo que puede usarse como modelo unico para tareas mixtas de comprension y segmentacion.

## Benchmarks y rendimiento

| Tarea | Resultado |
|---|---|
| Referring segmentation (RES) | 78,4 |
| Referring segmentation robusta (Re-RES) | 85,0 |
| Generalized referring segmentation (GRES) | 79,5 |
| Multi-target / no-target segmentation (MRRS) | 81,7 |
| Dense grounded captioning (DGC) | 65,5 |
| Flexible-prompt region understanding (REGC) | 68,6 |
| VQA general | 79,1 (a 0,5 puntos del backbone Qwen3.5-4B) |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en formato tabla, ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4-3,8 GB en cuantizaciones de 3-4 bits (IQ3_XS a Q4_K_XL), 3,4-3,7 GB en 5 bits, y 9,74 GB en BF16.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para cuantizaciones altas y BF16; A100 o H100 para despliegues de mayor volumen o BF16 con contexto largo.
- Cabe en GPU de consumo: si, en cuantizaciones de 3-5 bits (2,4-3,8 GB), lo que permite ejecucion en GPUs con 6-8 GB de VRAM.
- Opciones de despliegue: llama.cpp, llama-cli, Ollama (a traves de GGUF), Transformers >=5.6 con el paquete SAMTok-v2, text-generation-inference.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Formato |
|---|---|---|---|---|---|
| SAMTok-v2-4B (este) | ~4,86B | No disponible | Segmentacion referida, captioning denso, VQA | Apache 2.0 | GGUF, safetensors |
| SAMTok-v2-0.8B | ~0,8B | No disponible | Mismas tareas (familia SAMTok-v2) | Apache 2.0 | No disponible |
| SAMTok-v2-2B | ~2B | No disponible | Mismas tareas (familia SAMTok-v2) | Apache 2.0 | No disponible |
| SAMTok-v2-9B | ~9B | No disponible | Mismas tareas (familia SAMTok-v2) | Apache 2.0 | No disponible |
| SAMTok-v2-27B | ~27B | No disponible | Mismas tareas (familia SAMTok-v2) | Apache 2.0 | No disponible |

No se dispone de datos de benchmarks comparativos con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al estar entrenado principalmente con datos en ingles y chino, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinacion inherente a los modelos de lenguaje: las descripciones y captions pueden contener errores factuales, especialmente en imagenes ambiguas o de dominios no representados en el entrenamiento.
- La longitud de contexto no esta especificada, lo que limita la planificacion de aplicaciones con conversaciones o imagenes de alta resolucion prolongadas.
- El modelo requiere el tokenizador SAMTok-v2-Tokenizer para la decodificacion de mascaras; no es un modelo autonomo de segmentacion sin ese componente.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones de los datasets de entrenamiento (DenseWorld-v2, Honey-Data-1M) y del backbone Qwen3.5-4B.
- El numero de descargas (26) y likes (1) es muy bajo, lo que sugiere poca validacion comunitaria hasta la fecha.
- No se ha confirmado soporte de tool calling ni de razonamiento multi-paso, por lo que no debe asumirse para pipelines de agentes.
- El tamano del repositorio (86,4 GB) incluye todas las cuantizaciones; la descarga individual de un solo archivo es mucho menor.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/SAMTok-v2-4B-GGUF
- Modelo base: https://huggingface.co/MSALabPKU/SAMTok-v2-4B
- Dataset DenseWorld-v2: https://huggingface.co/datasets/MSALabPKU/DenseWorld-v2
- Dataset Honey-Data-1M: https://huggingface.co/datasets/Open-Bee/Honey-Data-1M
- Backbone Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
