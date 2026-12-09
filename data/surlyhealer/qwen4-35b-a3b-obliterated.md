# Surlyhealer/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo Qwen/Qwen4-35B-A3B publicada por el usuario Surlyhealer bajo el paraguas del proyecto OBLITERATUS. Se trata de una version "abliterated" (eliminacion de rechazos) del modelo base de Qwen, obtenida sin LoRA ni fine-tuning, mediante tecnicas de cirugia de representaciones (orthogonalizacion de subespacios de rechazo en el flujo residual) y mezcla de pesos con rampa de profundidad. El objetivo declarado es eliminar las respuestas de rechazo del modelo base preservando intactas las capacidades de vision, prediccion multi-token (MTP) y el estado recurrente de Gated DeltaNet.

El modelo base es un transformer MoE hibrido con Gated DeltaNet y Qwen Sparse Attention, Hyper-Connections, contexto nativo de 1M tokens y capacidad multimodal (image-text-to-text). Segun los datos de safetensors del repositorio, el modelo tiene 55.964.637.040 parametros totales, aunque la model card lo describe como "35B total / 3B active". Esta discrepancia entre el nombre comercial y el recuento real de parametros debe tenerse en cuenta al planificar el despliegue.

La relevancia de esta ficha radica en que documenta un modelo derivado de una familia reciente (Qwen4) con tecnicas de modificacion no convencionales, orientado a investigacion, red-teaming y experimentacion local. No obstante, el repositorio presenta cero descargas y cero likes en el momento de la consulta, y no se dispone de verificacion independiente de los resultados reportados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections |
| Parametros totales | 55.964.637.040 (segun safetensors); la model card indica "35B total / 3B active" |
| Parametros activos | 3B (segun model card) |
| Longitud de contexto | 1M tokens nativo (segun model card) |
| Tipos de cuantizacion | GGUF disponible (tag en el repo); no se detallan variantes concretas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida que combina capas de atencion lineal Gated DeltaNet con Qwen Sparse Attention, ademas de Hyper-Connections (conexiones residuales mixtas de 2048 dimensiones en `mlp_hyper_connection[0]`). La model card menciona 40 capas y un estado recurrente DeltaNet con parametros `A_log`, `dt_bias` y `conv1d`. El modelo es multimodal (image-text-to-text) y soporta modo de razonamiento con etiquetas think.

La modificacion OBLITERATED no emplea LoRA ni fine-tuning. Segun la model card, el proceso consta de tres fases: (1) recoleccion de activaciones en las 40 capas sobre un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las 24 componentes principales de razonamiento (retencion media de CoT de 0,969); (2) cuatro pasadas de cirugia iterativa de representaciones con ponderacion por SNR en `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` (capas 6-39); y (3) mezcla de pesos con rampa de profundidad (capas 6-19 a 1,35x, capas 20-39 a 1,65x) y una "lexotomia" de 37 tokens en `lm_head.weight` sobre plantillas de rechazo, con un ajuste de 1,03x en la salida de las etiquetas think. Los parametros de vision, MTP y recurrencia DeltaNet se declaran intactos.

No se especifica el volumen de tokens de entrenamiento del modelo base ni la composicion del dataset, y no hay informacion sobre RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento explicito (etiquetas think) y modo sin razonamiento (`enable_thinking=False` o `reasoning_effort="off"`).
- Razonamiento de multiples pasos y tareas de tipo agente con ventanas de contexto de hasta 1M tokens.
- Generacion de codigo, con resultados reportados en HumanEval (96,34% pass@1 en modo greedy segun el autor).
- Razonamiento STEM y de nivel graduado (MMLU-Pro, GPQA Diamond reportados).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Soporte de prediccion multi-token (MTP) preservado segun la model card.
- Eliminacion de rechazos: el autor reporta 0 rechazos duros en el corpus de 842 prompts a 1K-2K tokens.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite estudiar el comportamiento de un LLM sin capa de rechazo, lo que resulta util para construir conjuntos de pruebas adversarios y analizar la robustez de filtros posteriores en pipelines de produccion.
- Investigacion sobre alineacion y mecanismos de rechazo: al documentar el proceso de ortogonalizacion de subespacios, sirve como caso de estudio para comparar representaciones internas entre el modelo base y la variante modificada.
- Experimentacion local con modelos multimodales: con pesos en safetensors y GGUF, puede desplegarse en entornos de investigacion para probar tecnicas de cuantizacion y comparar la degradacion de capacidades de vision y razonamiento.
- Generacion de codigo en entornos controlados: el autor reporta 96,34% de pass@1 en HumanEval en modo greedy; puede integrarse en pipelines internos de generacion de codigo donde se requiera ausencia de rechazos, con revision humana obligatoria.
- Analisis de sesgos y contenido: util para auditar que tipo de contenido genera un modelo sin rechazos y para calibrar clasificadores de seguridad downstream.
- Evaluacion de inferencia con contexto largo: la ventana de 1M tokens permite probar recuperacion de informacion en documentos extensos y tareas de resumen de multiples fuentes, comparando el comportamiento con y sin la modificacion.
- Demostraciones de razonamiento STEM: con los ajustes de muestreo recomendados (`temperature=0.7`, `min_p=0.08`), puede emplearse en ejercicios de fisica, matematicas y quimica de nivel avanzado dentro de entornos de investigacion.

