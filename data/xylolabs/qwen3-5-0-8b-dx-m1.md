# Xylolabs/Qwen3.5-0.8B-DX-M1

## Resumen

Qwen3.5-0.8B-DX-M1 es una exportación comunitaria del modelo Qwen/Qwen3.5-0.8B de Qwen a formato DXNN, es decir, grafos compilados para la NPU DEEPX DX-M1. Lo publica el usuario Xylolabs bajo los tags dxrt, deepx, dx-m1, dxnn y edge-npu, y se distribuye con la librería dxrt. El problema que resuelve es doble: llevar un modelo vision-language de 0.8B a una NPU de borde con memoria muy limitada y ofrecer un conjunto de grafos listos para ejecutar en un M.2 DX-M1 sin recompilar el modelo.

La solución es una cuantización mixta muy agresiva: grafos de feed-forward en 6 bits, LM head en 4 bits y proyecciones de atención y DeltaNet en INT8, más un codificador de visión de 51 grafos en INT8 a 448x448. El host ejecuta embeddings, normalizaciones, la recurrencia DeltaNet, la atención y el muestreo. El repo ocupa 2.2 GB y la NPU necesita 1.42 GiB para sus grafos.

Es relevante ahora porque demuestra que el pipeline Tensix BFP-GPTQ de Xylolabs es capaz de cuantizar por debajo de 8 bits un modelo híbrido DeltaNet y de mantener calidad cercana a BF16 en WikiText-2 y en chat, con 45.5 tok/s de decodificación y 243 ms de TTFT en una NPU de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas DeltaNet y atención (según la model card, el host ejecuta la recurrencia DeltaNet y la atención); exportado a grafos DXNN |
| Parámetros totales | 0.8B (heredados del modelo base Qwen/Qwen3.5-0.8B) |
| Parámetros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No se especifica el máximo oficial; los ejemplos y benchmarks usan `--ctx 1024` y prompts de 128 tokens |
| Tipos de cuantización | Mixta: FFN en 6 bits, LM head en 4 bits, proyecciones de atención y DeltaNet en INT8, codificador de visión en INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-0.8B) |
| Formato de pesos | Grafos DXNN para DEEPX DX-M1 (`graphs/`, `prefill128.txt`, `prefill.txt`, `vision/`), más `pack/` con tokenizer y metadatos; no es safetensors ni GGUF |
| Librería | dxrt |
| Pipeline | image-text-to-text (vision-language) |
| Tamaño del repo | 2.2 GB |
| Tamaño del codificador de visión | 99 MiB (51 grafos, entrada 448x448) |
| Memoria de grafos en NPU | 1.42 GiB (104 grafos de decode, 72 + 96 de prompt) |
| Repetición de pesos base | commit `2fc06364715b` de Qwen/Qwen3.5-0.8B |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-0.8B es un modelo vision-language de 0.8B de parámetros con una arquitectura híbrida: alterna o combina capas de atención con capas DeltaNet, un mecanismo de recurrencia lineal eficiente que sustituye a la atención completa en parte de la red. Los pesos se han obtenido por cuantización post-entrenamiento (BFP-GPTQ, según el repositorio tensix-bfp-gptq de Xylolabs) y se han compilado a grafos DXNN para ejecutarse en una NPU DEEPX DX-M1 en formato M.2.

No se publican detalles del dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en esta ficha; esa información pertenece al modelo base y no se reproduce aquí. La innovación destacable de esta exportación es el reparto de trabajo entre NPU y host: la NPU ejecuta los bloques de feed-forward, la LM head y las proyecciones lineales de atención y DeltaNet, además del encoder de visión completo, mientras que el host asume embeddings, normalizaciones, la recurrencia DeltaNet, aten ción y muestreo. Hay además dos conjuntos de grafos de prefill separados para bloques de 128 tokens y para colas de menos de 64 tokens, lo que reduce el coste de los prompts cortos: 115 ms de TTFT en un chat de 25 tokens frente a 243 ms en 128 tokens.

