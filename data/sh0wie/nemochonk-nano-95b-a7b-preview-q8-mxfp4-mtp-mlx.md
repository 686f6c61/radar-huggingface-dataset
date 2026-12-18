# sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q8-MXFP4-MTP-MLX

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Q8-MXFP4-MTP-MLX es una build pre-cuantizada en formato MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, un transformer de mezcla de expertos (MoE) de 95,2B parametros totales y 6,7B activos, con 512 expertos enrutados y 10 activos por token. La build la publica el usuario sh0wie y esta pensada para Apple Silicon (mlx-lm / oMLX).

La particularidad de esta cuantizacion es que mantiene intactos al 100% los expertos MoE nativos en MXFP4 (las 28 capas MoE del tronco mas la capa MTP nativa) y los routers MoE en precision completa, y solo cuantiza a 8 bits afines (group_size=64) el tronco denso. El resultado es una reduccion de ~42,5% en bytes activos leidos por token de decodificacion respecto al BF16 original, con un pico medido de 68,27 tok/s frente a 49,27 tok/s en BF16 sobre un M4 Max de 128 GB.

Es relevante porque demuestra que en arquitecturas MoE con expertos ya comprimidos a 4 bits, cuantizar solo el tronco denso maximiza la ganancia de velocidad sin doble cuantizacion de los expertos, y porque incluye pesos MTP nativos (depth-3) para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (512 expertos enrutados, 10 activos por token); tronco con 31 capas recurrentes GDP, 9 capas de atencion DSA, expertos compartidos y 4 capas FFN densas |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Tronco denso: 8-bit affine (group_size=64); expertos MoE enrutados: MXFP4 nativo (group_size=32, 4 bits); routers y norms sin cuantizar |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (MLX), 12 shards, 51,29 GiB en disco |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 95,2B parametros totales y 6,7B activos. El tronco combina 31 capas recurrentes GDP, 9 capas de atencion DSA, expertos compartidos y 4 capas FFN densas, con 512 expertos enrutados de los que se activan 10 por token. Los expertos enrutados representan el 90% del tamano del fichero (47,92 GB) y ya vienen en MXFP4 nativo de origen, mientras que el tronco denso es solo el 10% del fichero pero supone el 80% de los bytes activos leidos en cada paso de decodificacion. Ademas incluye una capa MTP nativa (mtp.layer) con pesos depth-3 para decodificacion especulativa.

Esta build no reentrena el modelo: es una cuantizacion selectiva del checkpoint mistralai/NemoChonk-Nano-95B-A7B-Preview. Se cuantiza unicamente el tronco denso a 8-bit affine (group_size=64) y se dejan intactos los expertos MXFP4 y los routers, evitando doble cuantizacion. La metadata de cuantizacion mixta por capa (group_size=64, bits=8, mode="affine" para el tronco; group_size=32, bits=4, mode="mxfp4" para los switch_mlp) se declara en config.json y se carga directamente con mlx_lm.utils.load_model. Usa el tokenizer tekken.json de Mistral. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto en 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Razonamiento con modo de pensamiento (etiquetas think) y parametro reasoning_effort.
- Soporte de tool calling / function calling (los pesos incluyen tool-calling; el encoder de vision se omite).
- Decodificacion especulativa nativa mediante pesos MTP depth-3 incluidos en los shards.
- Capacidades de codigo: la model card reporta sondas de codigo deterministas (temperature=0) con resultados de canary 3/4 en el conjunto de 4 sondas para esta build Q8.
- Razonamiento multi-paso y uso en agentes: no confirmado explicitamente en la informacion disponible.
- Vision: no disponible (encoder de vision omitido en esta build).

## Casos de uso

- Inferencia local en Apple Silicon: cargar el modelo con mlx-lm u oMLX en un Mac con 96-128 GB de memoria unificada para generacion de texto a 68-77 tok/s de decodificacion en un solo stream, aprovechando la cuantizacion selectiva que reduce el ancho de banda activo a 5,53 GB/token.
- Asistente de codigo en el portatil o estacion de trabajo: con 6,7B parametros activos y tool calling, usar el modelo para autocompletado, generacion de parches y tareas de codigo con reasoning_effort bajo, reservando al menos la mitad de max_tokens para la implementacion porque el modelo puede consumir el presupuesto dentro de las etiquetas think.
- Servicio de chat multilingue: atender conversaciones en los 10 idiomas soportados con un unico modelo cuantizado, reduciendo el uso de memoria respecto al BF16 (51,25 GiB activos frente a 55,68 GiB).
- Decodificacion especulativa en produccion local: usar los pesos MTP depth-3 incluidos para acelerar la generacion en un solo stream, que es donde MLX y llama.cpp alcanzan su optimo con mtp_depth=3.
- Evaluacion de arquitecturas MoE en investigacion: comparar el efecto de cuantizar solo el tronco denso frente a cuantizar todo el modelo, con las builds Q4/Q6/Q8 del mismo autor como referencia controlada.
- Prototipado de agentes con tool calling en un entorno sin CUDA: aprovechar la compatibilidad con mlx-lm para integrar el modelo en pipelines locales de agentes que invoquen herramientas, siempre que no se requiera vision ni paralelismo multi-slot.

