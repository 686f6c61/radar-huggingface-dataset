# Xylolabs/Qwen3-4B-DX-M1

## Resumen

Xylolabs/Qwen3-4B-DX-M1 es un empaquetado en formato DXNN v9 con cuantizacion INT8 de Qwen/Qwen3-4B, publicado por Xylolabs para su ejecucion en el acelerador NPU de borde DEEPX DX-M1 mediante el runtime de codigo abierto dx-open-runtime (libreria dxrt). No es un modelo nuevo a nivel de arquitectura, sino una cuantizacion y compilacion de grafos especifica para hardware: el paquete incluye grafos de decodificacion, grafos de prefill y el tokenizer, pensados para inferencia de borde con memoria de tarjeta limitada.

El modelo base Qwen3-4B es un transformer denso de 4.000 millones de parametros de la familia Qwen3, con soporte de modo de razonamiento (etiquetas think) y contexto largo. Este empaquetado prioriza la eficiencia en la NPU DX-M1: el build principal ocupa 3,76 GiB en memoria de tarjeta con grafos de decodificacion en 8 bits, y existe una variante `t6/` que ocupa 2,83 GiB en su mayoria en 6 bits y decodifica aproximadamente un 40 % mas rapido (11,1 tokens/s frente a 7,9 tokens/s) a cambio de algo mas de perdida de fidelidad frente al modelo FP32.

Es relevante ahora porque demuestra la viabilidad de ejecutar un LLM de 4B con calidad cercana al original (KL de 0,0096 frente al FP32 en WikiText-2 y 96,5 % de acierto top-1) en hardware de borde de bajo consumo, con soporte de licencia Apache 2.0 y con el runtime publico en GitHub, lo que abre la puerta a despliegues locales sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B de Qwen); empaquetado DXNN v9 con grafos de prefill y decodificacion compilados para DEEPX DX-M1 |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | El ejemplo de uso emplea `--ctx 512`; longitud maxima nativa no especificada en la informacion proporcionada (modelo base Qwen3-4B) |
| Tipos de cuantizacion | INT8 (build principal); variante `t6/` en su mayoria 6 bits (2,83 GiB); comparativa contra BF16/FP32 del modelo base |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 (los pesos permanecen bajo la licencia upstream de Qwen/Qwen3-4B) |
| Formato de pesos | DXNN v9 (libreria dxrt, runtime dx-open-runtime); no GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B, un transformer denso autoregresivo de 4.000 millones de parametros. Este repositorio no reentrena el modelo: lo compila en formato DXNN v9 para la NPU DEEPX DX-M1, con un paquete que contiene `pack/`, `graphs/`, grafos de prefill (`prefill_s16`) y el tokenizer (`pack/tokenizer.json`). La cuantizacion es INT8 en el build principal y mixta, mayoritariamente 6 bits, en la variante `t6/`, que sacrifica parte de la fidelidad (KL de 0,0296 en WikiText-2 frente a 0,0096 del build principal) a cambio de mayor velocidad de decodificacion.

Los datos de entrenamiento del modelo base no se detallan en la informacion proporcionada. La model card si documenta la evaluacion de fidelidad de la cuantizacion: KL y top-1 medidos contra el modelo FP32 sobre 4.088 filas de WikiText-2 y 314 filas de chat, con resultados de 0,0096 / 96,5 % en WikiText-2 y 0,0123 / 95,2 % en chat para el build principal (firmware 2.7.6). El runtime dx-open-runtime se distribuye en versiones v0.5.0 y v0.6.0 (esta ultima obligatoria para la variante `t6/`, ya que las versiones v0.1.2 a v0.5.0 pueden generar texto incorrecto en ese camino).

## Capacidades

- Generacion de texto en streaming con prefill explicito y decodificacion en la NPU DX-M1.
- Soporte de plantilla de chat del modelo Qwen3 para responder como asistente conversacional.
- Modo de razonamiento del modelo base Qwen3 (etiquetas think) y codigo y matematicas heredados del modelo base.
- Ejecucion con ventana de contexto configurable via `--ctx` (512 en el ejemplo) y numero de tokens nuevos via `--max-new`.
- Inferencia en hardware de borde sin GPU, con grafos precompilados por el vendedor.
- Funcionamiento con dos configuraciones de memoria: build principal (8 bits) y `t6/` (6 bits, sin swap de memoria de tarjeta tras el primer token).
- Sin capacidades de vision, audio ni tool calling documentadas en la informacion proporcionada.

## Casos de uso

- Asistentes locales en dispositivos de borde: un asistente conversacional offline sobre un mini-PC con NPU DX-M1, usando la plantilla de chat y grafos precompilados, con un TTFT de aproximadamente 1,4 s y decodificacion de 7,9-11,1 tokens/s.
- Procesamiento de texto en kioscos o terminales industriales: resumenes y clasificacion de tickets o incidencias con contexto corto (por ejemplo, 512 tokens), aprovechando el bajo consumo y la ausencia de GPU.
- Generacion de codigo en entornos air-gapped: sustitucion de lineas o explicacion de fragmentos con el modelo Qwen3-4B cuantizado, ejecutando el binario `dx_open_llm` compilado en Rust sin dependencias de nube.
- Evaluacion y benchmarking de cuantizacion: usar el build principal frente a `t6/` para medir el compromiso entre velocidad y fidelidad (KL y top-1) con el script de benchmark reproducible en BENCHMARKS.md.
- Prototipado de inferencia en NPU en investigacion: validar arquitecturas de runtime y compilacion DXNN usando un modelo Qwen3-4B como referencia reproducible y de peso moderado.
- Integracion en pipelines industriales donde el determinismo importa: decodificacion greedy con `--fast --fast-math` y numero de hilos y spin fijados, para obtener latencias estables en produccion.

