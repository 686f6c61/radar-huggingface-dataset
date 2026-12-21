# Xylolabs/Qwen3.5-0.8B-DX-M1

## Resumen

Xylolabs/Qwen3.5-0.8B-DX-M1 es una exportación cuantizada del modelo base Qwen/Qwen3.5-0.8B, un modelo de lenguaje con capacidades de visión (pipeline image-text-to-text) desarrollado por Qwen y adaptado por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. El repositorio no contiene pesos en formato estándar (safetensors o GGUF), sino grafos DXNN precompilados para el acelerador, con cuantización heterogénea: grafos feed-forward en 6 bits, LM head en 4 bits, y proyecciones de atención y DeltaNet en INT8.

La relevancia de esta ficha radica en que muestra un caso concreto de despliegue de un modelo de 0,8B parámetros en hardware de borde (edge NPU) con un presupuesto de memoria de 1,42 GiB para los grafos NPU, incluyendo un encoder de visión de 51 grafos a 448x448. El modelo base emplea arquitectura híbrida con capas DeltaNet (atención lineal) y atención estándar, y el runtime reparte la ejecución: la NPU ejecuta los grafos cuantizados y el host (CPU) se encarga de embeddings, normalizaciones, recurrencia DeltaNet, atención y muestreo.

La licencia es Apache 2.0, heredada del modelo base, y el proyecto se declara independiente, sin afiliación con DEEPX Co., Ltd.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con DeltaNet (atención lineal) y atención estándar; modelo base Qwen/Qwen3.5-0.8B |
| Parametros totales | 0,8B (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea `--ctx 1024` |
| Tipos de cuantizacion | Feed-forward 6 bits, LM head 4 bits, atención y proyecciones DeltaNet INT8, vision encoder INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (runtime dx-open-runtime, librería `dxrt`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B es un modelo de lenguaje con capacidades multimodales (image-text-to-text) que combina capas de atención estándar con capas DeltaNet, un mecanismo de atención lineal recurrente. Esta exportación de Xylolabs no reentrena el modelo: convierte el checkpoint base (commit `2fc06364715b`) en grafos DXNN para la NPU DX-M1, con una división explícita de trabajo entre NPU y host. La NPU ejecuta los grafos feed-forward (6 bits), el LM head (4 bits), las proyecciones de atención y DeltaNet (INT8), dos conjuntos de prefill (128 tokens y 16 tokens) y un encoder de visión de 51 grafos a 448x448 en INT8 (99 MiB). El host ejecuta embeddings, normalizaciones, la recurrencia DeltaNet, la atención y el muestreo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La cuantización empleada por Xylolabs se apoya en el repositorio tensix-bfp-gptq del autor, según las referencias de la model card.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy en los benchmarks publicados.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el encoder de visión de 51 grafos a 448x448.
- Razonamiento con modo de pensamiento opcional: la model card reporta resultados con "thinking on" (etiquetas think) en la prueba de answer check.
- Ejecución en NPU de borde (DEEPX DX-M1) con runtime propio, orientada a dispositivos con presupuesto de memoria reducido.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente visual en dispositivos de borde: el encoder de visión de 51 grafos a 448x448 (57,1 ms en NPU) permite clasificar o describir imágenes en un dispositivo con NPU DX-M1 sin depender de la nube, usando el pipeline image-text-to-text del modelo base.
- Chat de baja latencia en hardware embebido: con TTFT de 115 ms para un prompt de chat de 25 tokens y 45 tok/s de decodificación, el modelo es adecuado para interfaces conversacionales en dispositivos con Ryzen 5 9600X y NPU DX-M1.
- Procesamiento de documentos con presupuesto de memoria ajustado: los grafos NPU ocupan 1,42 GiB, lo que permite integrar el modelo en sistemas embebidos con memoria limitada para tareas de extracción o resumen de texto e imagen.
- Validación de pipelines de cuantización: el repositorio sirve como referencia para evaluar el impacto de cuantización mixta (6/4/INT8) comparando KL y top-1 frente a BF16 (WikiText-2 KL 0,0201, top-1 91,9%).
- Prototipado de inferencia híbrida NPU+host: el ejemplo de uso con `dx_open_vlm` y el reparto de operaciones entre NPU y CPU permite estudiar arquitecturas de despliegue para modelos con DeltaNet.
- Investigación en modelos pequeños multimodales: el modelo base de 0,8B con visión es útil para experimentos de razonamiento visual en entornos con restricciones de cómputo, usando el modo de pensamiento opcional.

## Benchmarks y rendimiento

Datos publicados en la model card para DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X, `dxm1-open 3.2.2`, <= 70 °C; prompt WikiText-2 de 128 tokens + 128 tokens greedy (media de 5 ejecuciones); KL post-prompt. El encoder de visión se midió en silicio real frente a PyTorch FP32.

| Metrica | Valor |
|---|---|
| Decode | 45,0 tok/s (22,24 ms/tok) |
| TTFT (128 tokens) | 315 ms |
| TTFT (chat 25 tokens) | 115 ms |
| Grafos NPU | 1,42 GiB (104 decode, 72 + 96 prompt) |
| WikiText-2 KL / top-1 | 0,0201 / 91,9% |
| Chat KL / top-1 | 0,0174 / 96,8% |
| Answer check | 20/33 (BF16: 22/33, ninguno perdido); 2/7 con thinking on (BF16: 0/7) |
| Vision encoder (448x448, 51 grafos) | 57,1 ms NPU / 435-452 ms wall (99 MiB, cos 0,974-0,993) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU: DEEPX DX-M1 (M.2, PCIe 3.0 x4) con driver `dxm1-open` en Linux; los grafos NPU ocupan 1,42 GiB.
- Host: se ha probado con Ryzen 5 9600X; el host ejecuta embeddings, normalizaciones, recurrencia DeltaNet, atención y muestreo, por lo que requiere CPU con hilos suficientes (el ejemplo usa `--threads 4`).
- VRAM/GPU: no aplica; el despliegue es sobre NPU DX-M1 más CPU host. No se indica compatibilidad con GPU consumer (RTX 4090, etc.) ni con A100/H100.
- Opciones de despliegue: runtime `dx-open-runtime` (Rust, compilado con `cargo build --release`), binario `dx_open_vlm`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 45,0 tok/s de decodificación, TTFT de 315 ms (128 tokens) y 115 ms (chat de 25 tokens); encoder de visión a 57,1 ms en NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-DX-M1 | 0,8B | no disponible (ejemplo con ctx 1024) | 45 tok/s en DX-M1; KL 0,0201 en WikiText-2 | Apache 2.0 | Hugging Face, solo grafos DXNN para DX-M1 |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Referencia BF16: answer check 22/33 | Apache 2.0 | Hugging Face, pesos estándar |
| Otros modelos de 0,8B con visión | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de alternativas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- El repositorio solo contiene grafos DXNN para la NPU DEEPX DX-M1; no es utilizable en GPU ni CPU genéricas sin el runtime y el driver específicos.
- La ejecución requiere Linux con `dxm1-open` y `dx-open-runtime >= f9a0909`; el ejemplo fija el commit `f9a0909`.
- El contexto máximo no está documentado en la model card; el ejemplo de uso emplea `--ctx 1024`, por lo que no debe asumirse una ventana mayor.
- La cuantización mixta (6/4/INT8) introduce degradación medible: answer check 20/33 frente a 22/33 en BF16, y KL de 0,0201 en WikiText-2.
- El modo de pensamiento (etiquetas think) muestra resultados muy bajos en la prueba publicada: 2/7 con thinking on frente a 0/7 en BF16; no debe asumirse que el razonamiento extendido funcione de forma fiable.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es independiente y no está afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card del repositorio)
