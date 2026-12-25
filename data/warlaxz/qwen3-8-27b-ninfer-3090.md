# WarlaxZ/Qwen3.8-27B-NInfer-3090

## Resumen

Qwen3.8-27B-NInfer-3090 es una conversión del modelo multimodal Qwen3.8-27B (desarrollado por Qwen/Alibaba, con arquitectura `Qwen3_5ForCausalLM`) al formato propietario `.ninfer`, realizada por el usuario WarlaxZ mediante el fork de motor de inferencia ashalliants/ninfer-3090. El objetivo es ejecutar un modelo de 27.000 millones de parámetros con capacidades de visión sobre una única GPU de consumo RTX 3090 (24 GB), algo que en formatos convencionales como safetensors en FP16 o GGUF Q4 requeriría más memoria o sacrificaría más precisión.

El artefacto pesa 17,68 GiB (18.979.828.480 bytes), frente a los 20,44 GB del artefacto upstream equivalente, y emplea una codificación de pesos propia denominada `grouped_search` con cuantización mixta (4 y 5 bits, embeddings de 4 bits y cabeza de salida de 6 bits). El repositorio acumula 13.613 descargas y 7 likes, con licencia Apache 2.0. Es relevante porque demuestra una vía concreta de despliegue local de modelos multimodales de gran tamaño en hardware de gama alta de consumo, con mejoras medibles de perplejidad y velocidad de decodificación frente a la versión upstream y frente a llama.cpp.

