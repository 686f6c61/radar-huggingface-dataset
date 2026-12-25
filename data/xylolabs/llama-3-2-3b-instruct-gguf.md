# Xylolabs/Llama-3.2-3B-Instruct-GGUF

## Resumen

`Xylolabs/Llama-3.2-3B-Instruct-GGUF` es una coleccion de cuantizaciones GGUF calibradas con imatrix del modelo base `meta-llama/Llama-3.2-3B-Instruct` (revision `0cb88a4f`), publicada por Xylolabs para su uso con `llama.cpp` y ecosistemas compatibles (Ollama, servidores GGUF, endpoints compatibles con la API de OpenAI). El modelo base es un transformer denso de 3.212.749.888 parametros desarrollado por Meta, ajustado para instrucciones y conversacion, con una ventana de contexto de 128.000 tokens segun la documentacion de Llama 3.2 (la model card de esta cuantizacion no la detalla).

La relevancia de esta publicacion es practica: ofrece variantes desde `IQ1_S` (0,87 GB) hasta `Q8_0` (3,42 GB) con metricas de fidelidad frente a la referencia BF16 (divergencia KL y acuerdo top-1 en WikiText-2 y prosa reservada), lo que permite elegir el punto de la curva tamano/calidad para despliegues en CPU, GPUs de gama media o Apple Silicon. El repo ocupa 29,9 GB en total y acumula 24.681 descargas.

La ficha se centra en la cuantizacion publicada; los datos de arquitectura, entrenamiento e idiomas del modelo base se indican como no disponibles cuando no aparecen en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Llama 3.2 3B Instruct; detalles de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 3.212.749.888 (3,21 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el autor indica ejecucion con hasta 32K de contexto en GPUs de 6 GB o mas con `Q8_0` |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, Q2_K, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy en `USE_POLICY.md`) |
| Formato de pesos | GGUF (safetensors solo en el modelo base original) |

Rango de tamanos de los ficheros GGUF: de 0,87 GB (`IQ1_S`) a 3,42 GB (`Q8_0`).

## Arquitectura y entrenamiento

El artefacto es una conversion a GGUF y posterior cuantizacion del checkpoint `meta-llama/Llama-3.2-3B-Instruct` de Meta. La cuantizacion emplea calibracion imatrix, una tecnica de `llama.cpp` que estima la importancia de cada peso a partir de estadisticas de activaciones sobre un corpus de calibracion, lo que mejora la retencion de calidad en niveles bajos de bits (especialmente en las variantes IQ1 e IQ2) frente a cuantizacion uniforme.

Xylolabs documenta la fidelidad de cada variante frente a una referencia BF16 en GGUF mediante dos metricas: divergencia KL media y acuerdo top-1 del siguiente token, evaluadas en WikiText-2 y en prosa reservada. La calidad crece de forma monotona con el tamano del fichero: desde KL 2,506769 / top-1 34,17% en `IQ1_S` hasta KL 0,000587 / top-1 98,68% en `Q8_0`. El punto de equilibrio recomendado para uso general es `Q4_K_M` (2,02 GB, KL 0,020474, top-1 92,72%).

No se dispone en la informacion proporcionada de datos sobre el corpus de entrenamiento del modelo base, numero de tokens, composicion del dataset ni etapas de alineacion (RLHF/DPO).

## Capacidades

- Generacion de texto conversacional en formato instruct (chat multi-turno), con plantilla de chat del modelo base Llama 3.2 Instruct.
- Razonamiento textual y respuesta a instrucciones; el modelo base esta ajustado para seguir instrucciones, aunque no se documentan modos de razonamiento extendido en esta cuantizacion.
- Generacion de codigo y matematicas basicas, limitada por el tamano de 3B parametros.
- Soporte de cuantizacion selectiva por bits: permite sacrificar calidad por tamano segun el presupuesto de memoria.
- Ejecucion local en CPU, GPU y Apple Silicon mediante `llama.cpp` y runners compatibles con GGUF.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repo) y con el flujo `llama-cli -hf` de descarga directa desde el Hub.
- Capacidades multimodales, tool calling nativo, agentes multi-paso y multilinguismo: no documentadas en la informacion proporcionada para esta cuantizacion.

## Casos de uso

