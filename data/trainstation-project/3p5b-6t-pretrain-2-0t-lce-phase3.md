# trainstation-project/3p5b-6t-pretrain-2.0T-lce-phase3

## Resumen

`trainstation-project/3p5b-6t-pretrain-2.0T-lce-phase3` es el checkpoint final de la fase 3 de midtraining del modelo `gg-3.5b`, un decoder denso de 3,52 mil millones de parámetros entrenado desde cero por el proyecto trainstation-project. La fase 3 continúa el entrenamiento en contexto largo (128K tokens) sobre trazas de razonamiento y de tipo agente, partiendo del checkpoint de la fase 2.

El modelo se entrenó sobre 56,8 mil millones de tokens adicionales en esta fase (2,23 billones acumulados incluyendo preentrenamiento y fases 1 y 2), con un mix de datos dominado por tareas agénticas de ingeniería de software (39,5 %) y terminal (23,1 %). La longitud de contexto es de 131.072 tokens, con RoPE theta 1.000.000 heredado del preentrenamiento sin escalado.

Su relevancia radica en que documenta de forma abierta la receta completa de un midtraining largo con datos agénticos y de razonamiento, incluyendo la composición exacta del mix, curva de pérdida (0,690 de media en los últimos 500 pasos) y configuración de entrenamiento distribuido en 28 GPU AMD MI355X. No obstante, se distribuye únicamente como checkpoint DCP de PyTorch para reanudar entrenamiento, no como modelo listo para inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso (32 capas, ancho 2.560) |
| Parametros totales | 3,52B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | No disponible (checkpoint en fp32) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch Distributed Checkpoint (DCP), 28 shards `__N_0.distcp` + `.metadata`; no es formato `transformers` |
| Embeddings | Compartidos entrada/salida, vocabulario 162.816 |
| RoPE | theta 1.000.000, sin escalado |
| Pasos de la fase 3 | 7.739 |
| Tokens vistos en la fase 3 | 56.804.507.648 (7.340.032 por paso) |
| Tokens acumulados | 2,23T (preentrenamiento + fases 1, 2 y 3) |
| Tamaño del repo | 43,9 GB (43.930.973.069 bytes) |
| Optimizador | AdamW (betas 0,9 / 0,95, weight decay 0,1) |
| Precisión de entrenamiento | Pesos y estado del optimizador en fp32, cómputo bf16, reducción de gradientes fp32 |
| Hardware de entrenamiento | 28 GPU AMD MI355X (4 nodos x 7), HSDP con 4 réplicas de FSDP 7-way |

## Arquitectura y entrenamiento

El modelo es un transformer decoder denso con 32 capas, dimensión de modelo de 2.560 y embeddings de entrada y salida compartidos con un vocabulario de 162.816 tokens (tokenizador `kimi-k3-d1`). Usa RoPE con theta 1.000.000 sin escalado adicional desde el preentrenamiento. En cada fila de 128K tokens se empaquetan varias trazas con atención restringida a cada traza individual, de modo que el contexto no se contamina entre conversaciones.

El entrenamiento de la fase 3 partió del checkpoint de fase 2 (paso 6.812), inicializando pesos del modelo y estado de AdamW, pero reiniciando el data loader, el scheduler de learning rate y el contador de pasos. La tasa de aprendizaje decreció linealmente desde 6,025e-5 hasta 6,025e-6 sin warmup. La pérdida se calculó únicamente sobre los tokens generados por el asistente (último turno del asistente para instrucciones). El mix de datos usó 21 conjuntos con 19,52B de tokens únicos, en formato de chat Qwen4: matemáticas (16,7 % de los tokens entrenados, 2 pasadas), código de turno único (18,9 %, 2 pasadas), seguimiento de instrucciones (1,8 %, 2 pasadas), SWE agéntico (39,5 %, 4 pasadas), terminal agéntico con profesor Qwen4 (13,2 %, 4 pasadas) y terminal agéntico con profesor Qwen3.8-27B (9,9 %, 4 pasadas). La pérdida media de los últimos 500 pasos fue de 0,690 (último paso: 0,67).

## Capacidades

- Generación de texto con ventana de contexto efectiva de 131.072 tokens.
- Razonamiento matemático: el mix destina un 16,7 % de los tokens entrenados a conjuntos de matemáticas (4,75B únicos, 2 pasadas).
- Generación de código de turno único (18,9 % de los tokens, 5,37B únicos).
- Ingeniería de software agéntica (SWE): la mayor parte del entrenamiento (39,5 %, 5,60B únicos, 4 pasadas) se dedica a trazas de agente en tareas de código.
- Uso de terminal en modo agéntico: 23,1 % de los tokens, procedente de profesores Qwen4 y Qwen3.8-27B.
- Seguimiento de instrucciones: pequeño conjunto específico (0,52B únicos, 1,8 % de los tokens).
- Formato de conversación chat Qwen4 (el entrenamiento usa ese formato de chat, aunque no se declaran idiomas soportados).
- No se documenta soporte explícito de tool calling, visión, audio ni modo de razonamiento con etiquetas think en la información disponible.

## Casos de uso

