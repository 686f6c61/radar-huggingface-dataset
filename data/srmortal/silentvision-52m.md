# srmortal/SilentVision-52M

## Resumen

SilentVision-52M (identificado en la model card como SilentVision-4B) es un modelo de lenguaje conversacional bilingüe inglés-árabe derivado de Qwen/Qwen3-4B, publicado por el autor srmortal (Youssef Mohamed Aly) bajo licencia Apache 2.0. Su propuesta no es tanto arquitectónica como de despliegue: el modelo se distribuye segmentado por capas en ficheros `.seg` propietarios y se ejecuta mediante un runtime de streaming que mantiene residente en RAM una sola capa cada vez, lo que permite correr un modelo de 4B parámetros en un Raspberry Pi Zero 2 W con 512 MiB de RAM física y sin paginación sostenida.

El repositorio ocupa 6,8 GB e incluye pesos en formato ONNX y GGUF Q4_K_M (2375,95 MB según las mediciones del autor), junto con un índice de segmentos (`index.json`), 36 ficheros de capa de aproximadamente 64 MB cada uno y un fichero compartido de embeddings y proyección de salida de 319 MB. El vocabulario es el original de Qwen3, con 151.936 tokens y sin remapeo.

La relevancia actual del proyecto reside en su enfoque de "streaming de capas" para sortear la barrera de capacidad de memoria en dispositivos ARM de gama muy baja, un nicho poco cubierto por los runtimes convencionales (llama.cpp, Ollama) que asumen que el modelo completo o al menos una fracción significativa cabe en RAM. El autor reporta 19.783 descargas y 5 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 36 capas, GQA con 8 KV heads |
| Parametros totales | 4B (modelo base Qwen/Qwen3-4B); el identificador del repo indica 52M, dato no verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens en la politica de runtime para Raspberry Pi (`configs/pi_target.yaml`); contexto nativo de Qwen3-4B no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (2375,95 MB); pesos ONNX en el repo |
| Idiomas soportados | Ingles y arabe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF segmentado (`.seg` por capa + fichero compartido de embeddings/salida) y ONNX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B y conserva su arquitectura: 36 capas, dimension oculta de 2560, dimension FFN de 9728, 32 cabezas de atencion con 8 cabezas KV (GQA) y dimension de cabeza de 128. El vocabulario es el original de Qwen3 con 151.936 entradas, sin remapeo de tokens. La innovacion principal no esta en el entrenamiento sino en el empaquetado y la ejecucion: el modelo se trocea en 36 ficheros de capa de unos 64 MB cada uno mas un fichero compartido de 319 MB que contiene `token_embd`, `output_norm` y `output_weight`, todo indexado mediante un `index.json`.

En inferencia, el runtime (`src/ai/inference/streaming.py`, apoyado en `src/ai/data/segment_loader.py`) mapea en memoria una sola capa cada vez y transmite la proyeccion de vocabulario/salida en bloques de 64 filas. El motor de streaming combina GGML para la generacion token a token con NumPy BLAS para el procesamiento por lotes del prompt. El autor indica que el runtime es solo de inferencia, sin ruta de entrenamiento, LoRA ni backend C++ adicional, y que la politica para Raspberry Pi exige `require_native_ggml: true`, un limite de contexto de 256 tokens y 512 MiB de RAM con cero paginacion sostenida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO mas alla de lo que herede del modelo base Qwen3-4B.

## Capacidades

- Generacion de texto conversacional en ingles y arabe.
- Razonamiento y respuesta a preguntas de cultura general (el ejemplo de la model card es "What is the capital of France?").
- Capacidad multilingue limitada a los dos idiomas declarados (en, ar).
- Ejecucion en entornos edge ARM con presupuesto de memoria extremadamente reducido (512 MiB).
- Inferencia con contexto acotado a 256 tokens en la configuracion de Raspberry Pi.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Asistente conversacional offline en Raspberry Pi Zero 2 W: el modelo se ejecuta con el runtime de streaming y un limite de 256 tokens de contexto, lo que permite mantener un asistente bilingue local sin conexion a red y sin swap, usando menos de 400 MB de RAM activa segun las mediciones del autor.
- Kioscos o dispositivos empotrados con RAM muy limitada: al mantener solo una capa residente y transmitir la proyeccion de salida en bloques de 64 filas, el modelo cabe en equipos donde un GGUF Q4_K_M completo de 2,3 GB no cabria ni con cuantizacion agresiva.
- Aplicaciones de accesibilidad en arabe e ingles en hardware de bajo coste: la combinacion de ambos idiomas y el consumo reducido lo hace adecuado para interfaces de voz o texto en dispositivos de asistencia domestica.
- Prototipado de pipelines de inferencia segmentada: el formato `.seg` con `index.json` sirve como banco de pruebas para investigar tecnicas de carga por capas y streaming de pesos en arquitecturas transformer.
- Educacion e investigacion en sistemas empotrados: el proyecto documenta mediciones fisicas en un Pi Zero 2 W con Debian 12 de 64 bits y 415 MiB de RAM util, lo que lo convierte en un caso de estudio reproducible sobre la "barrera de capacidad" en edge AI.
- Despliegue en entornos sin GPU ni aceleradores: el runtime híbrido GGML + NumPy BLAS permite ejecutar el modelo en CPU ARM Cortex-A53 a 1,0 GHz, sin depender de CUDA ni de bibliotecas propietarias.

