# Xylolabs/Qwen2.5-Math-1.5B-Instruct-DEEPX

## Resumen

Qwen2.5-Math-1.5B-Instruct-DEEPX es una version cuantizada a 8 bits del modelo Qwen/Qwen2.5-Math-1.5B-Instruct, empaquetada por Xylolabs en forma de grafos DXNN completos para la NPU DEEPX DX-M1. No es un modelo nuevo: es una distribucion de inferencia optimizada para hardware de borde, con 48 grafos (capa `l00_qkv`, 28 bloques transformer fusionados y 19 fragmentos de LM-head) que permanecen residentes en 1,45 GiB de DRAM de la NPU sin intercambio de bancos de memoria.

El modelo base es un transformer denso de 1.500 millones de parametros especializado en matematicas, desarrollado por el equipo Qwen de Alibaba. Su relevancia actual reside en que demuestra que un modelo de razonamiento matematico de 1,5B puede ejecutarse de forma autonoma en una NPU de bajo consumo (DX-M1 en formato M.2, PCIe 3.0 x4) a mas de 21 tokens por segundo, con una fidelidad numerica frente a FP32 muy alta en prompts matematicos (KL de 0,0002 y coseno de 0,99999).

La ficha describe tanto las caracteristicas del empaquetado DEEPX como las del modelo base, indicando explicitamente cuando un dato no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), cuantizado a 8 bits en grafos DXNN |
| Parametros totales | 1.500 millones (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea `--ctx 512`) |
| Tipos de cuantizacion | 8 bits (DXNN); KV cache en FP32 o int8 |
| Idiomas soportados | Ingles y chino (el modelo base esta orientado a problemas matematicos en EN/ZH); no disponible el detalle del empaquetado |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (libreria `dxrt`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-Math-1.5B-Instruct es un transformer denso de la familia Qwen2, con 1.500 millones de parametros, afinado para instrucciones y especializado en resolucion de problemas matematicos. Soporta dos modos de razonamiento: Chain-of-Thought (CoT) y Tool-Integrated Reasoning (TIR), que permite delegar calculos precisos a herramientas externas (por ejemplo, interpretes de Python) para tareas como raices de ecuaciones cuadraticas o calculo de valores propios. El modelo fue entrenado y ajustado por el equipo Qwen de Alibaba; no se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

El empaquetado DEEPX no modifica la arquitectura: divide el modelo en 48 grafos DXNN (una capa QKV inicial, 28 bloques transformer fusionados y 19 fragmentos de LM-head) cuantizados a 8 bits, que se cargan en la NPU DX-M1 en 1,04-1,11 segundos y ocupan 1,45 GiB de DRAM. El runtime `dx-open-runtime` (binario `dx_open_llm`, commit `d4af7ab3` o posterior) ofrece opciones como `--fast`, `--spin-us`, `--async-reap` y `--kv-dtype int8` para ajustar latencia y precision. La evaluacion en silicio real reporta una divergencia KL de 0,0543 y coseno de 0,9691 frente a FP32 en un conjunto general de 8 prompts EN/KO, y valores de 0,0002 y 0,00001 en prompts matematicos.

## Capacidades

- Generacion de texto orientada a resolucion de problemas matematicos en ingles y chino.
- Razonamiento paso a paso mediante Chain-of-Thought (CoT).
- Razonamiento integrado con herramientas (TIR): el modelo puede emitir llamadas a un interprete para calculos simbolicos o numericos precisos.
- Ajuste a instrucciones (variante Instruct).
- Inferencia en NPU de borde DEEPX DX-M1 con grafos residentes en memoria, sin intercambio de bancos.
- Soporte de KV cache en FP32 o int8 para ajustar precision y velocidad.
- No se documentan capacidades de vision, audio, agentes multi-paso ni tool calling generico fuera del esquema TIR del modelo base.

## Casos de uso

- Tutoria matematica en dispositivos de borde: el modelo puede resolver problemas de algebra, calculo y aritmetica en local sobre una NPU DX-M1 de bajo consumo, sin depender de la nube, usando CoT para explicar el procedimiento paso a paso.
- Asistencia en calculo simbolico y numerico: mediante TIR, el modelo puede delegar operaciones exactas (raices, valores propios, integrales) a un interprete Python y devolver la solucion con el razonamiento intermedio.
- Evaluacion de pipelines de cuantizacion: los grafos DXNN y las metricas KL/coseno publicadas permiten usar este paquete como referencia para validar la fidelidad de otras cuantizaciones a 8 bits en la misma NPU.
- Integracion en sistemas embebidos educativos: con 1,45 GiB de DRAM en NPU y 21-22 tokens por segundo, el modelo cabe en placas M.2 y puede alimentar asistentes de ejercicios matematicos en aulas o laboratorios.
- Generacion de explicaciones de soluciones: el modelo puede convertir un enunciado en una solucion comentada en ingles o chino, util para material didactico.
- Prototipado de inferencia en hardware DEEPX: el runtime `dx_open_llm` permite medir latencia y throughput reales (46 ms por token) antes de desplegar modelos mayores de la misma familia.

## Benchmarks y rendimiento

Datos medidos por el autor del empaquetado en una DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X, prompt WikiText-2 de 128 tokens y 128 tokens greedy, mediana de 3 ejecuciones en frio a 57-63 C. La precision se mide frente a PyTorch FP32.

| Metrica | Valor |
|---|---|
| Decode (`--fast --spin-us 2000`, KV FP32) | 21,45 tok/s (46,6 ms/tok) |
| Decode (`--async-reap`, bit-exacto vs KV FP32) | 21,71 tok/s (46,1 ms/tok) |
| Decode (`--kv-dtype int8`) | 22,05 tok/s (45,4 ms/tok) |
| Huella en NPU | 1,45 GiB (48 grafos, carga de 1,04-1,11 s) |
| KL / coseno / top-1 en silicio (8 prompts) | 0,0543 / 0,9691 / 7 de 8 |
| KL / coseno en prompts matematicos | 0,0002 / 0,00001 |
| Aciertos en 33 items EN/KO | 4/33 (FP32: 4/33, sin perdidas) |

En el modelo base, la model card de Qwen indica que Qwen2.5-Math-1.5B-Instruct alcanza 79,7 en el benchmark MATH usando TIR. No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K para este empaquetado.

## Requisitos de hardware

- VRAM/DRAM de NPU: 1,45 GiB para los 48 grafos DXNN residentes; no requiere GPU dedicada.
- Hardware objetivo: NPU DEEPX DX-M1 en formato M.2 con enlace PCIe 3.0 x4.
- Host de referencia: Ryzen 5 9600X con Linux y driver `dxm1-open`.
- No cabe en GPU consumer ni en GPU de datacenter: los pesos estan en formato DXNN, no en safetensors ni GGUF.
- Despliegue: runtime `dx-open-runtime` (binario `dx_open_llm`, Rust, commit `d4af7ab3` o posterior) y driver `dx-open-driver`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 46,1-46,6 ms por token en decodificacion, 21,45-22,05 tok/s segun configuracion; carga de grafos en 1,04-1,11 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Math-1.5B-Instruct-DEEPX | 1,5B | No disponible | Matematicas, NPU DEEPX DX-M1 | Apache 2.0 | Hugging Face (formato DXNN) |
| Qwen2.5-Math-1.5B-Instruct | 1,5B | No disponible | Matematicas, GPU/CPU | Apache 2.0 | Hugging Face (safetensors) |
| Qwen2.5-Math-7B-Instruct | 7B | No disponible | Matematicas, mayor precision (85,3 en MATH con TIR) | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-72B-Instruct | 72B | No disponible | Matematicas, maxima precision (87,8 en MATH con TIR) | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Qwen2.5-Math porque la informacion proporcionada no incluye otros modelos comparables en el mismo formato de NPU.

## Limitaciones y advertencias

- Modelo especializado: la model card de Qwen advierte explicitamente de que Qwen2.5-Math esta pensado para problemas matematicos en ingles y chino mediante CoT y TIR, y no se recomienda para otras tareas. En el conjunto general EN/KO de 33 items solo acierta 4, igual que FP32, lo que refleja la naturaleza del checkpoint base.
- Idiomas: el soporte se limita a ingles y chino; no hay datos de rendimiento en castellano.
- Dependencia de hardware: los pesos solo son utilizables con la NPU DEEPX DX-M1 y el runtime `dx-open-runtime`; no hay conversion documentada a GGUF ni a safetensors.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente y no esta afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- Riesgo de alucinacion: como cualquier LLM de 1,5B, puede producir razonamientos plausibles pero incorrectos; el modo TIR mitiga errores de calculo pero no los elimina.
- Longitud de contexto: no se especifica en la informacion disponible; el ejemplo de uso emplea `--ctx 512`, por lo que contextos mayores requieren verificacion.
- Fidelidad de cuantizacion: las metricas KL/coseno son buenas en prompts matematicos pero notablemente peores en prompts generales (KL 0,0543), lo que refuerza la recomendacion de uso exclusivamente matematico.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Math-1.5B-Instruct-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct
- Repositorio del modelo base: https://github.com/QwenLM/Qwen2.5-Math
- Blog de Qwen2.5-Math: https://qwenlm.github.io/blog/qwen2.5-math/
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper de referencia (arxiv:2409.12122): https://arxiv.org/abs/2409.12122
- Documentacion de requisitos y rendimiento de Qwen2: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
