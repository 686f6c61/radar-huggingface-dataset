# risheendra/Qwen3.5-9B-sm89-engine

## Resumen

`risheendra/Qwen3.5-9B-sm89-engine` es un paquete de inferencia para Qwen3.5-9B que combina un motor CUDA escrito desde cero con los pesos del modelo ya convertidos a un formato propio. El autor es el usuario de Hugging Face `risheendra` (repositorio de código en GitHub bajo `rishindra2005/optimise`), y el modelo base es `Qwen/Qwen3.5-9B`, una arquitectura híbrida de Gated DeltaNet más atención con compuertas. El objetivo no es publicar un modelo nuevo, sino ofrecer una alternativa de ejecución de alto rendimiento para GPU con compute capability 8.9 (RTX 40xx y L4) con 8 GB o más de VRAM.

La pieza diferencial es que el motor consume los pesos Q4_K_M GGUF exactos mediante un reempaquetado bit a bit, sin recuantizar, y añade decodificación especulativa usando la cabeza MTP del propio modelo. Según la model card, esto permite alcanzar 91 tok/s con un único usuario y 1.100 tok/s con 32 secuencias concurrentes en una RTX 4070 Laptop de 8 GB, manteniendo la salida idéntica token a token respecto a la decodificación voraz simple.

Es relevante ahora porque demuestra que un modelo de 9B en cuantización de 4 bits puede servirse con latencias de decenas de milisegundos por token en hardware de consumo, con un servidor compatible con la API de OpenAI y batching continuo, sin depender de vLLM ni de llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + atención con compuertas (modelo base Qwen3.5-9B); el paquete aporta un motor CUDA propio |
| Parámetros totales | 9B (según el nombre del modelo base; no se detalla el desglose) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Configurable por petición (`Q35_CTX`, por defecto 4096); el pool KV se dimensiona según la VRAM libre, con ejemplos de hasta 88k tokens KV compartidos |
| Tipos de cuantización | Pesos Q4_K / Q5_K / Q6_K (reempaquetado exacto del Q4_K_M GGUF); cabeza draft MTP en 4 bits grupo 32; KV cache en int8 (escalas cada 32 dimensiones), fp8 o bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propietario del motor (`weights.bin` + `index.txt`, `embed_bf16.bin`, `mtp.bin` + `mtp_index.txt`); no es safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura híbrida que combina capas Gated DeltaNet (una variante de atención lineal con estado recurrente) con capas de atención con compuertas. El paquete de `risheendra` no entrena nada: reempaqueta los bloques Q4_K, Q5_K y Q6_K del GGUF Q4_K_M en una disposición de tiles propia para GEMMs W4 con tensor cores y split-K autotuneado, y reempaqueta los tensores `mtp.*` del modelo bf16 original a 4 bits con grupos de 32 para usarlos como cabeza draft.

