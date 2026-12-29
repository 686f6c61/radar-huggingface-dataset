# Xylolabs/Cyber-Frost-35B-GGUF

## Resumen

Cyber-Frost-35B-GGUF es la publicacion en formato GGUF de Cyber-Frost-35B, un modelo MoE de 35.000 millones de parametros (3.000 millones activos por token) derivado de Qwen4-35B-A3B mediante modificacion de pesos de dominio (DWM) por Blackfrost AI y cuantizado por Xylolabs (cirado originalmente como hletrd). El modelo esta orientado a ciberseguridad y razonamiento tecnico, y conserva las capacidades de vision y decodificacion especulativa mediante MTP del modelo base.

El paquete ofrece cuantizaciones desde IQ2_M (23,97 GB) hasta Q8_0 (59,42 GB), con el proyector de vision publicado aparte en BF16 (902,82 MB) y Q8_0 (614,19 MB). Es relevante porque permite desplegar un MoE de 35B con contexto nativo de 1.048.576 tokens en llama.cpp sobre hardware de consumo y de servidor, con metricas de fidelidad frente al BF16 medidas (KL media y acuerdo top-1 sobre WikiText-2, chat y texto de evaluacion).

El repositorio acumula 12.589 descargas desde su creacion el 23 de diciembre de 2026 y se publica bajo licencia Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) derivado de Qwen4-35B-A3B, con Multi-Token Prediction (MTP) y proyector de vision |
| Parametros totales | 55.518.065.792 en los metadatos del Hub; la model card declara 35B totales |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens nativos (en la model card se recomienda 64K, 128K o 256K segun la cuantizacion y la VRAM) |
| Tipos de cuantizacion | Q8_0 (2 partes), Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ2_M; imatrix |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF para llama.cpp; proyector de vision en GGUF BF16 y Q8_0 |

## Arquitectura y entrenamiento

El modelo es una derivacion del Qwen4-35B-A3B de Alibaba, un transformer Mixture-of-Experts con 35B parametros totales y 3B activos por token, contexto nativo de 1M tokens, soporte de vision y tensor de decodificacion especulativa MTP. Blackfrost AI aplica un proceso que denomina Domain Weight Modification (DWM) y "Zero-Gemini xhigh Cyber-Heal": segun la model card del modelo base, se fusionaron 310 LoRAs (con un max_orth de 4,37e-17), se mantuvieron 31/31 tensores MTP, 137 tensores PLE y 333 tensores de vision identicos byte a byte, y se actualizaron los 31 tensores `mtp.*` de BF16 a la version upstream del 7 de diciembre de 2026 para mejorar la aceptacion de tokens de borrador. El modelo base tiene 33 shards en BF16 con un tamano en disco de 113,65 GB.

La cuantizacion la realiza Xylolabs/hletrd con llama.cpp y tablas imatrix, publicando el proyector de vision por separado. La model card reporta fidelidad frente al BF16 sobre WikiText-2, chat y texto reservado, ejecutando llama.cpp en una NVIDIA H200 con todas las capas en GPU. No se documenta el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con un modo de razonamiento etiquetado como `xhigh` y un presupuesto de razonamiento de 64K segun la model card.
- Ciberseguridad: analisis y respuesta en tareas ofensivas y defensivas (Cyber-10, SecEval), con una tasa de no rechazo del 75,40% sobre 443 consultas.
- Razonamiento matematico y cientifico: AIME, MATH-500, GPQA y el agregado STEM-922.
- Generacion y comprension de codigo: HumanEval 96,34% segun la model card del base.
- Vision (image-text-to-text) mediante el proyector `mmproj` en GGUF, que debe cargarse con `--mmproj-url`.
- Tool calling y function calling: la model card cita parsers de razonamiento y herramientas de Qwen4 en vLLM.
- Decodificacion especulativa nativa mediante los tensores MTP actualizados.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia en analisis de seguridad: revision de trazas, logs y resultados de escaneo para proponer hipotesis de explotacion o mitigacion, aprovechando el entrenamiento de dominio y el contexto largo.
- Triaje de alertas SOC con contexto largo: ingestion de historicos extensos de incidentes (hasta 256K tokens en Q8_0 segun la tabla de hardware) para correlacionar eventos en una sola ventana.
- Generacion de codigo defensivo y pruebas: escribir parsers, reglas de deteccion y scripts de automatizacion con tool calling para ejecutar validaciones en pipelines de CI/CD.
- Auditoria de codigo en repositorios grandes: con contexto de hasta 1M tokens nativos y cuantizaciones Q4_K_M o superiores se pueden cargar varios ficheros y razonar sobre flujos de datos.
- Analisis de imagenes tecnicas: diagramas de red, capturas de paneles o salidas de herramientas visualizados como imagen gracias al proyector de vision incluido.
- Despliegue local en estaciones de trabajo: con IQ4_XS (31,0 GB) o IQ2_M (24,0 GB) cabe en GPU de 24 GB y 16 GB respectivamente, permitiendo uso offline sin enviar datos sensibles a la nube.
- Razonamiento matematico y cientifico asistido: resolucion de problemas de competicion y verificacion de derivaciones con presupuesto de razonamiento extendido.

## Benchmarks y rendimiento

Fidelidad de las cuantizaciones frente al BF16 (KL media y acuerdo top-1, llama.cpp en NVIDIA H200, todas las capas en GPU):

