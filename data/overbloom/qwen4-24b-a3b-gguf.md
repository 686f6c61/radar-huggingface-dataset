# overbloom/Qwen4-24B-A3B-GGUF

## Resumen

Qwen4-24B-A3B-GGUF es una distribución cuantizada en formato GGUF de un derivado experimental y no oficial del modelo Qwen/Qwen4-35B-A3B. Lo publica el usuario overbloom y no está afiliado ni respaldado por el equipo Qwen de Alibaba. El modelo parte de la fuente cuantizada ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (formato IQ3_XXS) y aplica una poda equilibrada de expertos: se conservan los 160 expertos más usados de los 256 por capa según su popularidad de enrutamiento.

Se trata de un transformer de mezcla de expertos (MoE) con arquitectura `qwen4exp`, 41 capas, 160 expertos por capa, enrutamiento top-8, tamaño oculto de 2.048 y contexto máximo declarado de 1.048.576 tokens. Aunque el Hub muestra 43,99 mil millones de parámetros almacenados (23,51 B del shard transformer más 20,48 B de un tensor *engram* compartido), solo unos 3 B de parámetros están activos por token, lo que permite inferencia económica en hardware de consumo.

Resulta relevante para desarrolladores que quieran ejecutar un MoE de calidad cercana al modelo original de 35 B en GPUs consumer mediante llama.cpp, a cambio de admitir que se trata de un artefacto comunitario sin validación oficial y con contexto probado únicamente hasta 128k tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (transformer MoE), 41 capas, 160 expertos por capa, enrutamiento top-8, tamaño oculto 2.048 |
| Parametros totales | 43,99 B almacenados (23,51 B transformer + 20,48 B *engram* compartido) |
| Parametros activos | ~3 B por token |
| Longitud de contexto | 1.048.576 tokens máximos declarados; validado localmente hasta 128k (prueba needle 3/3 a ~101k). 262k no validado |
| Tipos de cuantizacion | GGUF: gate/up Q4_K_M, down Q5_K, router F16, tensor *engram* Q8_0; resto de tensores copiados de la fuente IQ3_XXS |
| Idiomas soportados | No disponibles (la batería local de pruebas incluye tareas en italiano) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF dividido en dos shards (00001-of-00002: 14,33 GiB; 00002-of-00002: 20,27 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos denominado `qwen4exp`, derivado de Qwen/Qwen4-35B-A3B. La intervención del autor consiste en podar los expertos de cada capa de 256 a 160, seleccionándolos por popularidad de enrutamiento (poda equilibrada), y en recuantizar gate/up a Q4_K_M y down a Q5_K con el router en F16. El resto de tensor, incluido el *engram* compartido `per_layer_token_embd.weight`, se copia de la fuente. El tensor *engram* no se poda y supone aproximadamente 20,48 B de los 43,99 B almacenados.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO: el modelo es un derivado cuantizado y podado, no un entrenamiento nuevo. Tampoco se especifican innovaciones de decodificación especulativa ni mecanismos de atención lineal. Requiere una compilación reciente de llama.cpp con soporte para la arquitectura `qwen4exp`.

## Capacidades

- Generación de texto conversacional y de razonamiento (evaluado en la batería local con 15 tareas de opción múltiple).
- Matemáticas: 14/15 en la batería local del autor.
- Generación de código: 5/5 en la batería local.
- Multilingüe limitado: 9/10 en tareas de italiano; no se documentan otros idiomas.
- Seguimiento de instrucciones: 4/5 en la batería local.
- Contexto largo: manejo de streams de 128k tokens y prueba needle 3/3 a ~101k tokens (no validado a 262k).
- Inferencia con llama.cpp / llama-server; compatible con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Procesamiento de documentos largos en local: con contexto probado hasta 128k tokens, se puede usar para resumir o responder preguntas sobre contratos, artículos o base de código en un único pase, evitando servicio en la nube.
- Asistencia de programación en escritorio: la puntuación 5/5 en la batería de código y la cuantización Q4_K_M/Q5_K permiten integrarlo vía llama-server en un editor local para autocompletado y generación de fragmentos.
- Razonamiento matemático en notebooks: el 14/15 en matemáticas lo hace apto para resolver problemas paso a paso en un entorno de pruebas o tutoría técnico-educativa.
- Evaluación comparativa de variantes MoE podadas: sirve como referencia "quality-first" frente al hermano de 20B (más ligero) y al original de 35B, útil en experimentos de poda y cuantización.
- Procesamiento batch en CPU/RAM con offload parcial: con el shard principal mapeado en host, permite inferencia en equipos con poca VRAM, adecuado para pruebas de integración o desarrollo sin GPU dedicada.
- Prototipado de chatbots conversacionales en italiano o inglés: la batería multilingüe en italiano (9/10) lo hace utilizable en demos internas y validación de prompts antes de pasar a un modelo oficial.

## Benchmarks y rendimiento

Los datos proceden de mediciones locales no oficiales del autor en una RTX 3060 12 GB (memoria con OC +1200 MHz), probabilidad de perplejidad sobre una muestra de código de 1.936 tokens y una batería propia de 50 tareas.

| Metrica | Qwen4-35B-A3B (fuente) | Qwen4-20B-A3B (hermano) | Qwen4-24B-A3B (este repo) |
|---|---|---|---|
| Expertos por capa | 256 (todos) | 128 (podados) | 160 (podados) |
| Parametros transformer | 35,90 B | 19,38 B | 23,51 B |
| Perplejidad (holdout de código) | 1,910 | 2,034 (+6,5 %) | 1,935 (+1,3 %) |
| Batería local /50 | 48/50 | 46/50 | 47/50 |
| Stream 128k en caliente | 17,2 tok/s | 25,1 tok/s | 29,3 tok/s |
| llama-bench pp4096 / tg128 | 354 / 24,1 tok/s | 951 / 87,7 tok/s | ~484 / ~25,1 tok/s |
| Contexto validado | no probado | 262k (needle 3/3 a ~248k) | 128k (needle 3/3 a ~101k) |

Desglose de la batería local: opción múltiple 15/15, matemáticas 14/15, italiano 9/10, código 5/5, seguimiento de instrucciones 4/5. Total 47/50 frente a 48/50 de la fuente y 46/50 del hermano de 20B. Esta variante es la opción orientada a calidad.

## Requisitos de hardware

- VRAM/RAM: el shard principal ocupa 14,33 GiB y el de engrama 20,27 GiB; en total ~37,1 GB en disco. En la prueba local se mapeó el shard principal parcialmente en host (buffer CUDA0 de ~9,4 GiB) con los expertos/engram en memoria del sistema.
- GPUs recomendadas: no se documenta hardware superior; el autor lo ejecutó en una RTX 3060 12 GB con offload parcial. Dado el tamaño del shard principal, no cabe completo en GPUs consumer de 12-16 GB.
- Caben en consumer solo con offload parcial (host-mapped experts), con penalización de velocidad.
- Despliegue: llama.cpp (requiere build reciente con arquitectura `qwen4exp`); `llama-server -m Qwen4-24B-A3B-00001-of-00002.gguf -c 32768`. No se documenta vLLM, Ollama, TGI ni transformers.
- Latencia/throughput: pp4096 ~484 tok/s y tg128 ~25,1 tok/s en llama-bench con `--fit-target 1504 -ub 2048 -fa on` en la RTX 3060; stream 128k en caliente 29,3 tok/s. Dispersion alta por offload parcial.
- Parámetros de muestreo GGUF recomendados: temperature 1.0, top_p 0.95, top_k 20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity (holdout) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (fuente) | 35,90 B transformer (56,38 B almacenados) | no probado en local | 1,910 | Apache-2.0 | Hugging Face (oficial Qwen) |
| Qwen4-20B-A3B (hermano) | 19,38 B transformer (39,86 B almacenados) | 262k validado | 2,034 (+6,5 %) | Apache-2.0 | Hugging Face (overbloom) |
| Qwen4-24B-A3B (este repo) | 23,51 B transformer (43,99 B almacenados) | 128k validado; 262k no | 1,935 (+1,3 %) | Apache-2.0 | Hugging Face (overbloom) |

Frente al hermano de 20B, esta variante es más pesada (15,38 GB vs 10,74 GB de shard principal) pero con mejor perplejidad y batería local; frente a la fuente de 35B es más pequeña y rápida en 128k a costa de +1,3 % de perplejidad.

## Limitaciones y advertencias

- Modelo no oficial y no afiliado a Qwen/Alibaba; sin garantías de soporte ni de calidad tratada como oficial.
- Requiere una compilación reciente de llama.cpp con soporte `qwen4exp`; versiones antiguas fallan al cargar.
- Contexto de 262.144 tokens ([sic] / 262k) no validado: solo se probó hasta 128k tokens (needle a ~101k). No usar en producción con ventanas cercanas al máximo declarado.
- Sesgos y alucinaciones no evaluados; los resultados son de una batería local de 50 tareas, no de benchmarks oficiales.
- Alto consumo de memoria (37,1 GB en disco) y necesidad de offload en GPUs consumer, con dispersión alta en throughput.
- Los dos shards GGUF son obligatorios y deben mantenerse juntos con el prefijo y sufijo correctos para que llama.cpp los cargue.
- El tensor *engram* añade 20,48 B de parámetros almacenados no podados, lo que infla la huella sin aumentar los parámetros activos.
- Licencia Apache-2.0 permitiría uso comercial, pero al ser un derivado comunitario no validado, se recomienda extremar la cautela en producción.

## Enlaces

- Hugging Face: https://huggingface.co/overbloom/Qwen4-24B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente cuantizada: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Hermano de 20B (referenciado en la model card): no disponible (sin URL explícita en la información proporcionada)