## Benchmarks y rendimiento

Mediciones del autor en DEEPX DX-M1 M.2 (PCIe 3.0 x4) con Ryzen 5 9600X, `dxm1-open 3.2.2`, prompt de 128 tokens, 128 tokens greedy y temperatura <= 70 °C. KL y top-1 frente al modelo FP32 en 4.088 filas de WikiText-2 y 314 filas de chat (firmware 2.7.6). La columna `t6/` corresponde a firmware 2.8.1 y `dx_open_llm` v0.6.0; el build principal a firmware 2.7.6.

| Metrica | Build principal | `t6/` |
|---|---:|---:|
| Decode | 7,9 tokens/s (125,9 ms) | 11,1 tokens/s (89,9 ms) |
| Tiempo al primer token | 1,4 s | 1,6 s |
| WikiText-2 KL / top-1 | 0,0096 / 96,5 % | 0,0296 / 93,0 % |
| Chat KL / top-1 | 0,0123 / 95,2 % | 0,0204 / 93,3 % |
| Respuestas correctas (BF16: 29/33) | 29/33 | 29/33 |
| Memoria de tarjeta, grafos de decode | 3,76 GiB, 8 bits | 2,83 GiB, mayoritariamente 6 bits |
| Memoria de tarjeta con grafos de prompt | swap tras el primer token, 3,2 s | 2,91 GiB, sin swap |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son de fidelidad y rendimiento del empaquetado cuantizado, no de capacidades del modelo base.

## Requisitos de hardware

- Hardware objetivo: NPU DEEPX DX-M1 (variante M.2, PCIe 3.0 x4). No es ejecutable directamente en GPU consumer ni en CPU sin el runtime de DEEPX.
- Memoria de tarjeta (del NPU): 3,76 GiB para el build principal con grafos de decodificacion; 2,91 GiB para la variante `t6/` incluyendo grafos de prompt.
- Plataforma de referencia: Ryzen 5 9600X para el host; 4-6 hilos y `--spin-us 2000` en el ejemplo de `t6/`.
- Compilacion del runtime: Rust con `cargo build --release --locked --manifest-path runtime/Cargo.toml`; se recomienda `dx-open-runtime` v0.5.0 para el build principal y v0.6.0 para `t6/`.
- Dependencias de cliente: Python con `tokenizers<1` para generar `prompt.ids` a partir de `pack/tokenizer.json`.
- Opciones de despliegue: binario nativo `dx_open_llm` de dx-open-runtime (no vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: 7,9 tokens/s y TTFT de 1,4 s en el build principal; 11,1 tokens/s y TTFT de 1,6 s en `t6/`, con un swap de 3,2 s tras el primer token en el build principal cuando se usan grafos de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Qwen3-4B-DEEPX (este) | 4B denso, INT8/6 bits DXNN | 512 en ejemplo | NPU DEEPX DX-M1 | 7,9-11,1 tokens/s, KL 0,0096 frente a FP32 | Apache 2.0 |
| Qwen/Qwen3-4B (base) | 4B denso, BF16/FP32 | nativo del base (no especificado aqui) | GPU o CPU | Referencia de calidad; rendimiento no indicado en la informacion disponible | Apache 2.0 |
| Empaquetados GGUF/llama.cpp de Qwen3-4B | 4B denso, INT8/4 bits | segun implementacion | CPU/GPU consumer | no disponible en la informacion proporcionada | Apache 2.0 |

La comparativa se limita al modelo base y a formatos de cuantizacion genericos porque la informacion proporcionada no incluye otros empaquetados especificos de NPU con los que confrontarlo; no hay datos de benchmarks cruzados con otras alternativas.

## Limitaciones y advertencias

- Ejecucion atada al hardware DEEPX DX-M1 y al runtime dx-open-runtime: no es un checkpoint portable ni compatible con ecosistemas como llama.cpp, vLLM u Ollama.
- En el build principal, con grafos de prompt, se produce un swap de memoria de tarjeta tras el primer token que anade 3,2 s; en recursos limitados, `t6/` es sin swap pero con peor fidelidad (KL tres veces mayor en WikiText-2).
- La variante `t6/` requiere dx-open-runtime v0.6.0 o superior; las versiones v0.1.2 a v0.5.0 pueden escribir texto incorrecto en ese camino.
- Cuantizacion INT8/6 bits frente al modelo FP32: hay perdida medible de fidelidad (96,5 % top-1 en WikiText-2 en el build principal, 93,0 % en `t6/`), aunque el acierto de respuestas se mantiene en 29/33, igual que BF16.
- El proyecto es una iniciativa comunitaria independiente: no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- Los pesos permanecen bajo la licencia upstream Apache 2.0; los cambios de empaquetado se documentan en el archivo NOTICE, por lo que conviene revisar ambos.
- Riesgos de alucinacion y sesgos: no hay documentacion al respecto en la informacion proporcionada; son los inherentes a Qwen3-4B, no evaluados aqui.
- Idiomas soportados no documentados en este repositorio; se asumen los del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio de referencia tensix-bfp-gptq (activos de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: BENCHMARKS.md, incluido en el repositorio del modelo.
- License y NOTICE, incluidos en el repositorio del modelo.
