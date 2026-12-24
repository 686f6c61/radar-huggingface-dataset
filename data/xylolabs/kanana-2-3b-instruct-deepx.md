# Xylolabs/kanana-2-3b-instruct-DEEPX

## Resumen

kanana-2-3b-instruct-DEEPX es una distribucion cuantizada a 8 bits (W8) del modelo kakaocorp/kanana-2-3b-instruct, desarrollada por Xylolabs y empaquetada como grafos DXNN para la NPU DEEPX DX-M1. El modelo base es el SLM de 3B parametros de Kakao (serie Kanana-2), entrenado desde cero en clusters de TPU y ajustado posteriormente con supervised fine-tuning y reinforcement learning para tareas de instrucciones y razonamiento. Esta variante concreta no es un modelo nuevo, sino una conversion de pesos a 8 bits que permite ejecutar el 3B instruct en hardware edge dedicado en lugar de GPU.

La relevancia de esta ficha es practica: demuestra un caso real de despliegue de un SLM de 3B en una NPU de bajo consumo (tarjeta M.2, PCIe 3.0 x4), con todos los grafos residentes en 2.98 GiB de DRAM de la NPU. El repo pesa 3.9 GB y contiene 49 grafos DXNN. En las mediciones publicadas por el autor, el modelo alcanza 11.23 tokens/s en decodificacion y un TTFT de 9.76 s para un prompt de 128 tokens, con una fidelidad respecto al modelo FP32 de referencia de WikiText-2 KL 0.0011 y top-1 del 98.0%.

Conviene remarcar que el modelo esta pensado para entornos Linux con el runtime dx-open-runtime y el driver dxm1-open; no es un artefacto GGUF ni safetensors generico para vLLM o llama.cpp, y la licencia Kanana Open License impone restricciones comerciales relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Kanana-2-3B; grafos DXNN para NPU DX-M1) |
| Parametros totales | 3B (segun el modelo base kakaocorp/kanana-2-3b-instruct) |
| Parametros activos | no es MoE; no disponible |
| Longitud de contexto | Hasta 32K segun la serie Kanana-2 (SWA en 1.3B); en la demo de la NPU se usa `--ctx 512` |
| Tipos de cuantizacion | W8 (8-bit weight), grafos DXNN; KV cache FP32 o int8 en runtime |
| Idiomas soportados | No disponibles en los metadatos; los benchmarks incluyen prompts en ingles y coreano (33 EN+KO) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | Grafos DXNN (formato propietario de DEEPX) + pack; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Kanana-2-3B fue preentrenado desde cero por Kakao en clusters de TPU y posteriormente ajustado mediante supervised fine-tuning y reinforcement learning para mejorar el seguimiento de instrucciones y el razonamiento. La serie Kanana-2 incluye variantes de 3B, 1.3B y 0.9B; la 1.3B se obtiene mediante un pipeline de cascade pruning y distillation, y adopta Sliding Window Attention (SWA) con un layout hibrido 3:1 de capas SWA y capas de atencion completa, con ventana de 1024 tokens y YaRN aplicado a las capas de atencion completa. Esta info de SWA se describe para la serie y, en particular, para la variante 1.3B; para el 3B en NPU no se detalla si conserva ese layout.

La innovacion de este artefacto DEEPX es la compilacion del modelo a 49 grafos DXNN con pesos de 8 bits, ejecutables de forma residente en 2.98 GiB de DRAM de la NPU DX-M1. La inferencia se realiza con `dx_open_llm` (repo dx-open-runtime, version v0.5.0), sobre Linux y con el driver dxm1-open. El autor publica metricas de fidelidad frente a PyTorch FP32: WikiText-2 KL 0.0011 y top-1 98.0% (4.088 filas), y chat KL 0.0036 y top-1 97.9% (285 filas). No se indica composicion detallada del dataset de entrenamiento del base ni si hubo DPO, RLHF o solo RL generico; esa informacion no esta disponible en la documentacion proporcionada. Kakao indica que no se usaron datos de usuarios de Kakao en preentrenamiento ni postentrenamiento.

