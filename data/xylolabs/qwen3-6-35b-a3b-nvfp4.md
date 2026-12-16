# Xylolabs/Qwen3.6-35B-A3B-NVFP4

## Resumen

Qwen3.6-35B-A3B-NVFP4 es una version cuantizada del modelo Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs. Se trata de un checkpoint de precision mixta NVFP4 (W4A16) generado con ModelOpt y GPTQ/OBS, disenado para reducir el peso en disco y en memoria del modelo original manteniendo una fidelidad alta frente a la version en BF16. El modelo base es un MoE de Qwen con arquitectura `qwen3_5_moe` y capacidad image-text-to-text, lo que indica soporte multimodal.

La cuantizacion aplica NVFP4 (W4A16) a los expertos MoE enrutados y compartidos y a `lm_head`, FP8 a las proyecciones de atencion, y mantiene en BF16 la torre de vision (`model.visual.*`), el modulo MTP nativo (`mtp.*`), los embeddings, los routers y las normalizaciones. El resultado es un repositorio de 23.5 GB con licencia Apache-2.0, compatible con `transformers` y con endpoints, orientado a despliegues en GPU NVIDIA que soporten NVFP4.

Su relevancia radica en que permite servir un modelo MoE multimodal de gran tamano con un footprint de memoria notablemente menor que BF16, con una perdida medida de calidad (KL) muy baja frente al modelo original en WikiText-2, chat y texto retenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen3_5_moe), multimodal image-text-to-text |
| Parametros totales | 35B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | 3B (segun nombre del modelo base; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16) en expertos MoE y lm_head; FP8 en proyecciones de atencion; BF16 en vision, MTP, embeddings, routers y norms |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base Qwen/Qwen3.6-35B-A3B (revision `345d467b117d1fd5eda9b879a5988de9ae5f47a7`), un transformer MoE con arquitectura `qwen3_5_moe` y pipeline `image-text-to-text`, es decir, con capacidad de procesar imagen y texto. El nombre indica 35B parametros totales y 3B activos por token, aunque el recuento de parametros de la ficha de Hugging Face figura como no verificado.

La cuantizacion se realizo con ModelOpt en modo `MIXED_PRECISION` y con GPTQ/OBS. Los expertos MoE (enrutados y compartidos) y `lm_head` se cuantizaron a NVFP4 en formato W4A16; las proyecciones de atencion pasaron a FP8; y se preservaron en BF16 la torre de vision, el modulo MTP nativo, los embeddings, los routers y las normalizaciones. No se dispone de informacion sobre el proceso de entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Procesamiento multimodal image-text-to-text, con torre de vision conservada en BF16.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen3.6 (no se detallan capacidades especificas en la informacion disponible).
- Soporte de decodificacion con MTP nativo (`mtp.*`), preservado en BF16.
- Compatibilidad con endpoints (`endpoints_compatible`) y con la libreria `transformers`.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue multimodal en produccion: al conservar la torre de vision en BF16 y las proyecciones de atencion en FP8, el modelo puede atender consultas sobre imagenes y texto con un footprint de 23.5 GB, adecuado para servidores con GPU NVIDIA que soporten NVFP4.
- Atencion al cliente con contexto conversacional: el tag `conversational` y la naturaleza MoE con 3B parametros activos permiten gestionar dialogos multi-turno con coste computacional por token reducido frente a un modelo denso de 35B.
- Generacion de codigo asistida: el modelo base Qwen3.6 esta orientado a tareas de codigo y razonamiento; la version NVFP4 reduce el coste de servir este tipo de cargas en pipelines de desarrollo.
- Analisis de documentos con imagenes: la combinacion de vision y texto permite extraer informacion de capturas, diagramas o documentos escaneados dentro de un flujo de automatizacion.
- Evaluacion comparativa de cuantizaciones: el checkpoint incluye metricas de KL y top-1 frente a BF16, util para equipos que comparan estrategias de cuantizacion (NVFP4 frente a Q4_K_M de llama.cpp) antes de adoptar una.
- Investigacion en eficiencia de inferencia: el uso de precision mixta (NVFP4 + FP8 + BF16 selectivo) sirve como referencia para estudiar el impacto de la cuantizacion en modelos MoE multimodales.
- Servicio en endpoints compatibles: al estar marcado como `endpoints_compatible`, puede integrarse en infraestructuras de inferencia gestionada sin cambios de API.

## Benchmarks y rendimiento

Metricas publicadas por el autor del checkpoint, medidas en NVIDIA H200 con PyTorch y `transformers 5.27.0` (W4A16) frente a BF16:

| Metrica | Valor |
|---|---|
| Tamano del checkpoint | 23.424 GB |
| WikiText-2 KL | 0.026132 |
| WikiText-2 top-1 | 92.57% |
| Chat KL | 0.040305 |
| Chat top-1 | 93.74% |
| Held-out KL | 0.043316 |
| Held-out top-1 | 92.65% |
| Answer check | 40/40 |

El autor indica ademas una comparacion `33 + 7` answer check frente a BF16 (39/40) y una comparacion con el baseline `Q4_K_M` de llama.cpp estandar (`0.83x`). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 23.424 GB en disco; en memoria se requiere espacio adicional para el contexto KV y overhead de runtime, por lo que se recomienda una GPU con al menos 24-32 GB de VRAM (estimacion orientativa, no confirmada en la informacion proporcionada).
- GPU recomendadas: NVIDIA H200 (utilizada por el autor para las mediciones). El formato NVFP4 requiere GPU NVIDIA que soporten esta precision (generacion Blackwell o posterior); no se garantiza funcionamiento en arquitecturas anteriores.
- Cabe en consumer GPU: no disponible; el soporte NVFP4 en tarjetas de consumo no esta confirmado en la informacion proporcionada.
- Opciones de despliegue: `transformers` (libreria declarada), endpoints compatibles. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-NVFP4 | 35B totales / 3B activos (sin verificar) | no disponible | NVFP4 W4A16 + FP8 + BF16 selectivo | apache-2.0 | Hugging Face (63 descargas) |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos (sin verificar) | no disponible | BF16 | apache-2.0 | Hugging Face |
| Baseline Q4_K_M de llama.cpp (mencionado por el autor) | 35B totales / 3B activos | no disponible | Q4_K_M | apache-2.0 | llama.cpp |

El autor reporta que el checkpoint NVFP4 obtiene una comparacion de `0.83x` frente al baseline `Q4_K_M` de llama.cpp estandar. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de calidad medible (KL de 0.026-0.043 y top-1 de 92.57-93.74% frente a BF16); no es equivalente al modelo original en precision completa.
- El formato NVFP4 depende de GPU NVIDIA compatibles; no hay confirmacion de soporte en hardware consumer ni en aceleradores no NVIDIA.
- El recuento de parametros (35B totales / 3B activos) proviene del nombre del modelo y figura como no verificado en la ficha de Hugging Face.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas para esta version cuantizada.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE` del repositorio.
- El checkpoint tiene muy poca traccion (63 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de validacion por terceros.
- Las metricas de accuracy fueron medidas por el propio autor en H200; no se han replicado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (relativo al repo del modelo): https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv (relativo al repo del modelo): https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-NVFP4/blob/main/accuracy-by-size.csv
