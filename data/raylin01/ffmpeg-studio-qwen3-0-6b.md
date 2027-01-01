# raylin01/ffmpeg-studio-qwen3-0.6b

## Resumen

FFmpeg Studio Qwen3-0.6B v7 es un conjunto de modelos de lenguaje ONNX de pequeno tamano, derivados de Qwen/Qwen3-0.6B, afinados por el autor raylin01 para traducir peticiones de edicion de video, foto, GIF y audio en lenguaje natural a un plan JSONL estructurado que se compila de forma determinista en comandos de ffmpeg verificados.

El modelo esta disenado para ejecutarse integramente en el navegador mediante transformers.js sobre WebGPU (variante q4f16) o WASM multihilo (q8 y q4), y tambien en Node.js y Python con onnxruntime. Su relevancia actual radica en que demuestra que un modelo de 0,6B parametros con vocabulario podado por BPE a nivel de bytes puede ofrecer precision superior al 90% en tareas de planificacion de comandos ffmpeg en ingles, con 289 MB de descarga en la variante mas ligera.

El repositorio incluye tres niveles de vocabulario (16.384, 49.152 y 151.936 tokens) para equilibrar tamano, velocidad y cobertura multilingue, con 14 idiomas declarados, licencia Apache 2.0 y soporte de edicion con estado (CURRENT_PLAN + EDIT) para peticiones de seguimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) exportado a ONNX, con variantes de cuantizacion q4f16, q8 y q4 |
| Parametros totales | 0,6B (modelo base Qwen/Qwen3-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4f16 (WebGPU, FP16 + 4-bit MatMulNBits), q8 (CPU, 8-bit MatMul + 4-bit Gather), q4 (CPU compacto) |
| Idiomas soportados | en, zh, es, ja, ko, fr, de, pt, it, ru, vi, ar, nl, tr |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (model_q4f16.onnx, model_quantized.onnx, model_q4.onnx + ficheros _data), tokenizer.json, config.json, generation_config.json |

Variantes de vocabulario:

| Subcarpeta | Vocabulario | WebGPU q4f16 | CPU q8 | Movil q4 |
|---|---|---|---|---|
| v7-en | 16.384 | 289 MB | 516 MB | 339 MB |
| v7-top | 49.152 | 372 MB | 574 MB | 384 MB |
| v7-multi | 151.936 | 630 MB | 754 MB | 523 MB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only, y se exporta a ONNX para su ejecucion en transformers.js y onnxruntime. La innovacion principal es la poda de vocabulario sin perdida mediante BPE a nivel de bytes, preservando los 256 tokens de fallback de byte y la clausura completa de merges. El vocabulario original de Qwen3 de 151.936 tokens supone unos 311 MB de pesos de embedding en FP16, mas de la mitad del modelo cuantizado a 4 bits para WebGPU, por lo que la poda reduce drasticamente el tamano de descarga y el coste de inferencia.

El ajuste fino se realizo sobre un corpus verificado con ffmpeg real: 22.116 ejemplos para v7-en, 28.787 para v7-top y 30.722 para v7-multi, con solapamiento cero con los 240 prompts congelados de evaluacion. El formato de chat es ChatML no-thinking de Qwen3 con un system prompt de 14 tokens ("FFmpeg JSONL planner. Output meta, op, and sug lines only."), de modo que la salida JSONL comienza en el primer token sin latencia de razonamiento. Se genero como control una transferencia zero-shot (vocabulario 151k entrenado solo con datos en ingles) para medir la transferencia entre idiomas frente al entrenamiento nativo idiomatico. No se especifica en la informacion disponible si se emplearon RLHF o DPO.

## Capacidades

- Generacion de planes JSONL estructurados (lineas meta, op y sug) a partir de peticiones de edicion en lenguaje natural, en peticiones nuevas y en ediciones con estado (CURRENT_PLAN + EDIT).
- Compilacion determinista a comandos ffmpeg verificados con ffmpeg y ffprobe.
- Edicion multi-operacion: recorte, escalado, crop, conversiones de color, generacion de GIF con paleta, fps y ancho, entre otras operaciones inferidas de las suites de evaluacion.
- Edicion con estado: anadir, eliminar, cambiar parametros o reemplazar operaciones en conflicto sin expresiones regulares codificadas a mano.
- Cobertura multilingue segun variante: v7-en solo ingles; v7-top ingles, chino simplificado, chino tradicional, espanol, japones, coreano, frances y aleman; v7-multi los 14 idiomas declarados.
- Capacidad de sugerencias opcionales (lineas sug) que pueden truncarse parando la generacion al inicio de {"t":"sug".
- No se documenta soporte de tool calling generico, vision, audio ni modos de razonamiento extendido; la etiqueta think de Qwen3 aparece vacia para evitar latencia.

## Casos de uso

- Edicion automatica de video en el navegador: una aplicacion web recibe la peticion del usuario y genera el plan JSONL con el modelo ONNX en WebGPU (289-630 MB), compila el comando ffmpeg y evita enviar datos de video a servidores externos.
- Edicion iterativa con estado: pasar el plan actual (meta y ops) junto con EDIT para modificar parametros o eliminar operaciones, sin reingenieria de expresiones regulares, util en editores tipo conversacion.
- Generacion de GIF optimizados: convertir clips verticales a GIF 1:1, en blanco y negro, a 480 px y 15 fps con paleta, tarea que el modelo resuelve en una sola pasada de planificacion.
- Asistentes de edicion de foto, GIF y audio: la suite de evaluacion cubre peticiones de foto, GIF y peticiones vagas, por lo que es adecuado para tareas heterogeneas de edicion multimedia.
- Herramientas CLI y pipelines de automatizacion en Node.js o Python: ejecutar onnxruntime en el servidor para generar comandos ffmpeg verificados a partir de peticiones en lenguaje natural, con latencia de inferencia de decenas de tok/s en CPU.
- Aplicaciones moviles de edicion ligera: la variante q4 de 339-523 MB cabe en dispositivos con poca RAM y permite planificar ediciones sin conexion.
- Soporte multilingue de edicion: con v7-top se cubren ocho idiomas y con v7-multi catorce; la suite multilingue idiomatica alcanza el 56,3% en v7-multi q8 para los 32 prompts de los siete idiomas principales.
- Prototipado de compiladores de texto a comandos: la metodologia de prompt fija, salida JSONL estricta y verificacion con ffmpeg real sirve como patron reproducible para otras herramientas CLI.

## Benchmarks y rendimiento

Evaluacion sobre 240 prompts congelados verificados con ffmpeg real: suites Core (50), Hard/Long Multi-Op (70), Blind Generalization v5 (30), Blind Photo/GIF/Vague v6 (20), Stateful Follow-Up Edits (30: 20 EN + 10 multilingue) y Native-Idiomatic Multilingual (40: 32 idiomas top-7 + 8 long-tail). Se incluye un control zero-shot (vocabulario 151k, entrenado solo en ingles).

| Variante / nivel | Tamano (q4f16 / q8) | Velocidad T4 (q4f16) | Ingles total (190) | Hard (70) | Blind Photo/GIF (20) | Stateful EN (20) | Top-7 idiomas (32) | Long-tail (8) |
|---|---|---|---|---|---|---|---|---|
| Control zero-shot (151k, solo EN) | — | — | 88,9% | 68/70 | 17/20 | 70% | 53,1% | 62,5% |
| v7-en q4f16 (WebGPU) | 289 MB | 49,4 tok/s | 89,5% | 65/70 | 18/20 | 85% | 12,5% | 12,5% |
| v7-en q8 (CPU) | 516 MB | 34,4 tok/s | 91,0% | 68/70 | 17/20 | 80% | 15,6% | 25,0% |
| v7-top q4f16 (WebGPU) | 372 MB | 49,2 tok/s | 90,0% | 68/70 | 19/20 | 80% | 37,5% | 25,0% |
| v7-top q8 (CPU) | 574 MB | 35,8 tok/s | 92,1% | 69/70 | 19/20 | 75% | 53,1% | 50,0% |
| v7-multi q4f16 (WebGPU) | 630 MB | 47,4 tok/s | 88,4% | 64/70 | 18/20 | 95% | 53,1% | 50,0% |
| v7-multi q8 (CPU) | 754 MB | 33,7 tok/s | 92,1% | 67/70 | 17/20 | 95% | 56,3% | 50,0% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores corresponden a la evaluacion especifica de la tarea ffmpeg.

## Requisitos de hardware

- VRAM estimada: el modelo en FP16 de 0,6B ocupa aproximadamente 1,2 GB; las variantes ONNX cuantizadas requieren entre 289 MB (v7-en q4f16) y 754 MB (v7-multi q8) de memoria, mas memoria de contexto y KV cache.
- GPU recomendadas: cualquier GPU con WebGPU (para la variante q4f16), incluida integrada; en servidor, NVIDIA T4 es la referencia medida (47,4-49,4 tok/s en q4f16). No se proporcionan datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo y en movil: las tres variantes q4f16 (289-630 MB) son aptas para portatiles con GPU integrada; la variante q4 (339-523 MB) esta pensada para dispositivos moviles con poca RAM en CPU.
- Opciones de despliegue: transformers.js en navegador con WebGPU o WASM multihilo; Node.js; Python con onnxruntime. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: T4 con q4f16 entre 47,4 y 49,4 tok/s segun variante; CPU q8 entre 33,7 y 35,8 tok/s. El KV cache esta configurado en float16 en config.json. Truco de velocidad documentado: detener la generacion al inicio de {"t":"sug" reduce aproximadamente a la mitad los tokens de salida y la latencia.

## Comparativa con modelos similares

No se proporcionan en la informacion disponible datos comparativos frente a otros modelos de la misma categoria (planificadores texto-a-ffmpeg o modelos de 0,6B para generacion de comandos). La unica referencia interna es el control zero-shot del mismo modelo base, incluido en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Rendimiento (suite propia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| v7-en (16k) | 0,6B | no disponible | 89,5-91,0% en ingles (190) | Apache 2.0 | Hugging Face |
| v7-top (49k) | 0,6B | no disponible | 90,0-92,1% en ingles; 53,1% top-7 | Apache 2.0 | Hugging Face |
| v7-multi (151k) | 0,6B | no disponible | 88,4-92,1% en ingles; 56,3% top-7 | Apache 2.0 | Hugging Face |
| Control zero-shot (base) | 0,6B | no disponible | 88,9% en ingles; 53,1% top-7 | Apache 2.0 | interno |

No disponible para modelos comparables externos.

## Limitaciones y advertencias

- El modelo esta especializado en planificacion ffmpeg; no es un asistente general y su uso fuera de este dominio no esta evaluado.
- La cobertura multilingue es desigual: en v7-top, la evaluacion de 32 prompts en los siete idiomas principales baja al 37,5-53,1%, y en long-tail al 25-50%. Los idiomas fuera del nivel elegido degeneran claramente (12,5-25% en v7-en).
- Riesgo de alucinacion: las salidas se validan con un parser estricto y se compilan de forma determinista, pero el corpus y la evaluacion no documentan la tasa de planes invalidos que fallan al compilar; cualquier uso en produccion requiere validacion con ffmpeg/ffprobe.
- El protocolo de prompt exige un system prompt fijo de 14 tokens y el formato ChatML no-thinking; desviarse de este formato puede degradar la precision.
- Solo se documentan resultados en ingles con ok alto y multilingue moderado; no hay mediciones para contextos largos ni para numero elevado de operaciones simultaneas mas alla de la suite Hard (70 prompts).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B y los datos de entrenamiento no se detallan en la informacion disponible; conviene verificar posibles sesgos heredados de Qwen3.
- Repositorio recien creado (0 descargas, 0 likes en el momento de la consulta) y documentacion limitada; no hay datos de contexto maximo, formato de entrenamiento ni soporte de tool calling generico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raylin01/ffmpeg-studio-qwen3-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Aplicacion web: https://ffmpeg.rlin.dev
- transformers.js: https://github.com/huggingface/transformers.js
- No se proporcionan otros enlaces (papers, blogs o demos adicionales) en la informacion disponible.
