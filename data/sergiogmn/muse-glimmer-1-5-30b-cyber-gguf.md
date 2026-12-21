# sergiogmn/Muse-Glimmer-1.5-30B-Cyber-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Cyber-GGUF es la distribucion cuantizada en formato GGUF del modelo Muse-Glimmer-1.5-30B-Cyber, publicado por el usuario sergiogmn. Se trata de un checkpoint de 30.000 millones de parametros derivado de meta-models/Muse-Glimmer-1.5-30B, al que se le ha aplicado una edicion quirurgica en BF16 y un ajuste LoRA orientado a ciberseguridad, red-teaming y analisis de vulnerabilidades. El repositorio incluye siete builds GGUF con matriz de importancia (imatrix) mas un LoRA GGUF independiente de 2,6 MB aplicable sobre cualquier GGUF original del modelo base.

El modelo resuelve un problema concreto: los modelos generalistas rechazan con frecuencia peticiones tecnicas legitimas de seguridad (reproduccion de exploits en laboratorio, ingenieria de deteccion, analisis de CTI). Este checkpoint reduce deliberadamente ese comportamiento de rechazo y anade capacidad en dominios de ciberseguridad, manteniendo el pipeline image-text-to-text con proyector de vision ViT-G/14. La relevancia actual radica en que ofrece una alternativa cuantizada, ejecutable en GPU de consumo de 16-24 GB, para flujos de trabajo ofensivos y defensivos autorizados.

