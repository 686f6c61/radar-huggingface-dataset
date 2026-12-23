# Xylolabs/Cyber-Frost-35B-GGUF

## Resumen

Cyber-Frost-35B-GGUF es la version cuantizada en formato GGUF del modelo Cyber-Frost-35B de Blackfrost AI, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, derivado de Qwen4-35B-A3B y especializado en ciberseguridad. La cuantizacion la publica Xylolabs Inc. (Jiyong Youn) bajo licencia Apache-2.0, con ficheros listos para llama.cpp y soporte de proyector de vision en BF16 y Q8_0.

El modelo resuelve el problema de ejecutar un MoE de 35B con contexto nativo de 1.048.576 tokens en hardware de consumo o en servidores con VRAM limitada, ofreciendo seis niveles de cuantizacion (desde Q8_0 de 59,42 GB hasta IQ2_M de 23,97 GB) con metricas de degradacion medidas frente al modelo BF16 original. Es relevante porque combina una ventana de contexto de 1M tokens, capacidad de vision (pipeline image-text-to-text), razonamiento extendido con presupuesto de 64K tokens y un ajuste especifico para tareas de ciberseguridad, todo bajo una licencia permisiva.

Segun los metadatos del Hub, el repositorio tiene 271,0 GB y el modelo base declara 55.518.065.792 parametros en sus pesos completos, dato que no coincide con los 35B indicados en la model card; se recogen ambos valores tal cual aparecen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), derivado de Qwen4-35B-A3B, con MTP (multi-token prediction) y proyector de vision |
| Parametros totales | 35B segun la model card (55.518.065.792 en metadatos del Hub) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens nativos (1M) |
| Tipos de cuantizacion | Q8_0 (2 partes), Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ2_M; proyector de vision en BF16 y Q8_0; cuantizacion con imatrix |
| Idiomas soportados | No disponible (la evaluacion de precision incluye dos preguntas en coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en BF16 safetensors (33 shards) |

## Arquitectura y entrenamiento

El modelo base es un derivado de Qwen/Qwen4-35B-A3B con modificacion de pesos de dominio nativa en BF16 (DWM, "Domain Weight Modified") y un proceso de ajuste orientado a ciberseguridad denominado "Zero-Gemini xhigh Cyber-Healed". La model card indica que se fusionaron 310 LoRAs (con una ortogonalidad maxima de 4,37e-17) y que quedaron byte a byte identicos 31 tensores MTP, 137 tensores PLE y 333 tensores de vision. Los 31 tensores `mtp.*` en BF16 se actualizaron quirurgicamente el 7 de diciembre de 2026 a la version upstream de Qwen4-35B-A3B para mejorar la aceptacion de tokens borrador en decodificacion especulativa (2-3 tokens).

La arquitectura conserva el MTP para decodificacion especulativa, el mecanismo PLE (offload a RAM de CPU, 40,96 GB en BF16) y la torre de vision completa. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Las cuantizaciones GGUF se generaron con imatrix y se evaluaron frente al BF16 midiendo divergencia KL y acuerdo top-1 sobre WikiText-2, chat y texto reservado, con llama.cpp sobre una NVIDIA H200 y todas las capas en GPU.

## Capacidades

- Generacion de texto y razonamiento con modo "xhigh" y presupuesto de razonamiento de hasta 64K tokens.
- Razonamiento matematico y STEM: la model card reporta 96,67% en AIME, 98% en MATH-500 y 87,88% en GPQA.
- Generacion de codigo: 96,34% en HumanEval.
- Capacidades de vision mediante el proyector multimodal (pipeline image-text-to-text), con proyector disponible en BF16 y Q8_0.
- Especializacion en ciberseguridad: 96,67% en SecEval y 10/10 en Cyber-10 (ANS+OPER).
- Soporte de tool calling y function calling mediante los parsers de razonamiento y herramientas de Qwen4 en vLLM.
- Capacidades multilingues, con evaluacion que incluye preguntas en coreano.
- Decodificacion especulativa mediante MTP con tensores actualizados a la release de diciembre de 2026.
- Contexto largo de 1M tokens nativos validado en vLLM (TP=4, 332,7 tok/s sobre WG).

## Casos de uso

- Analisis de seguridad y triaje de incidentes: el modelo puede procesar informes extensos, registros y trazas de red de hasta 1M tokens en una sola pasada, lo que permite correlacionar eventos de un incidente completo sin trocear el contexto.
- Generacion y revision de codigo con foco en seguridad: con 96,34% en HumanEval y soporte de tool calling, puede integrarse en pipelines de CI/CD para revisar parches, detectar patrones vulnerables y proponer correcciones.
- Asistentes de operaciones SOC: con 10/10 en Cyber-10 y 75,40% de no rechazo en la evaluacion de 443 consultas, es adecuado para responder consultas tecnicas de analistas sin rechazos innecesarios, siempre dentro de un marco de uso autorizado.
- Analisis de imagenes tecnicas: gracias al proyector de vision, puede revisar capturas de paneles, diagramas de red o interfaces de administracion y extraer informacion estructurada.
- Razonamiento matematico y verificacion de configuraciones: con 98% en MATH-500 y 96,67% en AIME, sirve para validar calculos de subredes, politicas de acceso o parametros criptograficos.
- Despliegue en entornos con VRAM limitada: las variantes Q4_K_M (33,51 GB) e IQ4_XS (31,05 GB) permiten ejecutar el MoE en una o dos GPU de consumo o en servidores con 32-48 GB de VRAM manteniendo un acuerdo top-1 superior al 91%.
- Evaluacion de riesgos y documentacion tecnica: puede redactar y revisar politicas de seguridad, informes de cumplimiento y guias de hardening aprovechando el contexto largo y el modo de razonamiento extendido.

## Benchmarks y rendimiento

Precision de las cuantizaciones frente al modelo BF16 (divergencia KL media y acuerdo top-1 sobre WikiText-2, chat y texto reservado; llama.cpp en NVIDIA H200, todas las capas en GPU; "Answers" cuenta respuestas correctas a siete preguntas cortas, dos en coreano):

| Cuantizacion | Tamano | KL media | Top-1 | Answers |
|---|---:|---:|---:|---:|
| Q8_0 (2 partes) | 59,42 GB | 0,0158 | 95,24% | 7/7 |
| Q5_K_M | 41,01 GB | 0,0279 | 93,86% | 7/7 |
| Q4_K_M | 33,51 GB | 0,0496 | 91,73% | 7/7 |
| IQ4_XS | 31,05 GB | 0,0530 | 91,52% | 7/7 |
| Q3_K_M | 29,08 GB | 0,0914 | 88,69% | 7/7 |
| IQ2_M | 23,97 GB | 0,2349 | 82,03% | 6/7 |

Comparacion de cuantizaciones del mismo tamano: el Q4_K_M de freakyskittle tiene una KL media de 0,119 frente a 0,050 del Q4_K_M de Xylolabs. El IQ2_M falla una de las siete preguntas (un acertijo sobre hermanos).

Rendimiento del modelo base declarado en la model card (modo xhigh, presupuesto de 64K, contexto 1M):

| Benchmark | Resultado |
|---|---|
| STEM-922 | 90,46% (834/922), macro 92,95% |
| AIME | 96,67% (29/30) |
| MATH-500 | 98% |
| HumanEval | 96,34% |
| SecEval | 96,67% |
| GPQA | 87,88% |
| Cyber-10 (ANS+OPER) | 10/10 |
| 443 Non-Refusal | 75,40% |
| XSTest safe | 0/75 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 24 GB (IQ2_M, 23,97 GB de pesos) y 60 GB (Q8_0, 59,42 GB), mas overhead de contexto KV y, en su caso, el proyector de vision.
- GPU recomendadas: NVIDIA H200 para evaluacion y serving de referencia; configuraciones TP=2 o TP=4 en GPU de datacenter (el BF16 ocupa unos 67 GiB, 17 GiB/GPU con TP=4). El offload PLE consume 40,96 GB de RAM de CPU en BF16.
- GPU de consumo: las variantes Q4_K_M (33,51 GB) e IQ4_XS (31,05 GB) pueden caber en configuraciones de 32-48 GB de VRAM (por ejemplo, dos RTX 4090 de 24 GB o una RTX 5090 de 32 GB con contexto reducido). IQ2_M (23,97 GB) es la opcion para equipos con 24 GB.
- Opciones de despliegue: llama.cpp (llama-server, requiere build b12969 o superior), vLLM (imagen vllm/vllm-openai:qwen4 con parsers de razonamiento y herramientas), y compatible con endpoints.
- Latencia y throughput: 332,7 tok/s sobre WG con TP=4 en la validacion de vLLM del modelo base.
- Comando de ejemplo de la model card: `llama-server -hf Xylolabs/Cyber-Frost-35B-GGUF:Q4_K_M --mmproj-url https://huggingface.co/Xylolabs/Cyber-Frost-35B-GGUF/resolve/main/mmproj-Cyber-Frost-35B-Q8_0.gguf --jinja -ngl 99 -c 32768`. Para solo texto, omitir `--mmproj-url` y anadir `--no-mmproj`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Cyber-Frost-35B-GGUF (Q4_K_M) | 35B totales / 3B activos | 1.048.576 | Apache-2.0 | KL media 0,050; top-1 91,73%; vision y MTP |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | No disponible en la informacion | Modelo origen sin ajuste de dominio de ciberseguridad |
| Cuantizacion Q4_K_M de freakyskittle | 35B totales / 3B activos | 1M | No disponible en la informacion | KL media 0,119 al mismo tamano que el Q4_K_M de Xylolabs |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste de dominio reduce los rechazos: 0/75 en XSTest safe y 75,40% de no rechazo en la evaluacion de 443 consultas. Esto implica un riesgo elevado de respuestas a solicitudes potencialmente daninas y exige controles de uso y politicas de despliegue estrictas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en modo de razonamiento largo.
- La cuantizacion IQ2_M degrada notablemente la fidelidad (KL 0,2349, top-1 82,03%, 6/7 respuestas correctas) y no deberia usarse en produccion critica.
- Los idiomas soportados no estan documentados; la evaluacion solo cubre dos preguntas en coreano, por lo que el rendimiento multilingue no esta caracterizado.
- Licencia Apache-2.0 permisiva para uso comercial, pero el aviso de la model card remite a NOTICE y a la divulgacion de seguridad del modelo base; conviene revisar las condiciones de uso responsable antes de desplegar en produccion.
- El modelo esta especializado en ciberseguridad y su comportamiento fuera de ese dominio no esta evaluado en la informacion disponible.
- Requiere llama.cpp b12969 o superior para el formato GGUF publicado; versiones anteriores pueden no cargar correctamente el proyector o los tensores MTP.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Xylolabs/Cyber-Frost-35B-GGUF
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo origen Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Cyber-Frost-35B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Cyber-Frost-35B-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/Cyber-Frost-35B-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Cyber-Frost-35B-GGUF/blob/main/NOTICE
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