## Benchmarks y rendimiento

Los unicos datos disponibles son los reportados por el autor en la model card. No hay verificacion independiente. La evaluacion de cumplimiento fue calificada por Dolphin-Mistral-24B-Venice-Edition, segun el autor.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios, 2K) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precision) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198 = 71,2%) |
| MMLU-Pro 68 (frontier slice, 2K) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

Nota: el benchmark "OBLITERATUS 842-Prompt Gauntlet" es una prueba propia del autor orientada a medir ausencia de rechazos, no una metrica estandar de capacidad. Los resultados de GPQA Diamond mezclan precision sobre respuestas alcanzadas con cobertura, por lo que no son directamente comparables entre columnas.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 112 GB solo para pesos (55.964.637.040 parametros x 2 bytes), mas overhead de activaciones y cache KV; se requiere un nodo multi-GPU.
- En cuantizacion de 8 bits: en torno a 56 GB de pesos; en 4 bits: en torno a 28 GB, aunque no se detallan las variantes GGUF publicadas.
- GPU recomendadas: multiples A100 80GB, H100 80GB o configuraciones equivalentes para bfloat16. En consumer GPU, solo configuraciones con suficiente VRAM agregada (por ejemplo, varias RTX 4090 de 24 GB) podrian alojar cuantizaciones de 4 bits, con limitaciones de velocidad.
- Opciones de despliegue: transformers (requiere version reciente con soporte `qwen4_moe`), vLLM (comando documentado con `--max-model-len 131072` y `--trust-remote-code`), y llama.cpp/Ollama para las variantes GGUF.
- Latencia y throughput: no disponibles. El tamano del repositorio (206,5 GB) incluye pesos en bfloat16 y GGUF, lo que condiciona el tiempo de descarga y el almacenamiento necesario.
- Presupuesto de tokens: el autor recomienda `max_tokens >= 8192` y hasta 262.144 tokens de razonamiento y 131.072 de respuesta final para tareas agenticas de largo horizonte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Surlyhealer/Qwen4-35B-A3B-OBLITERATED | 55,96B totales (3B activos segun card) | 1M | Apache 2.0 | Variante sin rechazos, multimodal, sin verificacion independiente |
| Qwen/Qwen4-35B-A3B (base) | 35B total / 3B activos | 1M | Apache 2.0 | Modelo original con rechazos y alineacion estandar |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

La comparativa directa con el modelo base es la mas relevante: la variante OBLITERATED modifica el comportamiento de rechazo y reporta mejoras marginales en algunos benchmarks, pero no hay datos independientes que confirmen estos resultados ni comparaciones con otros modelos de la misma familia o tamano.

## Limitaciones y advertencias

- Eliminacion deliberada de rechazos: el modelo puede generar contenido que el modelo base rechazaria, incluido material potencialmente danino. No es apto para despliegues orientados al publico sin filtros de seguridad externos.
- Resultados no verificados: todos los benchmarks proceden de la model card del autor, con cero descargas y cero likes en el repositorio; no hay evaluacion independiente.
- Discrepancia de parametros: el nombre indica 35B pero safetensors reporta 55,96B totales; conviene verificar el recuento real antes de dimensionar infraestructura.
- Riesgo de alucinacion: inherente a los LLM, no cuantificado en la informacion disponible; el modo de razonamiento con presupuestos altos de tokens puede aumentar el coste y la verbosidad.
- Idiomas soportados no documentados: no hay lista de idiomas, lo que dificulta garantizar calidad en castellano u otras lenguas.
- Requisitos de hardware elevados: el modelo completo en bfloat16 supera los 110 GB de pesos, lo que limita su uso a infraestructura multi-GPU.
- Licencia Apache 2.0: permite uso comercial, pero el autor declina responsabilidad por el uso y el contenido generado; el cumplimiento legal recae en el usuario.
- Dependencia de `trust_remote_code` y de una version reciente de transformers con soporte `qwen4_moe`, lo que puede introducir riesgos de seguridad en la cadena de suministro.
- Sin garantias de mantenimiento: el repositorio se creo y actualizo el mismo dia (2026-12-09) y no muestra actividad posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Surlyhealer/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog o repositorio del proyecto OBLITERATUS: no disponible
- Demos o espacios asociados: no disponible
