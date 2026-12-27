# olnnn/Inkling-2-Mini-EMEANS

## Resumen

Inkling-2-Mini-EMEANS es un paquete de cuantizaciones experimentales de precisión mixta en formato `.emns` (e-means) del modelo Inkling-2-Mini, publicado por el usuario olnnn en Hugging Face. El modelo base, desarrollado por Thinking Machines, es un MoE de 26,4B parámetros totales con 5,4B efectivos activos, orientado a tareas de imagen-texto a texto (`image-text-to-text`).

La propuesta principal de esta publicación es ofrecer cuatro builds cuantizados de muy bajo bitrate (entre 2,27 y 3,04 bits por peso) que reducen el peso del modelo a un rango de 5,89 GiB a 9,20 GiB, permitiendo ejecutar un MoE de 26,4B dentro de una GPU de 12 GB (y con el build más pequeño, en 8 GB). Todos los builds incorporan un LoRA de recuperación de bucle mediante GRPO (`inkling2_grpo_v1`) y un kernel propio distribuido en el fork `llama.cpp-emeans`.

La relevancia actual reside en la eficiencia extrema de memoria: el autor reporta velocidades de decodificación de entre 47,6 y 48,5 tok/s sin derrame de pesos a VRAM, lo cual habilita el despliegue local de modelos de mayor tamaño en hardware de consumo (CUDA y ROCm).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), base transformer |
| Parametros totales | 26,4B (modelo base) |
| Parametros activos | 5,4B efectivos |
| Longitud de contexto | Hasta 32.768 tokens (configuración recomendada); 53.248 tokens posible en GPU de 12 GB con EM-Q3 |
| Tipos de cuantizacion | e-means (`.emns`) de precisión mixta: EM-Q2_XXS (2,27 bpw), EM-Q2_S (2,52 bpw), EM-Q2_L (2,50 bpw), EM-Q3 (3,04 bpw); `mmproj-Q4` opcional para visión |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.emns` (formato e-means) + `metadata-stub.gguf` obligatorio |

| Parametro adicional | Valor |
|---|---|
| Tamano del repositorio | 38,9 GB |
| Descargas | 1.740 |
| Creado / actualizado | 2026-11-25 / 2026-12-27 |
| Modelo base | thinkingmachines/Inkling-2-Mini |

## Arquitectura y entrenamiento

Inkling-2-Mini es un modelo de arquitectura Mixture of Experts (MoE) con 26,4B parámetros totales y 5,4B parámetros efectivos activos por token, lo que reduce el coste computacional por inferencia respecto a un modelo denso del mismo tamaño. La cuantización propuesta emplea un esquema de precisión mixta denominado e-means (`.emns`), que comprime los pesos hasta 2,27–3,04 bits por peso.

El autor menciona que los builds EM-Q2_XXS y EM-Q2_S podan a 104 de 128 expertos y remapean en la GPU, mientras que EM-Q2_L conserva los 128 expertos completos. Todos los builds incorporan un LoRA de recuperación de bucle entrenado con GRPO (`inkling2_grpo_v1`) que el autor describe como "loop-recovery". No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 32.768 tokens.
- Procesamiento de imagen a texto (pipeline `image-text-to-text`), con codificador de visión opcional `mmproj-Q4` (4,0 bpw).
- Razonamiento y recuperación de bucles mediante el LoRA GRPO embebido.
- Compatibilidad con API compatible con OpenAI (`/v1`) del servidor parcheado `llama-server`.
- Despliegue en CUDA (NVIDIA) y ROCm/HIP (AMD).
- Inferencia en CPU como alternativa de respaldo.
- Visión opcional con cómputo en CPU a 4 bits y 0 MiB de VRAM (`EMEANS_VISION_MODEL`).
- Uso mediante CLI (`llama-cli`) o mediante clientes como Open WebUI, OpenCode, Cline, SillyTavern y Python.

## Casos de uso

- **Inferencia local en GPU de consumo**: ejecutar un MoE de 26,4B en una GPU de 12 GB (RX 6700 XT, RTX con 12 GB) gracias a los builds de 5,89–9,20 GiB con 47–48 tok/s de decodificación.
- **Asistente de código en local con agentes**: el servidor expone una API compatible con OpenAI que se integra con Cline u OpenCode para autocompletado y razonamiento de código sin salida a la nube.
- **Aplicaciones de visión-lenguaje**: usando `mmproj-Inkling-2-Mini-Q4.emns` se habilita descripción de imágenes, OCR ligero y QA visual en hardware doméstico, incluida la modalidad CPU a 0 MiB de VRAM.
- **Chat conversacional multi-turno**: su pipeline `conversational` y ventana de 32.768 tokens lo hacen apto para asistentes con memoria extendida de conversación y contexto extenso.
- **Investigación sobre cuantización de MoE de bajo bitrate**: los cuatro builds permiten estudiar el impacto de bpw (2,27–3,04) en calidad frente a tamaño usando una misma familia de kernels.
- **Evaluación de kernels personalizados `e-means`**: útil para desarrolladores que quieran medir throughput y latencia de un kernel propio frente a `llama.cpp` estándar.
- **Despliegue en centros con GPU AMD**: los binarios ROCm permiten reutilizar clústeres AMD existentes sin depender de CUDA.
- **Prototipado de agentes con bucle controlado**: el LoRA GRPO reduce bucles degenerados en tareas de razonamiento de varios pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta métricas internas de "sanity check" en suites pequeñas autoejecutadas:

| Build | Bits por peso | Tamaño (GiB / GB) | Sanity check | Decode (`tg`) |
|---|---|---|---|---|
| EM-Q2_XXS | 2,27 bpw | 5,89 / 6,33 | 7/12 (suite 12 tareas) | 48,5 tok/s |
| EM-Q2_S | 2,52 bpw | 6,51 / 7,00 | 10/12 (suite 12 tareas) | 48,1 tok/s |
| EM-Q2_L | 2,50 bpw | 7,59 / 8,15 | 11/12 (suite 12 tareas) | 48,3 tok/s |
| EM-Q3 | 3,04 bpw | 9,20 / 9,87 | 10/13 (`ab_bench`) | 47,6 tok/s |
| mmproj-Q4 | 4,0 bpw | 0,16 / 0,18 | cos = 0,995 vs F16 | — |

Las suite de 12 y 13 tareas son distintas y no son comparables entre filas, según el propio autor. Las mediciones se realizaron en una RX 6700 XT.

## Requisitos de hardware

- **VRAM estimada**: entre 5,89 GiB (EM-Q2_XXS) y 9,20 GiB (EM-Q3) para los pesos; con KV cache cuantizada (`-ctk q4_0 -ctv q4_0`) y `-c 32768` se logra encajar en 12 GB sin derrame.
- **GPUs recomendadas**: RX 6700 XT (usada por el autor) para 12 GB; GPU de 8 GB con EM-Q2_XXS y contexto reducido (`-c 16384`); soporte para NVIDIA CUDA (12.4 Windows / 12.8 Linux) y AMD ROCm/HIP.
- **Compatibilidad con GPU de consumo**: sí. Los cuatro builds caben al 100 % en 12 GB a ~47–48 tok/s; EM-Q2_XXS cabe en 8 GB.
- **Opciones de despliegue**: exclusivamente mediante `olsn-bit/llama.cpp-emeans` (release `v0.6.0-emeans`); servidor `llama-server` con API compatible con OpenAI o CLI `llama-cli`. **No** compatible con `llama.cpp` estándar, LM Studio ni Ollama.
- **Latencia y throughput**: ~48,5 tok/s (EM-Q2_XXS), ~48,1 tok/s (EM-Q2_S), ~48,3 tok/s (EM-Q2_L), ~47,6 tok/s (EM-Q3) en RX 6700 XT, sin derrame de pesos.
- **Requisitos de entorno**: drivers GPU estándar; no requieren CUDA Toolkit ni ROCm SDK si se usan los binarios precompilados.

## Comparativa con modelos similares

No se dispone de información de modelos comparables (mismo tamaño o misma tarea) en la información proporcionada. Los modelos de referencia serían el propio `thinkingmachines/Inkling-2-Mini` en precisión original (no cuantizado) y el mismo modelo en formato GGUF estándar, pero no se han facilitado datos comparativos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-EMEANS (este) | 26,4B MoE / 5,4B activos | hasta 32.768 (53.248 con EM-Q3) | Apache 2.0 | Hugging Face + fork `llama.cpp-emeans` |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B MoE / 5,4B activos | no disponible | no disponible | Hugging Face |
| Modelos comparables de misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Dependencia de un fork no estándar**: los archivos `.emns` solo se cargan con `olsn-bit/llama.cpp-emeans` (v0.6.0-emeans). No funciona con `llama.cpp` oficial, LM Studio ni Ollama, lo que limita su portabilidad y soporte a largo plazo.
- **Pérdida de calidad por cuantización extrema**: el propio autor indica que EM-Q2_XXS pasa 7 de 12 tareas, EM-Q2_S y EM-Q3 pasan 10, y EM-Q2_L pasa 11. En 2,27 bpw la degradación es notable.
- **No comparable across suites**: los sanity checks de 12 y 13 tareas no son directamente comparables entre builds, lo que dificulta ordenar objetivamente por calidad.
- **Podado de expertos**: EM-Q2_XXS y EM-Q2_S eliminan 24 de los 128 expertos (quedan 104), lo que puede afectar la cobertura de conocimiento del MoE.
- **Contexto reducido frente al modelo base**: se recomienda `-c 32768`; sin KV cache cuantizada el margen en 12 GB es escaso.
- **Idiomas no especificados**: la model card no declara cobertura multilingüe, por lo que no se garantiza calidad fuera del inglés.
- **Riesgo de alucinación**: no se han publicado evaluaciones de fidelidad ni benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que la fiabilidad en producción no está validada.
- **Sesgos desconocidos**: no se documenta análisis de sesgos ni composición de datos de entrenamiento.
- **Licencia**: Apache 2.0 (permite uso comercial), pero el uso está sujeto a la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, que la información no detalla.
- **Formato experimental**: el prefijo "experimental" en la model card sugiere que la estabilidad del formato `.emns` y del kernel puede cambiar entre versiones.

## Enlaces

- Hugging Face: https://huggingface.co/olnnn/Inkling-2-Mini-EMEANS
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Fork `llama.cpp-emeans` (release v0.6.0-emeans): https://github.com/olsn-bit/llama.cpp-emeans/releases/tag/v0.6.0-emeans
- Repositorio `llama.cpp-emeans`: https://github.com/olsn-bit/llama.cpp-emeans
