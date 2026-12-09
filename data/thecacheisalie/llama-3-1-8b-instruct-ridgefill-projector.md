# TheCacheIsALie/Llama-3.1-8B-Instruct-RidgeFill-Projector

## Resumen

RidgeFill-Projector para Llama-3.1-8B-Instruct es un conjunto de mapas de proyección (no un modelo completo) desarrollado por el usuario TheCacheIsALie que implementa la técnica RidgeFill descrita en un estudio de referencia. Estos mapas permiten sustituir una fracción de las capas KV de Llama-3.1-8B-Instruct por una proyección lineal ajustada en forma cerrada, acelerando el prefill (procesamiento del prompt) en llama.cpp sin modificar los pesos del modelo base. El objetivo es reducir el coste computacional de prompts largos manteniendo la calidad de recuperación de información.

El artefacto contiene mapas ajustados sobre estados ocultos de Llama-3.1-8B-Instruct en cuatro profundidades de split (8, 12, 16 y 20 de 32 capas), más una conversión GGUF del split 12 para el fork de llama.cpp. El modelo base subyacente es Llama-3.1-8B-Instruct de Meta, con 8.030 millones de parámetros y 131.072 tokens de contexto, aunque los ficheros publicados aquí suman solo 335,6 millones de parámetros (los mapas, no el modelo).

Es relevante porque aborda un cuello de botella práctico: el tiempo hasta el primer token en contextos largos. Según las mediciones del autor en una RTX 4090, el prefill se acelera entre 1,26× y 1,74× en ventanas de 8K a 32K, a costa de un aumento medible en la perplejidad del tramo rellenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapas de proyección lineal (RidgeFill) sobre Llama-3.1-8B-Instruct (transformer decoder) |
| Parametros totales | 335.626.240 (mapas publicados); modelo base: 8.030 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens en el modelo base; mediciones realizadas hasta 32K |
| Tipos de cuantizacion | bf16 (safetensors y GGUF), Q8_0 (GGUF); el modelo base admite F16, Q4_K_M, etc. |
| Idiomas soportados | no disponible (heredados del modelo base Llama-3.1, oficialmente 8 idiomas) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

RidgeFill no es un modelo generativo sino un artefacto de inferencia: un conjunto de matrices que aproximan el efecto de un bloque de capas KV intermedias mediante una proyección lineal. Los mapas se ajustaron en forma cerrada (regresión ridge con λ = 0,03) sobre 834.541 filas procedentes de 71 documentos de calibración, usando los estados ocultos reales de Llama-3.1-8B-Instruct (revision 4699cc75 de unsloth). El split indica en qué capa se inserta la proyección: 8, 12, 16 o 20 de 32.

El hallazgo técnico central es que Llama-3.1-8B carece de normalización de claves, por lo que el error de relleno se concentra en las keys. En split 12 (3/8 de profundidad) el relleno ajustado añade más pérdida que el relleno identidad (+1,006 frente a +0,505 nats en tokens nuevos), mientras que en splits 16 y 20 la pérdida es mucho menor (+0,085 y +0,030 frente a +0,563 y +0,406). Para tareas de pérdida se recomienda split 16 o superior; para recuperación en split 12 es necesario activar la selección de filas exactas por atención. No hay RLHF ni DPO: los mapas son puramente analíticos.

## Capacidades

- Aceleración del prefill en llama.cpp: reduce el tiempo de procesamiento del prompt entre 1,26× y 1,74× según longitud y cuantización.
- Reducción del tiempo hasta el primer token: de 0,77 a 0,60 s en 8K, de 1,73 a 1,14 s en 16K y de 4,30 a 2,47 s en 32K (Q4_K_M, RTX 4090).
- Mejora de RULER en la región rellenada: +39,7 puntos frente al relleno identidad en split 12 (216 muestras, 8K a 64K).
- No altera la velocidad de generación (tg128 idéntica con y sin RidgeFill).
- Compatible con cuantizaciones F16 y Q4_K_M del modelo base.
- No añade capacidades nuevas de razonamiento, código, visión ni tool calling: estas dependen íntegramente de Llama-3.1-8B-Instruct.
- Solo aplica el modo de relleno simple con cola exacta; los modos de selección del port Qwen3.8-27B no son válidos aquí.

## Casos de uso

- Procesamiento de documentos largos en producción: para pipelines de resumen o extracción sobre prompts de 16K a 32K, RidgeFill recorta el tiempo de prefill casi a la mitad, lo que reduce coste por petición en servidores con llama.cpp.
- Chat con contexto extenso: en asistentes que arrastran historial de conversación largo, el tiempo hasta el primer token baja de 4,30 a 2,47 s en 32K, mejorando la percepción de latencia sin tocar los pesos.
- RAG con muchos fragmentos recuperados: cuando se inyectan decenas de pasajes en el prompt, el prefill domina la latencia; el modo con cola exacta de 4K a 8K preserva la recuperación en la región no rellenada.
- Evaluación de retrieval a gran escala: útil para experiments de RULER o needle-in-a-haystack donde se necesita iterar rápido sobre ventanas de 8K a 32K con menor coste de prefill.
- Servidores con GPU de 24 GB: al no aumentar el uso de VRAM del modelo base (los mapas Q8_0 ocupan ~357 MB), permite servir Llama-3.1-8B en una RTX 4090 con mayor throughput en prompts largos.
- Investigación sobre compresión de caché KV: sirve como referencia reproducible para estudiar el compromiso entre velocidad de prefill y calidad, con splits alternativos (8, 16, 20) para experimentar.
- Despliegue en el fork de llama.cpp: integrable mediante `--ridgefill` y `--ridgefill-tail` en llama-server, sin cambios en la aplicación cliente.

