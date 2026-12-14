# ShamelesAbyss/DeepSeek-R1-Distill-Qwen-7B-QMF

## Resumen

DeepSeek-R1-Distill-Qwen-7B-QMF es una cuantización experimental del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, publicada por el autor ShamelesAbyss bajo el sello Quantum Morph Laboratory (QML) en su versión v0.12.0 "CONVERGENCE". El modelo base es un destilado de razonamiento de DeepSeek que emplea la arquitectura Qwen2ForCausalLM con 7.615.616.512 parámetros, 28 capas, dimensión oculta de 3584, 4 cabezas KV y un vocabulario de 152.064 tokens. Esta versión QMF no modifica los pesos en sentido funcional: los reempaqueta en un contenedor propietario comprimido para reducir el espacio en disco y la VRAM necesaria.

El problema que resuelve es la huella de memoria: los safetensors originales ocupan 14,19 GiB en BF16, lo que impide su ejecución completa en GPU en equipos de consumo con 8 GiB de VRAM. Los artefactos QMF publicados reducen el peso a 2,46-2,68 GiB en VRAM, permitiendo ejecución 100% en GPU en una RTX 4070 Laptop de 8 GiB con decodificación de aproximadamente 23-32 tokens por segundo. La compresión se logra mediante cuantización INT3 con transformada de Hadamard y GPTQ, o bien con la variante QMR-300 (MAP-B + GPTQ).

Es relevante ahora porque demuestra una vía de despliegue de modelos de razonamiento de 7B en hardware de consumo, a costa de una pérdida de fidelidad numérica medible. La licencia es MIT y el modelo solo declara soporte para inglés. Los artefactos se distribuyen en formato QMF propietario, no en safetensors ni GGUF, por lo que requieren el motor qml 0.12.0 para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only, 28 capas, hidden 3584, 4 KV heads, vocab 152.064) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 8192 tokens en las pruebas publicadas; contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT3 (Hadamard + GPTQ) y QMR-300 (CONVERGENCE MAP-B + GPTQ); KV cache en INT8 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | QMF v1 (contenedor propietario de Quantum Morph Laboratory); no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base DeepSeek-R1-Distill-Qwen-7B, un transformer decoder-only de la familia Qwen2 con 28 capas, dimensión oculta 3584, 4 cabezas KV y 339 tensores. El modelo base es un destilado de razonamiento de DeepSeek-R1 sobre Qwen2.5, entrenado por DeepSeek; los detalles de composición del dataset de destilación, número de tokens y si hubo RLHF o DPO no están disponibles en la información proporcionada. Esta publicación no reentrena ni ajusta el modelo: solo lo comprime.

La innovación técnica de esta ficha es el pipeline de compresión QMF, implementado en Rust puro con `#![forbid(unsafe_code)]` y sin dependencias de Python. Se publican dos variantes: `int3-general.qmf`, de 3.095.137.383 bytes (3,2514 bits por parámetro, ratio de compresión 4,9210x frente al original), y `qmr-300-general.qmf`, de 2.855.844.437 bytes (2,999988 bpp, ratio 5,3334x). La calibración se realizó sobre un corpus de 6 documentos y 197 tokens, disjunto de los conjuntos de evaluación. La fidelidad numérica se midió contra logits de referencia BF16 calculados por streaming acotado (perplejidad de referencia 14,007603): la variante INT3 alcanza una perplejidad candidata de 15,337372 (ratio 1,0949x), error de Frobenius relativo medio 0,2326, KL medio de logits 0,260639 y acuerdo Top-1 del 82,39%; la variante QMR-300 empeora a perplejidad 18,942105 (ratio 1,3523x), KL 0,465759 y Top-1 del 75,00%.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, heredadas del destilado de DeepSeek-R1, con modo de razonamiento expresado mediante etiquetas think.
- Razonamiento matemático y resolución de problemas con formato de respuesta `\boxed{...}`.
- Generación de código y tareas de instrucción general propias del modelo base Qwen2.
- Cierre del bloque de razonamiento: la variante INT3 cierra la etiqueta think en 12/12 casos de la evaluación suplementaria; QMR-300 en 11/12.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para esta variante.
- Capacidades de agente autónomo: no disponibles en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades de visión o audio: no disponibles (modelo solo texto).

## Casos de uso

- Despliegue de razonamiento en portátiles con GPU de 8 GiB: el contenedor INT3 ocupa 2,68 GiB de VRAM y ejecuta 100% en GPU con KV INT8, lo que permite tener un modelo de razonamiento de 7B en una RTX 4070 Laptop sin descarga a CPU.
- Asistente de resolución de problemas matemáticos en local: el modelo conserva el formato de respuesta `\boxed{...}` y el modo de razonamiento, útil para prototipos educativos o de investigación que no puedan enviar datos a la nube.
- Generación de código en entornos aislados: al ejecutarse íntegramente en GPU de consumo, encaja en estaciones de trabajo sin conectividad o con requisitos de privacidad estrictos.
- Evaluación comparativa de técnicas de cuantización: las métricas publicadas (perplejidad, KL, acuerdo Top-1, paridad de tokens entre backends) permiten usar el bundle como referencia reproducible en estudios de compresión.
- Prototipado de pipelines de razonamiento con contexto de hasta 8192 tokens: útil para cadenas de pensamiento largas con presupuesto de 4096 tokens de generación, aunque con la limitación de cierre del bloque think en algunos casos.
- Integración en herramientas de línea de comandos basadas en el motor qml 0.12.0: el binario `qml.exe` para Windows permite invocar el modelo con `--backend gpu` y KV INT8 sin pila Python.
- Docencia y demostraciones de cuantización extrema: la diferencia medible entre INT3 y QMR-300 (ratio de perplejidad 1,095x frente a 1,352x) sirve para ilustrar el compromiso entre tamaño y fidelidad.