El codificador de visión está dividido en 51 grafos INT8 que operan sobre entradas de 448x448; su salida se inyecta en la secuencia de texto con `--splice-token 248056`. Los benchmarks publicados indican que la cuantización apenas degrada la calidad: KL de 0.0201 y top-1 del 91.9% en WikiText-2, KL de 0.0174 y top-1 del 96.8% en chat, y 20/33 respuestas correctas en la comprobación de preguntas frente a 22/33 en BF16.

## Capacidades

- Generación de texto y razonamiento en un modelo de 0.8B, con modo de pensamiento (etiquetas think) disponible, aunque en la comprobación de respuestas con thinking activado pasa de 0/7 en BF16 a 2/7 en la versión DX-M1.
- Comprensión de imagen y texto (image-text-to-text): el codificador de visión de 51 grafos INT8 procesa imágenes de 448x448 y las fusiona en la secuencia con el token 248056.
- Conversación multiturno dentro de la ventana configurada en el runtime, con prompts de hasta 128 tokens por bloque de prefill.
- Ejecución de inferencia en NPU de borde con baja memoria (1.42 GiB de grafos) y decodificación a 45.5 tok/s.
- Capacidad de ejecución híbrida NPU/host: el runtime de Rust `dx_open_vlm` orquesta ambos dispositivos.
- Soporte de cuantización de baja precisión (4, 6 y 8 bits) ya compilado, sin necesidad de reconvertir pesos.
- No se documenta soporte de tool calling ni de agentes en la model card; no disponible.

## Casos de uso

- Inferencia de visión en un dispositivo de borde: un asistente que describe o responde preguntas sobre una imagen capturada por una cámara, usando el encoder de visión INT8 de 57.1 ms en NPU y el LLM en la misma tarjeta DX-M1, con un consumo de memoria inferior a 1.5 GiB.
- Chat local en un mini PC con una NPU DX-M1 M.2: el TTFT de 115 ms en prompts cortos y los 45.5 tok/s de decodificación permiten una conversación fluida en un equipo de bajo consumo (el benchmark usa un Ryzen 5 9600X con hasta 70 °C).
- Clasificación o etiquetado de imágenes en línea de producción: un pipeline que recibe fotos de una línea industrial y genera descripciones o alertas, aprovechando que el modelo cabe en NPU y no compite por la GPU del host.
- Prototipado de aplicaciones vision-language en Linux: el repo incluye el runtime Rust `dx_open_vlm` y el tokenizer empaquetado, de modo que un desarrollador puede lanzar inferencia con un comando `dx_open_vlm` sin construir el modelo.
- Evaluación de cuantización de bajo bit: investigadores que quieran medir cómo se degrada un modelo híbrido DeltaNet al pasar de BF16 a 6 bits en FFN y 4 bits en la LM head, usando los KL y top-1 publicados como punto de partida.
- Integración en sistemas embebidos con requisitos de memoria y coste estrictos: la ausencia de GPU dedicada y el tamaño de 2.2 GB del paquete simplifican el despliegue en hardware DEEPX DX-M1.
- Demostraciones educativas de modelos multimodales en borde: la combinación de un LLM de 0.8B y un encoder de 99 MiB permite mostrar el flujo completo en una tarjeta M.2 de bajo coste.

## Benchmarks y rendimiento

Los datos publicados por el autor (DX-M1 M.2 PCIe 3.0 x4, Ryzen 5 9600X, `dxm1-open 3.2.2`, ≤ 70 °C, firmware 2.8.1 y `dx-open-runtime` v0.5.0, salvo indicación):

| Métrica | Valor |
|---|---:|
| Decode | 45.5 tok/s (21.99 ms/tok) |
| TTFT (128 tokens, `dx-open-runtime` v0.7.0, mediana de 4 ejecuciones) | 243 ms |
| TTFT (chat de 25 tokens, firmware 2.7.6, `f9a0909`) | 115 ms |
| Grafos NPU | 1.42 GiB (104 de decode, 72 + 96 de prompt) |
| WikiText-2 KL / top-1 | 0.0201 / 91.9% |
| Chat KL / top-1 | 0.0174 / 96.8% |
| Answer check | 20/33 (BF16: 22/33, ninguno perdido); 2/7 con thinking activado (BF16: 0/7) |
| Encoder de visión (448x448, `vision/`, 51 grafos) | 57.1 ms NPU / 435-452 ms wall (99 MiB, cos 0.974-0.993) |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible; el detalle de comparaciones y del reparto host/NPU está en el archivo BENCHMARKS.md del repositorio.

