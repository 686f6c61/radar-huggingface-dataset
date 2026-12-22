# omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF

## Resumen

MiniCPM5-15B-A2.5B-llama_cpp-GGUF es un repositorio de cuantizaciones GGUF del modelo base openbmb/MiniCPM5-15B-A2.5B, un modelo conversacional de mezcla de expertos (MoE) de 15.000 millones de parametros totales con 2.500 millones activos por token. Lo publica el usuario omko-ai bajo su receta propia "Omko Fit v1", orientado a su ejecucion en llama.cpp sobre GPU o CPU.

El principal valor anadido del repositorio es la comparativa de calidad frente a otras nueve compilaciones publicas del mismo modelo base, medida con dos metricas: coincidencia del token mas probable con el modelo original BF16 ("same top token") y divergencia KLD media sobre 1.163.438 tokens de evaluacion. En las tres horquillas de tamano publicadas (5,3 GB, 7,0 GB y 8,6 GB), las compilaciones de Omko obtienen los mejores valores de coincidencia y KLD de su grupo.

Es relevante ahora porque permite ejecutar un MoE de 15B con solo 2,5B activos en equipos de consumo: la compilacion IQ2_S ocupa 5,29 GB y la IQ4_XS 8,63 GB, con una ventana declarada de hasta 524.288 tokens (32.768 configurados en la receta de ejecucion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer; arquitectura interna del base no detallada en la informacion disponible |
| Parametros totales | 15.002.556.640 (aprox. 15B) |
| Parametros activos | 2,5B |
| Longitud de contexto | Hasta 524.288 tokens segun la model card; la receta de ejecucion recomienda 32.768 |
| Tipos de cuantizacion | IQ2_S (5,3 GB), IQ3_XS (7,0 GB), IQ4_XS (8,6 GB) |
| Idiomas soportados | No disponible |
| Licencia | OOML (licencia propia del autor, "other") |
| Formato de pesos | GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo base es un MoE conversacional de 15B parametros totales con 2,5B activos por token, lo que reduce el coste computacional por token respecto a un denso de 15B. La informacion proporcionada no detalla el numero de expertos, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

El repositorio no contiene un modelo entrenado desde cero, sino compilaciones cuantizadas del base mediante la receta "Omko Fit v1". La validacion de estas compilaciones se hizo comparando cada build con el modelo original en BF16 sobre 1.163.438 tokens generados a partir de 600 prompts de dominios publicos de chat, codigo, uso de herramientas, matematicas y multilingue, midiendo coincidencia del siguiente token y KLD media sobre los 1.024 tokens mas probables del original. Las compilaciones soportan el modelo base con 32.768 tokens de contexto, sin MTP (multi-token prediction) y sin vision, en Linux con CUDA.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento, codigo, matematicas y uso de herramientas: los dominios evaluados en la validacion de las cuantizaciones incluyen chat, coding, tool-use, math y multilingue.
- API compatible con OpenAI mediante llama-server, lo que facilita la integracion en agentes y aplicaciones existentes.
- Ventana de contexto ampliable hasta 524.288 tokens segun la model card (32.768 en la receta recomendada).
- Entrada solo de texto: no hay soporte de vision en estas compilaciones.
- No se documentan capacidades de audio, modo thinking ni function calling nativo mas alla de lo implicito en los dominios de evaluacion.

## Casos de uso

- Asistentes conversacionales autoalojados: con 5,3 GB en IQ2_S o 8,6 GB en IQ4_XS, el modelo cabe en una GPU de consumo y expone una API OpenAI-compatible en localhost, adecuada para prototipos y despliegues privados sin dependencia de la nube.
- Agentes con uso de herramientas: el modelo base fue evaluado en dominios de tool-use y su API compatible con OpenAI permite conectarlo a frameworks de agentes existentes sin adaptadores.
- Generacion de codigo en local: el dominio de coding forma parte del conjunto de evaluacion; la cuantizacion IQ4_XS conserva un 94,3% de coincidencia con el original, suficiente para autocompletado y generacion asistida en entornos sin GPU dedicada.
- Procesamiento de documentos largos: la ventana declarada de hasta 524.288 tokens permite resumir o consultar documentos extensos, aunque en la practica la receta recomienda 32.768 por coste de memoria KV.
- Despliegue en CPU o GPU Vulkan: la model card indica soporte para cualquier GPU o CPU compatible con llama.cpp, incluyendo builds Vulkan para Linux y Windows, lo que habilita inferencia en portatiles y servidores sin CUDA.
- Evaluacion comparativa de cuantizaciones: el repositorio publica tablas de same top token y KLD frente a nueve builds de terceros, util para elegir el compromiso tamano/calidad en pipelines de produccion.
- Chat multilingue: el conjunto de evaluacion incluye prompts multilingues, aunque la lista de idiomas soportados no esta publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card publica metricas de fidelidad de cuantizacion frente al modelo original BF16 (1.163.438 tokens, 600 prompts):

| Build | Tamano (GB) | Same top token | Mean KLD |
|---|---|---|---|
| Omko IQ2_S | 5,29 | 89,6% | 0,096 |
| bartowski IQ2_S | 5,29 | 84,3% | 0,205 |
| maternion IQ2_S-2.84bpw | 5,33 | 83,8% | 0,217 |
| mudler APEX-I-Nano | 5,33 | 76,7% | 0,430 |
| Omko IQ3_XS | 7,00 | 92,2% | 0,054 |
| bartowski Q3_K_S | 7,00 | 91,1% | 0,063 |
| bartowski IQ3_XS | 7,00 | 88,2% | 0,141 |
| maternion IQ3_S-3.75bpw | 7,04 | 90,1% | 0,080 |
| mudler APEX-I-Compact | 7,38 | 88,5% | 0,106 |
| Omko IQ4_XS | 8,63 | 94,3% | 0,027 |
| bartowski IQ4_XS | 8,63 | 93,4% | 0,036 |
| maternion IQ4_XS-4.60bpw | 8,63 | 94,3% | 0,026 |

KLD menor es mejor. Las metricas solo son comparables dentro de la misma columna y texto de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,3 GB (IQ2_S), 7,0 GB (IQ3_XS) y 8,6 GB (IQ4_XS) solo para pesos; hay que sumar la memoria de la cache KV segun contexto.
- GPU recomendadas: cualquier GPU soportada por llama.cpp (CUDA o Vulkan); la model card cita explicitamente Linux con CUDA y builds Vulkan para Linux y Windows.
- Cabe en GPU de consumo: si, las tres compilaciones caben en tarjetas de 8 GB o mas (IQ2_S e IQ3_XS con holgura; IQ4_XS justo en 8 GB sin margen para cache KV).
- Opciones de despliegue: llama.cpp (build b12969 o superior) mediante llama-server con API OpenAI-compatible; Ollama 0.40.22 o posterior; descarga directa con `-hf omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay datos de modelos comparables de la misma categoria en la informacion proporcionada. La unica comparativa disponible es entre compilaciones cuantizadas del mismo modelo base (ver tabla de benchmarks): frente a builds de bartowski, maternion y mudler en tamanos equivalentes, las de Omko obtienen mayor coincidencia de token y menor KLD en las tres horquillas.

| Compilacion | Tamano | Same top token | Mean KLD | Licencia |
|---|---|---|---|---|
| Omko IQ2_S / IQ3_XS / IQ4_XS | 5,3 / 7,0 / 8,6 GB | 89,6% / 92,2% / 94,3% | 0,096 / 0,054 / 0,027 | OOML |
| bartowski (IQ2_S, Q3_K_S, IQ4_XS) | 5,3 / 7,0 / 8,6 GB | 84,3% / 91,1% / 93,4% | 0,205 / 0,063 / 0,036 | No disponible |
| maternion (IQ2_S, IQ3_S, IQ4_XS) | 5,3 / 7,0 / 8,6 GB | 83,8% / 90,1% / 94,3% | 0,217 / 0,080 / 0,026 | No disponible |
| mudler APEX (Nano, Compact) | 5,3 / 7,4 GB | 76,7% / 88,5% | 0,430 / 0,106 | No disponible |

## Limitaciones y advertencias

- Licencia OOML propia del autor ("other"): hay que revisar el archivo LICENSE antes de cualquier uso comercial; no se detallan condiciones en la informacion disponible.
- Solo texto: estas compilaciones no incluyen vision ni MTP, segun la model card.
- Las cuantizaciones de 2 y 3 bits degradan la fidelidad respecto al BF16 original (89,6% y 92,2% de coincidencia de token); para tareas sensibles conviene IQ4_XS o el modelo base sin cuantizar.
- La ventana maxima declarada (524.288 tokens) no se ha validado en estas compilaciones; la receta recomienda 32.768, y contextos mayores incrementan mucho el consumo de memoria KV.
- Riesgo de alucinacion y sesgos: no hay informacion especifica sobre sesgos del modelo base en los datos proporcionados.
- Idiomas soportados no documentados; la evaluacion incluye prompts multilingues pero no se publica la lista de idiomas.
- Requiere llama.cpp b12969 o superior; builds anteriores pueden no cargar correctamente el modelo.
- El repositorio pesa 20,9 GB en total, pero cada descarga individual es de 5,3 a 8,6 GB.

## Enlaces

- Repositorio GGUF: https://huggingface.co/omko-ai/MiniCPM5-15B-A2.5B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Receta Omko Fit v1 (changelog): https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
