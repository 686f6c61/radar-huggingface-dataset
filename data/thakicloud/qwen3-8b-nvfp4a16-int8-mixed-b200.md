# ThakiCloud/Qwen3-8B-NVFP4A16-INT8-Mixed-B200

## Resumen
ThakiCloud/Qwen3-8B-NVFP4A16-INT8-Mixed-B200 es una cuantizacion de precision mixta de Qwen/Qwen3-8B (revision b968826d9c46dd6066d109eabc6255188de91218) desarrollada por ThakiCloud, publicada el 16 de noviembre de 2026 y pensada para ejecucion en NVIDIA Blackwell. El checkpoint pesa 6.32 GB (6.320.384.652 bytes), lo que equivale a 6.17 bits por peso sobre los 8.19 B de parametros de Qwen3-8B, y ocupa 5.92 GiB de memoria de pesos en una B200.

La receta, denominada A81, procede del articulo *Beyond Bitwidth: Deployment-Constrained Mixed-Precision Quantization for Multilingual LLM Inference on NVIDIA Blackwell* (arXiv:2611.21974). Combina NVFP4A16 (FP4 E2M1, grupo 16, activaciones de 16 bits) para el cuerpo decodificador, 46 unidades en INT8 weight-only (41 de atencion y 5 de MLP) y lm_head en INT8, con embeddings en BF16.

Su relevancia es de investigacion: valida una metodologia de cuantizacion mixta guiada por restricciones de despliegue en un unico B200 con vLLM 0.29.0. No ha sido validada ni aprobada para produccion o servicio comercial, y no cuenta con evaluacion de seguridad ni de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3-8B (modelo base); el checkpoint es una cuantizacion de precision mixta, sin cambios arquitectonicos |
| Parametros totales | 8,19 B (modelo base Qwen/Qwen3-8B); el recuento de parametros del repo esta sin verificar |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8192 tokens verificados (`max_model_len` 8192); el modelo base Qwen3-8B permite mas, pero el repo no lo verifica |
| Tipos de cuantizacion | NVFP4A16 (FP4 E2M1, group size 16, activaciones 16-bit) en el cuerpo; INT8 weight-only simetrico (group size 128) en 46 unidades y lm_head; embeddings en BF16; GPTQ; 6,17 bits por peso efectivos |
| Idiomas soportados | coreano (ko) y ingles (en) declarados en la model card y en las etiquetas |
| Licencia | Apache 2.0 |
| Formato de pesos | `compressed-tensors` (llm-compressor 0.15.0, compressed-tensors 0.20.1); fichero `model.safetensors` de 6,32 GB; repo de 6,3 GB |

Datos adicionales del repositorio: identificador de checkpoint `59e12a5f0c94a3b824bb10e81dce01e9f97afebb7105b9ab871a574712cd23b5` (SHA-256 del fichero `SHA256SUMS`, que cubre 7 ficheros) y SHA-256 del fichero de pesos `285c2530414baa623ad5f36cf081cb5cf148a81a172758eb3f41c68208181581`. Descargas: 66; likes: 0; actualizado el 24 de diciembre de 2026.

## Arquitectura y entrenamiento
No hay entrenamiento: el checkpoint es una cuantizacion post-entrenamiento de Qwen/Qwen3-8B, un transformer denso de 8.19 B de parametros, ajustado solo mediante calibracion. La receta A81 reparte las capas segun su sensibilidad: las capas lineales del decodificador usan NVFP4A16 (pesos FP4 E2M1 con grupo de 16 y activaciones de 16 bits) y GPTQ para la asignacion de pesos; 46 unidades concretas (41 en mecanismos de atencion y 5 en bloques MLP) se mantienen en INT8 weight-only simetrico con grupo de 128, y lm_head tambien se lleva a INT8 batch-128; los embeddings de tokens permanecen en BF16.

El material proporcionado no incluye el detalle del dataset de calibracion, del que solo se remite a la seccion "Calibration data and license" de la model card. Los kernels empaquetados verificados son MarlinNvFp4 para el cuerpo FP4 y Marlin para las unidades INT8 y lm_head, confirmados en B200 con vLLM 0.29.0 y torch 2.13.0+cu130. En otras pilas de software el mismo fichero puede cargarse mediante kernels distintos o caer a coma flotante, con velocidad y precision diferentes.