- Asistentes conversacionales locales en portatil o sobremesa: ejecutando `Q4_K_M` (2,02 GB) con `llama.cpp`, el modelo cabe en cualquier GPU con 4 GB o mas de VRAM y en Apple Silicon, permitiendo un chatbot privado sin conexion a servicios externos.
- Clasificacion y resumen de documentos en pipelines batch: la variante `Q8_0` mantiene un acuerdo top-1 del 98,68% frente a BF16, adecuada cuando la fidelidad al modelo original importa mas que la velocidad y se procesan volumenes moderados en CPU.
- Prototipado rapido de aplicaciones LLM: la descarga directa con `llama-cli -hf Xylolabs/Llama-3.2-3B-Instruct-GGUF:Q4_K_M` permite validar prompts y plantillas de chat en minutos sin infraestructura GPU dedicada.
- Despliegue en dispositivos con memoria muy limitada: las variantes `IQ2_M` (1,23 GB) e `IQ3_S` (1,54 GB) permiten ejecutar el modelo en Raspberry Pi, mini-PC o contenedores con pocos GB de RAM, aceptando la perdida de calidad documentada (top-1 68,84% y 81,03% respectivamente en WikiText-2).
- Evaluacion comparativa de cuantizaciones en investigacion: las metricas KL y top-1 publicadas por variante sirven como referencia reproducible para estudiar el impacto de imatrix y de los esquemas IQ frente a los K-quants clasicos en modelos de 3B.
- Generacion de texto en entornos sin GPU dentro de CI: integrable en scripts de documentacion o generacion de changelogs con una imagen de contenedor pequena y sin dependencias CUDA, usando `Q5_K_M` (2,32 GB) para mayor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion frente a la referencia BF16 en GGUF.

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL prosa reservada | Top-1 prosa reservada |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 0,87 GB | 2,506769 | 34,17% | 3,022378 | 23,54% |
| IQ1_M | 0,92 GB | 1,566647 | 48,55% | 2,053456 | 36,45% |
| IQ2_XXS | 1,02 GB | 0,850036 | 60,91% | 1,262626 | 49,00% |
| IQ2_M | 1,23 GB | 0,336567 | 74,09% | 0,448477 | 68,84% |
| IQ3_S | 1,54 GB | 0,102076 | 85,58% | 0,162659 | 81,03% |
| Q3_K_M | 1,69 GB | 0,059207 | 88,29% | 0,090798 | 84,63% |
| IQ4_XS | 1,83 GB | 0,026521 | 91,81% | 0,041784 | 89,55% |
| Q4_K_M | 2,02 GB | 0,020474 | 92,72% | 0,031131 | 90,67% |
| Q5_K_M | 2,32 GB | 0,007542 | 95,61% | 0,012022 | 94,28% |
| Q6_K | 2,64 GB | 0,003542 | 97,02% | 0,005878 | 95,75% |
| Q8_0 | 3,42 GB | 0,000587 | 98,68% | 0,001137 | 98,23% |

(Subconjunto representativo; la model card incluye la tabla completa con 18 variantes.)

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero mas el cache KV. `Q8_0` (3,42 GB) entra en GPUs de 6 GB o mas; `Q4_K_M` (2,02 GB) entra en GPUs de 4 GB; `IQ2_M` (1,23 GB) puede ejecutarse en menos de 2 GB.
- GPU recomendadas: segun el autor, el modelo cabe en GPUs de 6 GB o mas y en Apple Silicon Mac a hasta 32K de contexto usando `Q8_0`. No se especifican modelos concretos (A100, H100, RTX 4090) en la informacion proporcionada.
- Cabe en GPU de consumo: si, en tarjetas consumer con 4 GB o mas de VRAM para `Q4_K_M` y con 6 GB o mas para `Q8_0`; tambien en Mac con memoria unificada.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`), Ollama y cualquier runtime compatible con GGUF; el repo esta marcado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles. No se han publicado cifras de tokens por segundo en la informacion proporcionada.
- Tamano en disco del repo completo: 29,9 GB, por incluir todas las variantes de cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-3B-Instruct-GGUF | 3,21 B | Hasta 32K segun el autor | GGUF (18 cuantizaciones) | Llama 3.2 Community License | Cuantizaciones imatrix con metricas KL y top-1 por variante |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128K segun la documentacion de Meta) | Safetensors (BF16) | Llama 3.2 Community License | Modelo base original; requiere mas memoria |
| Cuantizaciones GGUF de terceros del mismo modelo base | 3,21 B | Segun el runner | GGUF | Llama 3.2 Community License | Existen publicaciones equivalentes de la comunidad; no dispongo de datos concretos en la informacion proporcionada |
| Llama 3.2 1B Instruct | 1,24 B | 128K segun la documentacion de Meta | Safetensors / GGUF | Llama 3.2 Community License | Alternativa mas ligera, menor calidad; datos de este repo no disponibles |

No se han encontrado en la informacion proporcionada comparativas de benchmarks frente a otros modelos, por lo que la comparativa se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- Riesgo de alucinacion propio de un modelo de 3 B parametros en tareas de conocimiento factual y razonamiento complejo; no usar como fuente de verdad sin verificacion.
- Las cuantizaciones de muy baja precision (IQ1 e IQ2) presentan degradacion severa documentada: `IQ1_S` solo alcanza un 34,17% de top-1 en WikiText-2. No recomendadas para produccion.
- Las metricas de fidelidad (KL y top-1) miden la similitud con BF16, no la calidad absoluta en tareas; no sustituyen a una evaluacion propia en el caso de uso.
- Restricciones de licencia: se aplica la Llama 3.2 Community License, con Acceptable Use Policy en `USE_POLICY.md`. Es necesario revisar las condiciones de uso comercial y atribucion antes de desplegar.
- Idioma: no se documentan idiomas soportados en esta cuantizacion; el modelo base Llama 3.2 esta orientado principalmente al ingles según la documentacion de Meta, con reservas para castellano.
- Contexto: la model card solo garantiza hasta 32K de contexto en GPUs de 6 GB o mas con `Q8_0`; el uso de ventanas mayores depende del runner y del cache KV disponible.
- Repo de gran tamano (29,9 GB) si se descarga completo; conviene descargar solo el fichero de la cuantizacion deseada mediante `llama-cli -hf`.
- No se documentan evaluaciones de sesgo ni de seguridad especificas para esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Guia del autor: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del proyecto de cuantizacion (assets referenciados): https://github.com/XylolabsInc/tensix-bfp-gptq