## Capacidades

- Generacion de texto en modo instruct (chat) y respuestas a instrucciones multi-turno.
- Razonamiento e instrucciones complejas gracias al postentrenamiento con SFT y RL del modelo base.
- Capacidad multilingue: en los benchmarks del autor se evaluan 33 prompts en ingles y coreano con 27/33 aciertos, identico al FP32.
- Ejecucion en NPU edge (DX-M1) con todos los grafos residentes en DRAM, sin intercambio a host durante la decodificacion.
- Soporte de KV cache en FP32 y en int8 (opciones `--async-reap` y `--kv-dtype int8` en el runtime).
- Soporte de contexto variable en runtime (`--ctx`), con ejemplo de 512 tokens en la demo; la serie Kanana-2 anuncia hasta 32K en 1.3B.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en dispositivo edge: el modelo puede ejecutar chat en una NPU DX-M1 de bajo consumo con 2.98 GiB de DRAM, util para cajas, kioscos o equipos industriales donde no hay GPU.
- Procesamiento de texto en local para privacidad: al ejecutarse en hardware embebido sin llamadas a la nube, encaja en aplicaciones con requisitos de confidencialidad, siempre que se respete la licencia.
- Evaluacion y prototipado de pipelines con dx-open-runtime: util para desarrolladores que quieran medir latencia, TTFT y fidelidad de cuantizacion W8 frente a FP32 en su propio hardware.
- Clasificacion y resumen de documentos cortos: con 512-1024 tokens de contexto en la configuracion de demo, puede resumir tickets, correos o notas tecnicas en tiempo casi interactivo.
- Traduccion o generacion EN/KO en dispositivos: los 33 prompts EN+KO muestran cobertura bilingue; sirve para interfaces en ingles y coreano en hardware empotrado.
- Benchmarking de compilacion DXNN: util como referencia para validar el pipeline de conversion de un modelo de 3B a NPU y comparar metricas KL/top-1 frente a PyTorch.
- Investigacion sobre SLMs en edge: permite reproducir el estudio de fidelidad de cuantizacion W8 con `dx_open_llm` y analizar el impacto de KV int8 en la calidad.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en una tarjeta DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6) con host Ryzen 5 9600X (B850, 2x32 GB DDR5-5200, NVMe), `dxm1-open 3.2.2` y `dx_open_llm d4af7ab3`, batch 1, prompt de 128 tokens, 128 tokens greedy (`--fast --spin-us 2000`, mediana de 3 ejecuciones en frio a 56-62 C). La precision se mide frente a PyTorch FP32; KL y top-1 de WikiText-2 y chat se midieron con firmware 2.8.1 y `dx_open_llm v0.5.0`.

| Metrica | Valor |
|---|---:|
| Decode (`--fast --spin-us 2000`, KV FP32) | 11.23 tok/s (89.1 ms/tok) |
| Decode (`--async-reap`, mismos tokens que KV FP32) | 11.00 tok/s (90.9 ms/tok) |
| Decode (`--kv-dtype int8`, primeros 9/128 tokens coinciden con KV FP32) | 11.14 tok/s (89.8 ms/tok) |
| TTFT (prompt de 128 tokens, KV FP32 serial) | 9.76 s |
| Huella en NPU | 2.98 GiB (49 grafos, carga 1.95-2.01 s) |
| Answer check (33 prompts EN+KO) | 27/33 (identico a FP32: 27/33) |
| WikiText-2 KL / top-1 (4.088 filas) | 0.0011 / 98.0% |
| Chat KL / top-1 (285 filas) | 0.0036 / 97.9% |

No se publican resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son de fidelidad y latencia frente a FP32.

## Requisitos de hardware