## Capacidades
- Generacion de texto y conversacion en coreano e ingles mediante plantilla de chat de Qwen3.
- Razonamiento con modo thinking opcional del modelo base; las mediciones publicadas se hicieron con `enable_thinking=False`, por lo que el modo thinking no esta verificado en este checkpoint.
- Conocimiento general y respuesta a preguntas, cubierto parcialmente por la evaluacion REL-81 (solo 81 items).
- Habilidad numerica y matematica, ejercitada en el eje numerico de REL-81, con las reservas descritas mas abajo.
- Compatibilidad con el servidor OpenAI-compatible de vLLM (`/v1/chat/completions`), lo que habilita integraciones con SDK de OpenAI.
- Tool calling y function calling: el modelo base Qwen3 lo soporta, pero no hay verificacion publicada en este checkpoint.
- Agentes y razonamiento multi-paso: no verificado. El periodo de contexto verificado se limita a 8192 tokens.
- Vision y audio: no disponible; modelo de solo texto.

## Casos de uso
- Investigacion en cuantizacion de precision mixta: reproduccion de la receta A81 y de la evaluacion REL-81 en un unico B200 con vLLM 0.29.0 para comparar la caida de calidad frente a BF16 en tareas multilingues.
- Benchmarking de kernels FP4 e INT8 en Blackwell: el repositorio permite medir latencia a batch 1 con decodificacion voraz y contrastar MarlinNvFp4 y Marlin con implementaciones en coma flotante.
- Experimentos academicos de despliegue con restriccion de memoria: encaja en entornos con una B200 y 5.92 GiB de pesos, dejando el resto de VRAM para cache KV con `max_model_len` 8192, siempre en laboratorio.
- Chat conversacional en coreano o ingles dentro de un banco de pruebas de investigacion: el ejemplo de la model card (pregunta en coreano sobre la capital del pais) muestra el flujo con `temperature=0.0`, `max_tokens=256` y thinking desactivado.
- Evaluacion de no inferioridad estadistica: uso del checkpoint como caso de estudio para validar procedimientos de evaluacion con intervalos de confianza al 95 % y umbrales preregistrados de caida de calidad.
- Reproducibilidad y trazabilidad de artefactos: verificacion de la identidad del checkpoint mediante SHA-256 de pesos, lista `SHA256SUMS` e identificador de checkpoint en pipelines de auditoria de investigacion.

## Benchmarks y rendimiento
La model card publica resultados de la evaluacion REL-81 (81 items) y de FINAL-81 (build del articulo) frente a BF16, con decodificacion voraz, thinking desactivado y semilla 0. Los porcentajes de precision numerica son cota inferior de capacidad de este checkpoint.

| Medida | Primero publicado | Recalculado (scorer corregido, 2026-12-24) |
|---|---|---|
| Precision numerica REL-81, BF16 -> checkpoint | 89,7 % -> 87,5 % | 90,7 % -> 89,5 % |
| Cambio numerico REL-81 (pt) | -2,20 (-4,13 a -0,27) | -1,21 (-2,95 a +0,52) |
| Cambio global REL-81 (pt) | -0,71 (-1,60 a +0,19) | -0,41 (-1,27 a +0,45) |
| Retencion por niveles REL-81 | 0,930 | 0,938 |
| Cambio global FINAL-81 (build del articulo) (pt) | -0,31 (-1,18 a +0,55) | -0,40 (-1,25 a +0,45) |

No se publican MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El veredicto RELEASE_PASS se mantiene tras el recalculado, pero los tests preregistrados no se sustituyen por el nuevo scorer.

