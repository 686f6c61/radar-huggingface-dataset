# Xylolabs/DaisyRose-27B-GGUF

## Resumen

DaisyRose-27B-GGUF es la distribucion en formato GGUF del modelo RadixArk/DaisyRose-27B, un ajuste fino multimodal (image-text-to-text) construido sobre Qwen3.8-27B. La publica Xylolabs, que se encarga de la conversion a GGUF y de la cuantizacion optimizada para llama.cpp, con soporte para CUDA, Metal y CPU, incluyendo el proyector de vision necesario para la entrada de imagenes. El modelo tiene 27.320.697.856 parametros totales y esta pensado para ejecucion local en hardware de consumo y estaciones de trabajo.

El interes principal de esta publicacion no esta en el modelo base, sino en el trabajo de cuantizacion: Xylolabs ofrece siete niveles de cuantizacion (desde Q2_K de 9,92 GB hasta Q8_0 de 29,05 GB) con metricas de divergencia KL y precision top-1 frente a BF16, ademas de un imatrix propio. Esto permite elegir el compromiso entre calidad y memoria con datos objetivos, algo poco habitual en repositorios GGUF.

La licencia Apache 2.0 y la disponibilidad de pesos en formato GGUF lo hacen atractivo para despliegues en produccion sobre infraestructura propia, sin dependencia de APIs externas. Los idiomas declarados son ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.8-27B |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K segun hardware (32K en GPU de 24 GB; 128K en 48 GB; 256K en 80 GB o mas) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_M, Q2_K; proyector de vision en F16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector mmproj en GGUF |

## Arquitectura y entrenamiento

El modelo base es RadixArk/DaisyRose-27B, descrito en la model card como un fine-tune de Qwen3.8-27B. Se trata por tanto de una arquitectura transformer densa de aproximadamente 27.300 millones de parametros, con capacidad multimodal de entrada de imagen y texto (pipeline image-text-to-text), lo que implica un proyector de vision separado que en esta publicacion se distribuye como archivo mmproj en F16 (0,928 GB) o Q8_0 (0,629 GB).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card de esta publicacion se centra exclusivamente en el proceso de cuantizacion: Xylolabs emplea tecnicas de Full-Hessian Block-OBS e Intra-Block GPTQ para generar algunas cuantizaciones (Q2_K y Q6_K actualizadas el 2026-12-06), y publica un archivo imatrix propio (0,023 GB) para cuantizacion con importancia matricial. El modelo incorpora modo de razonamiento activado por defecto, desactivable mediante el parametro de plantilla de chat `enable_thinking`.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes (image-text-to-text): descripcion, respuesta a preguntas sobre imagenes y tareas derivadas.
- Razonamiento con modo thinking activado por defecto; puede desactivarse para respuestas directas.
- Soporte de plantilla de chat compatible con llama.cpp (`--jinja`), lo que habilita tool calling segun la plantilla del modelo base.
- Capacidades multilingues limitadas a ingles y coreano.
- Ejecucion local en CUDA, Metal y CPU mediante llama.cpp.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistente conversacional local con privacidad de datos: desplegado con llama-server sobre una RTX 4090 con Q4_K_M (16,6 GB) y contexto de 32K, permite mantener conversaciones multi-turno sin enviar datos a terceros.
- Analisis de imagenes en entornos sin conectividad: usando llama-mtmd-cli con el proyector F16, se pueden procesar fotografias y documentos escaneados localmente, util en entornos industriales o sanitarios con restricciones de red.
- Atencion al cliente en coreano e ingles: el soporte nativo de ambos idiomas y el contexto largo (hasta 256K en H100) permiten gestionar historiales de conversacion extensos y documentacion de referencia en el prompt.
- Procesamiento de documentos largos con imagenes intercaladas: con 128K de contexto en configuraciones de 48 GB, el modelo puede analizar informes con graficos y texto en una sola pasada.
- Prototipado e investigacion en vision-lenguaje: la disponibilidad de siete cuantizaciones con metricas KL permite estudiar el impacto de la compresion en tareas multimodales sin reentrenar.
- Despliegue en estaciones de trabajo Apple Silicon: con Mac Studio M5 Max o Ultra y Q8_0, se obtiene la maxima fidelidad (KL 0,000878 en WikiText-2) con contexto de hasta 256K en memoria unificada.
- Generacion asistida en pipelines de codigo: aunque no se documentan benchmarks de codigo, la plantilla Jinja y el soporte de tool calling permiten integrarlo en flujos de automatizacion con llama.cpp como backend.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL y precision top-1 frente a BF16), no benchmarks de tareas estandar como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 29,05 GB | 0,000878 | 98,64% | 0,001366 | 99,22% | 0,001049 | 98,92% |
| Q6_K | 22,43 GB | 0,002062 | 97,82% | 0,003335 | 98,27% | 0,003036 | 98,04% |
| Q5_K_M | 19,64 GB | 0,004663 | 96,89% | 0,008671 | 97,86% | 0,007632 | 96,83% |
| Q4_K_M | 16,65 GB | 0,010676 | 95,28% | 0,017040 | 97,04% | 0,020638 | 95,44% |
| IQ4_XS | 15,54 GB | 0,017650 | 94,11% | 0,022368 | 95,91% | 0,030512 | 94,15% |
| IQ3_M | 12,97 GB | 0,038040 | 91,00% | 0,049326 | 93,80% | 0,064674 | 91,31% |
| Q2_K | 9,92 GB | 0,108982 | 85,57% | 0,140202 | 88,38% | 0,195700 | 84,64% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 9,92 GB (Q2_K) y 29,05 GB (Q8_0) para los pesos, mas el proyector de vision (0,629 GB en Q8_0 o 0,928 GB en F16) y la cache KV segun contexto.
- GPU recomendadas segun la model card:
  - RTX 4090 / RTX 3090 (24 GB): Q4_K_M, contexto 32K.
  - RTX 5090 (32 GB): Q6_K, contexto 32K.
  - RTX 6000 Ada o 2 x 24 GB (48 GB): Q8_0, contexto 128K.
  - H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), B200 (192 GB), B300 (288 GB): Q8_0, contexto 256K.