## Benchmarks y rendimiento

| Metrica (M4 Max 128 GB, 546 GB/s, mtp=3) | Esta build Q8 MLX | BF16 safetensors stock |
|---|---:|---:|
| Pesos en disco (12 shards) | 51,29 GiB | 59,0 GiB |
| Pesos activos en RAM | 51,25 GiB | 55,68 GiB |
| Pico de memoria MLX medido | 54,3-54,4 GiB | 58,79 GiB |
| Bytes activos leidos por token | 5,53 GB/tok (-42,5%) | 9,61 GB/tok |
| Decodificacion single-stream mediana | 68,27 tok/s | 49,27 tok/s |
| Decodificacion single-stream pico | 77,14 tok/s | 56,07 tok/s |
| Canary de codigo | 3/4 (conjunto de 4 sondas) | 4/5 |

Comparativa de variantes del tronco (M4 Max, mtp=3, mismas sondas deterministas de codigo):

| Cuantizacion del tronco | RAM activa | Mediana | Pico | Canary |
|---|---:|---:|---:|---|
| bf16 (stock) | 55,68 GiB | 49,27 tok/s | 56,07 tok/s | 4/5 |
| Q8 MLX (esta build) | 51,25 GiB | 68,27 tok/s | 77,14 tok/s | 3/4 |
| Q6 MLX | 50,13 GiB | 76,8-79,0 tok/s (en caliente) | 85,44 tok/s | 4/5 |
| Q4 MLX | 48,96 GiB | 81,44 tok/s | 96,23 tok/s | 4/5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 51,29 GiB en disco y 51,25 GiB activos en RAM; pico medido de 54,3-54,4 GiB con mtp=3 en esta build Q8.
- GPU recomendadas: Apple Silicon con 96 GB o 128 GB de memoria unificada (medido en M4 Max de 128 GB, 546 GB/s). No hay datos para CUDA; el autor remite a builds GGUF companeras para llama.cpp/CUDA.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en Macs de 64 GB.
- Opciones de despliegue: mlx-lm (con soporte nemochonk) y oMLX con parches nemochonk + MTP nativo. Para llama.cpp/CUDA/multi-slot, builds GGUF companeras del mismo autor.
- Latencia y throughput: 68,27 tok/s mediana y 77,14 tok/s pico en single-stream con mtp=3 en M4 Max; 5,53 GB/token de ancho de banda activo. En las builds GGUF companeras se reportan hasta 100,4 tok/s con 4-8 carriles concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build Q8 MLX | 95,2B / 6,7B | no disponible | 68,27 tok/s mediana (M4 Max, mtp=3) | mistral-5-ecosystem-open-weight-license | MLX, safetensors |
| NemoChonk-Nano-95B-A7B-Preview BF16 | 95,2B / 6,7B | no disponible | 49,27 tok/s mediana (M4 Max) | mistral-5-ecosystem-open-weight-license | safetensors BF16 |
| NemoChonk-Nano Q6 MLX (mismo autor) | 95,2B / 6,7B | no disponible | 76,8-79,0 tok/s mediana; 85,44 pico | mistral-5-ecosystem-open-weight-license | MLX, safetensors |
| NemoChonk-Nano Q4 MLX (mismo autor) | 95,2B / 6,7B | no disponible | 81,44 tok/s mediana; 96,23 pico | mistral-5-ecosystem-open-weight-license | MLX, safetensors |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Las mediciones de velocidad son de una sola maquina (Apple M4 Max, 128 GB, 546 GB/s) y sobre sondas de codigo deterministas (temperature=0, reasoning_effort=low); no son extrapolables a otro hardware ni a otras cargas.
- Solo incluye pesos de texto y tool calling; el encoder de vision esta omitido.
- En turnos de codigo con presupuesto acotado (max_tokens=1536 o 2048), el modelo puede consumir todo el presupuesto dentro de las etiquetas think; conviene reservar aproximadamente la mitad de max_tokens para la implementacion.
- La build Q8 obtiene 3/4 en el canary de codigo frente a 4/5 de BF16 y Q6/Q4, lo que sugiere una ligera perdida de calidad en esas sondas concretas.
- Requiere mlx-lm con soporte nemochonk (o parches de oMLX) para cargar la cuantizacion mixta por capa; no funciona con mlx-lm estandar sin ese soporte.
- Licencia mistral-5-ecosystem-open-weight-license: revisar LICENSE.md antes de uso comercial; no es una licencia permisiva generica.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El recuento de parametros figura como no verificado en la informacion proporcionada; no se debe inferir el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q8-MXFP4-MTP-MLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build Q6 MLX: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q6-MXFP4-MTP-MLX
- Build Q4 MLX: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX
- Licencia: LICENSE.md en el repositorio de Hugging Face
