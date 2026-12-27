# Xylolabs/Qwen3-1.7B-Mobilint-ARIES

## Resumen

Qwen3-1.7B-Mobilint-ARIES es un paquete de pesos cuantizados en formato `.mxqpack` del modelo Qwen/Qwen3-1.7B, preparado por Xylolabs para ejecutarse sobre la NPU Mobilint ARIES (MLA100) mediante la pila de software `aries-open-compiler`, `aries-open-runtime` y `aries-open-driver`. No se trata de un modelo nuevo, sino de una conversion cuantizada del Qwen3-1.7B original orientada a inferencia en hardware de aceleracion dedicada.

El repositorio ofrece varias variantes de cuantizacion (predominantemente 6 bits, mixtas 8/6, 6/4, 8 bits y 4/8 bits) con distintos compromisos entre tamano (1,63-2,38 GB), fidelidad frente al modelo FP32 (medida en divergencia KL) y velocidad de decodificacion (24,7-45,7 tok/s). La implementacion consume alrededor de 23,5-23,9 W, lo que lo hace adecuado para dispositivos con presupuesto energetico reducido.

Es relevante porque demuestra la disponibilidad de Qwen3-1.7B fuera de GPU convencionales (NPU ARIES), con datos de precision publicados (MMLU de hasta 55,6 % frente al 56,1 % del FP32 original) y una pila abierta de herramientas para su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3-1.7B), cuantizado para NPU Mobilint ARIES MLA100; detalles de la arquitectura del modelo base no disponibles en la informacion proporcionada |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B); parametros efectivos del paquete no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen3 lo soporta; cifras concretas no disponibles) |
| Tipos de cuantizacion | Pesos de 8 bits, 6 bits y 4 bits (variantes w6a16o16, w8w6a16o16, w6w4a16o16, w8a16o16, w8a8, w4a16 mixta con w8) |
| Idiomas soportados | Ingles, coreano y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (formato propio de Mobilint ARIES); no safetensors ni GGUF |
| Tamano del repo | 14,9 GB (incluye todas las variantes) |
| Libreria | `mobilint` |

## Arquitectura y entrenamiento

El modelo base es Qwen3-1.7B, el modelo de 1.700 millones de parametros de la familia Qwen3. La informacion proporcionada no detalla la arquitectura interna del modelo base (tipo de atencion, atencion lineal, decodificacion especulativa, datos de entrenamiento, uso de RLHF/DPO). Lo que si se documenta es el proceso de cuantizacion: los pesos del modelo original se convierten a representaciones enteras (4, 6 y 8 bits) y se empaquetan en ficheros `.mxqpack` mediante `aries-open-compiler` para su ejecucion en la NPU MLA100 a traves de `aries-open-runtime`.

Las variantes cuantizadas se evaluaron midiendo la divergencia KL frente al modelo FP32 original con prompts de 256 y 2.048 tokens, y el rendimiento en MMLU (1.000 preguntas). El original en FP32 obtiene 56,1 % en ese conjunto. La variante mas fiel (8/6 bits) alcanza 55,3 % de MMLU con KL de 0,0047/0,0041; la mas agresiva (6/4 bits) mantiene 54,5 % con mayor KL (0,0785/0,0664) pero llega a 45,7 tok/s.

## Capacidades

- Generacion de texto (pipeline `text-generation`).
- Razonamiento y respuesta a preguntas (verificado en MMLU con 53,3-55,6 %).
- Capacidades multilingues: ingles, coreano y otros idiomas (la version `aries-rt` >= 0.1.5 corrige la tokenizacion de tailandes, hindi y escrituras similares).
- Ejecucion sobre NPU Mobilint ARIES (MLA100) con la pila `aries-open-driver`/`aries-open-runtime`/`aries-open-compiler`.
- Funcionamiento en modo chat (`--chat` en `aries-rt`).
- Modo thinking del modelo base Qwen3: no se documenta en la model card si esta funcionalidad se preserva en las variantes cuantizadas.
- Tool calling / function calling: no disponible en la informacion proporcionada (el modelo base Qwen3 lo soporta, pero no se confirma en las variantes cuantizadas).