Las innovaciones técnicas del motor son varias: un grafo CUDA por paso de decodificación con la actualización de estado DeltaNet en registros; flash-attention en tensor cores para el prefill (que pasa de 731 a 1.278 tok/s con prompts de 32k) y split-KV para decodificación en contexto largo (de 26 a 36 tok/s con 24k); caché KV paginada en int8 con una escala por cada 32 dimensiones; y decodificación especulativa con la cabeza MTP, eligiendo el número de borradores por ronda y confirmando las filas aceptadas de forma perezosa dentro del siguiente pase. La model card no documenta el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto autoregresiva con decodificación voraz y especulativa (la salida especulativa es idéntica token a token a la voraz simple).
- Razonamiento y matemáticas: la model card reporta 83,6 % en GSM8K con este motor.
- Conocimiento general: 70,8 % en MMLU (subconjunto de 600 preguntas).
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`) con batching continuo.
- C API y wrapper de Python (`tools/v2/engine.py`) para integración directa: `prefill`, `spec_step`.
- Contexto configurable con pool KV compartido entre slots (hasta 88k tokens KV en el ejemplo de batch 1 con MTP desactivado).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Servicio de chat local en estación de trabajo: el servidor compatible con OpenAI permite levantar un endpoint en `127.0.0.1:8010` con 16 slots por defecto y 4096 tokens de contexto por petición, adecuado para asistentes personales o equipos pequeños sobre una RTX 4070.
- Inferencia de bajo coste en GPU de consumo: con 91 tok/s para un usuario y 1.100 tok/s a 32 secuencias en 8 GB de VRAM, el motor sirve cargas interactivas sin necesidad de GPUs de datacenter.
- Evaluación de modelos cuantizados: el paquete incluye referencia PyTorch, conversores y evaluaciones de KL y tareas, útiles para verificar que una cuantización Q4_K_M mantiene calidad (KL 0,042 y 93,6 % de acuerdo top-1 frente al bf16 original).
- Procesado por lotes de documentos con prompts largos: el prefill con flash-attention alcanza 1.278 tok/s con prompts de 32k, lo que permite resumir o clasificar documentos extensos con latencia de prefill contenida.
- Despliegue en entornos Linux con GPU L4 o RTX 40xx: el binario precompilado para sm_89 con CUDA 13 permite integrar el motor como librería compartida (`libq35v2.so`) en pipelines existentes.
- Investigación en decodificación especulativa: el código fuente y la documentación de arquitectura permiten reproducir y modificar la estrategia de borradores MTP, el reparto de KV y los grafos CUDA.

## Benchmarks y rendimiento

Rendimiento de decodificación en RTX 4070 Laptop de 8 GB (tok/s):

| Batch | 1 | 2 | 4 | 8 | 16 | 32 |
|---|---|---|---|---|---|---|
| Decodificación simple | 41 | 80 | 155 | 293 | 529 | 844 |
| Decodificación especulativa MTP | 91 | 179 | 276 | 458 | 907 | 1100 |
| Tokens KV (pool compartido), MTP on / off | 60k / 88k | – | 54k / 83k | 47k / 77k | 34k / 64k | 10k / 38k |

Fidelidad numérica frente a la referencia GGUF fp32:

| Configuración | KL media | Acuerdo top-1 | PPL (WikiText-2, 2k tokens) |
|---|---|---|---|
| Motor (KV int8) vs referencia GGUF fp32 | 0,00007 | 99,90 % | 6,174 |
| Motor (KV bf16) vs referencia GGUF fp32 | 0,00006 | 99,95 % | 6,175 |
| GGUF Q4_K_M vs modelo bf16 original | 0,042 | 93,6 % | 6,174 vs 6,086 |

Tareas:

| Motor | GSM8K | MMLU (600) |
|---|---|---|
| Este motor | 83,6 % (83 % en las mismas 100 que Ollama) | 70,8 % |
| Ollama `qwen3.5:9b`, mismo GGUF | 77 % (100 preguntas) | 70,8 % |

## Requisitos de hardware

- GPU con compute capability 8.9 (RTX 40xx, L4) y al menos 8 GB de VRAM; el binario precompilado es para sm_89 con CUDA 13 sobre Linux x86-64.
- Los pesos ocupan 4,8 GiB en la disposición de tiles del motor, más 218 MB de la cabeza draft MTP en 4 bits; los embeddings bf16 permanecen en memoria host con copia cero.
- Sistema operativo Linux y Python 3.12 con `numpy` y `transformers`; `fastapi` y `uvicorn` para el servidor.
- Opciones de despliegue: servidor propio compatible con OpenAI (`server/v2_server.py`), wrapper de Python (`tools/v2/engine.py`) o C API sobre `libq35v2.so`. No se ofrece integración con vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia medidos: 91 tok/s con batch 1 y 1.100 tok/s con batch 32 en una RTX 4070 Laptop de 8 GB; prefill de 32k a 1.278 tok/s; decodificación a 24k de contexto a 36 tok/s con split-KV.
- La recompilación opcional requiere `nvcc` con `-arch=sm_89`.

## Comparativa con modelos similares

| Modelo / motor | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-sm89-engine (este) | 9B | Configurable (4k por defecto; pool KV hasta 88k tokens) | 91 tok/s batch 1, 1.100 tok/s batch 32 en RTX 4070 Laptop; GSM8K 83,6 %; MMLU 70,8 % | Apache-2.0 | Hugging Face (repo de 7,4 GB) + GitHub |
| Ollama `qwen3.5:9b` (mismo GGUF Q4_K_M) | 9B | Según configuración de Ollama | GSM8K 77 % (100 preguntas); MMLU 70,8 % | Apache-2.0 (modelo base) | Ollama |
| Qwen/Qwen3.5-9B (bf16 original) | 9B | No disponible en la información | PPL WikiText-2 6,086 (vs 6,174 del Q4_K_M) | Apache-2.0 | Hugging Face |

La comparativa se limita al mismo modelo base en distintas formas de ejecución; no se han proporcionado datos de modelos alternativos de otros fabricantes.

## Limitaciones y advertencias

- El motor solo funciona en GPU sm_89 (RTX 40xx, L4) con Linux x86-64; no hay soporte para otras arquitecturas ni para Windows.
- Los scripts `tools/v2/*.py` y `server/v2_server.py` contienen rutas absolutas de la máquina de desarrollo (`HF_SNAPSHOT` y `GGUF_PATH`) que deben ajustarse; el tokenizador se descarga aparte de `Qwen/Qwen3.5-9B` y el GGUF solo es necesario para reconversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no es el desarrollador original del modelo base; conviene auditar el código antes de usarlo en producción.
- La cuantización Q4_K_M introduce una divergencia medible frente al bf16 original (KL 0,042, acuerdo top-1 del 93,6 %, PPL 6,174 frente a 6,086).
- La caché KV en int8 añade una divergencia mínima (KL 6e-5) pero no nula; para máxima fidelidad puede usarse bf16.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingüe; la model card no incluye información sobre datos de entrenamiento ni evaluaciones de seguridad.
- El contexto por petición es de 4096 tokens por defecto y el pool KV compartido se reduce al aumentar el batch (10k tokens KV con 32 secuencias y MTP activado), lo que limita conversaciones largas en alta concurrencia.
- La licencia Apache-2.0 del paquete y del modelo base permite uso comercial, pero debe verificarse que los términos del modelo base se mantienen al redistribuir el reempaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/risheendra/Qwen3.5-9B-sm89-engine
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Código e historial: https://github.com/rishindra2005/optimise
- Documentación de arquitectura: `docs/ARCHITECTURE.md` dentro del repositorio de Hugging Face