## Benchmarks y rendimiento

Resultados publicados por el autor con `--backend gpu` (GpuFull). Las suites TITAN, CHIMERA, SCRIBE, CONVERGENCE y MICRO son conjuntos internos del proyecto QML, no benchmarks estándar de la industria.

| Variante | Backend | TITAN /12 | CHIMERA /12 | SCRIBE /16 | CONVERGENCE /24 | MICRO /10 (max=128) | Throughput |
|---|---|---:|---:|---:|---:|---:|---:|
| int3-general | gpu (GpuFull) | 6/12 | 5/12 | 2/16 | 8/24 | 0/10 (+2 no puntuados) | 25,54-26,55 tok/s |
| qmr-300-general | gpu (GpuFull) | 5/12 | 4/12 | 3/16 | 5/24 | 0/10 (+2 no puntuados) | 23,31-25,44 tok/s |

Evaluación suplementaria de razonamiento DeepSeek (ctx=8192, max_tokens=4096, greedy, KV INT8):

| Variante | Pass estricto `<final>` | Exact match `\boxed{...}` | Cierre think | Tope 4096 tokens | Líneas repetidas |
|---|---:|---:|---:|---:|---:|
| int3-general | 1/12 | 4/12 | 12/12 | 1 | 1 |
| qmr-300-general | 1/12 | 4/12 | 11/12 | 1 | 1 |

Fidelidad numérica frente a referencia BF16 (perplejidad 14,007603):

| Variante | Error Frobenius rel. medio | Perplejidad cand. | Ratio PPL | KL logits medio | Acuerdo Top-1 | Coseno capa final | Fidelidad compuesta |
|---|---:|---:|---:|---:|---:|---:|---:|
| int3-general | 0,2326 | 15,337372 | 1,0949x | 0,260639 | 82,39% | 0,9300 | 86,86% |
| qmr-300-general | 0,2321 | 18,942105 | 1,3523x | 0,465759 | 75,00% | 0,8549 | 74,47% |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM de pesos: 2,68 GiB para `int3-general.qmf` y 2,46 GiB para `qmr-300-general.qmf`.
- VRAM de KV cache: 60.555.264 bytes en INT8 con contexto de 2048 tokens; escala con la longitud de contexto.
- Residencia completa en GPU: 197 operadores en GPU y 0 fallbacks a CPU en las pruebas del autor.
- GPU probada: NVIDIA GeForce RTX 4070 Laptop de 8 GiB (Vulkan) sobre Windows 11, Intel Core i9-14900HX y 32 GiB de RAM.
- Cabe en GPU de consumo de 8 GiB; el requisito mínimo no se detalla más allá de la referencia de 8 GiB.
- Despliegue: exclusivamente mediante el motor qml 0.12.0 (binario `qml.exe` en Windows) con `--backend gpu` y KV INT8. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato QMF es propietario.
- Throughput medido: 23,31-32,14 tok/s en GpuFull; el backend híbrido cae a 3,27-3,57 tok/s (aceleración de 8,85x-9,00x con GpuFull).
- Paridad GpuFull frente a GpuHybrid: 128/128 tokens idénticos en `qmr-300-general`; en `int3-general` ambos backends divergieron desde el token 0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-7B-QMF (este) | 7,62B | 8192 en pruebas | QMF v1 | MIT | HF, requiere motor qml |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (base) | 7,62B | no disponible | safetensors BF16 | MIT | HF |
| Alternativas GGUF del mismo base | 7,62B | según implementación | GGUF | MIT | ecosistema llama.cpp |

La comparación con alternativas GGUF no puede cuantificarse porque no se han publicado métricas de fidelidad equivalentes en la información disponible. Frente al modelo base, la diferencia principal es la huella: 14,19 GiB en BF16 frente a 2,46-2,68 GiB en QMF, con la contrapartida de una perplejidad entre 1,095x y 1,352x superior y la dependencia de un motor propietario.

## Limitaciones y advertencias

- Pérdida de fidelidad numérica significativa: ratio de perplejidad 1,0949x en INT3 y 1,3523x en QMR-300; el acuerdo Top-1 baja al 82,39% y 75,00% respectivamente.
- Bajo rendimiento en las suites de razonamiento publicadas: 1/12 en pass estricto y 4/12 en exact match de `\boxed{...}` en ambas variantes.
- Riesgo de bucles degenerados: se registró una bandera de líneas repetidas en cada variante y un caso que alcanzó el tope de 4096 tokens.
- Cierre incompleto del bloque de razonamiento en QMR-300 (11/12 casos).
- Solo inglés declarado; el rendimiento en castellano no está evaluado.
- El formato QMF es propietario y requiere el motor qml 0.12.0; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y la integración en producción.
- Corpus de calibración muy reducido (197 tokens en 6 documentos), lo que puede sesgar la cuantización hacia dominios concretos.
- Licencia MIT heredada del modelo base, sin restricciones comerciales adicionales indicadas, pero la licencia del motor qml debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto experimental sin validación independiente.
- Riesgo de alucinación inherente al modelo base, agravado por la cuantización extrema; no recomendado para producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShamelesAbyss/DeepSeek-R1-Distill-Qwen-7B-QMF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio GitHub de Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
- Release v0.12.0 CONVERGENCE: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/releases/tag/v0.12.0
- Colección en Hugging Face: https://huggingface.co/collections/ShamelesAbyss/quantum-morph-laboratory-6b15f26335f8a6a66b63fa0c
