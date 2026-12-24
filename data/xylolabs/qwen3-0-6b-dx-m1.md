# Xylolabs/Qwen3-0.6B-DX-M1

## Resumen

Qwen3-0.6B-DX-M1 es una version cuantizada a INT8 del modelo Qwen3-0.6B de Alibaba, empaquetada por Xylolabs en formato DXNN v9 para su ejecucion en las NPU DEEPX DX-M1. El paquete incluye 243 grafos de prefill y decode que se ejecutan en la NPU, mientras que el host (CPU) se encarga de las embeddings, las normalizaciones, el RoPE, la atencion y el muestreo.

El modelo resuelve un problema muy concreto: desplegar un LLM de 0.6B parametros en hardware de borde con NPU dedicada (DX-M1 en formato M.2), con un consumo de memoria en NPU de solo 0.57 GiB y una velocidad de decodificacion de 42.28 tokens por segundo en un Ryzen 5 9600X. Es relevante porque permite ejecutar generacion de texto en dispositivos embebidos con requisitos de latencia y potencia acotados, usando un runtime abierto (dx-open-runtime) y manteniendo la licencia Apache 2.0 del modelo base.

El repositorio ocupa 1.4 GB e incluye el pack de pesos, los grafos de decode, los grafos de prefill con S=16 y el tokenizador. La fecha de creacion es el 14 de diciembre de 2026 y la ultima actualizacion el 23 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) cuantizado a INT8, empaquetado en DXNN v9 para NPU DX-M1 |
| Parametros totales | 0.6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no especificada en el pack; el ejemplo de uso emplea `--ctx 512` |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | no disponibles (heredados del modelo base Qwen3-0.6B) |
| Licencia | Apache 2.0 |
| Formato de pesos | DXNN v9 (pack propietario de DEEPX); tokenizador en JSON |
| Libreria de inferencia | dxrt / dx-open-runtime |
| Hardware objetivo | NPU DEEPX DX-M1 (M.2, PCIe 3.0 x4) |
| Memoria en NPU | 0.57 GiB (grafos S=16 compartiendo pesos de decode); grafos en disco: 0.97 GiB |

## Arquitectura y entrenamiento

El modelo base es Qwen3-0.6B, un transformer denso de aproximadamente 0.6 mil millones de parametros. Sobre el se ha aplicado una cuantizacion a INT8 y un empaquetado especifico para la NPU DEEPX DX-M1 en formato DXNN v9. El pack contiene 243 grafos de prefill y decode que se ejecutan en la NPU; el host se encarga de las operaciones que no se descargan a la NPU: embeddings, normalizaciones, RoPE, atencion y muestreo.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la documentacion proporcionada. Tampoco se detalla el metodo exacto de cuantizacion (por ejemplo, si se empleo GPTQ, AWQ o calibracion propia) mas alla de la etiqueta `int8` y la referencia al repositorio `tensix-bfp-gptq` en los enlaces del autor. La innovacion tecnica principal del pack es la division de trabajo NPU/host y el uso de grafos de prompt compartidos con los pesos de decode para reducir el uso de memoria en la NPU.

## Capacidades

- Generacion de texto autoregresiva con el modelo base Qwen3-0.6B.
- Razonamiento y codigo heredados del modelo base (capacidades de Qwen3-0.6B).
- Etiquetas think del modelo base Qwen3 (modo de razonamiento), segun la model card del modelo original.
- Ejecucion de prefill y decode en NPU DX-M1 con grafos optimizados.
- Soporte de multiples tamanos de prompt mediante grafos de prefill S=16.
- Tokenizacion compatible con el tokenizador de Qwen3 (JSON incluido en el pack).
- Inferencia con muestreo greedy y control de contexto mediante `--ctx`.
- No se documentan capacidades de tool calling, agentes, vision o audio en la informacion disponible.

## Casos de uso

- Asistentes de texto en dispositivos de borde: el modelo se ejecuta en una NPU DX-M1 en formato M.2 con 0.57 GiB de memoria, lo que permite integrar generacion de texto en equipos industriales, kioscos o dispositivos IoT con restricciones de potencia.
- Generacion de respuestas en tiempo real con baja latencia: con 300.6 ms de TTFT para 128 tokens de prompt y 42.28 tokens por segundo en decode, es adecuado para interfaces conversacionales donde la respuesta debe empezar en menos de medio segundo.
- Clasificacion y resumen de textos cortos en el borde: el modelo cabe en memoria de un sistema embebido y puede resumir o etiquetar entradas de sensores, registros o mensajes sin enviar datos a la nube.
- Prototipado rapido de aplicaciones LLM en NPU: el runtime abierto `dx-open-runtime` y los grafos incluidos permiten validar pipelines de inferencia en DX-M1 sin compilar el modelo desde cero.
- Educacion e investigacion en hardware de IA: el pack sirve para estudiar tecnicas de cuantizacion INT8 y particionado NPU/host en modelos de 0.6B, con metricas de KL y top-1 publicadas frente a FP32.
- Generacion de codigo asistida en entornos locales sin GPU: el modelo base Qwen3-0.6B tiene capacidades de codigo; en una NPU de bajo consumo puede ofrecer autocompletado o explicaciones de fragmentos de codigo en estaciones de trabajo sin GPU dedicada.
- Pruebas de conformidad y reproducibilidad: los benchmarks publicados (KL de WikiText-2, KL de chat, verificacion de respuestas greedy) permiten usar el pack como referencia para validar otras implementaciones de cuantizacion.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, medidos en una DX-M1 M.2 (PCIe 3.0 x4) sobre Ryzen 5 9600X con `dxm1-open 3.2.2`, prompt de 128 tokens y 128 tokens greedy (media de 6 ejecuciones, firmware 2.8.1, `dx-open-runtime` v0.5.0). Las metricas de KL y de respuestas usan firmware 2.7.6 y commit `84364fd`.

