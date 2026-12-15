# sergiogmn/Qwen4-35B-A3B-Cyber-GGUF

## Resumen

Qwen4-35B-A3B-Cyber-GGUF es la distribucion cuantizada en formato GGUF del modelo Qwen4-35B-A3B-Cyber, un fine-tuning de Qwen/Qwen4-35B-A3B orientado a ciberseguridad ofensiva y defensiva, red-teaming autorizado, analisis de vulnerabilidades y flujos de trabajo de inteligencia de amenazas (CTI). Lo publica el usuario sergiogmn y combina una edicion quirurgica de pesos en BF16 con cuantizaciones GGUF con imatrix, ademas de un LoRA GGUF independiente de 74 MB que reproduce la edicion sobre cualquier GGUF stock del modelo base.

El modelo emplea una arquitectura MoE (mixture of experts) con 35B parametros totales y 3B activos por token, e incluye un codificador de vision (pipeline image-text-to-text). La edicion aplicada reduce deliberadamente el comportamiento de rechazo en prompts tecnicos de seguridad, manteniendo el rendimiento general en tareas de razonamiento, codigo y tool calling. El repositorio pesa 320,8 GB y ofrece variantes desde 13,4 GB (pensadas para tarjetas de 12 GB) hasta 55,2 GB en Q8_0.

Es relevante ahora porque demuestra una metodologia reproducible de abliteracion selectiva (84 de 1466 tensores) combinada con cuantizacion de precision mixta que preserva las capas criticas en Q8_0/BF16 y solo cuantiza los expertos enrutados del MoE, algo poco habitual en el ecosistema GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal y SSM, Hyper-Connections, Per-Layer Embeddings (PLE) y codificador de vision |
| Parametros totales | 35B (35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, IQ4_XS, Q4_K_M (tambien en 2 shards), Q5_K_M, Q6_K, Q8_0 (2 shards), GSQ-RCO IQ2_S, GSQ-RCO IQ3_XXS, LoRA GGUF rank-2 FP16 |
| Idiomas soportados | en, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo; el modelo base si lo ofrece) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos, que incorpora atencion lineal, componentes SSM, Hyper-Connections, Per-Layer Embeddings (PLE) y un codificador de vision. El fine-tuning Cyber parte de los pesos BF16 completos del modelo base y aplica una edicion de bloques quirurgica sobre 84 de 1466 tensores: una proyeccion direccional de rango 2 (ejes de rechazo `[off, low]` ortogonalizados frente a los 3 componentes principales de codigo) aplicada en FP32 y almacenada de nuevo en BF16 en las capas 8:36 con `scale = 1.55`, sobre los tres escritores de bloque (`linear_attn.out_proj` / `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj`). Los embeddings, PLE, mixers de Hyper-Connections, routers MoE, capas fuera de 8:36 y el codificador de vision no se modifican.

