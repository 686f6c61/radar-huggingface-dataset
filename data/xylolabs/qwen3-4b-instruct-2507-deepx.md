# Xylolabs/Qwen3-4B-Instruct-2507-DEEPX

## Resumen

Qwen3-4B-Instruct-2507-DEEPX es una distribucion cuantizada del modelo Qwen/Qwen3-4B-Instruct-2507 preparada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime abierto dx-open-runtime. No es un modelo nuevo: es una conversion del checkpoint oficial de Qwen3-4B-Instruct-2507 (commit `cdbee75f17c0`) a grafos DXNN de 6 y 8 bits, empaquetados junto con el tokenizador y los metadatos necesarios para la inferencia en hardware de borde.

El interes practico reside en que demuestra que un transformer de 4B parametros puede quedar completamente residente en la DRAM de una NPU de bajo consumo: los 56 grafos (proyeccion QKV inicial, 36 bloques transformer fusionados y 19 fragmentos de LM-head) ocupan 3,35 GiB sin intercambio de bancos de memoria. Con ello se obtienen alrededor de 9,3-9,6 tokens por segundo en una tarjeta DX-M1 M.2 sobre PCIe 3.0 x4, con una fidelidad numerica frente a PyTorch FP32 de coseno 0,9941 y KL 0,0381 en ocho prompts de prueba.