- NPU: DEEPX DX-M1 (tarjeta M.2, PCIe 3.0 x4, 8 GT/s, firmware 2.7.6 o 2.8.1 segun metrica). Todos los grafos residentes en 2.98 GiB de DRAM de la NPU.
- Host de referencia: Ryzen 5 9600X, placa B850, 2x32 GB DDR5-5200, NVMe; no se especifica minimo de RAM, pero el repo ocupa 3.9 GB en disco.
- Software: Linux, driver dxm1-open, runtime dx-open-runtime v0.5.0 (binario `dx_open_llm` compilado con cargo, Rust) y `dxm1-open 3.2.2` en las mediciones.
- GPU: no aplica; el artefacto esta compilado para NPU DX-M1, no para CUDA.
- No cabe en GPU consumer porque no esta en formato GGUF/safetensors para CUDA; la ejecucion en consumer GPU no esta soportada por este artefacto.
- Despliegue: `hf download`, compilacion de `dx_open_llm` y ejecucion con flags `--pack`, `--graphs`, `--ids`, `--ctx`, `--max-new`, `--fast`, `--spin-us`, `--output`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: 11.23 tok/s en decode, 89.1 ms/tok y TTFT de 9.76 s para prompt de 128 tokens en la configuracion medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Comentarios |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-DEEPX (este) | 3B | Hasta 32K en la serie (demo con 512) | DXNN / NPU DX-M1 | kanana-open-license | Conversion W8 de comunidad; 2.98 GiB en NPU, 11.23 tok/s |
| kakaocorp/kanana-2-3b-instruct | 3B | Hasta 32K en la serie | Pesos HF para GPU/CPU | kanana-open-license | Modelo base instruct original de Kakao; sin cuantizar |
| kakaocorp/kanana-2-1.3b-instruct | 1.3B | Hasta 32K (SWA + YaRN) | Pesos HF | kanana-open-license | Derivado por cascade pruning y distillation; pensado para on-device |
| Otros SLM 3B (p. ej. Qwen2.5-3B-Instruct) | 3B | 32K | Safetensors, GGUF, AWQ, etc. | Apache 2.0 / Qwen | Ecosistema amplio en llama.cpp, vLLM, Ollama; comparativa cuantitativa no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- El artefacto depende de hardware y software muy concretos (NPU DX-M1, driver dxm1-open, runtime dx-open-runtime v0.5.0 en Linux); no funciona en GPU, macOS ni Windows segun la documentacion disponible.
- La cuantizacion W8 puede introducir divergencias en generaciones largas: con KV int8 solo coinciden los primeros 9 de 128 tokens con KV FP32.
- El contexto practico en la demo es 512 tokens; aunque la serie Kanana-2 anuncia 32K, no se aportan mediciones de NPU a esa longitud.
- Los idiomas soportados no estan declarados en metadatos; la evidencia publica se limita a prompts en ingles y coreano (33).
- Riesgo de alucinacion propio de un SLM de 3B; no se han publicado evaluaciones de seguridad ni tasas de alucionacion.
- Licencia: Kanana Open License. Uso permitido para desarrollo y servicios propios; ofrecer o revender via API/cloud, integrar en soluciones on-premise o embebido en dispositivos de terceros requiere licencia comercial separada de Kakao Corp. Ademas debe cumplirse la guia de IA responsable de Kakao.
- El proyecto es una iniciativa comunitaria independiente no afiliada a DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- Algunas medidas (WikiText-2, chat KL) se tomaron con firmware 2.8.1 y runtime v0.5.0, distintas de las condiciones del benchmark de decode (firmware 2.7.6, runtime d4af7ab3), por lo que no son directamente comparables entre si.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-DEEPX
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct/tree/6a5d7889964c4c590299d16e309eabab1f73f8a9
- Coleccion Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog de Kakao: https://tech.kakao.com/posts/826
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repo de herramientas asociado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metricas completas (BENCHMARKS.md) y licencia (LICENSE, NOTICE) dentro del repositorio de Hugging Face.