## Requisitos de hardware
- Memoria de pesos: 5.92 GiB en B200 (fichero `model.safetensors` de 6,32 GB, 6,17 bits por peso). Es una estimacion del autor, no un calculo derivado del recuento de parametros del repo (sin verificar).
- GPU verificada: una unica NVIDIA B200. No hay verificacion en ninguna otra GPU, ni en otros productos Blackwell, ni en Hopper o anteriores.
- GPU de consumo (RTX 4090, etc.): no verificadas. El soporte de NVFP4 depende del hardware Blackwell y los kernels empaquetados solo se confirmaron en B200 con vLLM 0.29.0; en otras pilas la carga puede cambiar de kernel o caer a coma flotante.
- Motor de servicio verificado: vLLM 0.29.0 (`vllm/vllm-openai:v0.29.0`, torch 2.13.0+cu130) con `--max-model-len 8192 --gpu-memory-utilization 0.90 --generation-config vllm`. Transformers, TGI, SGLang y llama.cpp no estan verificados.
- Latencia y throughput: solo se midio latencia a batch 1; el rendimiento con batch mayor no esta verificado. No se publican cifras concretas de latencia ni de tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y precision | Licencia | Estado de validacion |
|---|---|---|---|---|---|
| ThakiCloud/Qwen3-8B-NVFP4A16-INT8-Mixed-B200 (este) | 8,19 B (base) | 8192 verificado | compressed-tensors, precision mixta NVFP4A16 + INT8 + BF16, 6,17 bpw | Apache 2.0 | Beta de investigacion; solo una B200 con vLLM 0.29.0 |
| Qwen/Qwen3-8B (modelo base, BF16) | 8,19 B | mayor que 8192, pero el repo no lo verifica | safetensors BF16, 16 bpw | Apache 2.0 | Modelo publicado por Qwen; referencia contra la que se evaluo |
| Otras cuantizaciones de Qwen3-8B (GGUF, INT8 weight-only) | 8,19 B (base) | depende del runtime | GGUF o compressed-tensors | no disponible | no verificado en esta receta de precision mixta |
| Alternativas de 7-9 B con cuantizacion FP4/INT8 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con benchmarks concretos frente a alternativas no esta disponible: UQwen3-8B en BF16 es la unica referencia publicada en la model card.

## Limitaciones y advertencias
- Release experimental y de investigacion: no validada ni aprobada para produccion ni para servicio comercial, sin evaluacion de seguridad ni de dominio.
- Alcance de validacion minimo: una B200, vLLM 0.29.0, decodificacion voraz, thinking desactivado. El modo thinking, el muestreo, el batch mayor que 1 y contextos superiores a 8192 no estan verificados.
- Precision numerica como punto debil conocido: con el scorer original, el intervalo de confianza al 95 % del cambio (-4,13 a -0,27 puntos) cruzaba el limite de -3 puntos y la no inferioridad estadistica no se establecio. Tras el recalculado (-2,95 a +0,52) el intervalo queda justo por encima del limite. La correccion se hizo a posteriori y no sustituye los tests preregistrados.
- Riesgo de alucinacion: no se realizo ninguna evaluacion de veracidad; la model card solo publica 81 items de evaluacion de liberacion.
- Cobertura linguistica declarada: solo coreano e ingles; no hay datos de rendimiento en castellano ni en otros idiomas.
- Restriccion de licencia: el checkpoint es Apache 2.0, pero los datos empleados en la calibracion pueden tener condiciones distintas; la model card remite a la seccion "Calibration data and license", no incluida en la informacion proporcionada. Debe revisarse antes de cualquier uso.
- Dependencia de kernels: otros versiones de vLLM o motores (Transformers, TGI, SGLang, llama.cpp) pueden cargar el fichero con kernels distintos o en coma flotante, con cambios de velocidad y precision.
- Parametros del repo sin verificar: no deben inferirse tamano de pesos ni VRAM a partir del recuento de parametros publicado.
- Repositorio sin likes y con 66 descargas en la fecha de consulta: ecosistema de uso muy reducido y sin validacion independiente.

## Enlaces
- Hugging Face: https://huggingface.co/ThakiCloud/Qwen3-8B-NVFP4A16-INT8-Mixed-B200
- Tarjeta en coreano: https://huggingface.co/ThakiCloud/Qwen3-8B-NVFP4A16-INT8-Mixed-B200/blob/main/MODEL_CARD.ko.md
- Lista de hashes: https://huggingface.co/ThakiCloud/Qwen3-8B-NVFP4A16-INT8-Mixed-B200/blob/main/SHA256SUMS
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Articulo (arXiv): https://arxiv.org/abs/2611.21974