## Casos de uso

- **Inferencia en dispositivos edge con NPU ARIES**: la variante 6/4 bits ocupa 1,63 GB y consume unos 23,2 W, adecuada para sistemas embebidos con presupuesto termico y electrico limitado.
- **Asistentes locales de bajo consumo**: ejecucion de un asistente conversacional en ingles o coreano sobre hardware MOVILINT MLA100, sin depender de GPU.
- **Generacion de texto en tiempo real con baja latencia**: la variante `w6w4a16o16` alcanza 45,7 tok/s y 0,16 s hasta el primer token con prompt de 128 tokens, adecuada para interfaces interactivas.
- **Prototipado y despliegue de un LLM pequeno en entornos sin GPU**: la pila abierta (`aries-rt`, `aries-open-driver` >= 0.1.5) permite levantar el modelo con un solo comando `aries-rt pack-llm`.
- **Aplicaciones multilingues en ingles y coreano**: soporta ambos idiomas nativamente; util para productos dirigidos a mercados en estos idiomas.
- **Razonamiento y respuesta a preguntas de dominio general**: los valores de MMLU (54-55 %) permiten usos de clasificacion, resumen y Q&A simples donde no se requiere un modelo grande.
- **Investigacion sobre cuantizacion y eficiencia**: el repositorio publica curvas de KL frente a tamano, util para estudiar compromisos bits/precision/velocidad en NPUs.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluacion sobre MMLU con 1.000 preguntas; el FP32 original puntua 56,1 %; velocidad medida generando 128 tokens tras un prompt de 128 tokens):

| Variante | Pesos | Tamano | KL 256 tok (wiki / chat) | KL 2.048 tok | MMLU | Decode | Primer token | Potencia |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `qwen3_1p7b_w6a16o16_global8.mxqpack` | mayoritariamente 6 bits | 1,96 GB | 0,0140 / 0,0138 | 0,0110 | 53,3 % | 36,0 tok/s | 0,28 s | 23,5 W |
| `qwen3_1p7b_w8w6a16o16_global8.mxqpack` | 8 y 6 bits | 2,17 GB | 0,0047 / 0,0041 | 0,0040 | 55,3 % | 33,3 tok/s | 0,19 s | 23,9 W |
| `qwen3_1p7b_w6w4a16o16_global8.mxqpack` | 6 y 4 bits | 1,63 GB | 0,0785 / 0,0664 | 0,0649 | 54,5 % | 45,7 tok/s | 0,16 s | 23,2 W |
| `qwen3_1p7b_w8a16o16_global8.mxqpack` | 8 bits | 2,38 GB | 0,0146 / 0,0088 | - | - | 29,7 tok/s | 0,07 s* | 23,9 W |
| `qwen3_1p7b_w8a16o16_s8.mxqpack` | 8 bits | 2,38 GB | 0,0134 / 0,0185 | 0,0086 | 54,8 % | 24,7 tok/s | 1,71 s* | - |
| `w8a8/qwen3_1p7b_w8a8_4core.mxqpack` | 8 bits, activaciones 8 bits | 2,37 GB | 0,0199 / 0,0303 | 0,0208 | 54,6 % | 25,4 tok/s | 1,64 s* | - |
| `w4a16/qwen3_1p7b_w4a16o16_mixedw8_s8.mxqpack` | 4 y 8 bits | 1,98 GB | 0,0548 / 0,0593 | 0,0512 | 55,6 % | 36,3 tok/s | 2,83 s | 23,7 W |

(*) Prompt de 12 tokens (Global8) o de 51 tokens. KL medida frente al original FP32.

