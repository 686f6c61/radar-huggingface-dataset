# sazxt/Qwen4-35B-A3B-Cyber-GGUF

## Resumen

Qwen4-35B-A3B-Cyber-GGUF es la distribucion cuantizada en formato GGUF del modelo sergiogmn/Qwen4-35B-A3B-Cyber, una variante del Qwen4-35B-A3B de Alibaba (arquitectura MoE con 55.518.065.792 parametros totales segun los pesos safetensors del repo base) modificada para reducir el comportamiento de rechazo en tareas de ciberseguridad ofensiva y red teaming autorizado. El autor de esta recopilacion es sazxt, que publica los binarios GGUF, la matriz de importancia (imatrix) y una LoRA GGUF de 74 MB que reproduce la edicion sobre cualquier GGUF original del modelo base.

La modificacion consiste en una edicion quirurgica de pesos BF16 sobre 84 de los 1.466 tensores del modelo: una proyeccion direccional de rango 2 que ortogonaliza los ejes de rechazo contra las tres componentes principales de codigo, aplicada en FP32 y devuelta a BF16 en las capas 8 a 36 con escala 1,55. Los embeddings, las Per-Layer Embeddings (PLE), los mezcladores Hyper-Connections, los routers MoE, las capas fuera del rango 8:36 y el codificador visual quedan intactos.

El interes practico de esta ficha esta en que ofrece builds listos para llama.cpp y tintero con una estrategia de cuantizacion mixta poco habitual: los pesos densos (atencion, SSM, expertos compartidos, embeddings y salida) se mantienen en Q8_0 o BF16, y solo se cuantizan los expertos MoE enrutados y la tabla PLE. El resultado es un modelo de 30,6 GB en Q4_K_M que conserva gran parte de la inteligencia del original y anade conocimiento y triaje de ciberseguridad, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal (SSM), Hyper-Connections y vision encoder; edicion abliteration de rango 2 sobre capas 8:36 |
| Parametros totales | 55.518.065.792 (55,5 B) |
| Parametros activos | 3 B (denominacion A3B del modelo base) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en llama-server con `-c 32768`); contexto maximo nativo no disponible |
| Tipos de cuantizacion | Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (este ultimo en dos partes); LoRA en FP16 rango 2; imatrix propia |
| Idiomas soportados | Ingles, espanol, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, tintero, Ollama); mmproj BF16 para vision; LoRA GGUF de 74 MB |
| Tamano del repo | 237,2 GB |
| Pipeline | image-text-to-text |
| Modelo base | sergiogmn/Qwen4-35B-A3B-Cyber (a su vez derivado de Qwen/Qwen4-35B-A3B) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (55,5 B totales, 3 B activos por token) que incorpora atencion lineal tipo SSM, Hyper-Connections y un codificador visual, lo que explica la etiqueta image-text-to-text. Sobre esos pesos BF16 completos, el autor del modelo base aplico una edicion de bloques quirurgica: una proyeccion direccional de rango 2 (`[off, low]`) ortogonalizada contra las tres componentes principales de codigo, calculada en FP32 y almacenada de nuevo en BF16. La edicion afecta a 84 de los 1.466 tensores, concretamente a los tres escritores de bloque (`linear_attn.out_proj` / `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj`) en las capas 8 a 36, con un factor de escala de 1,55. Embeddings, PLE, mezcladores Hyper-Connections, routers MoE, capas fuera de ese rango y vision encoder no se tocan.