La ficha se basa únicamente en la información disponible en el repositorio de Hugging Face y la model card; cualquier dato ausente se indica como "no disponible".

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForCausalLM` (transformer multimodal; incluye codificador de visión, MTP, DFlash2 y cabeza de propuesta de 131.072 filas) |
| Parametros totales | 27.000 millones (según denominación del modelo base Qwen3.8-27B; desglose exacto no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantización mixta interna: 4 bits (embedding de token, query/key/gate/up, proyecciones de salida en capas tempranas, MLP down en capas tempranas), 5 bits (value/z/gate/down/output, salida de atención desde capa 23, salida GDN desde capa 24, MLP down desde capa 30), 6 bits (cabeza de salida); codificación `grouped_search` con escala FP16 por grupo de 64 pesos |
| Idiomas soportados | No disponible (los benchmarks de perplejidad incluyen inglés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor versión 3, archivo `qwen3_8_27b.ninfer`); no es safetensors ni GGUF |
| Tamano del artefacto | 17,68 GiB (18.979.828.480 bytes) |
| SHA-256 | `38304957e3e8b43122ef109e05bad1e18600f8f300e3347fda3092fc51acc381` |
| Objetos almacenados | 1.190 (1.184 tensores y 6 recursos) |
| Revision | 2026-11-16 |
| Repositorio | 38,0 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer multimodal de 27.000 millones de parámetros con módulo de visión, cabeza MTP (multi-token prediction) y DFlash2 (decodificación especulativa). El artefacto de WarlaxZ no entrena el modelo, sino que lo cuantiza al formato nativo `.ninfer` mediante el convertidor del fork ashalliants/ninfer-3090. Los detalles de datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

La innovación técnica principal del artefacto es el codificador `grouped_search`: para cada grupo de 64 pesos, busca la escala FP16 entre 50 candidatos minimizando el error cuadrático ponderado por la importancia de cada canal (media del cuadrado de la activación de entrada, es decir, una imatrix). Las escalas pueden ser negativas, aprovechando todo el rango de códigos (−8 para Q4, −16 para Q5). Además, la distribución de bits se asigna según el error ponderado: la revisión de 2026-11-16 (PR #445) colocó los bytes de 5 bits en las capas donde el error de redondeo ponderado es mayor (capas 0–35 para las proyecciones afectadas, 36–63 en Q4), reduciendo la divergencia KL aproximadamente un 9% respecto a la primera revisión sin cambiar el tamaño en bytes. La matriz de importancia (`qwen3_8_27b.imatrix.safetensors`) y el informe de conversión (`.conversion.json`) se incluyen en el repositorio para reproducir el artefacto.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Comprensión de imágenes y texto combinados (módulo de visión incluido en el artefacto, codificado con la codificación upstream).
- Decodificación especulativa mediante MTP y DFlash2, con cabeza de propuesta de 131.072 filas.
- Codificación y razonamiento genérico propio del modelo base Qwen3.8-27B (capacidades específicas como tool calling, agentes o matemáticas no están documentadas en la información disponible).
- Capacidades multilingües: los corpus de evaluación incluyen inglés y chino, pero la lista oficial de idiomas no está disponible.
- Despliegue orientado a inferencia local en RTX 3090 (24 GB) y, según la model card, también en Tesla V100 de 32 GB mediante las versiones del fork con DFlash2 y MTP3.

## Casos de uso

- Despliegue local multimodal en estación de trabajo: ejecutar un modelo de 27.000 millones de parámetros con visión en una RTX 3090 de 24 GB usando el artefacto `.ninfer` y el fork ashalliants/ninfer-3090, sin necesidad de GPU de datacenter.
- Asistencia de código en local: el corpus de evaluación de perplejidad incluye streams de código (GitHub y código propio), indicando que el modelo está destinado a flujos de programación; puede integrarse en editores mediante un servidor local si el fork expone una API compatible (no documentado en la información disponible).
- Análisis de documentos con imágenes: al soportar `image-text-to-text`, permite describir capturas, diagramas o páginas escaneadas en un entorno local, sin enviar datos a la nube.
- Evaluación comparativa de cuantizaciones: los investigadores pueden reproducir las métricas de perplejidad y KL divergencia (con `qwen3_8_27b.imatrix.safetensors` y `ninfer-perplexity --quick --kv-dtype int8`) para estudiar el impacto de la cuantización mixta 4/5/6 bits frente a Q8_0 GGUF.
- Prototipado de decodificación especulativa: el artefacto incluye MTP, DFlash2 y la cabeza de propuesta de 131.072 filas, lo que permite experimentar con estrategias de decodificación especulativa en un único GPU de consumo.
- Investigación sobre optimización de memoria en inferencia: comparar el tamaño (17,68 GiB) y las métricas de calidad frente al artefacto upstream (20,44 GB) para estudiar layouts de bits por capa (atención, GDN, MLP down).
- Conversación multi-turno local: aplicaciones de chat con contexto de imagen y texto en un entorno aislado, con licencia Apache 2.0 que permite uso comercial.

## Benchmarks y rendimiento

La model card proporciona métricas de perplejidad y KL divergencia, no benchmarks estándar como MMLU o HumanEval.

Perplejidad (`ninfer-perplexity --quick --kv-dtype int8`):

| Corpus | Upstream | Primera revisión | Esta revisión | Cambio vs upstream |
|---|---:|---:|---:|---:|
| `perplexity-1m` (heredado) | 4,3428 | 4,3025 | 4,3014 | −0,95% |
| `perplexity-heldout-2026-09` (Wikipedia en/zh, arXiv, GitHub, código propio, chat) | 4,3396 | 4,3169 | 4,3224 | −0,40% |

Divergencia KL frente a GGUF Q8_0 de Unsloth en el corpus held-out (8 × 4096 tokens por stream, llama.cpp b11316):

| Pesos | KLD media |
|---|---:|
| Codificación y layout upstream | 0,0376 |
| Layout de la primera revisión con embedding de 6 bits | 0,0304 |

La tabla de KLD queda incompleta en la información disponible: la última fila citada se corta en "First revision (4-bit embedd". El resto de filas no está disponible.

Rendimiento de velocidad: la model card menciona mejoras de hasta 2,1 veces la velocidad de decodificación frente a llama.cpp en la RTX 3090 y ganancias de prefill y de turnos de agente con NInfer-3090 v0.15.1, pero no se detallan cifras concretas de tokens por segundo en el texto proporcionado.

## Requisitos de hardware

- VRAM: el artefacto ocupa 17,68 GiB; cabe en una RTX 3090 de 24 GB dejando aproximadamente 6 GB para KV cache y activaciones. La KV cache puede usar `int8` (`--kv-dtype int8`), según los comandos de la model card.
- GPU recomendadas: RTX 3090 (24 GB) es el objetivo principal; la model card también muestra resultados en Tesla V100 de 32 GB con DFlash2 y MTP3.
- Consumo: no cabe en GPUs de consumo con menos de 20 GB (por ejemplo, RTX 3080 de 10 GB o 4070 de 12 GB) con este formato.
- Despliegue: exclusivamente mediante el fork ashalliants/ninfer-3090 (script `download-model qwen38-27b`); no funciona con llama.cpp, vLLM, Ollama ni TGI. Upstream NInfer y builds antiguas del fork rechazan el artefacto al arrancar porque carecen de la ruta MLP down a 4 bits.
- Requisitos de software: CUDA 12.8 en Windows según las mediciones.
- Latencia y throughput: no se ofrecen cifras exactas; se indica hasta 2,1 veces más rápido que llama.cpp en decodificación y mejoras de prefill y turnos de agente con la versión v0.15.1 del fork.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Qwen3.8-27B-NInfer-3090 (este) | 27 B | No disponible | Perplejidad held-out 4,3224; KLD 0,0304 (primera revisión) | Apache 2.0 | `.ninfer`, fork ninfer-3090 |
| neroued/Qwen3.8-27B-NInfer (upstream) | 27 B | No disponible | Perplejidad held-out 4,3396; KLD 0,0376 | Apache 2.0 | `.ninfer`, NInfer upstream |
| Qwen/Qwen3.8-27B (base) | 27 B | No disponible | Referencia de precisión completa | Apache 2.0 | Safetensors, Transformers |
| GGUF Q8_0 de Unsloth (referencia de KLD) | 27 B | No disponible | Usado como referencia de precisión | No disponible | GGUF, llama.cpp |

No se han encontrado en la información proporcionada comparaciones con modelos de otros fabricantes de tamaño similar.

## Limitaciones y advertencias

- El artefacto solo funciona con el fork ashalliants/ninfer-3090; no es un checkpoint de Transformers, no está en safetensors ni en GGUF, y el NInfer upstream lo rechaza.
- Los requisitos de software (CUDA 12.8, Windows en las mediciones) limitan la portabilidad; no hay datos de rendimiento en Linux.
- La cuantización mixta 4/5/6 bits introduce pérdida de precisión: la perplejidad en el corpus held-out es 4,3224 frente a 4,3396 del upstream, y la KLD frente a Q8_0 es 0,0304 (primera revisión), lo que implica divergencia respecto al modelo en precisión completa.
- La revisión de 2026-11-16 empeora ligeramente el corpus held-out en chino Wikipedia (de 9,14 a 9,27) respecto a la primera revisión, aunque mejora arXiv, código y chat.
- La lista de idiomas oficiales no está disponible; solo se confirma evaluación en inglés y chino.
- El modelo base puede alucinar y presentar sesgos, como cualquier LLM; no hay documentación específica de mitigaciones en la información disponible.
- Riesgo de consumo de VRAM: 17,68 GiB de pesos más KV cache y activaciones; en RTX 3090 de 24 GB el margen es limitado con contextos largos.
- El repositorio ocupa 38,0 GB, aunque el archivo de pesos son 17,68 GiB, por lo que el espacio en disco debe planificarse en consecuencia.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen3.8-27B no se detallan en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WarlaxZ/Qwen3.8-27B-NInfer-3090
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Artefacto upstream: https://huggingface.co/neroued/Qwen3.8-27B-NInfer
- Motor y convertidor (fork): https://github.com/ashalliants/ninfer-3090
- Pull request de la revisión: https://github.com/ashalliants/ninfer-3090/pull/445
