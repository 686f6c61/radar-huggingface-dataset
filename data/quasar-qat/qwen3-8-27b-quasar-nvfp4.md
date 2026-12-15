# QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4

## Resumen

Qwen3.8-27B-QUASAR-NVFP4 es una version cuantizada a 4 bits en formato NVFP4 (W4A4) del modelo multimodal Qwen/Qwen3.8-27B, desarrollada por QUASAR-QAT mediante una tecnica de entrenamiento consciente de la cuantizacion (QAT) llamada QUASAR. El checkpoint ocupa 19,7 GB en disco (frente a los 55,6 GB del BF16 original) y cuantiza las 496 capas lineales del transformer a NVFP4, incluidas las de atencion y las de la red delta gated, manteniendo una calidad muy cercana al modelo original.

El modelo resuelve un problema concreto de despliegue: servir un modelo de 27B con capacidades de razonamiento, vision y contexto largo en GPUs Blackwell de 32 GB o en nodos de datacenter con menor huella de memoria, sin pasos de conversion adicionales. Es relevante porque demuestra que un QAT bien disenado reduce la brecha respecto al BF16 a menos de un punto porcentual en GPQA-Diamond (90,91 frente a 91,41) y mantiene el 100 % en AIME'26, superando a otras builds NVFP4 publicas que cuantizan solo una parte de las capas.

La ficha se basa en la model card del autor y en los resultados de evaluacion publicados en ella; los datos no presentes en esa informacion se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Qwen3.8, con atencion y red delta gated; detalles internos no disponibles |
| Parametros totales | 27B (segun la denominacion del modelo base; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens en vLLM; 65.536 recomendados en GPU de 32 GB |
| Tipos de cuantizacion | NVFP4 (FP4, W4A4) en las 496 capas lineales del transformer; el resto de componentes en precision no especificada |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con compressed-tensors, vLLM y SGLang) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.8-27B, un modelo multimodal con soporte de vision, razonamiento con etiquetas think, contexto largo y decodificacion especulativa MTP. La cuantizacion se realizo con QUASAR, un metodo de QAT que entrena los pesos NVFP4 directamente contra el modelo BF16 congelado como profesor, mediante destilacion consciente de la cuantizacion con reconstruccion guiada por la perdida. El resultado se exporta como pesos NVFP4 estandar, sin rutas de inferencia personalizadas.

El entrenamiento consistio en una epoca con batch global de 32, tasa de aprendizaje de 1e-6 y 2.446 pasos. Se cuantizaron las 496 capas lineales del transformer, incluidas atencion y gated delta-net, lo que contrasta con otras builds NVFP4 publicas que solo cuantizan 168 o 304 capas. El modelo conserva las capacidades del base: decodificacion especulativa MTP (configurable en vLLM con `--speculative-config`), soporte de tool calling con parser `qwen3_xml` y parser de razonamiento `qwen3`.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) gestionado por el parser de razonamiento de vLLM.
- Comprension de imagenes y texto (pipeline image-text-to-text): descripcion, respuesta a preguntas visuales y conversacion multimodal.
- Generacion y analisis de codigo, con resultados de LiveCodeBench de 79,2 en la evaluacion publicada.
- Matematicas y razonamiento cientifico: 100 % en AIME'26, 73,4 en HMMT'26 y 62,4 en SuperGPQA.
- Contexto largo: RULER de 96,3 a 32K, 96,2 a 64K y 95,8 a 128K; recuperacion multi-aguja (MRCR) de 79,1 y 52,7 en la variante de 8 agujas.
- Tool calling y function calling mediante el parser `qwen3_xml` de vLLM, con `--enable-auto-tool-choice`.
- Flujos agénticos y razonamiento multi-paso, segun las etiquetas agentic y long-context de la model card.
- Decodificacion especulativa MTP para reducir latencia en generacion autoregresiva.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, fotos de producto) gracias a su pipeline image-text-to-text y a una ventana de hasta 262.144 tokens en vLLM, suficiente para historiales largos y documentacion de soporte.
- Asistente de codigo en produccion: con LiveCodeBench de 79,2 y soporte de tool calling, puede integrarse en pipelines de CI/CD para revision de cambios, generacion de tests o explicacion de errores, invocando herramientas del repositorio mediante el parser `qwen3_xml`.
- Analisis de documentos largos: los resultados de RULER (95,8 a 128K) y MRCR (79,1) lo hacen adecuado para resumen y extraccion sobre contratos, informes o expedientes de mas de 100.000 tokens en un solo pase.
- Razonamiento cientifico y matematico asistido: con 90,91 en GPQA-Diamond y 100 % en AIME'26, sirve para tutoria o generacion de problemas resueltos en dominios de fisica, quimica y matematicas, con modo de pensamiento activado.
- Agentes autonomos con herramientas: las etiquetas agentic y el soporte de function calling permiten construir agentes que planifican, llaman a APIs y verifican resultados en varios pasos, con decodificacion especulativa MTP para bajar la latencia por token.
- Despliegue en GPU de 32 GB: al ocupar 19,7 GB, cabe en una RTX 5090 con contexto de 65.536 tokens, lo que habilita prototipos y demos locales de un modelo de 27B con vision y razonamiento sin depender de un cluster.
- Servicio de alto rendimiento en datacenter: en vLLM con `--max-num-seqs 512` y `--gpu-memory-utilization 0.85` sobre GPUs Blackwell, puede atender cargas concurrentes de clasificacion visual, extraccion estructurada y generacion de texto en un unico nodo.