- Reanudación de entrenamiento con contexto largo: el checkpoint incluye estado completo de PyTorch DCP (pesos fp32, optimizador, scheduler, posición del data loader), por lo que se puede cargar con `torch.distributed.checkpoint` para continuar una fase posterior de midtraining sin recalcular el estado.
- Evaluación de recetas de midtraining agéntico: al publicarse la composición exacta del mix, número de pasadas por dominio y curva de pérdida (0,690 medio en 500 pasos), sirve para estudiar el efecto de sobremuestrear datos agénticos frente a código o matemáticas en modelos de 3,5B.
- Investigación sobre empaquetado de trazas largas: el modelo entrena con trazas de hasta 131.072 tokens y atención aislada por traza dentro de cada fila, lo que permite analizar cómo escala la calidad cuando se empaquetan varias trazas en un contexto de 128K.
- Extensión a un modelo de inferencia: tras convertir los pesos fp32 a un formato estándar (no incluido), sería la base para un modelo denso de 3,5B orientado a tareas de código y terminal de tipo agente.
- Fine-tuning específico de dominio: al ser un modelo de 3,52B con vocabulario de 162.816 y 128K de contexto, es candidato a ajuste fino para tareas de seguimiento de instrucciones con contexto muy largo en entornos de desarrollo.
- Validación de pipelines de entrenamiento distribuido: el repo incluye las referencias al código (torchtitan PR #55 y #61) y a la ejecución de W&B (`p3-28gpu-phase3-1224a`), útil para reproducir flujos HSDP con FSDP de 7 vías sobre 28 GPU MI355X.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El checkpoint ocupa 43,9 GB en disco (pesos fp32 + estado del optimizador + scheduler y estado del data loader; 28 shards DCP).
- Para reanudar entrenamiento se requiere un nodo multigpu: el autor usó 28 GPU AMD MI355X (4 nodos x 7) con HSDP (4 réplicas FSDP de 7 vías). DCP permite reshards al cargar, por lo que no es obligatorio disponer de exactamente 28 GPU.
- Para inferencia no se indica configuración válida: el repo no es formato `transformers` ni GGUF y no se publican requisitos de VRAM. Los pesos fp32 en solitario rondarían los 14,1 GB (3,52B x 4 bytes), pero no hay datos confirmados de inferencia ni soporte de cuantización.
- No se documentan GPU recomendadas (A100, H100, RTX 4090, MI300X/MI355X) para inferencia, ni si cabe en GPU de consumo, ni opciones de despliegue (vLLM, llama.cpp, Ollama, TGI).
- No se publican latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Estado | Licencia | Formato |
|---|---|---|---|---|---|---|
| 3p5b-6t-pretrain-2.0T-lce-phase3 (este) | 3,52B dense | 131.072 | Midtraining checkpoint | Publicado | No disponible | DCP (fp32) |
| 3p5b-6t-pretrain-2.0T-lce-phase2 | 3,52B dense | 131.072 | Midtraining phase 2 | Publicado | No disponible | DCP |
| 3p5b-6t-pretrain-2.0T-lce-phase1 | No disponible | 32.768 | Midtraining phase 1 | Publicado | No disponible | No disponible |
| 3p5b-6t-pretrain-2.0T | No disponible | No disponible | Preentrenamiento base | Publicado | No disponible | No disponible |

No se dispone de datos de benchmarks ni de licencia para comparar frente a modelos externos de tamaño similar. La comparativa se limita a los checkpoints de la misma familia.

## Limitaciones y advertencias

- No es un modelo de inferencia: el repo solo contiene un checkpoint DCP de PyTorch para reanudar entrenamiento; la model card indica que no se puede cargar con `from_pretrained`.
- Licencia no disponible: no hay información sobre condiciones de uso comercial ni restrictivas; debe consultarse antes de cualquier uso en producción.
- Idiomas no declarados: no se especifica si el modelo es multilingüe ni qué cobertura tiene más allá del formato de chat Qwen4.
- Riesgo de alucinación no cuantificado: el modelo se encuentra en fase de midtraining, sin publicar evaluaciones de exactitud.
- Contexto largo dependiente del empaquetado: las trazas se empaquetan dentro de filas de 128K con atención restringida a cada traza, por lo que el comportamiento en prompts muy largos y continuos no está validado por benchmarks.
- Sesgos: no se documentan análisis de sesgo, toxicidad ni mitigaciones.
- Checkpoint en fp32 de 43,9 GB: requiere memoria y almacenamiento significativos y no se ofrece versión cuantizada.
- Entrenado sobre datos con profesores externos (Qwen4 y Qwen3.8-27B en los conjuntos de terminal), por lo que puede heredar sesgos o errores de esos profesores; no se describe qué porción exacta es sintética.
- Reproducibilidad: depende de las ramas de `torchtitan` PR #55 y #61 y del tokenizador `kimi-k3-d1`, cuyo acceso no está detallado en el repo.

## Enlaces

- Hugging Face: https://huggingface.co/trainstation-project/3p5b-6t-pretrain-2.0T-lce-phase3
- Checkpoint fase 2: https://huggingface.co/trainstation-project/3p5b-6t-pretrain-2.0T-lce-phase2
- Checkpoint fase 1: https://huggingface.co/trainstation-project/3p5b-6t-pretrain-2.0T-lce-phase1
- Checkpoint de preentrenamiento: https://huggingface.co/trainstation-project/3p5b-6t-pretrain-2.0T
- Código de entrenamiento: trainstation-project/torchtitan, PR #55 (config `gpt_trainstation_4b_midtrain_phase3_sft`) y PR #61 (FSDP shard degrees)
- Curvas de entrenamiento: Weights & Biases, proyecto `trainstation-team/main-runs`, run `p3-28gpu-phase3-1224a`
