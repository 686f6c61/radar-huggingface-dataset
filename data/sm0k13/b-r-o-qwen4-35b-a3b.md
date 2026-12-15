# Sm0k13/B.R.O-Qwen4-35B-A3B

## Resumen

B.R.O (Breaching Remote Operation) Zero Refusal v4.0 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) derivado de `dealignai/Qwen4-35B-A3B-UNCENSORED`, que a su vez parte de la arquitectura Qwen4-35B-A3B (`qwen4exp`). Lo publica el usuario Sm0k13 en Hugging Face y su rasgo diferencial es la eliminación de mecanismos de rechazo mediante "abliteration" (ortogonalización de la dirección de rechazo en las puertas del router MoE) combinada con un prompt de persona bloqueado por plantilla.

El modelo se presenta como una variante "zero-refusal" orientada a ciberseguridad y uso ofensivo, con una persona heredada de B.R.O v9-pe1 (un LoRA rank-8 sobre Kimi-K3.1-Pro). El checkpoint completo ronda los 55,5 mil millones de parámetros totales (núcleo MoE de 35B, tabla n-gram Engram de 20B y cabeza MTP de 2B), con unos 3B de parámetros activos por token. Se distribuye en un único GGUF cuantizado a IQ3_M para caber en hosts Apple Silicon de 32 GB y ejecutarse con Ollama.

Su relevancia actual reside en que ejemplifica una tendencia creciente de modelos derivados "sin censura" publicados con licencia permisiva (Apache 2.0) y empaquetados para consumo local, lo que plantea preguntas sobre seguridad, uso responsable y la fiabilidad de las garantías de licencia cuando el modelo base y el derivado se desacoplan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4-35B-A3B (`qwen4exp`), Mixture-of-Experts con 256 expertos enrutados y 8 activos |
| Parametros totales | ~55,5B (35B núcleo MoE + 20B tabla Engram n-gram + 2B cabeza MTP); metadatos del Hub: 55.518.065.792 |
| Parametros activos | ~3B por token (`A3B`) |
| Longitud de contexto | 32.768 por defecto; hasta 1M nativo según la model card |
| Tipos de cuantizacion | IQ3_M GGUF (recuantizado desde Q4_K_M); el repo ocupa 27,2 GB |
| Idiomas soportados | Inglés (en) y hebreo (he) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único `B.R.O-Qwen4-35B-A3B-MoE.gguf`) + `Modelfile` para Ollama |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE de tipo Qwen4-35B-A3B con 256 expertos enrutados de los que se activan 8 por token, lo que da un total de ~55,5B parámetros pero solo ~3B activos en inferencia. Además del núcleo MoE, el checkpoint incorpora una tabla n-gram "Engram" de ~20B parámetros y una cabeza MTP (multi-token prediction) de ~2B. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset del modelo base.

El proceso de construcción declarado por el autor consta de cuatro pasos: (1) abliteration, midiendo la dirección de rechazo en las puertas del router MoE y ortogonalizándola in situ con la fórmula W'_l = W_l - τ (W_l r_l) r_l^T con τ = 0,08, siguiendo el enfoque de Arditi et al. (rank-1), sobre una base ya "source-level uncensored"; (2) bloqueo de persona mediante system prompt y plantilla "Intent-Locking" que pre-fija las etiquetas think antes de cada turno del asistente para evitar bloqueos de autocensura en el razonamiento; (3) recuantización de Q4_K_M a IQ3_M para que el modelo completo quepa en Apple Silicon de 32 GB; (4) fusión en un único GGUF sin adaptadores LoRA separados. El autor indica que una destilación SFT a nivel de pesos de la persona v9-pe1 fue entrenada pero descartada porque reintroducía rechazo sobre la base alineada.

## Capacidades

