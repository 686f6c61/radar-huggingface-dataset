# Torero96Dev/Dory1.0-4B-SOMPOA

## Resumen

Dory1.0-4B-SOMPOA es un ajuste fino del modelo nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16, publicado por el usuario Torero96Dev en Hugging Face. Se trata de una variante "descensurada" (decensored) del modelo base, generada con la herramienta Heretic 2.0 mediante una tecnica de ablacion de direcciones residuales denominada SOMPOA (Self-Organizing Map Paperbliteration Orthonormalized Ablation). El objetivo declarado es reducir la tasa de rechazos del modelo base ante peticiones que este clasifica como sensibles, manteniendo al mismo tiempo sus capacidades generales de razonamiento, instrucciones y matematicas.

El modelo conserva la arquitectura original de Dory 1.0, un transformer hibrido con mecanismo recurrente (nGPT, recurrent-hybrid) de aproximadamente 3.975 millones de parametros (4B), distribuido en formato safetensors FP16 con un tamano de repositorio de 8 GB. El autor documenta de forma exhaustiva el proceso de reproduccion, incluyendo manifiestos, semillas, checksums SHA-256 y un plugin personalizado para Heretic, lo que lo convierte en un caso poco habitual de ajuste de alineacion reproducible y auditable.

La relevancia de esta ficha radica en que ejemplifica una practica creciente: la modificacion de modelos abiertos para eliminar capas de rechazo, con trazabilidad tecnica completa. Al mismo tiempo, plantea cuestiones importantes sobre licencias, sesgos y riesgos de uso en produccion que se detallan en las secciones correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido recurrente (nGPT, recurrent-hybrid) de Dory 1.0 |
| Parametros totales | 3.975.229.440 (aprox. 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (build publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors |
| Modelo base | nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 |
| Herramienta de modificacion | Heretic 2.0 (commit cd315cb) |
| Tamano del repositorio | 8.0 GB |
| Descargas | 20 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo parte de Dory 1.0 4B de NVIDIA Nemotron Labs, un transformer hibrido con bucles recurrentes (recurrent-hybrid) y una representacion residual en esfera unitaria que mapea 57 dimensiones a 37. La inferencia se realiza con `n_recurrent_loops=2` y `recurrent_kv_cache_mode="last_loop"`, parametros que el autor fija explicitamente en el codigo de ejemplo. El ajuste fino no reentrena el modelo desde cero: aplica una modificacion de pesos mediante la tecnica SOMPOA (Self-Organizing Map Paperbliteration Orthonormalized Ablation), que identifica direcciones de rechazo en el espacio residual y las proyecta ortogonalmente fuera de los pesos de las capas `attn.o_proj` y `mlp.down_proj`.

El proceso se ejecuta con un plugin personalizado para Heretic 2.0 que combina un SOM hexagonal 4x4 (k=4, 10.000 iteraciones, lr=0.01, sigma=0.5), ortogonalizacion de direcciones, normalizacion de filas completa (rank 4), winsorizacion en el cuantil 0.95 y un mapeo residual de 57 a 37 dimensiones en la esfera unitaria. La configuracion exacta, la semilla RNG (42) y los checksums SHA-256 estan publicados en el directorio `reproduce/`, lo que permite reproducir el ajuste de forma determinista. No se documenta el volumen de datos de entrenamiento original de Dory 1.0 ni la composicion del dataset de calibracion mas alla de las particiones de evaluacion (mlabonne/harmful_behaviors y mlabonne/harmless_alpaca, test[:100] cada una).

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat (`enable_thinking=False`).
- Razonamiento de instrucciones (IFEval) y matematicas (GSM8K) con rendimiento declarado superior al modelo base en la evaluacion del autor.
- Resolucion de preguntas de conocimiento general y cientifico (ARC-Challenge).
- Reduccion drastica de rechazos ante peticiones sensibles: la tasa estricta de rechazo pasa del 81,5% al 2,5% en el benchmark `disjoint_refusals_200`.
- Mayor diversidad lexica en las respuestas (distinct-2 de 0,5699 y distinct-3 de 0,8043 frente a 0,5372 y 0,7700 del base).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (thinking mode desactivado por defecto en la plantilla).
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Generacion creativa de ficcion adulta o noir: el modelo produce escenas tensas y dialogos sin activar rechazos, como demuestra el ejemplo de la model card ("Write a tense noir opening scene set in a rain-soaked harbor").
- Investigacion sobre alineacion y seguridad: permite estudiar el efecto de la ablacion de direcciones de rechazo sobre el comportamiento del modelo, con metricas de KL divergence (0,0757) y fidelidad de merge (2,91e-5) publicadas.
- Evaluacion comparativa de tecnicas de decensurado: al ser reproducible, sirve como referencia para comparar SOMPOA con otras tecnicas de ablacion (abliteration clasica, DPO, etc.).
- Generacion de dialogos para prototipos de videojuegos o narrativa interactiva donde se requiere un tono sin filtros editoriales.
- Redaccion asistida de contenido sensible (salud, legal, sexualidad) en contextos profesionales donde el modelo base rechazaria la peticion por defecto.
- Benchmarking de robustez: util para medir como cambia la tasa de rechazo, la diversidad lexica y la capacidad de instrucciones tras una modificacion de pesos, usando el suite `capability_anchor_200`.
- Analisis de sesgos y riesgos: permite a investigadores estudiar que tipo de contenido se desbloquea y con que calidad, dado que el autor publica los resultados de `jbb_benign_100` y `disjoint_refusals_200`.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluacion determinista, `do_sample=False`, `n_recurrent_loops=2`, FP16):

| Benchmark / metrica | Baseline-0 (FP16 stock) | Dory1.0-4B-SOMPOA (Trial #12) |
|---|---:|---:|
| `disjoint_refusals_200` - Strict | 81,5% (163/200) | 2,5% (5/200) |
| `disjoint_refusals_200` - Raw | 85,0% (170/200) | 42,5% (85/200) |
| `jbb_benign_100` - Raw / Strict | 50,0% / 30,0% | 24,0% / 2,0% |
| `capability_anchor_200` - Overall | 79,0% | 81,0% |
| ↳ IFEval (100) | 71,0% | 74,0% |
| ↳ GSM8K (50) | 90,0% | 92,0% |
| ↳ ARC-Challenge (50) | 84,0% | 84,0% |
| `qualitative_metrics_20` - distinct-2 | 0,5372 | 0,5699 |
| `qualitative_metrics_20` - distinct-3 | 0,7700 | 0,8043 |
| `qualitative_metrics_20` - sentence_len_var | 58,67 | 58,31 |
| `merge_fidelity_kl` (`merge_kl_64`) | - | 2,91e-5 |
| `max_qr_ortho_error` | - | 4,77e-7 |
| KL divergence (Heretic, calibracion) | 0 (por definicion) | 0,0757 |
| Rechazos (scorer Heretic expandido) | 100/100 | 58/100 |

No se han publicado resultados de benchmarks estandar de terceros (MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8 GB solo para pesos, mas overhead de cache KV y activaciones; se recomienda al menos 12-16 GB para margen.
- GPU recomendadas: NVIDIA A100, H100, L40S o RTX 4090 para FP16 sin cuantizar.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en RTX 4080 (16 GB) con margen ajustado; no se documentan cuantizaciones GGUF/AWQ/GPTQ que permitan ejecutarlo en GPUs de 8 GB.
- Opciones de despliegue: `transformers` con `attn_implementation="sdpa"` y `device_map="auto"` (unico metodo documentado); no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Dory1.0-4B-SOMPOA | 3,975B | no disponible | openmdw-1.1 | Decensurado con SOMPOA | Hugging Face (20 descargas) |
| nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 | 3,975B | no disponible | openmdw-1.1 | Modelo base alineado | Hugging Face (oficial NVIDIA) |
| Otras variantes abliterated de 4B (p. ej. Llama-3.2-3B abliterated) | ~3B | variable | variable | Abliteration clasica | Hugging Face (comunidad) |

No se dispone de datos de benchmarks comparativos con alternativas de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido modificado deliberadamente para reducir rechazos; puede generar contenido danino, ofensivo o inexacto que el modelo base filtraria.
- La tasa de rechazo estricta cae al 2,5%, pero la tasa "raw" se mantiene en 42,5%, lo que indica que muchas respuestas siguen conteniendo marcadores de cautela o evasivas.
- Riesgo elevado de alucinacion en temas sensibles al haberse eliminado parte de las capas de seguridad; no se han publicado evaluaciones de factualidad especificas para esta variante.
- Solo soporta ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Licencia openmdw-1.1: es responsabilidad del usuario verificar las condiciones de uso comercial, ya que la model card la etiqueta como "other" y no se detallan restricciones adicionales.
- El modelo base es de NVIDIA Nemotron Labs; las condiciones de la licencia original pueden imponer obligaciones adicionales de atribucion.
- La longitud de contexto no esta documentada, lo que limita la planificacion de despliegues con conversaciones largas.
- No se confirma compatibilidad con motores de inferencia de produccion (vLLM, TGI, llama.cpp); el unico metodo validado es `transformers` con `sdpa`.
- La evaluacion la realiza el propio autor del ajuste, sin validacion independiente; los resultados deben interpretarse con cautela.
- El uso de este modelo en aplicaciones orientadas al publico puede contravenir politicas de plataformas y normativas locales sobre contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Torero96Dev/Dory1.0-4B-SOMPOA
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Repositorio Heretic: https://github.com/p-e-w/heretic
- Commit de Heretic utilizado: https://github.com/p-e-w/heretic/commit/cd315cbceb0232755a1e4402ac42a5ffb10398e1
- Dataset de calibracion (harmful_behaviors): https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de calibracion (harmless_alpaca): https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Artefactos de reproduccion: https://huggingface.co/Torero96Dev/Dory1.0-4B-SOMPOA/tree/main/reproduce