## Requisitos de hardware

- NPU DEEPX DX-M1 en formato M.2 con PCIe 3.0 x4; los grafos ocupan 1.42 GiB de memoria de la NPU (104 de decode, 72 y 96 de prompt).
- Host Linux con el driver `dxm1-open`; el benchmark se hizo con un AMD Ryzen 5 9600X, 4 hilos (`--threads 4`), y el codificador de visión mide 57.1 ms en NPU y 435-452 ms de tiempo total por pared.
- Repo de 2.2 GB, más los grafos y el pack en disco.
- No cabe en GPU de consumo convencional porque no se distribuyen pesos en safetensors ni GGUF, solo grafos DXNN; la ejecución requiere la NPU DEEPX.
- Despliegue mediante `dx-open-runtime` (Rust, `dx_open_vlm`); se requiere `cargo build --release --locked` y `dx-open-runtime >= f9a0909` (el ejemplo usa v0.7.0). Opciones recomendadas: `--prefill`, `--max-new 128`, `--ctx 1024`, `--fast`, `--spin-us 2000`.
- Latencia y throughput: 21.99 ms por token de decodificación (45.5 tok/s) y 243 ms de TTFT para 128 tokens.
- Para el pipeline de visión: Python con `tokenizers<1` para generar los IDs del prompt, y `--embeds` junto a `--splice-token 248056`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Ejecución | Rendimiento publicado |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-DX-M1 (este) | 0.8B | no especificado; ejemplos a 1024 | Apache 2.0 | NPU DX-M1 con dx-open-runtime | 45.5 tok/s, KL 0.0201 en WikiText-2 |
| Qwen/Qwen3.5-0.8B (base, BF16) | 0.8B | no disponible en la ficha | Apache 2.0 | GPU/CPU con PyTorch o frameworks habituales | 22/33 en answer check (BF16) frente a 20/33 en DX-M1 |
| Otras exportaciones DXNN de modelos de borde | no disponible | no disponible | no disponible | NPU DX-M1 | no disponible |

No se han encontrado en la información proporcionada comparativas con otros modelos de 0.8B de visión o con exportaciones a NPU de otros fabricantes; los únicos datos de referencia son los del modelo base BF16.

## Limitaciones y advertencias

- La cuantización degrada ligeramente la calidad: el answer check baja de 22/33 en BF16 a 20/33, y el modo de pensamiento mejora de 0/7 a 2/7, lo que sugiere que el thinking no es fiable en esta versión.
- El contexto está limitado por el runtime (`--ctx 1024` en los ejemplos) y por el particionado de prefill en bloques de 128 tokens y colas de menos de 64; prompts más largos requieren más bloques y probablemente más memoria.
- No se documentan idiomas soportados ni sesgos conocidos; al ser una cuantización hereda los sesgos del modelo base, pero no hay datos publicados al respecto.
- La licencia es Apache 2.0 para los pesos y el código heredado, aunque el repositorio incluye su propio NOTICE; conviene revisarlo antes de uso comercial.
- Requiere hardware DEEPX DX-M1 y el driver `dxm1-open` en Linux; no hay pesos en safetensors ni GGUF, así que no se puede ejecutar en GPU, CPU o con vLLM/Ollama/llama.cpp sin una conversión no documentada.
- El proyecto es una iniciativa comunitaria independiente y no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de esa empresa.
- El autor no publica detalles del dataset de entrenamiento ni del proceso de RLHF/DPO del modelo base, lo que limita la evaluación de riesgos de alucinación y sesgo.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación muy reciente (creada el 14 de diciembre de 2026, actualizada el 23 de diciembre de 2026) y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-DX-M1
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq (pipeline de cuantización): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks citado: BENCHMARKS.md (mencionado en la model card, sin URL directa en la información proporcionada)
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17 (referenciada en la model card; el repo incluye asimismo LICENSE y NOTICE)
- Repositorio de código de `dx_open_vlm`: https://github.com/XylolabsInc/dx-open-runtime (checkout v0.7.0 en el ejemplo de uso)