| Metrica | Valor |
|---|---|
| Memoria en NPU | 0.57 GiB (grafos S=16 compartiendo pesos de decode; grafos en disco 0.97 GiB) |
| TTFT de prefill (128 tokens) | 300.6 ms |
| Velocidad de decode | 42.28 tok/s (23.65 ms por token, TPOT) |
| KL en WikiText-2 vs FP32 (4,088 filas) | 0.01499 |
| Top-1 en WikiText-2 vs FP32 | 93.32% |
| KL en chat vs FP32 (312 filas) | 0.03602 |
| Top-1 en chat vs FP32 | 92.95% |
| Verificacion de respuestas greedy | 22/33 (BF16: 21/33) |

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU obligatoria: DEEPX DX-M1 (formato M.2, PCIe 3.0 x4). El pack no esta disenado para ejecutarse en GPU o CPU generica.
- Memoria en NPU: 0.57 GiB con los grafos de prefill S=16 compartiendo pesos con decode; los grafos ocupan 0.97 GiB en disco.
- CPU de host: se ha validado con Ryzen 5 9600X; el ejemplo de uso emplea `--threads 6`.
- Almacenamiento: el repositorio ocupa 1.4 GB.
- No cabe en GPUs de consumo (RTX 4090, etc.) en este formato: requiere la NPU DX-M1 y el runtime `dx-open-runtime`.
- Despliegue: `dx_open_llm` del repositorio `dx-open-runtime` (v0.1.2 o posterior; el benchmark usa v0.5.0), compilado con Cargo.
- Dependencias: `tokenizers<1` para Python (codificacion de prompts), `hf download` para obtener el pack.
- Latencia y throughput: 300.6 ms de TTFT para 128 tokens y 42.28 tok/s de decode; TPOT de 23.65 ms.
- No se documentan opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI) para este formato DXNN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-DX-M1 | 0.6B | no especificado en el pack | NPU DEEPX DX-M1 | Apache 2.0 | HF (Xylolabs) |
| Qwen/Qwen3-0.6B (base) | 0.6B | no disponible en la informacion | GPU/CPU genericos | Apache 2.0 | HF (Qwen) |
| Qwen3-0.6B en GGUF (cuantizacion comunitaria) | 0.6B | no disponible en la informacion | CPU/GPU con llama.cpp | Apache 2.0 | Comunitario en HF |
| Otros packs DXNN para DX-M1 de Xylolabs | no disponible | no disponible | NPU DEEPX DX-M1 | Apache 2.0 | HF (Xylolabs) |

La comparativa se limita a modelos del mismo tamano y al mismo hardware objetivo. No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada, por lo que no se comparan cifras de benchmarks.

## Limitaciones y advertencias

- Dependencia de hardware propietario: el pack solo funciona en NPU DEEPX DX-M1 con el runtime `dx-open-runtime`; no es portable a GPU ni a CPU sin reconversion.
- Cuantizacion INT8: la precision se reduce respecto a FP32/BF16. Los datos publicados muestran una caida de top-1 de aproximadamente 6.7 puntos en WikiText-2 y 7.05 puntos en chat frente a FP32, y KL de 0.015 y 0.036 respectivamente.
- Riesgo de alucinacion: como todo LLM de 0.6B parametros, el modelo base tiene una capacidad limitada de conocimiento factual y puede generar contenido incorrecto; la cuantizacion puede agravar este efecto.
- Contexto limitado: el ejemplo de uso configura `--ctx 512`; no se especifica si el pack soporta contextos mas largos.
- Idiomas: no se detallan los idiomas soportados en la informacion del pack; se heredan del modelo base Qwen3-0.6B.
- Licencia: Apache 2.0, compatible con uso comercial, pero se debe consultar el archivo NOTICE y respetar las marcas registradas de DEEPX Co., Ltd.
- Proyecto comunitario: la model card indica que es un proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion por terceros.
- El pipeline no esta especificado en Hugging Face, por lo que las herramientas automaticas de la plataforma no reconocen el formato DXNN.
- Dependencia de versiones concretas del firmware (2.8.1 para benchmarks de velocidad, 2.7.6 para KL) y del runtime (v0.5.0); cambios de version pueden alterar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-DX-M1
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks cruzados entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (referenciado en los assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, ruta relativa al repositorio de Hugging Face)
