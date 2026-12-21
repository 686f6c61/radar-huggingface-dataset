# Xylolabs/MiniCPM5-1B-DX-M1

## Resumen

MiniCPM5-1B-DX-M1 es una cuantizacion de MiniCPM5-1B (modelo base de OpenBMB) empaquetada en grafos DXNN de 4 y 6 bits para la NPU DEEPX DX-M1. La publica Xylolabs como proyecto comunitario independiente, sin afiliacion con DEEPX Co., Ltd. El objetivo es ejecutar un LLM de 1B de parametros en hardware de borde (edge NPU) con un runtime abierto, el dx-open-runtime.

La particularidad de este empaquetado es el reparto de trabajo: la NPU ejecuta las proyecciones y la LM head, mientras que el host (CPU) ejecuta los embeddings, las normalizaciones, RoPE, la atencion sobre la cache KV y el muestreo. El repositorio ocupa 1,6 GB e incluye grafos de decodificacion, grafos de prefill en INT8 y el tokenizer.

Es relevante ahora porque demuestra una via practica de despliegue de un modelo conversacional pequeno sobre aceleradores de borde no-GPU, con metricas publicadas de decodificacion (44,5 tok/s), TTFT (352 ms) y fidelidad frente al modelo BF16 (KL de 0,0761 en WikiText-2 y 90,9% de top-1 en chat).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM5-1B; grafos DXNN para NPU) |
| Parametros totales | 1B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 posiciones en la tabla RoPE; la evaluacion con thinking se ejecuto con --ctx 4352 |
| Tipos de cuantizacion | w4 y w6 (pesos); grafos de prefill en INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (dxrt) + pack/tokenizer.json; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento de openbmb/MiniCPM5-1B (commit ac83f813ba7d) en grafos DXNN para la NPU DX-M1. No se ha reentrenado: se generan grafos de inferencia de 4 y 6 bits que compilan las proyecciones y la LM head para la NPU, dejando en el host las operaciones que no se delegan (embeddings, normas, RoPE, atencion sobre cache KV y muestreo). El paquete incluye 88 grafos de decodificacion y 96 de prompt, que ocupan 1,10 GiB en total.

Ademas se proporcionan grafos de prefill en INT8 (directorio prefill_s16 con pack/balanced_prefill.f32) para acelerar la fase de prompt. La model card no documenta datos de entrenamiento, composicion del dataset ni procesos de RLHF/DPO del modelo base; esa informacion corresponde a la ficha de openbmb/MiniCPM5-1B, no a esta cuantizacion.

## Capacidades

- Generacion de texto autoregresiva con decodificacion greedy (los benchmarks usan 128 tokens greedy).
- Modo "thinking" (etiquetas think), evaluado en la answer check con 4/7 activaciones frente a 5/7 del BF16.
- Conversacion multiturno mediante cache KV gestionada en el host.
- Ejecucion en NPU de borde DX-M1 con runtime abierto dx-open-runtime (Rust, Linux, driver dxm1-open).
- Soporte de contexto hasta 8.192 posiciones segun la tabla RoPE.
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el modelo cabe en una NPU DX-M1 M.2 y ofrece 44,5 tok/s de decodificacion con TTFT de 352 ms, suficiente para chat interactivo local sin GPU.
- Procesamiento de documentos en el dispositivo: con contexto de hasta 8.192 posiciones se pueden resumir o responder preguntas sobre textos moderados sin enviar datos a la nube.
- Clasificacion y extraccion de informacion en tiempo real: la fidelidad top-1 del 82,6% en WikiText-2 frente al BF16 permite tareas de etiquetado y extraccion con baja latencia.
- Prototipado de pipelines de IA en hardware DEEPX: el runtime abierto y los grafos publicados permiten validar despliegues edge-NPU antes de invertir en modelos mayores.
- Investigacion en cuantizacion para NPU: los grafos w4/w6 y la comparativa con BF16 (answer check 20/33 frente a 21/33) sirven para estudiar el impacto de la cuantizacion en modelos de 1B.
- Ejecucion offline en entornos industriales o embebidos: al no requerir GPU ni servicios externos, encaja en equipos con Linux y un slot M.2 PCIe 3.0 x4.
- Evaluacion comparativa de runtimes: el proyecto incluye BENCHMARKS.md con el reparto host/NPU, util para medir cuellos de botella en atencion y muestreo.