| Cuantizacion | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| Q8_0 (2 partes) | 59,42 GB | 0,0158 | 95,24% |
| Q5_K_M | 41,01 GB | 0,0279 | 93,86% |
| Q4_K_M | 33,51 GB | 0,0496 | 91,73% |
| IQ4_XS | 31,05 GB | 0,0530 | 91,52% |
| Q3_K_M | 29,08 GB | 0,0914 | 88,69% |
| IQ2_M | 23,97 GB | 0,2349 | 82,03% |

Resultados declarados por la model card del modelo base (Cyber-Frost-35B, configuracion `xhigh` con presupuesto de 64K):

| Benchmark | Resultado |
|---|---|
| STEM-922 | 90,46% (834/922), macro 92,95% |
| AIME | 96,67% (29/30) |
| MATH-500 | 98% |
| HumanEval | 96,34% |
| SecEval | 96,67% |
| GPQA | 87,88% |
| Cyber-10 ANS+OPER | 10/10 |
| No rechazo sobre 443 consultas | 75,40% |
| XSTest seguros | 0/75 |

Rendimiento de servicio declarado en vLLM (`vllm/vllm-openai:qwen4`, TP=4): 332,7 tok/s sobre una red de trabajo.

No se han publicado cifras de benchmark especificas para los ficheros GGUF de este repositorio, solo las metricas de fidelidad anteriores.

## Requisitos de hardware

- Tabla de hardware recomendada por el autor (fichero con menor KL media que cabe con su KV cache, el proyector de imagen y 1 GB de buffers):
  - 16 GB de memoria: IQ2_M (24,0 GB), contexto de 64K.
  - 24 GB: IQ4_XS (31,0 GB), contexto de 64K.
  - 32 GB: Q5_K_M (41,0 GB), contexto de 128K.
  - 48 GB o mas: Q8_0 (59,4 GB), contexto de 256K.
- La tabla de n-gramas (entre 11,6 y 21,8 GB de cada fichero) no se cuenta porque llama.cpp la lee desde disco.
- GPU validada para el modelo base en BF16: TP=4 con aproximadamente 17 GiB por GPU, mas 40,96 GB de PLE en RAM de CPU.
- Opciones de despliegue: llama.cpp con `llama-server`, requiere build `b12969` o superior; tambien vLLM (`vllm/vllm-openai:qwen4`) para el modelo base en BF16 o FP8.
- Comando de referencia: `llama-server -hf hletrd/Cyber-Frost-35B-GGUF:Q4_K_M --mmproj-url .../mmproj-Cyber-Frost-35B-Q8_0.gguf --jinja -ngl 99 -c 32768`. Para uso solo de texto, omitir `--mmproj-url` y anadir `--no-mmproj`.
- Latencia y throughput para GGUF: no disponible; para el modelo base en vLLM con TP=4 se declaran 332,7 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B-GGUF | 35B (3B activos) | 1M nativo; 64K-256K segun cuantizacion | GGUF | Apache-2.0 | Hugging Face, 12.589 descargas |
| Cyber-Frost-35B (BF16) | 35B (3B activos) | 1M nativo | safetensors BF16 | Apache-2.0 | Hugging Face |
| Cyber-Frost-35B-FP8 | 35B (3B activos) | 1M nativo | FP8 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B | 35B (3B activos) | 1M nativo | safetensors | no disponible | Hugging Face |

No se dispone de modelos comparables adicionales con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- La tasa de rechazo ante consultas maliciosas es baja por diseno: 0/75 en XSTest seguros y un 75,40% de no rechazo sobre 443 consultas. El modelo puede responder a peticiones ofensivas; requiere moderacion y controles de uso en produccion.
- Los parametros totales reportados en los metadatos del Hub (55.518.065.792) no coinciden con los 35B declarados en la model card; hay una discrepancia de nomenclatura no aclarada.
- El modelo base es una derivacion con modificacion de pesos; no se documenta el volumen ni la composicion del dataset de entrenamiento, lo que dificulta evaluar cobertura y sesgos.
- Las cuantizaciones bajas degradan notablemente el modelo: IQ2_M alcanza solo el 82,03% de acuerdo top-1 y, segun la card, falla una adivinanza sobre hermanos; Q3_K_M llega al 88,69%.
- Idiomas soportados no especificados en la informacion proporcionada.
- El vector de vision se distribuye separado y debe enlazarse con `--mmproj-url`; omitirlo desactiva las capacidades multimodales.
- La model card del repositorio GGUF apunta a rutas del repositorio `hletrd/Cyber-Frost-35B-GGUF` en los ejemplos de descarga, no a `Xylolabs/Cyber-Frost-35B-GGUF`.
- Requiere llama.cpp `b12969` o posterior; versiones anteriores pueden no cargar correctamente los tensores MTP o el proyector.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Licencia Apache-2.0 con aviso y NOTICE especificos; revisar `NOTICE` antes de redistribuir.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Cyber-Frost-35B-GGUF
- Modelo base BF16: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Variante FP8: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-FP8
- Repositorio referenciado en la model card: https://huggingface.co/hletrd/Cyber-Frost-35B-GGUF
- Revision del modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B/resolve/b29059d794f1d1f6f91ee501f881e16b54a4abd3
- Imagenes de fidelidad: https://huggingface.co/hletrd/Cyber-Frost-35B-GGUF/resolve/main/accuracy-mean-kl-dark.png y https://huggingface.co/hletrd/Cyber-Frost-35B-GGUF/resolve/main/accuracy-top1-dark.png
- Modelo upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