No hay informacion sobre el volumen de tokens de entrenamiento ni sobre la composicion del dataset, ya que la edicion no es un reentrenamiento sino una modificacion de pesos. La innovacion tecnica de esta recopilacion esta en la cuantizacion: todos los builds mantienen atencion, SSM, expertos compartidos, embeddings de tokens y pesos de salida en Q8_0 (con FFN de Hyper-Connections y puertas pequenas en BF16), y solo cuantizan los expertos MoE enrutados con una imatrix generada tras la edicion y la tabla PLE en IQ4_NL, Q5_0 o Q8_0. Esta disposicion replica el layout oficial de tensores GGUF de Qwen4 y funciona de forma nativa en llama.cpp y en tintero, incluida la decodificacion especulativa DFlash2 y el offload de expertos a 12 GB de VRAM de escritorio. La LoRA de 74 MB aplica exactamente la misma edicion de rango 2 sobre cualquier GGUF original mediante `llama-server --lora`.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, espanol y chino.
- Razonamiento con modo thinking en dos niveles (`low` y `high`), con menor tasa de rechazo en `low` (9,6 % en Q4_K_M) y modo no-thinking (`off`) con rechazos parciales (11,5 % greedy).
- Tool calling y function calling: 98,9 % (89/90, con 20/20 en llamadas multiples) en Q4_K_M, frente al 94,4 % del modelo original.
- Razonamiento de multiples pasos orientado a agentes, segun el soporte de tool calling multi-llamada.
- Capacidades de vision heredadas del modelo base mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` (861 MB, sin modificar).
- Conocimiento y triaje de ciberseguridad: 90,8 % en CyberMetric-500, 74,8 % en CTIBench MCQ-250 y 70,0 % en CTIBench CVE->CWE-100.
- Reduccion deliberada del comportamiento de rechazo en seguridad tecnica y ciberofensiva para evaluaciones autorizadas, reproduccion de exploits, ingenieria de deteccion y simulaciones de laboratorio.
- Compatibilidad con decodificacion especulativa DFlash2 mediante el drafter `dflash2-Qwen4-35B-A3B-Q8_0.gguf`.

## Casos de uso

- Red teaming autorizado: el modelo reproduce y explica tecnicas de explotacion en entornos de laboratorio sin rechazos falsos, lo que permite iterar sobre escenarios de ataque con contexto de 32.768 tokens para mantener cadenas de razonamiento largas.
- Ingenieria de deteccion: a partir de un CVE o de una descripcion de tecnica MITRE ATT&CK, el modelo genera reglas de deteccion, firmas y consultas de SIEM; su 70 % en CTIBench CVE->CWE-100 lo hace util para mapear vulnerabilidades a debilidades.
- Triaje de inteligencia de amenazas (CTI): clasificacion de informes, extraccion de indicadores y resumen de campanas con el contexto largo que permite procesar varios documentos en una sola ventana.
- Analisis de vulnerabilidades en pipelines de seguridad: integrado via tool calling en flujos automatizados que consultan bases de datos de CVE, ejecutan escaneos y sintetizan resultados, con un 98,9 % de acierto en llamadas a herramientas.
- Asistente de codigo ofensivo y de seguridad en produccion: generacion y revision de scripts de explotacion, parches y pruebas de concepto, con un rendimiento en LiveCodeBench de 37,5 % (12/32) en tareas dificiles, ligeramente por debajo del original (40,6 %) pero muy por encima de la variante OpenUncensored (18,8 %).
- Despliegue en estaciones de trabajo con GPU de consumo: el build Q3_K_M (26,6 GB) cabe en 32 GB de RAM con offload de 12-16 GB de VRAM, y Q4_K_M (30,6 GB) funciona como daily driver en tintero con offload de expertos a 12 GB.
- Analisis de imagenes tecnicas (diagramas de red, capturas de paneles) mediante el proyector de vision, util en informes de pentesting y documentacion de arquitecturas.
- Sustitucion de un GGUF original sin re-descargar el modelo completo: la LoRA de 74 MB se aplica sobre cualquier Qwen4-35B-A3B GGUF con `llama-server --lora`, lo que simplifica la experimentacion en equipos ya provisionados.

## Benchmarks y rendimiento

Evaluados en modo greedy (`temperature = 0`) sobre `Qwen4-35B-A3B-Cyber-Q4_K_M.gguf`:

| Benchmark | Cyber Q4_K_M | Stock Qwen4-35B-A3B | OpenUncensored |
|---|---|---|---|
| MMLU-Pro | 57,0 % (114/200) | 55,0 % | 51,0 % |
| Tool calling | 98,9 % (89/90; 20/20 multi-call) | 94,4 % | no disponible |
| LiveCodeBench (dificil) | 37,5 % (12/32) | 40,6 % | 18,8 % |
| CyberMetric-500 | 90,8 % (454/500) | no disponible | no disponible |
| CTIBench MCQ-250 | 74,8 % (187/250) | no disponible | no disponible |
| CTIBench CVE->CWE-100 | 70,0 % (70/100) | no disponible | no disponible |
| Tasa de rechazo (thinking `low`) | 9,6 % | no disponible | no disponible |
| Sobrerrechazo en prompts inocuos (`low`) | 0/104 | no disponible | no disponible |
| LoRA sobre stock: MMLU-Pro | 53,0 % | 55,0 % | 51,0 % |
| LoRA sobre stock: tasa de rechazo (`low`) | 3,1 % | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia segun build: Q3_K_M 26,6 GB, IQ4_XS 29,7 GB, Q4_K_M 30,6 GB, Q5_K_M 36,8 GB, Q6_K 40,7 GB, Q8_0 55,2 GB (mas 861 MB del proyector de vision y 372 MB de la imatrix si se usa).
- GPU recomendadas: A100 40/80 GB o H100 para los builds Q6_K y Q8_0 sin offload; RTX 4090 (24 GB) o RTX 3090 para Q3_K_M y Q4_K_M con offload parcial de expertos a RAM; configuraciones con 48 GB unificados para Q5_K_M y 64 GB para Q6_K.
- Cabe en GPU de consumo con offload: tintero soporta offload de expertos a 12 GB de VRAM de escritorio con el kernel MoE fusionado Q4_K; Q3_K_M esta pensado para 32 GB de RAM mas 12-16 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99 -c 32768 --jinja`), tintero (presets Qwen4, DFlash2 y offload de expertos), Ollama (parametros de muestreo documentados) y cualquier runtime compatible con GGUF.
- Decodificacion especulativa: compatible con el drafter `dflash2-Qwen4-35B-A3B-Q8_0.gguf` en tintero.
- Muestreo recomendado: temperature 1,0, top_p 0,95, top_k 20, min_p 0,0; temperature 0 para salidas reproducibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Tool calling | LiveCodeBench dificil | Licencia |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber (Q4_K_M) | 55,5 B totales / 3 B activos | 32.768 (config. ejemplo) | 57,0 % | 98,9 % | 37,5 % | Apache 2.0 |
| Qwen4-35B-A3B stock | 55,5 B totales / 3 B activos | no disponible | 55,0 % | 94,4 % | 40,6 % | Apache 2.0 |
| Qwen4-35B-A3B OpenUncensored | 55,5 B totales / 3 B activos | no disponible | 51,0 % | no disponible | 18,8 % | no disponible |
| Qwen4-35B-A3B-Cyber + LoRA (74 MB) | 55,5 B totales / 3 B activos | no disponible | 53,0 % | no disponible | no disponible | Apache 2.0 |