Es relevante ahora porque el ecosistema de NPUs de borde esta pasando de ejecutar modelos pequenos especializados a servir LLMs instructivos completos con ventana de contexto util, y este paquete publica tanto los grafos como el procedimiento reproducible de compilacion e inferencia en Linux.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507); grafo DXNN fusionado por bloques |
| Parametros totales | 4B (modelo base Qwen3-4B-Instruct-2507) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de uso emplea `--ctx 512` |
| Tipos de cuantizacion | Mixta 6 bits y 8 bits (grafos DXNN); KV cache en FP32 o int8 |
| Idiomas soportados | No disponible oficialmente; la verificacion de respuestas cubre ingles y coreano (EN/KO) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN propietarios del runtime dxrt (no safetensors ni GGUF); incluye `pack/tokenizer.json` |
| Libreria | dxrt |
| Tamano del repositorio | 4,4 GB |
| Huella en NPU | 3,35 GiB (56 grafos, 2,18 s de carga) |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 (commit `cdbee75f17c0`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. Xylolabs no ha reentrenado el modelo: ha realizado una cuantizacion post-entrenamiento mixta de 6 y 8 bits y ha compilado el grafo en 56 subgrafos DXNN optimizados para la NPU DX-M1. La particion incluye un grafo `l00_qkv`, 36 bloques transformer fusionados y 19 fragmentos de LM-head, todos residentes simultaneamente en 3,35 GiB de DRAM de la NPU, lo que elimina el coste de carga y descarga de pesos entre tokens.

El runtime dx-open-runtime (Rust, compilado con Cargo) expone el binario `dx_open_llm`, que acepta los grafos y el pack de tokenizador, y ofrece modos de ejecucion como `--fast`, `--spin-us`, `--async-reap` y `--kv-dtype int8`. La decodificacion es greedy en los benchmarks publicados. No se documentan en la informacion disponible detalles sobre el dataset de entrenamiento original de Qwen3-4B-Instruct-2507, el numero de tokens vistos ni si hubo etapas de RLHF o DPO; esos datos corresponden a la model card del modelo base, no a esta distribucion.

## Capacidades

- Generacion de texto autoregresiva con decodificacion greedy en los benchmarks publicados.
- Razonamiento y respuesta a instrucciones heredados de Qwen3-4B-Instruct-2507.
- Generacion de codigo y matematicas como capacidades tipicas del modelo base (no verificadas especificamente en esta cuantizacion).
- Soporte multilingue limitado a lo verificado: la prueba de respuestas cubre 33 items en ingles y coreano, con 31/33 aciertos (identico a FP32).
- Ejecucion en NPU de borde DX-M1 con todos los grafos residentes en DRAM, sin swaps.
- KV cache configurable en FP32 o int8, con modo `--async-reap` bit-exacto frente a FP32.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia de LLM en dispositivos de borde sin GPU: la NPU DX-M1 con 3,35 GiB de DRAM residente permite servir un modelo instructivo de 4B en equipos embebidos con PCIe 3.0 x4, a unos 9,3-9,6 tok/s.
- Asistentes locales en kioscos o terminales industriales: con contexto configurable (el ejemplo usa 512 tokens) y respuestas verificadas en ingles y coreano, es adecuado para dialogos cortos de atencion al usuario en entornos con requisitos de privacidad.
- Clasificacion y extraccion de informacion en flujos documentales: el modelo puede generar resumenes o campos estructurados a partir de prompts cortos, aprovechando la baja latencia por token (aproximadamente 104-107 ms/token).
- Prototipado de pipelines de IA en hardware DEEPX: los grafos DXNN y el runtime dx-open-runtime permiten validar aplicaciones antes de portar a produccion, con metricas de fidelidad frente a FP32 publicadas.
- Evaluacion de cuantizacion mixta 6/8 bits: util para investigadores que comparan perdida de calidad (KL 0,0381, coseno 0,9941) frente a FP32 en silicon real.
- Despliegue en entornos Linux con driver dxm1-open: el procedimiento de compilacion con Cargo y el binario `dx_open_llm` facilitan la integracion en imagenes de contenedor o sistemas empotrados.
- Procesamiento por lotes de prompts cortos en el borde: la carga inicial de 2,18 s y la residencia permanente de grafos favorecen cargas de trabajo repetitivas con muchas peticiones pequenas.

## Benchmarks y rendimiento

Los datos publicados por el autor, medidos en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X, prompt de 128 tokens de WikiText-2 y 128 tokens greedy, mediana de 3 ejecuciones en frio a 57-63 C:

| Metrica | Valor |
|---|---:|
| Decode (`--fast --spin-us 2000`, KV FP32) | 9,34 tok/s (107,1 ms/tok) |
| Decode (`--async-reap`, bit-exacto vs KV FP32) | 9,42 tok/s (106,2 ms/tok) |
| Decode (`--kv-dtype int8`) | 9,63 tok/s (103,9 ms/tok) |
| Huella en NPU | 3,35 GiB (56 grafos, 2,18 s de carga) |
| KL / coseno / top-5 en silicon real (8 prompts) | 0,0381 / 0,9941 / 8/8 |
| Verificacion de respuestas (33 items, EN/KO) | 31/33 (FP32: 31/33, ninguna perdida) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La comparacion de precision se realiza contra PyTorch FP32 del mismo modelo.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 en formato M.2, con 3,35 GiB de DRAM de NPU ocupados por los 56 grafos.
- Host de referencia: Ryzen 5 9600X con Linux y el driver dxm1-open; interconexion PCIe 3.0 x4.
- No cabe en GPU consumer: el formato de pesos es DXNN y depende del runtime dxrt, no de CUDA, ROCm ni Metal.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; el unico runtime documentado es dx-open-runtime (binario `dx_open_llm`).
- Latencia y throughput: aproximadamente 104-107 ms por token y 9,3-9,6 tok/s en decodificacion greedy con el host de referencia.
- Carga inicial: 2,18 s para los 56 grafos.
- Requisitos de software: Linux, Rust/Cargo para compilar dx-open-runtime (commit `d4af7ab3` o posterior) y el driver dxm1-open.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-DEEPX | 4B | No disponible (ejemplo con 512) | DXNN / dx-open-runtime (NPU DX-M1) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible en la informacion proporcionada | Safetensors / transformers, vLLM, llama.cpp | Apache 2.0 | Hugging Face, modelo base oficial |
| Otras cuantizaciones de Qwen3-4B (GGUF, AWQ, GPTQ) | 4B | Depende de la distribucion | GGUF / llama.cpp, GPU consumer | Apache 2.0 | Amplia disponibilidad comunitaria |

La comparativa se limita al modelo base y a cuantizaciones genericas, ya que no se dispone de datos de otros modelos en formato DXNN para DX-M1. Frente al modelo base en FP32, esta distribucion sacrifica precision numerica (KL 0,0381) a cambio de ejecucion en NPU de bajo consumo con grafos residentes.

## Limitaciones y advertencias

- Dependencia total del hardware DEEPX DX-M1 y del runtime dxrt/dx-open-runtime: no es portable a GPU ni a CPU sin reconvertir el modelo.
- La cuantizacion mixta 6/8 bits introduce una perdida medible frente a FP32 (KL 0,0381, coseno 0,9941); en tareas sensibles a precision puede degradar resultados.
- La verificacion de respuestas se limita a 33 items en ingles y coreano; el comportamiento en castellano no esta documentado.
- No se publican datos de sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El contexto maximo soportado no esta documentado; el ejemplo de uso emplea `--ctx 512`, lo que sugiere ventanas cortas en la configuracion de referencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia: es un artefacto reciente sin validacion comunitaria.
- La licencia Apache 2.0 se hereda del modelo base; debe revisarse el archivo NOTICE para obligaciones de atribucion.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- El procedimiento de compilacion requiere fijar un commit concreto (`d4af7ab3`) del runtime, lo que anade fragilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq (assets y referencia de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio de Hugging Face
- Licencia: LICENSE y NOTICE en el repositorio de Hugging Face