## Benchmarks y rendimiento

DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X, dxm1-open 3.2.2, <= 70 °C; prompt de 128 tokens de WikiText-2 + 128 tokens greedy (media de 5 ejecuciones); KL post-prompt.

| Metrica | Valor |
|---|---|
| Decode | 44,5 tok/s (22,46 ms/tok) |
| TTFT | 352 ms |
| Grafos NPU | 1,10 GiB (88 decode, 96 prompt) |
| WikiText-2 KL / top-1 | 0,0761 / 82,6% |
| Chat KL / top-1 | 0,0747 / 90,9% |
| Answer check | 20/33 (BF16: 21/33) |
| Thinking on | 4/7 (BF16: 5/7) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU: DEEPX DX-M1 en formato M.2 (PCIe 3.0 x4); los grafos ocupan 1,10 GiB.
- Host: CPU x86-64 con Linux y driver dxm1-open; el ejemplo de uso emplea un Ryzen 5 9600X con 6 hilos.
- VRAM: no aplica (no se usa GPU); la memoria del host debe alojar embeddings, cache KV y muestreo.
- No cabe en GPU consumer porque el formato es DXNN especifico de NPU; no hay pesos GGUF ni safetensors en el repositorio.
- Despliegue: dx-open-runtime (Rust, binario dx_open_llm) con --pack, --graphs y --prefill; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 44,5 tok/s de decodificacion y 352 ms de TTFT en la configuracion medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-1B-DX-M1 | 1B | 8.192 (RoPE) | Grafos DXNN w4/w6 | Apache 2.0 | Hugging Face (Xylolabs) |
| openbmb/MiniCPM5-1B | 1B | no disponible en esta ficha | Pesos originales (BF16) | Apache 2.0 | Hugging Face (OpenBMB) |
| MiniCPM5-1B-DEEPX | 1B | 8.192 (RoPE) | Grafos DXNN w4/w6 | Apache 2.0 | Hugging Face (Xylolabs) |

La comparativa con otros modelos de 1B para edge (por ejemplo, variantes cuantizadas para NPU de otros fabricantes) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion con perdida: el answer check baja de 21/33 (BF16) a 20/33 y el modo thinking se activa en 4/7 frente a 5/7, con KL de 0,0761 en WikiText-2.
- Dependencia de hardware: solo funciona en NPU DEEPX DX-M1 con el driver dxm1-open y Linux; no es portable a GPU ni CPU sin reempaquetar.
- El repositorio no incluye pesos en safetensors ni GGUF, por lo que no se puede usar con runtimes estandar.
- Reparto host/NPU: la atencion sobre la cache KV y el muestreo se ejecutan en CPU, lo que puede limitar el throughput con contextos largos.
- La tabla RoPE cubre 8.192 posiciones; la evaluacion con thinking uso --ctx 4352, por lo que el rendimiento mas alla de ese contexto no esta validado.
- Idiomas soportados no disponibles; no hay evaluacion multilingue publicada.
- Licencia Apache 2.0 heredada del modelo base; se debe revisar NOTICE para atribuciones.
- Proyecto comunitario independiente: no afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- Riesgo de alucinacion propio de un modelo de 1B; no se han publicado evaluaciones de seguridad ni de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-DX-M1
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B/tree/ac83f813ba7da263c51a9f3ec37c2072597e54af
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (en el repositorio de Hugging Face)
- Licencia: LICENSE y NOTICE (en el repositorio de Hugging Face)
