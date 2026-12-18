# ShamelesAbyss/DeepSeek-R1-Distill-Qwen-14B-QMF

## Resumen

DeepSeek-R1-Distill-Qwen-14B-QMF es una cuantizacion experimental del modelo de razonamiento DeepSeek-R1-Distill-Qwen-14B (14.770 millones de parametros, arquitectura Qwen2) publicada por el usuario ShamelesAbyss bajo el proyecto Quantum Morph Laboratory (QML). El modelo base es un destilado de DeepSeek-R1 sobre Qwen2-14B, disenado para tareas de razonamiento paso a paso, matematicas y generacion de codigo.

La aportacion principal de esta ficha no es el modelo en si, sino el formato de compresion propietario QMF (Quantum Morph Format), que reduce los 27,51 GiB en BF16 del modelo original a entre 4,86 y 5,30 GiB de VRAM en GPU, permitiendo ejecutar un modelo de casi 15.000 millones de parametros en una GPU de consumo de 8 GiB (RTX 4070 Laptop). Se distribuyen dos variantes: `int3-general` (INT3 con Hadamard y GPTQ) y `qmr-300-general` (QMR-300 con MAP-B y GPTQ).

El proyecto se presenta como experimental y requiere el runtime propio `quantum-morph-laboratory` (v0.12.1, escrito en Rust), por lo que no es compatible con los formatos estandar (safetensors, GGUF) ni con los motores de inferencia habituales como vLLM, llama.cpp u Ollama. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only), 48 capas, hidden 5120, intermediate 13824, 40 cabezas de atencion, 8 KV heads, rope_theta 1000000.0, vocab 152.064 |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No especificada en la model card; las evaluaciones se realizaron con ctx=2048 y ctx=8192 |
| Tipos de cuantizacion | INT3 (Hadamard + GPTQ) y QMR-300 (CONVERGENCE MAP-B + GPTQ); KV cache en INT8 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | QMF v1 (propietario de Quantum Morph Laboratory); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es `deepseek-ai/DeepSeek-R1-Distill-Qwen-14B` (revision `1df8507178afcc1bef68cd8c393f61a886323761`), un transformer decoder-only de la familia Qwen2 con 48 capas, 40 cabezas de atencion y 8 cabezas KV (GQA), ventana de vocabulario de 152.064 tokens y 579 tensores. Se trata de un destilado del modelo de razonamiento DeepSeek-R1 sobre la base Qwen2-14B; la model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset de destilacion.

La innovacion tecnica de esta publicacion es la capa de compresion QMF aplicada sobre el modelo base. `int3-general` combina transformada de Hadamard con GPTQ para cuantizar a 3 bits, logrando 3,2517 bits por parametro (BPP) y una compresion de 4,9205x respecto al BF16 original. `qmr-300-general` usa el esquema propietario CONVERGENCE MAP-B junto con GPTQ, alcanzando 2,999995 BPP (5,3334x de compresion). La calibracion se realizo con 6 documentos y 197 tokens de fixtures generales de QML, un corpus muy reducido que conviene tener en cuenta al evaluar la fidelidad numerica.

## Capacidades

- Generacion de texto y razonamiento paso a paso, heredados del modelo DeepSeek-R1-Distill-Qwen-14B, con etiquetas think para el modo de razonamiento.
- Resolucion de problemas matematicos y tareas de logica, segun el proposito del destilado de R1.
- Generacion de codigo y asistencia en programacion.
- Conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Evaluacion de razonamiento profundo con contexto extendido (se probo ctx=8192 con max_tokens=4096).
- Capacidades multilingues limitadas al ingles segun los metadatos (`language: en`).
- No se documentan capacidades de vision, audio, tool calling ni function calling en la model card.

## Casos de uso