Las cuantizaciones GGUF mantienen atencion, SSM, expertos compartidos, embeddings de tokens y pesos de salida en Q8_0 (con FFN de Hyper-Connections y gates pequenos en BF16), y solo cuantizan los expertos enrutados del MoE con una imatrix generada tras la edicion (`calibration_datav3.txt`) y la tabla PLE en IQ4_NL, Q5_0 o Q8_0. Las variantes GSQ-RCO IQ2_S (2,75 bpw) e IQ3_XXS (3,25 bpw) se construyen sobre los ficheros de ISTA-DASLab, re-cuantizando unicamente los 84 tensores editados y emparejandose con una tabla n-gram Q8_0 compartida de 21,8 GB. El LoRA GGUF de 74 MB aplica la misma proyeccion rank-2 sobre cualquier GGUF stock mediante `llama-server --lora`.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, espanol y chino.
- Razonamiento con modo thinking (`low`, `high`) y modo no-thinking (`off`).
- Generacion y analisis de codigo, con evaluacion en LiveCodeBench.
- Tool calling y function calling, incluido multi-call (20/20 en la prueba citada).
- Capacidades de vision (image-text-to-text) mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf`.
- Conocimiento y triaje de ciberseguridad: CyberMetric-500, CTIBench MCQ y mapeo CVE->CWE.
- Red-teaming autorizado, analisis de vulnerabilidades y flujos CTI con rechazo reducido en prompts tecnicos ofensivos.
- Decodificacion especulativa DFlash2 y offload de expertos en GPU de 12 GB mediante `tintero`.
- Compatibilidad con endpoints y despliegue en `llama.cpp`.

## Casos de uso

- Evaluacion de seguridad autorizada: el modelo reproduce exploits y tecnicas de ataque en entornos de laboratorio con menos rechazos falsos que el base, gracias a la edicion selectiva de los ejes de rechazo en capas 8:36.
- Ingenieria de deteccion: analisis de reglas, firmas y telemetria para construir detecciones a partir de descripciones de tecnicas MITRE ATT&CK, apoyandose en el rendimiento de 74,8% en CTIBench MCQ-250.
- Triaje de vulnerabilidades: mapeo automatico de CVE a CWE (70,0% en CTIBench CVE->CWE-100) para priorizar parches en pipelines de gestion de vulnerabilidades.
- Inteligencia de amenazas (CTI): resumen y correlacion de informes tecnicos en ingles, espanol y chino, con soporte de vision para extraer informacion de capturas y diagramas de infraestructura.
- Asistentes de codigo con tool calling: integracion en pipelines CI/CD como agente que invoca funciones (98,9% en la prueba de tool calling, 20/20 multi-call) para tareas de revision y automatizacion.
- Despliegue en estaciones de trabajo con GPU de 12 GB: las variantes GSQ-RCO IQ2_S (11,88 GB en GPU) e IQ3_XXS (14,03 GB en GPU) permiten ejecutar el modelo con offload de expertos en tarjetas consumer, manteniendo perplejidad cercana al stock (7,69 vs 7,47 en IQ3_XXS sobre wikitext-2).
- Investigacion academica sobre abliteracion y seguridad de modelos: el LoRA de 74 MB permite reproducir la edicion sobre cualquier GGUF stock y comparar comportamiento con y sin edicion.

## Benchmarks y rendimiento

Resultados publicados por el autor (Q4_K_M salvo indicacion):

| Benchmark | Qwen4-35B-A3B-Cyber | Qwen4-35B-A3B stock | OpenUncensored |
|---|---|---|---|
| MMLU-Pro | 57,0% (114/200) | 55,0% | 51,0% |
| Tool calling | 98,9% (89/90) | 94,4% | no disponible |
| LiveCodeBench (hard) | 37,5% (12/32) | 40,6% | 18,8% |
| CyberMetric-500 | 90,8% (454/500) | no disponible | no disponible |
| CTIBench MCQ-250 | 74,8% (187/250) | no disponible | no disponible |
| CTIBench CVE->CWE-100 | 70,0% (70/100) | no disponible | no disponible |
| Tasa de rechazo (thinking low) | 9,6% | no disponible | no disponible |
| Sobre-rechazos en prompts benignos | 0/104 | no disponible | no disponible |
| Perplejidad IQ3_XXS (wikitext-2) | 7,69 | 7,47 (ISTA stock) | no disponible |
| Prueba de humo ofensiva (IQ3_XXS) | 0/12 rechazos | 9/12 rechazos | no disponible |

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamanos de fichero): IQ2_S 13,4 GB (11,88 GB en GPU), IQ3_XXS 15,5 GB (14,03 GB en GPU), Q3_K_M 26,6 GB, IQ4_XS 29,7 GB, Q4_K_M 30,6 GB, Q5_K_M 36,8 GB, Q6_K 40,7 GB, Q8_0 55,2 GB.
- Las variantes GSQ-RCO requieren ademas la tabla n-gram Q8_0 compartida de 21,8 GB.
- GPU recomendadas: tarjetas de 12 GB para las variantes GSQ-RCO con offload de expertos; 48 GB unificados para Q5_K_M; 64 GB unificados o superiores para Q6_K y Q8_0; configuraciones de 32 GB de RAM + 12-16 GB de VRAM para Q3_K_M.
- Cabe en GPU consumer de 12 GB solo con las variantes GSQ-RCO IQ2_S o IQ3_XXS y offload de expertos; el resto requiere GPU de gama alta o memoria unificada.
- Opciones de despliegue: `llama.cpp` (incluido `llama-server --lora`), `tintero` (con decodificacion especulativa DFlash2 y offload de expertos), `seppia` para intercambio de Engram Q8_0/BF16 y `llama.cpp --ple`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF en este repo | Edicion de rechazo, vision, tool calling |
| Qwen4-35B-A3B (stock) | 35B / 3B | no disponible | Apache 2.0 | Hugging Face | Base sin edicion; 55,0% MMLU-Pro, 94,4% tool calling |
| OpenUncensored (variante citada) | no disponible | no disponible | no disponible | no disponible | 51,0% MMLU-Pro, 18,8% LiveCodeBench |
| ISTA-DASLab GSQ-RCO (stock) | 35B / 3B | no disponible | no disponible | Hugging Face | Perplejidad 7,47 en IQ3_XXS sobre wikitext-2 |

## Limitaciones y advertencias

- El modelo reduce deliberadamente los rechazos en prompts tecnicos de seguridad ofensiva y no anade guardrails; no debe desplegarse sin filtrado a usuarios finales no confiables.
- Riesgo de alucinacion en contenido tecnico de seguridad: las salidas sobre exploits o CVE deben verificarse antes de su uso operativo.
- El modo no-thinking (`off`) mantiene rechazos parciales (11,5% greedy), por lo que el comportamiento varia segun el modo de razonamiento.
- La edicion de pesos afecta a capas 8:36; el rendimiento en tareas generales puede degradarse ligeramente (LiveCodeBench 37,5% frente a 40,6% del stock).
- La cuantizacion IQ2_S/IQ3_XXS introduce perdida de perplejidad (7,69 vs 7,47 en IQ3_XXS) y requiere la tabla n-gram adicional de 21,8 GB.
- Idiomas limitados a ingles, espanol y chino; no se documenta soporte para otros idiomas.
- La longitud de contexto no esta indicada en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el aviso del autor restringe el despliegue sin filtrado a usuarios no confiables.
- El recuento de parametros no ha sido verificado por la plataforma; los tamanos de pesos y requisitos de VRAM se basan en los ficheros publicados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Modelo base del fine-tuning: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio `tintero`: https://github.com/GodGMN/tintero
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