- Cabe en GPU de consumo: si, desde una RTX 3090/4090 con Q4_K_M hasta tarjetas de 32 GB con Q6_K.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y M5 Ultra (256/512 GB) soportan Q8_0 con contexto de hasta 256K.
- Opciones de despliegue: llama.cpp (llama-server, llama-mtmd-cli) a partir del release b12531, con `-ngl 99` para descarga completa en GPU; soporte CUDA, Metal y CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| DaisyRose-27B-GGUF | 27,3B | hasta 256K | texto + imagen | Apache 2.0 | GGUF |
| Qwen3.8-27B (base) | ~27B | no disponible | texto + imagen | no disponible | safetensors |
| RadixArk/DaisyRose-27B | 27,3B | no disponible | texto + imagen | Apache 2.0 (segun esta publicacion) | safetensors |

La comparativa con alternativas de otros autores no esta disponible en la informacion proporcionada. El modelo base Qwen3.8-27B y el fine-tune original RadixArk/DaisyRose-27B son las referencias directas; esta publicacion se distingue por ofrecer cuantizaciones GGUF con metricas de fidelidad publicadas.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y coreano; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad; como modelo conversacional de 27B, es esperable un riesgo apreciable en dominios especializados.
- Sesgos: no se publica informacion sobre sesgos conocidos ni sobre el proceso de alineacion del modelo base.
- Modo thinking por defecto: puede incrementar la latencia y el consumo de tokens si no se desactiva explicitamente con `enable_thinking: false`.
- Contexto: aunque se anuncian hasta 256K, el contexto efectivo depende de la VRAM disponible; en GPU de 24 GB se limita a 32K.
- Cuantizaciones agresivas: Q2_K e IQ3_M muestran una caida notable de fidelidad (top-1 del 85,57% y 91,00% en WikiText-2, respectivamente); no se recomiendan para produccion sensible a la precision.
- Licencia: Apache 2.0 permite uso comercial, pero la informacion sobre la licencia del modelo base Qwen3.8-27B no se detalla en esta publicacion; conviene verificarla antes de un despliegue comercial.
- Dependencia de version: requiere llama.cpp b12531 o posterior; versiones anteriores pueden no cargar correctamente el modelo o el proyector de vision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/DaisyRose-27B-GGUF
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Licencia: https://huggingface.co/Xylolabs/DaisyRose-27B-GGUF/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/Xylolabs/DaisyRose-27B-GGUF/blob/main/BENCHMARKS.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