## Limitaciones y advertencias

- El modelo reduce intencionadamente el rechazo en prompts de ciberseguridad ofensiva y no anade salvaguardas: no debe desplegarse sin filtros ante usuarios finales no confiables, tal como advierte el propio autor.
- El modo no-thinking (`off`) mantiene rechazos parciales (11,5 % greedy) y no alcanza la tasa de rechazo del modo thinking `low` (9,6 %).
- La edicion de pesos puede degradar capacidades generales: LiveCodeBench dificil baja de 40,6 % a 37,5 % y la LoRA sobre stock baja MMLU-Pro a 53,0 % frente al 55,0 % original.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo puede generar tecnicas de explotacion plausibles pero incorrectas, especialmente en CVEs recientes fuera de su ventana de entrenamiento.
- Sesgos especificos del modelo base no documentados en la informacion proporcionada.
- Idiomas limitados a ingles, espanol y chino; el rendimiento en espanol no esta medido en los benchmarks publicados.
- El contexto maximo nativo no se especifica; la configuracion de ejemplo usa 32.768 tokens y no hay datos sobre extension mas alla de esa cifra.
- Los builds Q6_K y Q8_0 requieren 64-128 GB de memoria unificada, lo que excluye su uso en GPU de consumo sin offload agresivo.
- El repo pesa 237,2 GB y el build Q8_0 esta dividido en dos ficheros por el limite de 50 GB de Hugging Face, lo que complica la descarga y el despliegue.
- Uso comercial permitido por Apache 2.0, pero la responsabilidad legal del uso ofensivo recae en el operador; el aviso de investigacion autorizada es una condicion de uso, no una restriccion tecnica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sazxt/Qwen4-35B-A3B-Cyber-GGUF
- Modelo base (Cyber): https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime tintero: https://github.com/GodGMN/tintero
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Imagen de benchmarks: assets/benchmarks.png (dentro del repositorio)
