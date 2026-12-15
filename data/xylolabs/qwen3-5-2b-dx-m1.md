# Xylolabs/Qwen3.5-2B-DX-M1

## Resumen

Qwen3.5-2B-DX-M1 es un paquete de cuantizacion INT8 en formato DXNN v9 del modelo Qwen/Qwen3.5-2B, publicado por Xylolabs para ejecutarse sobre aceleradores NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo nuevo: es una adaptacion de despliegue del modelo base de Qwen, fijado al commit 15852e8c1636, orientada a inferencia en el borde (edge) sobre hardware NPU concreto.

El pack distribuye 224 grafos (decode y prefill por lotes) que se ejecutan integramente en la NPU, mientras que los embeddings, las normalizaciones, las actualizaciones de estado de DeltaNet, la atencion y el muestreo permanecen en el host. El repositorio ocupa 4,3 GB e incluye tokenizador propio en pack/tokenizer.json.

Su relevancia es practica: permite ejecutar un modelo de 2B parametros en una tarjeta DX-M1 M.2 con un consumo de memoria residente de 1,77 GiB en decode, alcanzando 16,45 tokens por segundo con 128 tokens de prompt y 128 tokens generados. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con DeltaNet (modelo base Qwen3.5-2B); grafos DXNN v9 para NPU DX-M1 |
| Parametros totales | 2B (heredados del modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso emplea --ctx 320) |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pack DXNN v9 (grafos precompilados) + tokenizer.json; no son pesos safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B es un transformer de 2.000 millones de parametros que incorpora DeltaNet, un mecanismo de atencion lineal con estado recurrente. Xylolabs no reentrena el modelo: compila y cuantiza a INT8 los grafos de inferencia para la NPU DX-M1, separando las operaciones que van a la NPU (224 grafos de decode y prefill por lotes) de las que permanecen en el host (embeddings, normas, actualizaciones de estado de DeltaNet, atencion y muestreo).

No se dispone de datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si el modelo base empleo RLHF o DPO, ya que la informacion proporcionada no los incluye. La innovacion tecnica destacable es la compilacion completa de decode y prefill por lotes a grafos DXNN ejecutables en NPU, con calibracion INT8 verificada frente a FP32 (KL de 0,01288 en WikiText-2 y 0,00892 en un conjunto de 8 prompts de chat).

## Capacidades

- Generacion de texto autoregresiva en modo decode y prefill por lotes sobre NPU DX-M1.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5-2B (no se detallan capacidades especificas en la informacion disponible).
- Soporte de conversacion multi-turno mediante prompts de chat (se reporta KL/top-1 frente a FP32 sobre 298 filas de 8 prompts de chat).
- Ejecucion de 224 grafos compilados: decode y prefill por lotes.
- Tokenizacion mediante pack/tokenizer.json incluido en el repositorio.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo thinking en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia en el borde sobre NPU DX-M1: despliegue de un modelo de 2B en tarjetas M.2 DX-M1 con 1,77 GiB de memoria residente en decode, adecuado para dispositivos con restricciones de consumo y espacio.
- Asistentes locales de texto: generacion de respuestas en 16,45 tokens por segundo con 128 tokens de prompt, suficiente para chat interactivo en entornos sin GPU.
- Procesamiento por lotes en prefill: el modo prefill por lotes con S=16 (3,05 GiB de memoria) permite procesar prompts de 128 tokens con TTFT de 800,7 ms en dxm1-open 3.1.0.
- Prototipado de pipelines de IA en hardware DEEPX: uso de dx_open_vlm desde dx-open-runtime para validar flujos de inferencia antes de pasar a produccion.
- Evaluacion comparativa entre NPU: el repositorio npu-benchmarks de Xylolabs permite contrastar latencias y throughput entre aceleradores.
- Despliegue con requisitos de licencia permisiva: al heredar Apache 2.0 del modelo base, es apto para integracion comercial en productos con NPU DX-M1.

## Benchmarks y rendimiento

Medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con dx_open_vlm sobre dxm1-open 3.1.0, prompt de 128 tokens y 128 tokens de salida greedy (mediana de 10 ejecuciones):

| Metrica | Valor |
|---|---:|
| Memoria residente DX-M1 (decode) | 1,77 GiB |
| Memoria residente DX-M1 (prefill S=16) | 3,05 GiB |
| TTFT prefill por lotes (128 tokens) | 800,7 ms (dxm1-open 3.1.0) / 731,8 ms (3.0.0) |
| Velocidad de decode | 16,45 tokens/s (60,79 ms TPOT) |
| WikiText-2 KL / top-1 vs FP32 (4.088 filas) | 0,01288 / 94,30% |
| Chat KL / top-1 vs FP32 (8 prompts, 298 filas) | 0,00892 / 96,64% |
| Verificacion greedy de 33 items | 20/33 (BF16: 21/33) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 en formato M.2, con firmware 2.7.6 y conexion PCIe Gen3 x4.
- Memoria residente en la NPU: 1,77 GiB en decode; 3,05 GiB con prefill S=16.
- Host de referencia: Ryzen 5 9600X con 6 hilos (--threads 6 en el ejemplo de uso).
- No cabe en GPU consumer: el pack DXNN v9 esta compilado para NPU DX-M1 y no es ejecutable en CUDA, ROCm ni CPU convencional.
- Opciones de despliegue: dx_open_vlm del repositorio dx-open-runtime (libreria dxrt); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 800,7 ms para 128 tokens de prompt; 60,79 ms por token en decode (16,45 tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-DX-M1 | 2B | no disponible | 16,45 tokens/s en DX-M1; KL 0,01288 vs FP32 | Apache 2.0 | Hugging Face (Xylolabs) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | no disponible | Apache 2.0 | Hugging Face (Qwen) |
| Otras cuantizaciones INT8 de Qwen3.5-2B | 2B | no disponible | no disponible | Apache 2.0 | no disponible |

La comparativa se limita al modelo base y a cuantizaciones del mismo; no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: el pack solo se ejecuta en NPU DEEPX DX-M1 con dx-open-runtime; no es portable a GPU ni CPU.
- Perdida de precision por cuantizacion INT8: la verificacion greedy de 33 items obtiene 20/33 frente a 21/33 en BF16, y el top-1 frente a FP32 es del 94,30% en WikiText-2.
- Riesgo de alucinacion inherente al modelo base de 2B; no se documentan mitigaciones especificas.
- Longitud de contexto e idiomas soportados no disponibles en la informacion proporcionada; el ejemplo de uso emplea --ctx 320.
- Licencia Apache 2.0 heredada del modelo base; se recomienda revisar NOTICE para atribuciones.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks cruzados entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa en la informacion proporcionada)