## Benchmarks y rendimiento

El autor publica mediciones fisicas en un Raspberry Pi Zero 2 W con Debian 12 (Bookworm) 64-bit y 415 MiB de RAM fisica util:

| Modelo / Cuantizacion | Parametros | Tamano fichero (GGUF) | RAM activa | RAM libre | Velocidad | Paginacion |
|---|---|---|---|---|---|---|
| SilentVision-4B Q4_K_M | 4B | 2375,95 MB | <400 MB | >252,9 MB libre | Tokens/s en streaming (dependiente del contexto) | Cero paginacion sostenida |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La velocidad de generacion se describe cualitativamente como "streaming tokens/sec (context-dependent)" sin cifra concreta.

## Requisitos de hardware

- VRAM/RAM para inferencia: menos de 400 MB de RAM activa con Q4_K_M en el runtime de streaming (segun `configs/pi_target.yaml`), frente a los 2375,95 MB del fichero GGUF completo.
- Hardware de referencia: Raspberry Pi Zero 2 W (512 MiB de RAM fisica, 415 MiB utiles, CPU quad-core ARM Cortex-A53 a 1,0 GHz, Debian 12 64-bit).
- GPU recomendadas: no se documentan; el proyecto esta orientado a CPU ARM. Para uso en PyTorch/Transformers (solo desarrollo, no para despliegue en Pi) el autor sugiere `torch.float16` si hay CUDA disponible.
- Cabe en GPU consumer: no se proporcionan datos; el modelo base Qwen3-4B en Q4_K_M ocuparia aproximadamente 2,4 GB, pero no es el objetivo del proyecto.
- Opciones de despliegue: runtime propio `silentvision` (CLI), con `src/ai/inference/streaming.py` y `src/ai/data/segment_loader.py`; carga via Transformers para desarrollo. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras concretas; el autor indica que la velocidad depende del contexto y del streaming de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque edge | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SilentVision-4B (srmortal) | 4B (base Qwen3-4B) | 256 tokens en Pi; nativo no disponible | Streaming por capas, <400 MB RAM en Pi Zero 2 W | Apache 2.0 | Hugging Face, 19.783 descargas |
| Qwen3-4B (Alibaba) | 4B | Contexto nativo de Qwen3 (no disponible aqui) | Requiere runtime estandar (llama.cpp, vLLM) | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen3-4B GGUF Q4_K_M (comunidad) | 4B | Depende del runtime | Requiere cargar ~2,4 GB en RAM/VRAM | Apache 2.0 | Multiples repos comunitarios |

La diferencia clave frente a Qwen3-4B y sus GGUF convencionales es el presupuesto de memoria: SilentVision reduce la RAM activa a menos de 400 MB mediante segmentacion por capas, a cambio de un contexto muy limitado (256 tokens) y de un runtime propietario en lugar de llama.cpp u Ollama. No se dispone de datos de calidad comparativa frente al modelo base.

## Limitaciones y advertencias

- El recuento de parametros del identificador (52M) no coincide con el modelo base declarado (Qwen3-4B, 4B parametros); el propio autor advierte que el recuento no esta verificado.
- Contexto limitado a 256 tokens en la configuracion de Raspberry Pi, lo que restringe conversaciones multi-turno largas y tareas que requieran documentos extensos.
- Solo dos idiomas (ingles y arabe); no hay soporte documentado de castellano ni de otros idiomas.
- No se han publicado benchmarks de calidad (razonamiento, codigo, matematicas), por lo que el rendimiento real frente a Qwen3-4B es desconocido.
- El runtime de streaming es propietario y solo de inferencia; no es compatible con el ecosistema estandar (vLLM, llama.cpp, Ollama, TGI) y requiere usar los scripts del autor.
- La velocidad de generacion en Pi Zero 2 W se describe de forma cualitativa; no hay cifras de tokens por segundo, lo que dificulta estimar la viabilidad en produccion.
- Riesgo de alucinacion inherente a un modelo de 4B cuantizado a Q4_K_M, agravado por el contexto reducido.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones y sesgos de Qwen3-4B, no documentados en esta ficha.
- El uso en PyTorch/Transformers se indica explicitamente como solo para desarrollo, no para despliegue en Raspberry Pi.

## Enlaces

- Hugging Face: https://huggingface.co/srmortal/SilentVision-52M
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio citado en la model card (variante 4B): https://huggingface.co/srmortal/SilentVision-4B
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo ni demos adicionales.
