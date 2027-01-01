# thestashthai/Uni-Merge-Qwen3.5-2B-General-10in1-NVFP4-Basalt

## Resumen

Uni-Merge-Qwen3.5-2B-General-10in1-NVFP4-Basalt es un paquete de cuantizacion y conversion de formato publicado por el usuario thestashthai sobre el modelo inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1, un merge CADS-Flow de diez especialistas (cinco LLM y cinco MLLM) construido sobre Qwen/Qwen3.5-2B. El autor no realiza ningun entrenamiento ni ajuste fino: unicamente aplica cuantizacion NVFP4 post-entrenamiento (compressed-tensors, W4A16, grupo 16) y empaqueta el resultado en un contenedor unico `.basalt` v2 de 2,871 GiB.

El modelo resuelve un problema concrete de despliegue: ofrecer un checkpoint multimodal de 2B parametros con vision, OCR, razonamiento y generacion de codigo en un solo fichero, con torre de vision sin cuantizar, cabeza LM en F8_E4M3 y un drafter MTP nativo de una capa para decodificacion especulativa en GPUs NVIDIA Blackwell (SM120). La ventana de contexto declarada en el contenedor es de 262.144 tokens, lo que lo hace apto para documentos largos y pipelines de extraccion de informacion.

Su relevancia reside en la combinacion de compresion (1,765x frente a BF16, con SQNR minimo de 21,574 dB), soporte nativo de decodificacion especulativa y un formato de ejecucion propio (Basalt v0.10.0) pensado para hardware Blackwell. Es un artefacto muy especializado, con 0 descargas y 0 likes en el momento de la consulta, y requiere aplicar un parche C++ para funcionar con la configuracion HV=16 del modelo 2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (arquitectura `qwen35`), 24 capas, `embedding_length=2048`, `feed_forward_length=6144`, con torre de vision y drafter MTP de 1 capa |
| Parametros totales | Aproximadamente 2B (modelo base Qwen3.5-2B); no se detalla el desglose exacto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (`context_length=262144` en la cabecera del contenedor) |
| Tipos de cuantizacion | NVFP4 (`compressed-tensors`, W4A16, grupo 16); 150 matrices cuantizadas, 482 tensores sin cuantizar; cabeza LM en F8_E4M3 |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; incluye especialistas OCR en tailandes y turco) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.basalt` v2 (`BASALTMF`); 9 secciones, 2.871 GiB (3.082.445.975 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es un merge sin entrenamiento (training-free) mediante CADS-Flow de diez especialistas derivados de Qwen/Qwen3.5-2B, documentado en arXiv:2612.38977. Los diez especialistas son cinco LLM (matematicas y razonamiento con empero-ai/Qwen3.8-2B-Distill, codigo con allenai/tmax-2b, SQL con AlioLeuchtmann/qwen-3.5-sql-27B-Distill-2B, razonamiento general con occ-ai/Qwen3.5-2B-Unloop e instrucciones con trl-lab/qwen3.5-2b-grpo-sqale) y cinco MLLM (GUI grounding y OCR con tencent/WePocketModel1.0-2B, OCR tailandes con typhoon-ai/typhoon-ocr2-2b, OCR de documentos con AminiTech/Soma-1X-lite, parsing de documentos con infly/Infinity-Parser2-Flash y OCR turco con moganai/MoganOCR-TR). Todos los modelos de origen son Apache 2.0.

Este repositorio concreto no entrena nada: aplica cuantizacion NVFP4 post-entrenamiento sobre el merge de inclusionAI y empaqueta el resultado en un contenedor Basalt v2 con cabeza LM en F8_E4M3, torre de vision sin cuantizar (seccion `vision/mmproj` de 640,27 MiB) y un drafter MTP nativo de una capa para decodificacion especulativa. La calidad de la cuantizacion se mide con un SQNR frente a BF16 de 21,574 dB minimo y 21,789 dB de media, con el peor tensor en `model.language_model.layers.19.self_attn.v_proj.weight`. La compresion frente al BF16 original es de 1,765x (2,577 GB de safetensors cuantizado frente a 4,548 GB en BF16). No hay datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO, porque el proceso de cuantizacion no los introduce y la model card no los detalla.

## Capacidades

- Generacion de texto y razonamiento general, heredado de los especialistas de razonamiento y math incluidos en el merge.
- Generacion y edicion de codigo, incluyendo SQL (especialistas allenai/tmax-2b, AlioLeuchtmann y trl-lab).
- Vision y procesamiento multimodal de imagenes (`image-text-to-text`), con torre de vision propia sin cuantizar.
- OCR de documentos en varios idiomas, con especializacion en tailandes y turco.
- Document parsing y extraccion estructurada de informacion a partir de imagenes de documentos.
- GUI grounding: localizacion de elementos de interfaz en capturas de pantalla (por tencent/WePocketModel1.0-2B).
- Seguimiento de instrucciones complejas y multi-turno gracias a la ventana de 262.144 tokens.
- Decodificacion especulativa mediante drafter MTP nativo de una capa, con rendimiento medido de 674 / 819 / 629 t/s en tres configuraciones citadas por el autor.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidad de agentes multi-paso: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Extraccion de informacion de facturas y documentos administrativos: el modelo puede procesar la imagen de un albaran o factura y devolver campos estructurados (fecha, importe, NIF, lineas) aprovechando los especialistas de OCR de documentos y parsing que contiene el merge, y su ventana de 262.144 tokens permite encadenar lotes de imagenes en una misma conversacion.
- Digitalizacion de documentos en tailandes y turco: es casi el unico caso en el que un modelo 2B ofrece OCR especializado en ambos idiomas, gracias a typhoon-ocr2-2b y MoganOCR-TR; se usaria como paso previo a un pipeline de traduccion o indexacion.
- Automatizacion de GUI (gui grounding): dada una captura de pantalla de una aplicacion web o de escritorio, el modelo localiza botones y campos para que un agente ejecute clics; el componente WePocketModel1.0-2B del merge esta entrenado para esta tarea y el modelo cabe en una GPU de consumo.
- Asistencia de lectura de documentos largos: con 262.144 tokens de contexto, se puede cargar un informe extenso o varios PDF escaneados y hacer preguntas de seguimiento sin trocear el contenido.
- Generacion asistida de SQL sobre esquemas complejos: la combinacion del especialista SQL y la ventana larga permite mostrar el esquema completo de una base de datos y pedir consultas directamente en una sola pasada.
- Prototipado de agentes multimodales en hardware Blackwell: el drafter MTP nativo y la decodificacion especulativa lo hacen util para prototipos de baja latencia en GPUs SM120, con rendimiento de 629 a 819 t/s segun configuracion.
- Generacion de codigo en pipelines de CI: los especialistas de codigo (tmax-2b y grpo-sqale) permiten tareas de autocompletado y revision de parches con un modelo de 2B, aunque la precision frente a modelos dedicados de mayor tamano no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de cuantizacion y de inferencia:

| Metrica | Valor |
|---|---|
| SQNR minimo frente a BF16 | 21,574 dB |
| SQNR medio frente a BF16 | 21,789 dB |
| Peor tensor | `model.language_model.layers.19.self_attn.v_proj.weight` |
| Compresion frente a BF16 | 1,765x (2,577 GB vs 4,548 GB) |
| Rendimiento con drafter MTP | 674 / 819 / 629 t/s (tres configuraciones, sin detallar) |
| Matrices cuantizadas | 150 (de 632 tensores totales) |

No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones de OCR en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor pesa 2,871 GiB; en memoria de GPU se puede cargar en torno a 3 GB para pesos, mas overhead de activaciones y contexto. Con 262.144 tokens de contexto completo se requeriria una cantidad de KV cache proporcional y no documentada.
- GPU recomendadas: NVIDIA Blackwell con capacidad de computo SM120 (familia RTX 50, B100/B200) porque el formato usar kernels NVFP4 y la decodificacion especulativa MTP estan optimizados para ese objetivo.
- GPUs de consumo: cabe en RTX 5090 y tarjetas SM120, con un consumo de VRAM muy reducido para el tamano del modelo; en GPUs sin soporte NVFP4 nativo se puede intentar, pero la model card no garantiza el rendimiento.
- Opciones de despliegue: el autor solo documenta el motor Basalt v0.10.0 (repositorio jesdga95/basalt). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI; el formato `.basalt` v2 no es interoperable con esos motores sin conversion adicional.
- Parche obligatorio: el cargador de Basalt v0.10.0 (commit 46c5f9098) solo despacha las configuraciones HV en {32, 48} y n_embd en {2048, 2560, 5120}; para Qwen3.5-2B (HV=16, n_embd=1024 por rama, H=2048) es obligatorio aplicar `qwen35-2b-hv16.patch`, que anade tres despachos en `src/kernels/cuda/dense_ops.cu`, `src/kernels/cuda/gdn_prompt.cu` y `src/kernels/cuda/gdn_window.cu`.
- Latencia y throughput: 674, 819 y 629 t/s segun configuracion (el autor no detalla que varia entre las tres cifras).

## Comparativa con modelos similares

Los modelos comparables mas directos son el propio merge sin cuantizar y otros Qwen3.5-2B del mismo ecosistema. Los datos de rendimiento del resto no estan disponibles en la informacion proporcionada.

| Modelo | Parametros | Contexto | Cuantizacion | Motor | Licencia |
|---|---|---:|---|---|---|
| Uni-Merge-Qwen3.5-2B-General-10in1-NVFP4-Basalt (este) | ~2B | 262.144 | NVFP4 W4A16 | Basalt v0.10.0 (patch) | Apache 2.0 |
| inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1 | ~2B | No disponible | BF16 | Transformers / por confirmar | Apache 2.0 |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Múltiple (original) | Múltiple (vLLM, llama.cpp, etc.) | Apache 2.0 |
| rasyosef/Qwen3.5-2B-DFlash2 (drafter alternativo) | 2B | No disponible | — | No compatible con Basalt (exige capa full_attention) | No disponible |

## Limitaciones y advertencias

- Es solo un artefacto de cuantizacion y conversion: no se ha realizado ningun entrenamiento ni ajuste fino. Cualquier limitacion del merge de origen se hereda integra.
- SQNR de 21,574 dB minimo indica una degradacion de precision perceptible en la capa `layers.19.self_attn.v_proj`; conviene validar en tareas sensibles a la precision numerica (matematicas, SQL) frente a BF16.
- Requiere aplicar un parche C++ a Basalt v0.10.0 y compilar el motor; sin el parche, la inferencia falla con la configuracion HV=16 del modelo 2B. No hay binarios precompilados.
- Dependencia dura del ecosistema Basalt y de GPUs SM120: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ni para GPUs sin soporte NVFP4 nativo.
- El contexto de 262.144 tokens es la declaracion de la model card; no hay datos experimentales verificados de calidad de recuperacion ni de consumo de memoria con esa longitud.
- No hay lista de idiomas soportados; la presencia de especialistas en tailandes y turco no garantiza cobertura o calidad en esos idiomas para otras tareas.
- Riesgo de alucinacion inherente a modelos de 2B: el autor no publica evaluaciones de hallucination ni de calibracion.
- Sesgos: no disponibles; no se ha documentado ninguna evaluacion de sesgo por parte del autor.
- Licencia Apache 2.0 permite uso comercial, pero los pesos base y el motor Basalt tienen sus propias licencias (respectivamente Apache 2.0 y MIT), que deben respetarse al redistribuir.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2027-01-01; no existe validacion comunitaria de su funcionamiento.
- La model card advierte de que el drafter alternativo rasyosef/Qwen3.5-2B-DFlash2 no es compatible con el cargador de Basalt y que el modelo de 2B no puede compartir el drafter DFlash2 de 4B.

## Enlaces

- Hugging Face: https://huggingface.co/thestashthai/Uni-Merge-Qwen3.5-2B-General-10in1-NVFP4-Basalt
- Modelo base del merge: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper del merge CADS-Flow: https://arxiv.org/abs/2612.38977
- Motor Basalt: https://github.com/jesdga95/basalt
- Especialistas del merge:
  - https://huggingface.co/empero-ai/Qwen3.8-2B-Distill
  - https://huggingface.co/allenai/tmax-2b
  - https://huggingface.co/AlioLeuchtmann/qwen-3.5-sql-27B-Distill-2B
  - https://huggingface.co/occ-ai/Qwen3.5-2B-Unloop
  - https://huggingface.co/trl-lab/qwen3.5-2b-grpo-sqale
  - https://huggingface.co/tencent/WePocketModel1.0-2B
  - https://huggingface.co/typhoon-ai/typhoon-ocr2-2b
  - https://huggingface.co/AminiTech/Soma-1X-lite
  - https://huggingface.co/infly/Infinity-Parser2-Flash
  - https://huggingface.co/moganai/MoganOCR-TR