No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint ARIES (MLA100), accesible como `/dev/aries0`.
- Tamano en disco de cada paquete: 1,63-2,38 GB segun variante (el repo completo ocupa 14,9 GB).
- Consumo energetico medido: 23,2-23,9 W durante la generacion.
- Rendimiento: 24,7-45,7 tok/s de decodificacion y 0,07-2,83 s hasta el primer token segun variante y longitud de prompt.
- Software requerido: `aries-open-driver` y `aries-rt` version 0.1.5 o superior.
- No cabe en GPU de consumo (no se publican pesos en formatos GGUF/safetensors; el paquete solo es ejecutable con la pila de Mobilint).
- No se documentan opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible; el unico runtime documentado es `aries-rt`.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Hardware | Licencia | MMLU publicado | Notas |
|---|---|---|---|---|---|---|
| Qwen3-1.7B (FP32 original) | 1.700 M | safetensors | GPU/NPU generica | Apache 2.0 | 56,1 % | Referencia; MMLU y KL medidos en el mismo conjunto de 1.000 preguntas |
| Qwen3-1.7B-Mobilint-ARIES (w8w6a16o16) | 1.700 M | `.mxqpack` | NPU Mobilint ARIES (MLA100) | Apache 2.0 | 55,3 % | 2,17 GB, 33,3 tok/s, 23,9 W |
| Qwen3-1.7B-Mobilint-ARIES (w6w4a16o16) | 1.700 M | `.mxqpack` | NPU Mobilint ARIES (MLA100) | Apache 2.0 | 54,5 % | Variante mas pequena y rapida: 1,63 GB, 45,7 tok/s |
| Otras alternativas (por ejemplo, cuantizaciones GGUF de Qwen3-1.7B) | 1.700 M | GGUF | CPU/GPU | Apache 2.0 (heredada) | no disponible | No se proporcionan datos de comparacion en la informacion disponible |

## Limitaciones y advertencias

- El modelo solo es ejecutable en NPU Mobilint ARIES (MLA100) con la pila propietaria; no es portable a vLLM, llama.cpp, Ollama u otros motores.
- Requiere `aries-open-driver` >= 0.1.5; versiones anteriores tokenizan incorrectamente tailandes, hindi y escrituras similares.
- Perdida de fidelidad respecto al modelo FP32 original: la KL puede llegar a 0,0785 en la variante 6/4 bits (prompt de 256 tokens, wiki), lo que implica divergencias en la salida.
- Riesgo de alucinacion inherente a modelos de 1.700 M de parametros; la cuantizacion puede agravarlo ligeramente en tareas de razonamiento.
- Se desconoce si las capacidades de tool calling, modo thinking u otras del Qwen3 base se preservan tras la cuantizacion.
- No se detalla el comportamiento en contextos largos mas alla de los 2.048 tokens medidos; la longitud maxima de contexto del paquete no esta publicada.
- Los datos de rendimiento (tok/s, latencia, potencia) son especificos de la NPU MLA100 y no son extrapolables a otro hardware.
- Licencia Apache 2.0 sin restricciones adicionales documentadas; el proyecto es una iniciativa comunitaria de Xylolabs, no afiliado ni patrocinado por Mobilint, Inc. (marcas registradas de Mobilint).
- El repositorio completo ocupa 14,9 GB aunque cada paquete pesa entre 1,63 y 2,38 GB; conviene descargar solo el archivo deseado.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Xylolabs/Qwen3-1.7B-Mobilint-ARIES)
- [Modelo base Qwen/Qwen3-1.7B](https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e)
- [aries-open-compiler](https://github.com/XylolabsInc/aries-open-compiler)
- [aries-open-runtime](https://github.com/XylolabsInc/aries-open-runtime)
- [aries-open-driver](https://github.com/XylolabsInc/aries-open-driver)
- [npu-benchmarks](https://github.com/XylolabsInc/npu-benchmarks)
- [BENCHMARKS.md del repositorio](https://huggingface.co/Xylolabs/Qwen3-1.7B-Mobilint-ARIES/blob/main/BENCHMARKS.md)