## Benchmarks y rendimiento

Resultados del estudio de referencia (cola exacta de 4.096 tokens):

| Medida | Valor |
|---|---|
| RULER región rellenada, RidgeFill − relleno identidad, split 12 (216 muestras, 8K–64K) | +39,7 [+32,6, +46,5] puntos |
| RULER, RidgeFill + filas seleccionadas por atención − exacto, split 12 | +0,2 puntos, cota inferior −1,38 |
| Pérdida en tokens nuevos vs exacto, split 16 | +0,085 nats (relleno identidad +0,563) |
| Checkpoint SwiftKV publicado − RidgeFill, pérdida tokens nuevos, split 16 | +0,010 [−0,004, +0,025] nats |

Mediciones en llama.cpp (RTX 4090 24 GB, CUDA 12.4, flash attention, `-b 2048 -ub 512`, wikitext-2):

| Modelo | 8K | 16K | 32K |
|---|---|---|---|
| F16 (speedup prefill) | 1,26× | 1,51× | 1,74× |
| Q4_K_M (speedup prefill) | 1,26× | 1,52× | 1,73× |

Perplejidad (`llama-perplexity`, stock → RidgeFill):

| Modelo | -c 8192 | -c 16384 | -c 32768 |
|---|---|---|---|
| F16 | 6,1775 → 7,5485 | 5,8588 → 7,0083 | 6,7350 → 7,8851 |
| Q4_K_M | 6,3350 → 7,6229 | 6,0108 → 7,0517 | 6,9105 → 7,9416 |

Needle in a haystack (T = 4096): F16 stock 20/20 en 8K, 16K y 32K; F16 RidgeFill 19/20, 15/20 y 15/20 (35/44 agujas dentro de la región rellenada). Q4_K_M stock 20/20 en todas las longitudes.

## Requisitos de hardware

- VRAM adicional: los mapas Q8_0 ocupan ~357 MB; los bf16, entre 403 MB (split 20) y 805 MB (split 8). Se suman a la VRAM del modelo base Llama-3.1-8B.
- GPU recomendada: RTX 4090 24 GB es la plataforma validada por el autor. Para Llama-3.1-8B en F16 se necesitan ~16 GB; en Q4_K_M cabe en GPUs de 8-12 GB.
- Cabe en GPU de consumo: sí, con Llama-3.1-8B en Q4_K_M o Q8_0 más los mapas (RTX 3090, 4080, 4090; en 8 GB conviene Q4_K_M).
- Despliegue: exclusivamente el fork `Approximate-Science/llama.cpp-ridgefill` (commit fa8061c4b en las mediciones), con `llama-server --ridgefill <mapa> --ridgefill-tail <tokens>`. No funciona en vLLM, TGI ni Ollama estándar.
- Latencia: TTFT de 0,77 → 0,60 s (8K), 1,73 → 1,14 s (16K) y 4,30 → 2,47 s (32K) con Q4_K_M. La generación (tg128) no cambia.
- Throughput de prefill: speedup de 1,26× a 1,74× según longitud; el beneficio crece con el tamaño del prompt.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| RidgeFill-Projector (este) | Mapas de proyección KV | 335,6 M (mapas) | 131.072 (base) | Acelerar prefill en llama.cpp | llama3.1 |
| Llama-3.1-8B-Instruct (base) | Transformer decoder | 8.030 M | 131.072 | Modelo generativo general | llama3.1 |
| SwiftKV (checkpoint publicado) | Compresión de capas KV | no disponible | no disponible | Reducir coste de prefill | no disponible |
| Relleno identidad (baseline) | Sin proyección | n/a | n/a | Referencia de comparación | n/a |

Frente al relleno identidad, RidgeFill gana +39,7 puntos de RULER en la región rellenada (split 12) y reduce la pérdida en tokens nuevos de +0,563 a +0,085 nats (split 16). Frente al checkpoint SwiftKV, la diferencia de pérdida es de solo +0,010 nats a favor de SwiftKV, dentro del intervalo de confianza.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere Llama-3.1-8B-Instruct y el fork específico de llama.cpp; no funciona con llama.cpp upstream, vLLM, TGI ni Ollama.
- El relleno introduce degradación medible: la perplejidad sube de forma consistente (por ejemplo, 6,3350 → 7,6229 en Q4_K_M a -c 8192) y la recuperación needle-in-a-haystack cae de 20/20 a 15/20 en 16K y 32K con F16.
- En split 12 el relleno ajustado empeora la pérdida frente al identidad (+1,006 vs +0,505 nats); solo es viable con selección de filas exactas por atención, modo no incluido en este artefacto.
- Recomendado split 16 o superior para tareas sensibles a la pérdida; los GGUF publicados son split 12.
- La aceleración se mide solo en RTX 4090; no hay datos para otras GPU ni para CPU.
- Licencia Llama 3.1 Community: restricciones de uso comercial (límite de 700 millones de usuarios mensuales), obligación de atribución "Built with Llama" y política de uso aceptable.
- Sesgos y alucinaciones heredados íntegramente de Llama-3.1-8B-Instruct; el artefacto no los mitiga.
- Idiomas no declarados en la ficha; dependen del modelo base (oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés).
- Proyecto de investigación con 68 descargas y 0 likes: sin garantías de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/TheCacheIsALie/Llama-3.1-8B-Instruct-RidgeFill-Projector
- Repositorio de datos y código: https://github.com/Approximate-Science/ridgefill-data
- Fork de llama.cpp: https://github.com/Approximate-Science/llama.cpp-ridgefill
- Instrucciones del fork: https://github.com/Approximate-Science/llama.cpp-ridgefill/blob/main/RIDGEFILL.md
- Perfil del autor: https://huggingface.co/TheCacheIsALie
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