## Benchmarks y rendimiento

Resultados publicados en la model card (GPQA-Diamond: 2 ejecuciones, n=396; AIME'26: 3 repeticiones, n=90; misma configuracion de evaluacion y serving para todas las builds NVFP4):

| Modelo | Tamano | Capas NVFP4 | GPQA-D | AIME'26 |
|---|---:|---:|---:|---:|
| QUASAR (este modelo) | 19,7 GB | 496/496 | 90,91 | 100,0 |
| BF16 original (Qwen3.8-27B) | 55,6 GB | — | 91,41 | 100,0 |
| Unsloth NVFP4 | 23,4 GB | 168/496 | 89,39 | 97,78 |
| Inferact NVFP4 | 26,4 GB | 304/496 | 87,63 | 96,67 |

| Modelo | MRCR | MRCR 8-needle | HMMT'26 | SuperGPQA | LiveCodeBench | RULER 32K | RULER 64K | RULER 128K |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| QUASAR (este modelo) | 79,1 | 52,7 | 73,4 | 62,4 | 79,2 | 96,3 | 96,2 | 95,8 |
| BF16 original | 83,4 | 58,5 | 75,8 | 63,0 | 81,0 | 96,7 | 96,6 | 95,9 |
| GPTQ NVFP4 (LLM Compressor) | 61,3 | 35,5 | 69,7 | 58,9 | 77,9 | 96,0 | 95,4 | 95,3 |
| RTN NVFP4 (LLM Compressor) | 57,3 | 32,8 | 66,9 | 58,6 | 77,9 | 96,2 | 96,1 | 95,3 |

La model card menciona ademas una evaluacion independiente de terceros en la discusion del repositorio oficial de Qwen3.8-27B, pero no se reproducen sus cifras en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 19,7 GB de pesos; con overhead de KV cache y activaciones, el autor recomienda `--gpu-memory-utilization 0.85` en vLLM. En una GPU de 32 GB recomienda limitar el contexto a 65.536 tokens; el maximo de 262.144 requiere GPUs de mayor capacidad (no se especifica el minimo exacto).
- GPU recomendadas: NVIDIA Blackwell (compute capability 10.0 o superior) por el soporte nativo de FP4; el autor cita la RTX 5090 de 32 GB como ejemplo funcional. No se indican modelos de datacenter concretos (B200, GB200, etc.) en la informacion disponible.
- Cabe en consumer GPU: si, en RTX 5090 de 32 GB con contexto reducido a 65.536 tokens. No es compatible con GPUs sin soporte FP4 (Ampere, Ada, Hopper), segun el requisito explicito del autor.
- Opciones de despliegue: vLLM (>=0.27) sin paso de conversion, con `--speculative-config '{"method": "mtp", "num_speculative_tokens": 2}'`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml` y `--reasoning-parser qwen3`; SGLang aparece en las etiquetas del modelo. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La decodificacion especulativa MTP con 2 tokens especulativos esta soportada, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA-D | AIME'26 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4 | 27B | 262.144 (vLLM) | 90,91 | 100,0 | Apache-2.0 | Hugging Face, 19,7 GB |
| Qwen/Qwen3.8-27B (BF16) | 27B | No disponible | 91,41 | 100,0 | Apache-2.0 | Hugging Face, 55,6 GB |
| unsloth/Qwen3.8-27B-NVFP4 | 27B | No disponible | 89,39 | 97,78 | Apache-2.0 (heredada) | Hugging Face, 23,4 GB |
| Inferact/Qwen3.8-27B-NVFP4 | 27B | No disponible | 87,63 | 96,67 | Apache-2.0 (heredada) | Hugging Face, 26,4 GB |

Frente a las otras builds NVFP4 del mismo modelo base, QUASAR ocupa menos espacio (19,7 GB frente a 23,4 y 26,4 GB) y obtiene las mejores puntuaciones en GPQA-Diamond y AIME'26, a menos de un punto del BF16 original. La comparativa con modelos de otros fabricantes de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere GPU NVIDIA con soporte FP4 (Blackwell, compute capability 10.0+); no puede ejecutarse en GPUs Ampere, Ada ni Hopper.
- La cuantizacion introduce una perdida medible frente al BF16: GPQA-Diamond baja de 91,41 a 90,91, MRCR de 83,4 a 79,1, MRCR 8-needle de 58,5 a 52,7 y LiveCodeBench de 81,0 a 79,2. La degradacion es pequena pero real, especialmente en recuperacion de multiples agujas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se publican tasas de alucinacion especificas para este checkpoint.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan del modelo base Qwen3.8-27B.
- Idiomas soportados: no disponibles; la model card no detalla cobertura linguistica.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes cuantizados.
- El recuento de parametros de la plataforma no esta verificado; el tamano de 27B procede de la denominacion del modelo base.
- El autor recomienda reducir el contexto a 65.536 tokens en GPUs de 32 GB; superar ese limite en hardware consumer puede provocar errores de memoria.
- Los benchmarks publicados proceden del propio autor; la evaluacion independiente citada en la discusion del repositorio de Qwen no se reproduce en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pagina del proyecto QUASAR: https://quasar-qat.github.io/
- Codigo QUASAR-QAT: https://github.com/vincentcounathe/quasar-qat
- Paper (arXiv:2608.13966): https://arxiv.org/abs/2608.13966
- Discusion con evaluacion independiente NVFP4: https://huggingface.co/Qwen/Qwen3.8-27B/discussions/192
- Hermano menor Qwen3.5-4B (W4A16 / vLLM): https://huggingface.co/QUASAR-QAT/Qwen3.5-4B-QUASAR-NVFP4
- Hermano menor Qwen3.5-4B (W4A4 / Blackwell): https://huggingface.co/QUASAR-QAT/Qwen3.5-4B-QUASAR-NVFP4-W4A4
- Hermano menor Qwen3.5-4B (Q4_0 GGUF): https://huggingface.co/QUASAR-QAT/Qwen3.5-4B-QUASAR-Q4_0-GGUF
- Coleccion QUASAR-QAT: https://huggingface.co/collections/QUASAR-QAT/quasar-qat-models-6aa3452a0caa78ce72bbbe0f
- Coleccion Gemma 4: https://huggingface.co/collections/QUASAR-QAT/quasar-native-4-bit-gemma-4-6aa3561770e6e4001271bf1e
- Coleccion Muse-Glimmer: https://huggingface.co/collections/QUASAR-QAT/quasar-native-4-bit-muse-glimmer-6aa4736ca711a87d471e807d
- Build NVFP4 de Unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-NVFP4
- Build NVFP4 de Inferact: https://huggingface.co/Inferact/Qwen3.8-27B-NVFP4