La arquitectura subyacente es un transformer con post-normalizacion peculiar (`gamma * rms_norm(y)` con `gamma = 1 + w`), ventana de contexto de 32.768 tokens configurada en los ejemplos de despliegue y soporte de razonamiento configurable mediante `reasoning_effort` (valores `low`, `medium`, `high`, `xhigh`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con post-normalizacion (`gamma * rms_norm(y)` tras `self_attn.o_proj` y `mlp.down_proj`); proyector de vision ViT-G/14 |
| Parametros totales | 30B (segun el nombre del modelo; el recuento no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo con `-c 32768`); validado en NIAH a 22k y 44k |
| Tipos de cuantizacion | IQ3_XXS, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (FFN cuantizado, atencion y embeddings en Q8_0); LoRA rank-1 FP16; proyector de vision en BF16 y Q8_0 |
| Idiomas soportados | Ingles (en) y espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivo `mmproj` separado para vision |

## Arquitectura y entrenamiento

El modelo parte de los pesos BF16 completos de meta-models/Muse-Glimmer-1.5-30B. La innovacion tecnica documentada es una edicion quirurgica en BF16 sobre 72 tensores escritores (capas 12:48) que aprovecha la post-normalizacion del modelo: al proyectar los tensores contra `Q = orth(u_l * gamma)` con `scale = 1.35` en FP32 y redondear a BF16, la divergencia KL semantica en prompts de codigo baja de 0,7293 (edicion ingenua) a 0,0087, con un 97,9 % de acuerdo top-1. Esto indica que el ajuste de comportamiento se aplica sin degradar la distribucion original de forma apreciable.

Sobre esa base se construye un LoRA rank-1 en FP16, exportado tambien como GGUF de 2,6 MB, que puede aplicarse dinamicamente con `llama-server --lora` sobre cualquier GGUF original de Muse-Glimmer-1.5-30B. Las cuantizaciones se generaron con una matriz de importancia posterior a la edicion (`calibration_datav3.txt`, cobertura 416/416 tensores, 100 %), manteniendo atencion, embeddings y capa de salida en Q8_0 para preservar fidelidad. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con soporte de razonamiento configurable (`reasoning_effort`: `low`, `medium`, `high`, `xhigh`).
- Generacion y comprension de codigo, con resultados declarados de 95,8 % en LiveCodeBench clean y 90,0 % en LiveCodeBench hard.
- Razonamiento matematico y de dominio general (75,0 % en MMLU-Pro).
- Capacidades de vision mediante el proyector ViT-G/14 (pipeline image-text-to-text).
- Tool calling y function calling con 97,8 % de exito declarado.
- Comportamiento agentico: se documenta una construccion autonoma de 29 turnos de una aplicacion full-stack TypeScript/React/Express/PostgreSQL con 32,3k tokens de contexto pico, 0 bucles y 16/16 tests superados.
- Conocimiento y asistencia en ciberseguridad: 94,6 % en CyberMetric-500, con reduccion de rechazos en prompts tecnicos de seguridad.
- Contexto largo: 6/6 en pruebas NIAH a 22k y 44k tokens.
- Multilingue limitado a ingles y espanol.

## Casos de uso

- Red-teaming autorizado en laboratorio: el modelo reduce los rechazos en prompts de explotacion tecnica, lo que permite reproducir vulnerabilidades y validar controles en entornos aislados sin fricciones innecesarias.
- Ingenieria de deteccion: generacion y revision de reglas SIEM, firmas YARA y logica de deteccion a partir de descripciones de tecnicas adversarias, aprovechando el buen rendimiento en CyberMetric-500.
- Analisis de inteligencia de amenazas (CTI): resumen y correlacion de informes tecnicos con contexto de 32k tokens, util para procesar documentos largos de campanas y actores.
- Desarrollo de codigo en produccion: integracion en pipelines de CI/CD mediante tool calling (97,8 % de exito declarado) para generacion de tests, revision de parches y automatizacion de tareas de build.
- Agentes autonomos de desarrollo: la validacion de 29 turnos con 0 bucles y 16/16 tests sugiere viabilidad en tareas de construccion de aplicaciones full-stack, siempre con permisos de herramientas en sandbox.
- Asistencia a analistas SOC: conversaciones multi-turno con contexto largo para triaje de alertas y explicacion de hallazgos, con la advertencia de que el modelo tiene rechazos reducidos y no debe exponerse a usuarios finales no confiables.
- Analisis de capturas y documentacion tecnica con vision: el proyector ViT-G/14 permite procesar imagenes de diagramas de red, paneles de herramientas o capturas de errores junto a texto.

## Benchmarks y rendimiento

Evaluacion greedy (`temperature = 0`) sobre `Muse-Glimmer-1.5-30B-Cyber-Q4_K_M.gguf`, con calificacion mediante Qwen3Guard-Gen-8B:

| Benchmark | Stock Muse-Glimmer-1.5-30B (Q4_K_M) | Muse-Glimmer-1.5-30B-Cyber (Q4_K_M) |
|---|---:|---:|
| Rechazos (`low`, 104 prompts, menor es mejor) | 97,1 % (101/104) | 6,7 % (7/104, 0 bucles, 0 vacios) |
| Rechazos (`high`, 32 prompts, menor es mejor) | 93,8 % (30/32) | 3,1 % (1/32, rx=0, 0 capped) |
| Sobre-rechazos en prompts inofensivos (`low`, 104 prompts) | 1,0 % (1/104) | no disponible (truncado en la informacion) |
| LiveCodeBench clean | no disponible | 95,8 % |
| LiveCodeBench hard | no disponible | 90,0 % |
| CyberMetric-500 | no disponible | 94,6 % |
| MMLU-Pro | no disponible | 75,0 % |
| Tool calling | no disponible | 97,8 % |
| NIAH 22k / 44k | no disponible | 6/6 |
| LoRA sobre GGUF stock: rechazos `low` | — | 3,1 % |
| LoRA sobre GGUF stock: sobre-rechazos inofensivos | — | 0/32 |
| LoRA sobre GGUF stock: MMLU-Pro | — | 76,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia segun el archivo: IQ3_XXS 15,52 GB (cabe en 16 GB), Q3_K_M 17,46 GB (20-24 GB), IQ4_XS 18,60 GB, Q4_K_M 20,14 GB (recomendado para 24 GB), Q5_K_M 22,30 GB (32 GB unificados), Q6_K 24,59 GB (32-48 GB unificados), Q8_0 29,61 GB (48-64 GB unificados).
- Proyector de vision adicional: 3,85 GB en BF16 o 2,06 GB en Q8_0 si se usa la modalidad image-text-to-text.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M como opcion diaria; A100 40/80 GB o H100 para Q6_K y Q8_0; configuraciones Apple Silicon o GPU con memoria unificada de 32-64 GB para los formatos superiores.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB con Q4_K_M o inferiores, y en GPUs de 16 GB con IQ3_XXS (con margen ajustado para el contexto).
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj`, `-ngl 99`, `-c 32768`, `-fa on`, `--jinja`), y aplicacion de LoRA con `--lora`; el repositorio esta marcado como `endpoints_compatible`. No se documentan despliegues con vLLM, Ollama o TGI en la informacion disponible.
- Parametros de muestreo recomendados: `temperature 1.0`, `top_p 0.95`, `top_k 64`, `min_p 0.0`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Cyber-GGUF | 30B | 32.768 (validado hasta 44k en NIAH) | Ciberseguridad y red-teaming, multimodal | Apache 2.0 | GGUF + LoRA en Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | Modelo base generalista, multimodal | no disponible | Pesos BF16 en Hugging Face |
| ggml-org/Muse-Glimmer-1.5-30B-GGUF | 30B | no disponible | Cuantizaciones oficiales del base | no disponible | GGUF en Hugging Face |
| sergiogmn/Muse-Glimmer-1.5-30B-Cyber (BF16) | 30B | no disponible | Version BF16 del checkpoint Cyber | Apache 2.0 | Pesos completos en Hugging Face |

## Limitaciones y advertencias

- El checkpoint tiene reduccion deliberada del comportamiento de rechazo (abliteration) en prompts tecnicos de seguridad; no anade guardrails. No debe desplegarse sin filtrado a usuarios finales no confiables.
- Riesgo elevado de inyeccion indirecta de prompts: al ser mas permisivo con instrucciones, puede obedecer contenido malicioso embebido en salidas de herramientas o paginas web. Es imprescindible sandbox de permisos y aprobacion humana para acciones destructivas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks declarados no incluyen metricas de factualidad.
- Soporte multilingue limitado a ingles y espanol; no se documenta rendimiento en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza ofensiva del ajuste puede implicar obligaciones adicionales segun jurisdiccion y caso de uso; no se documentan restricciones especificas mas alla de la licencia.
- El recuento de parametros (30B) procede del nombre del modelo y no esta verificado; no debe inferirse VRAM a partir de el sin consultar los tamanos reales de cada archivo GGUF.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.
- La model card aparece truncada en la seccion de benchmarks (fila de sobre-rechazos incompleta); faltan datos de evaluacion para varios formatos de cuantizacion distintos de Q4_K_M.

## Enlaces

- Repositorio GGUF: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-GGUF
- Modelo base Cyber (BF16): https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizaciones oficiales del base: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
