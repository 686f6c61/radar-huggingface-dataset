# skkut/qwen3-embedding-8b-q4f16_1-MLC

## Resumen

`skkut/qwen3-embedding-8b-q4f16_1-MLC` es una conversión del modelo de embeddings `Qwen/Qwen3-Embedding-8B` (Apache-2.0) compilada con MLC-LLM y emsdk 3.1.56 para ejecutarse en el navegador mediante WebGPU a través de `@mlc-ai/web-llm`. El objetivo es permitir la generación de embeddings de 4096 dimensiones íntegramente en el cliente, sin servidor de inferencia, usando un modelo de 8B parámetros cuantizado en q4f16_1.

La ficha técnica del autor indica una ventana de contexto de 2048 tokens, chunk de prefill de 2048 y batch máximo de 2, con un requisito estimado de VRAM de unos 6,9 GB (6620 MB de compilación más KV). El pooling es por último token y la normalización L2 se realiza dentro del propio modelo compilado.

Es relevante porque cubre un hueco poco habitual: embeddings de calidad de un modelo de 8B en el navegador con WebGPU, sin dependencias de backend. La cuantización q4f16_1 se eligió porque la ruta fp8 de 8 bits no puede compilarse para WebGPU (el codegen wasm de TVM solo emite f16/f32).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-Embedding-8B); no se detalla la configuración interna en la información disponible |
| Parametros totales | 8B (según el nombre del modelo base; no se desglosa en la ficha) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 2048 tokens (prefill chunk 2048, max batch 2) |
| Tipos de cuantizacion | q4f16_1 (fp8 no compila para WebGPU) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLC: `params_shard_0–109.bin` (~4.0 GB), `tensor-cache.json`, `ndarray-cache.json`, más biblioteca `.wasm` por versión de runtime |

## Arquitectura y entrenamiento

El modelo es una conversión de `Qwen/Qwen3-Embedding-8B` a formato MLC para WebGPU. La información disponible no describe la arquitectura interna del transformer base ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO), por lo que esos datos deben consultarse en la model card del modelo original de Qwen.

Detalles técnicos destacables de la conversión: el checkpoint de 8B declara `tie_word_embeddings=false` pero no incluye `lm_head.weight`, por lo que la build ata la cabeza a la tabla de embeddings (irrelevante para uso como embedding). La tabla de embeddings en fp16 ocupa 1157 MiB, por encima del `maxBufferSize` de 1 GiB que el runtime solicita por defecto; es necesario elevar los límites de `GPUAdapter.requestDevice` a los máximos del adaptador antes de crear el engine. El pooling por último token y la normalización L2 están integrados en el modelo compilado, con dimensión de embedding de 4096.

## Capacidades

- Generación de embeddings de texto de 4096 dimensiones con pooling por último token y normalización L2 integrada.
- Extracción de características (`feature-extraction`) para búsqueda semántica, recuperación y clustering.
- Ejecución en navegador vía WebGPU con `@mlc-ai/web-llm` (versiones 0.2.89 y 0.2.84, cada una con su `.wasm` correspondiente).
- Soporte de instrucción en el lado de la consulta mediante el prefijo de Qwen3 (`Instruct: ... Query: ...`); los documentos se embeben sin prefijo.
- Procesamiento por lotes limitado a batch máximo 2 y contexto de 2048 tokens.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Búsqueda semántica en el navegador: el modelo permite calcular embeddings de consultas y documentos en el cliente con WebGPU, sin enviar texto a un servidor, usando el prefijo de instrucción en las consultas y embeddings sin prefijo en los documentos.
- Aplicaciones de privacidad por diseño: al ejecutarse íntegramente en el dispositivo, es adecuado para indexar y buscar documentos sensibles que no deben salir del navegador del usuario.
- Recuperación aumentada en aplicaciones web offline: con 2048 tokens de contexto por fragmento, se pueden indexar pasajes cortos y recuperar los más relevantes localmente antes de llamar a un LLM remoto.
- Clasificación y clustering de textos cortos: los embeddings normalizados de 4096 dimensiones permiten agrupar tickets, reseñas o correos en el cliente sin infraestructura de inferencia.
- Deduplicación y detección de near-duplicates: comparar embeddings L2-normalizados con similitud coseno para identificar contenido repetido en colecciones pequeñas o medianas.
- Prototipado y demos sin backend: la build incluye un `smoke-test/smoke8b.js` en el repositorio de build, útil para validar la integración WebGPU antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~6,9 GB (estimación de compilación de 6620 MB más KV), según la ficha del autor.
- GPU: funciona en NVIDIA con WebGPU (Dawn) según la información disponible; no se detallan otros fabricantes.
- Cabe en GPU consumer de gama alta con al menos ~7 GB de VRAM disponible para WebGPU; no se especifican modelos concretos.
- Limitación de buffer: la tabla de embeddings fp16 ocupa 1157 MiB y supera el `maxBufferSize` de 1 GiB por defecto; hay que elevar los límites de `GPUAdapter.requestDevice` a los máximos del adaptador antes de crear el engine.
- Despliegue: `@mlc-ai/web-llm` 0.2.89 (wasm `...-v0_2_87.wasm`, requiere `runtime.TensorAllocWithScope`) o 0.2.84 (wasm `...-webgpu.wasm`). El runtime 0.2.89 no puede cargar el wasm antiguo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ejecución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| skkut/qwen3-embedding-8b-q4f16_1-MLC | 8B | 2048 | Navegador (WebGPU, web-llm) | Apache-2.0 | Hugging Face (0 descargas, 0 likes en la información disponible) |
| Qwen/Qwen3-Embedding-8B | 8B | no disponible en esta ficha | Servidor (formato original) | Apache-2.0 | Hugging Face |
| Otras builds MLC de Qwen3-Embedding | no disponible | no disponible | WebGPU | Apache-2.0 | no disponible |

La comparativa se limita al modelo base y a la build MLC; no se dispone de datos de rendimiento para comparar calidad de embeddings entre alternativas.

## Limitaciones y advertencias

- Contexto limitado a 2048 tokens, muy por debajo de la ventana habitual del modelo base; los documentos largos deben trocearse.
- Batch máximo de 2, lo que limita el throughput en indexación masiva desde el navegador.
- Requiere elevar los límites de `GPUAdapter.requestDevice` por encima de 1 GiB para cargar la tabla de embeddings fp16; sin ese ajuste la carga falla.
- Compatibilidad de runtime frágil: cada versión de web-llm necesita su `.wasm` concreto; la 0.2.89 no carga el wasm de la 0.2.84.
- La cuantización q4f16_1 introduce pérdida de precisión frente al modelo original en fp16/bf16; no se han publicado evaluaciones de impacto en la calidad de recuperación.
- Solo se documenta funcionamiento en NVIDIA con Dawn; el soporte en otros adaptadores WebGPU no está verificado en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, y la build es de un autor individual, no del equipo de Qwen; conviene validar la integridad de los pesos antes de uso en producción.
- Licencia Apache-2.0 en pesos y tooling, sin restricciones comerciales conocidas; no obstante, el uso en producción debe verificar el cumplimiento de la licencia del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/skkut/qwen3-embedding-8b-q4f16_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Repositorio de build y parches: https://github.com/skkut/qwen3-embedding-webllm
- Runtime web-llm: https://github.com/mlc-ai/web-llm