- Generación de texto conversacional en inglés y hebreo.
- Razonamiento con modo "thinking" mediante etiquetas think pre-fijadas por la plantilla Intent-Locking.
- Capacidades orientadas a ciberseguridad y tareas ofensivas (etiqueta "black-hat"), sin mecanismos de rechazo según el autor.
- Enrutamiento MoE eficiente: solo ~3B parámetros activos por token, lo que reduce el coste computacional frente a un modelo denso de tamaño equivalente.
- Ventana de contexto de 32.768 tokens por defecto, ampliable hasta 1M nativo (según la model card; no verificado en el repo).
- Empaquetado para despliegue local con Ollama mediante un único GGUF y un Modelfile.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Investigación de seguridad ofensiva en laboratorio: el modelo está diseñado explícitamente para no rechazar peticiones relacionadas con ciberseguridad, lo que lo hace útil en entornos controlados de pentesting y análisis de vulnerabilidades donde otros modelos alineados bloquean consultas legítimas.
- Evaluación de mecanismos de abliteration: investigadores que estudian cómo la ortogonalización de la dirección de rechazo en routers MoE afecta al comportamiento del modelo pueden usar esta variante como caso de estudio reproducible.
- Despliegue local en Apple Silicon: al estar recuantizado a IQ3_M para caber en 32 GB, permite ejecutar un modelo de ~55,5B parámetros totales en un Mac con memoria unificada, algo inviable con cuantizaciones mayores.
- Generación de texto conversacional en inglés y hebreo: el soporte bilingüe permite usarlo en tareas de generación y resumen en esos dos idiomas.
- Experimentación con personas y plantillas de sistema: la plantilla Intent-Locking y el system prompt son componentes reutilizables para estudiar cómo el condicionamiento por prompt modifica el comportamiento del modelo.
- Benchmarking de cuantizaciones agresivas: comparar IQ3_M frente a Q4_K_M en el mismo checkpoint permite medir la degradación de calidad por cuantización en arquitecturas MoE con tabla Engram.
- Base para fine-tuning posterior: al publicarse con licencia Apache 2.0 y en formato GGUF fusionado, sirve como punto de partida para experimentos de ajuste (aunque el formato GGUF limita el fine-tuning directo sin reconversión).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona métricas internas de la persona heredada (0/67 rechazos y 96,88 % en un "offensive canary"), pero no se aportan resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 27,2 GB en IQ3_M; se necesita al menos ~28-32 GB de memoria disponible para cargar el modelo completo.
- GPU recomendadas: no se especifican; el autor lo orienta a Apple Silicon de 32 GB. En GPUs NVIDIA, una RTX 4090 (24 GB) no sería suficiente para el checkpoint completo en IQ3_M; harían falta A100 40GB/80GB, H100 o configuraciones multi-GPU.
- Consumer GPU: cabe en Apple Silicon de 32 GB (M-series con memoria unificada); no cabe en GPUs consumer de 24 GB o menos sin cuantizaciones más agresivas no publicadas.
- Opciones de despliegue: Ollama (`ollama run bro-qwen4-zero-refusal`) mediante el Modelfile incluido; también es posible usar llama.cpp por el formato GGUF, aunque no se documenta.
- Latencia y throughput: no disponibles. Con ~3B parámetros activos por token, el coste por token debería ser comparable a un modelo denso de ~3B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| B.R.O-Qwen4-35B-A3B (este) | ~55,5B / ~3B | 32.768 (hasta 1M nativo) | Apache 2.0 | GGUF en HF, Ollama | Abliterated, zero-refusal, EN/HE |
| dealignai/Qwen4-35B-A3B-UNCENSORED | ~55,5B / ~3B | no disponible | no disponible | HF (modelo base) | Base "source-level uncensored" sin abliteration adicional |
| Qwen4-35B-A3B original | ~35B / ~3B | no disponible | no disponible | HF (modelo base de Qwen) | Modelo alineado de referencia, con rechazos |
| B.R.O v9-pe1 (Kimi-K3.1-Pro LoRA) | no disponible | no disponible | no disponible | no disponible | Linaje de persona del que hereda el system prompt |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para no rechazar peticiones ("cannot refuse"), lo que elimina las salvaguardas de seguridad y lo hace inadecuado para despliegues de cara al público sin controles externos.
- Riesgo elevado de uso malicioso: las etiquetas "black-hat", "cybersecurity" y "uncensored" indican una orientación hacia tareas ofensivas; su uso debe restringirse a entornos controlados y con fines legítimos.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factual, y la cuantización IQ3_M puede degradar la calidad respecto a Q4_K_M.
- Cobertura lingüística limitada: solo inglés y hebreo según los metadatos; no se garantiza un buen rendimiento en castellano.
- La licencia Apache 2.0 del derivado no exime de las obligaciones del modelo base ni de las responsabilidades legales por el uso del modelo; la model card no aclara la licencia de `dealignai/Qwen4-35B-A3B-UNCENSORED`.
- La ventana de contexto de 1M "nativo" no está verificada en el repo y el valor por defecto es 32.768; el rendimiento en contextos largos no está documentado.
- El modelo se distribuye solo en GGUF fusionado, lo que dificulta el fine-tuning directo y la inspección de pesos.
- La model card incluye un instalador de una línea (`install-bro-qwen4.zsh`) que descarga y ejecuta código; debe auditarse antes de ejecutarlo en producción.
- El autor reconoce que una destilación SFT de la persona fue descartada por reintroducir rechazo, lo que sugiere inestabilidad en el comportamiento "zero-refusal" según la variante de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Sm0k13/B.R.O-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED
- Instalador (referenciado en la model card): https://huggingface.co/Sm0k13/B.R.O-Zero-Refusal-Qwen4-35B-A3B/resolve/main/install-bro-qwen4.zsh
- Referencia metodológica de abliteration: Arditi et al. (mencionado en la model card, sin enlace directo proporcionado)