- Razonamiento matematico en entornos con GPU de consumo: el modelo puede resolver problemas paso a paso con las etiquetas think y ejecutarse en una RTX 4070 Laptop de 8 GiB gracias a los 4,86-5,30 GiB de VRAM de los pesos comprimidos, algo inviable con el BF16 original (27,51 GiB).
- Asistencia de programacion local en portatiles: generacion de codigo y explicaciones tecnicas sin depender de la nube, aprovechando la ventana de contexto de 8192 tokens validada en las pruebas de razonamiento.
- Prototipado de agentes de razonamiento en hardware limitado: el modelo sirve para experimentar con cadenas de pensamiento largas (hasta 4096 tokens de salida) en maquinas con 8 GiB de VRAM y 32 GiB de RAM.
- Investigacion sobre cuantizacion extrema: las dos variantes (INT3 y QMR-300) permiten comparar fidelidad numerica (PPL ratio 1,0838x frente a 1,1362x, acuerdo top-1 del 89,20% frente al 85,23%) y velocidad (4,71 frente a 5,59 tok/s en TITAN) en un mismo modelo base.
- Evaluacion de tecnicas de compresion para despliegue en el borde: el proyecto documenta metricas de error de Frobenius, KL de logits y paridad bit-exacta entre modos GpuFull y GpuHybrid, utiles como referencia metodologica.
- Educacion e investigacion en modelos de razonamiento: al ser MIT y estar disponible en Hugging Face, puede usarse en cursos o estudios sobre destilacion de R1 y cuantizacion post-entrenamiento, siempre que se disponga del runtime QML.

## Benchmarks y rendimiento

La model card publica evaluaciones propias del proyecto QML (suites TITAN, CHIMERA, SCRIBE, CONVERGENCE y MICRO), no benchmarks estandar como MMLU o HumanEval.

| Variante | Backend | TITAN /12 | CHIMERA /12 | SCRIBE /16 | CONVERGENCE /24 | MICRO /10 (max=128) |
|---|---|---:|---:|---:|---:|---:|
| `int3-general` | gpu (GpuFull) | 6/12 (4,71 tok/s) | 5/12 (4,72 tok/s) | 1/16 (4,56 tok/s) | 8/24 (4,35 tok/s) | Rechazado (piso de 6 GiB) |
| `qmr-300-general` | gpu (GpuFull) | 5/12 (5,59 tok/s) | 5/12 (5,66 tok/s) | 1/16 (5,47 tok/s) | 4/24 (5,08 tok/s) | 0/10 (+2 sin puntuar) |

Fidelidad numerica frente a la referencia BF16 en streaming (Ref PPL = 10,470629):

| Variante | Error Frobenius medio | PPL candidato | Ratio PPL | KL medio de logits | Acuerdo top-1 | Coseno ultima capa | Fidelidad compuesta |
|---|---:|---:|---:|---:|---:|---:|---:|
| `int3-general` | 0,2270 | 11,348359 | 1,0838x | 0,123414 | 89,20% | 0,9563 | 90,74% |
| `qmr-300-general` | 0,2240 | 11,896446 | 1,1362x | 0,202889 | 85,23% | 0,9385 | 86,62% |

Evaluacion suplementaria de razonamiento (ctx=8192, max_tokens=4096, greedy): `qmr-300-general` obtuvo 0/12 en el criterio estricto de etiqueta final, pero 10/12 de coincidencia exacta con la respuesta de referencia (los 10 aciertos escribieron el formato `<final>ANSWER</final> <val>`), con 10/12 cierres correctos de la etiqueta think y 2 respuestas truncadas por el limite de 4096 tokens. `int3-general` no pudo ejecutarse por el piso de 6 GiB de VRAM libre.

## Requisitos de hardware

