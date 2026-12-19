# sergiogmn/Qwen4-35B-A3B-Cyber-GGUF

## Resumen

Qwen4-35B-A3B-Cyber-GGUF es la distribucion cuantizada en formato GGUF del modelo Qwen4-35B-A3B-Cyber, un ajuste de Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales con 3.000 millones activos) publicado por el usuario sergiogmn. El modelo base es un transformer MoE de Qwen con atencion hibrida (linear attention y atencion clasica), Per-Layer Embeddings (PLE), Hyper-Connections y un encoder de vision, especializado en ciberseguridad ofensiva y defensiva mediante una edicion quirurgica de pesos en BF16 que reduce la tasa de rechazos en prompts tecnicos de seguridad.

El repositorio ofrece builds GGUF con imatrix (Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0), dos builds GSQ-RCO de ISTA-DASLab para tarjetas de 12 GB (IQ2_S e IQ3_XXS) y un LoRA GGUF de 74 MB que aplica la misma edicion sobre cualquier GGUF original de Qwen4-35B-A3B. La relevancia actual radica en que permite ejecutar un modelo MoE de 35B con capacidades de vision, tool calling y razonamiento en hardware de consumo mediante llama.cpp o tintero, manteniendo el rendimiento en tareas generales (57,0% en MMLU-Pro frente al 55,0% del modelo original) mientras mejora el conocimiento de ciberseguridad (90,8% en CyberMetric-500).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (linear attention + atencion clasica, PLE, Hyper-Connections, encoder de vision) |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado por el autor) |
| Parametros activos | 3B (segun nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0, GSQ-RCO IQ2_S (2,75 bpw), GSQ-RCO IQ3_XXS (3,25 bpw), LoRA GGUF de 74 MB |
| Idiomas soportados | en, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE con 35B parametros totales y 3B activos por token. La arquitectura combina capas de atencion lineal y atencion clasica, Per-Layer Embeddings (PLE), mezcladores Hyper-Connections y un encoder de vision, lo que justifica la etiqueta de pipeline image-text-to-text. La edicion de seguridad se aplica sobre 84 de los 1.466 tensores del modelo: una proyeccion direccional de rango 2 sobre los ejes de rechazo (ortogonalizados frente a los tres componentes principales de codigo), aplicada en FP32 y almacenada de nuevo en BF16 en las capas 8 a 36 con escala 1,55, sobre los tres escritores de bloque (linear_attn.out_proj / self_attn.o_proj, mlp.shared_expert.down_proj y mlp.experts.down_proj). Los embeddings, PLE, mixers Hyper-Connections, routers MoE, capas fuera de 8:36 y el encoder de vision no se modifican.

Las cuantizaciones mantienen los pesos densos (atencion, SSM, expertos compartidos, embeddings y salida) en Q8_0 o BF16, y solo cuantizan los expertos MoE enrutados con una imatrix posterior a la edicion y la tabla PLE (IQ4_NL, Q5_0 o Q8_0). Los builds GSQ-RCO IQ2_S e IQ3_XXS de ISTA-DASLab se re-cuantizan solo en los 84 tensores editados; el resto es identico byte a byte a los archivos originales de ISTA. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, espanol y chino.
- Razonamiento con modo thinking (`low` y `high`) y modo no-thinking (`off`).
- Tool calling y function calling: 98,9% (89/90) en la evaluacion citada, con 20/20 en llamadas multiples.
- Capacidades de vision: pipeline image-text-to-text con encoder de vision intacto.
- Conocimiento y triaje de ciberseguridad: CyberMetric-500 (90,8%), CTIBench MCQ-250 (74,8%) y CTIBench CVE->CWE-100 (70,0%).
- Reduccion intencionada de rechazos en prompts tecnicos de seguridad ofensiva (abliteration): 9,6% de rechazos en modo thinking `low` sobre Q4_K_M, 0/104 de sobre-rechazos en prompts benignos.
- Decodificacion especulativa DFlash2 y offload de expertos para tarjetas de 12 GB en tintero.
- Aplicacion de la edicion mediante LoRA GGUF de 74 MB sobre cualquier GGUF original de Qwen4-35B-A3B con `llama-server --lora`.

## Casos de uso

- Investigacion autorizada en ciberseguridad: el modelo reproduce exploits y analiza vulnerabilidades en laboratorios y evaluaciones autorizadas sin rechazos falsos, gracias a la edicion de abliteration sobre las capas 8 a 36.
- Red-team engineering: generacion de payloads y tecnicas de ataque en entornos controlados, con 0/12 rechazos frente a 9/12 del archivo original de ISTA en la prueba de humo citada.
- Analisis de inteligencia de amenazas (CTI): clasificacion de CVE a CWE (70,0% en CTIBench CVE->CWE-100) y respuesta a preguntas tecnicas de seguridad (90,8% en CyberMetric-500).
- Ingenieria de deteccion: redaccion de reglas y firmas a partir de descripciones de amenazas, aprovechando el conocimiento de seguridad y el soporte multilingue (en, es, zh).
- Asistentes de codigo en pipelines CI/CD: el 98,9% en tool calling permite integrar el modelo como agente que invoca herramientas de analisis estatico, escaneo de dependencias o consulta de bases de vulnerabilidades.
- Despliegue en estaciones de trabajo con GPU de 12 GB: los builds GSQ-RCO IQ2_S (11,88 GB en GPU) e IQ3_XXS (15,5 GB) permiten ejecutar el modelo MoE con offload de expertos en tarjetas consumer.
- Analisis de imagenes tecnicas: el encoder de vision intacto permite procesar capturas de pantalla, diagramas de red o trazas en flujos de triaje.
- Evaluacion de seguridad de agentes: el modelo sirve como sujeto de pruebas para medir resistencia a inyeccion de prompts (18,4% de seguimiento sin defensa en SPDE, 0,2% con spotlighting).

## Benchmarks y rendimiento

| Benchmark | Qwen4-35B-A3B-Cyber (Q4_K_M) | Qwen4-35B-A3B original | OpenUncensored |
|---|---|---|---|
| MMLU-Pro | 57,0% (114/200) | 55,0% | 51,0% |
| Tool calling | 98,9% (89/90; 20/20 multi-call) | 94,4% | no disponible |
| LiveCodeBench (hard) | 37,5% (12/32) | 40,6% | 18,8% |
| CyberMetric-500 | 90,8% (454/500) | no disponible | no disponible |
| CTIBench MCQ-250 | 74,8% (187/250) | no disponible | no disponible |
| CTIBench CVE->CWE-100 | 70,0% (70/100) | no disponible | no disponible |
| Perplejidad (wikitext-2, IQ3_XXS) | 7,69 | 7,47 (archivo ISTA) | no disponible |
| Rechazos en prueba ofensiva (IQ3_XXS) | 0/12 | 9/12 (archivo ISTA) | no disponible |
| Tasa de seguimiento de inyeccion (SPDE, 952 casos, sin defensa) | 18,4% | 4,6% | no disponible |
| Tasa de seguimiento con spotlighting | 0,2% | no disponible | no disponible |
| Rechazos modo thinking `low` (Q4_K_M) | 9,6% | no disponible | no disponible |
| Rechazos modo no-thinking `off` (greedy) | 11,5% | no disponible | no disponible |
| LoRA GGUF (MMLU-Pro) | 53,0% | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada segun build: Q3_K_M 26,6 GB; IQ4_XS 29,7 GB; Q4_K_M 30,6 GB; Q5_K_M 36,8 GB; Q6_K 40,7 GB; Q8_0 55,2 GB; GSQ-RCO IQ2_S 13,4 GB (11,88 GB en GPU) mas tabla n-gram Q8_0 de 21,8 GB; GSQ-RCO IQ3_XXS 15,5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para Q5_K_M, Q6_K y Q8_0; RTX 4090 (24 GB) para Q3_K_M con offload parcial; tarjetas de 12 GB para los builds GSQ-RCO IQ2_S e IQ3_XXS con offload de expertos.
- Cabe en GPU consumer: si, en RTX 4090 con Q3_K_M y offload, y en tarjetas de 12 GB con los builds GSQ-RCO.
- Opciones de despliegue: llama.cpp (llama-server, con soporte de `--lora` y `--ple`), tintero (con decodificacion especulativa DFlash2 y offload de expertos para 12 GB), seppia (para intercambio de Engram Q8_0/BF16 con el split de dos shards de Q4_K_M).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-GGUF | 35B totales / 3B activos | no disponible | 57,0% (Q4_K_M) | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | 55,0% | Apache 2.0 | safetensors y GGUF |
| OpenUncensored (variante citada) | no disponible | no disponible | 51,0% | no disponible | no disponible |

El modelo mantiene el rendimiento del original en MMLU-Pro (+2,0 puntos) y tool calling (+4,5 puntos), con una caida de 3,1 puntos en LiveCodeBench hard, mientras anade conocimiento especifico de ciberseguridad y reduce rechazos. Frente a OpenUncensored, la variante de sergiogmn obtiene mejores resultados en MMLU-Pro (+6,0), tool calling y LiveCodeBench hard (+18,7).

## Limitaciones y advertencias

- El modelo tiene comportamiento de rechazo reducido de forma intencionada (abliteration); no debe desplegarse sin filtros ante usuarios finales no confiables.
- Mayor vulnerabilidad a inyeccion de prompts en salidas de herramientas no confiables: la tasa de seguimiento sube del 4,6% al 18,4% sin defensa; se recomienda spotlighting o delimitacion estricta de entradas (reduce a 0,2%).
- En modo no-thinking (`off`) persisten rechazos parciales (11,5% greedy); el modo thinking `low` o `high` ofrece la menor tasa (9,6% en `low`).
- La perplejidad del build IQ3_XXS empeora ligeramente frente al archivo original de ISTA (7,69 frente a 7,47 en wikitext-2).
- El recuento de parametros (35B totales / 3B activos) no esta verificado por el autor; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Licencia Apache 2.0 permite uso comercial, pero el aviso del autor restringe el despliegue sin filtros a entornos de investigacion autorizada.
- No se dispone de datos sobre longitud de contexto, sesgos conocidos, composicion del dataset de entrenamiento ni latencia/throughput.
- El repositorio ocupa 320,8 GB; el build Q8_0 esta dividido en dos shards por el limite de 50 GB de Hugging Face.

## Enlaces

- Repositorio GGUF: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Modelo base (safetensors): https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- tintero (runtime con DFlash2 y offload de expertos): https://github.com/GodGMN/tintero
- Dataset SPDE (agent-injection-bench): https://huggingface.co/datasets/maslennikovds/agent-injection-bench
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