- VRAM de pesos: 5,30 GiB (`int3-general`) y 4,86 GiB (`qmr-300-general`). KV cache INT8 de 198,00 MiB a ctx=2048.
- GPU recomendadas: el proyecto valida en NVIDIA GeForce RTX 4070 Laptop GPU de 8 GiB (Vulkan) con Windows 11, Intel Core i9-14900HX y 32 GiB de RAM. Cabe en GPU de consumo de 8 GiB; con 6 GiB libres como piso de seguridad, la ejecucion completa requiere margen.
- El modelo BF16 original (27,51 GiB) no cabe en GPUs de consumo; el runtime lo rechaza por superar el piso de VRAM y RAM.
- Opciones de despliegue: exclusivamente el runtime `quantum-morph-laboratory` v0.12.1 (binario `qml.exe` para Windows, escrito en Rust con `#![forbid(unsafe_code)]`). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 4,35-4,72 tok/s (`int3-general`) y 5,08-5,66 tok/s (`qmr-300-general`) en GpuFull; paridad bit-exacta 128/128 tokens entre GpuFull y GpuHybrid, con aceleracion de 2,63x en `qmr-300-general` (4,70 frente a 1,79 tok/s).
- En las pruebas, con carga de escritorio (~13,8 GiB de RAM usada), `qmr-300-general` requirio 5,16 GiB de archivo y 11,10 GiB de pico de RAM del host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-14B-QMF (este) | 14,77B | No especificado (probado a 8192) | QMF v1 propietario | MIT | Hugging Face, runtime QML |
| DeepSeek-R1-Distill-Qwen-14B (base) | 14,77B | 131.072 tokens (segun model card de DeepSeek) | safetensors BF16 | MIT | Hugging Face, ecosistema estandar |
| Qwen2.5-14B-Instruct | 14,7B | 131.072 tokens | safetensors, GGUF | Apache 2.0 | Hugging Face, amplio soporte |
| DeepSeek-R1-Distill-Qwen-7B | 7,6B | 131.072 tokens | safetensors, GGUF | MIT | Hugging Face, ecosistema estandar |

La ventaja de la variante QMF es el consumo de VRAM (4,86-5,30 GiB frente a 27,51 GiB en BF16), a costa de una perdida de fidelidad (PPL ratio 1,08-1,14x), un rendimiento bajo en tokens por segundo (4-6 tok/s) y la dependencia de un runtime propietario sin integracion con el ecosistema estandar.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como `experimental` y `calibration`, con un corpus de calibracion de solo 197 tokens, lo que limita la representatividad de la cuantizacion.
- Dependencia total del runtime QML v0.12.1: no hay soporte en vLLM, llama.cpp, Ollama ni TGI, y el binario publicado es para Windows (`qml.exe`).
- Perdida de calidad medible: ratio de perplejidad de 1,0838x (`int3-general`) y 1,1362x (`qmr-300-general`) frente a BF16, con acuerdo top-1 del 89,20% y 85,23% respectivamente.
- Resultados debiles en las suites propias: 1/16 en SCRIBE en ambas variantes y 0/12 en el criterio estricto de razonamiento de `qmr-300-general` (aunque 10/12 de coincidencia exacta con la respuesta de referencia).
- Idioma: solo ingles segun los metadatos; no se garantiza calidad en castellano.
- Riesgo de alucinacion: inherente a los modelos destilados de R1, agravado por la cuantizacion a 3 bits y el truncado observado a 4096 tokens de salida.
- Requisito de margen de VRAM: el runtime aplica un piso de seguridad de 6 GiB libres; con carga de escritorio puede rechazar la ejecucion.
- Licencia MIT: permite uso comercial, pero la ausencia de soporte en herramientas estandar supone un coste de integracion en produccion.
- Repositorio con 94 descargas y 0 likes: no hay evidencia de adopcion ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShamelesAbyss/DeepSeek-R1-Distill-Qwen-14B-QMF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Repositorio GitHub de Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
- Release v0.12.1 RESONANCE: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/releases/tag/v0.12.1
- Coleccion en Hugging Face: https://huggingface.co/collections/ShamelesAbyss/quantum-morph-laboratory-6b15f26335f8a6a66b63fa0c
