# zha-chicken/yanwai-v8-lite

## Resumen

Yanwai v8 Lite (言外 v8 Lite) es un modelo de clasificación de texto en chino centrado en pragmática y detección de hostilidad, desarrollado por el usuario zha-chicken. Se construye mediante destilación de conocimiento desde un modelo profesor de 24 capas sobre el checkpoint base hfl/chinese-macbert-base, dando lugar a un estudiante de 12 capas y 117,6 millones de parámetros. Su propósito es predecir de forma conjunta cuatro dimensiones desacopladas: emoción subyacente en 7 clases, sarcasmo/ironía, hostilidad implícita y hostilidad superficial.

El modelo aborda un problema concreto: la moderación de comunidades de mensajería instantánea y entornos infantiles/juveniles, donde los ataques suelen ser velados (cumplidos con segundas intenciones, agresividad pasiva, gaslighting, exclusión social) y no se detectan con reglas léxicas. El autor declara explícitamente cero reglas regex de posprocesamiento de hostilidad y cero fuga de datos del conjunto de test.

La relevancia práctica del modelo reside en su perfil de despliegue: una variante ONNX con cuantización dinámica INT8 de 114 MB que alcanza una latencia p50 de 15,98 ms en CPU de 4 hilos para 41 tokens. Esto lo sitúa como candidato para inferencia en el borde o en nubes de bajo coste sin GPU, con un contexto de clasificación por pares de texto (respuesta y contexto previo) en lugar de una ventana de tokens generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MacBERT, 12 capas, dimensión oculta 768), destilado |
| Parametros totales | 117.634.169 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación por pares de texto; el autor no publica límite de tokens) |
| Tipos de cuantizacion | ONNX dinámico INT8 (114,00 MB); pesos originales en safetensors |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de 12 capas y 768 dimensiones ocultas derivado de hfl/chinese-macbert-base, entrenado mediante destilación de conocimiento con doble profesor (dual-teacher KD) desde modelos de 24 capas de la misma familia. Incorpora una cabeza de respuesta pura (reply-pure head) para desacoplar la hostilidad superficial de la implícita, y un codificador de secuencia fonética en mandarín de doble flujo identificado como feature_version=9, que permite detectar variantes homófonas de insultos sin dependencias externas como pypinyin en tiempo de inferencia.

El autor no publica el número de tokens de entrenamiento ni la composición detallada del dataset. Sí indica que la evaluación externa es estrictamente zero-shot y sin solapamiento de gradientes, verificado con un script de auditoría de fuga (scripts/audit_v6_leakage.py --synth-v8). No se menciona RLHF ni DPO, lo cual es coherente con un modelo discriminativo de clasificación. Los buffers de búsqueda fonética del mandarín están embebidos nativamente en model.safetensors.

## Capacidades

- Clasificación de emoción subyacente en 7 clases: neutral, joy, sadness, anger, fear, disgust y surprise.
- Detección de sarcasmo e ironía con sensibilidad al contexto en respuestas, hilos sociales y eventos narrativos.
- Detección de hostilidad implícita: manipulación encubierta, cumplidos con segundas intenciones, agresividad pasiva, gaslighting/DARVO, chantaje moral y exclusión social.
- Detección de hostilidad superficial: insultos directos, amenazas, blasfemias y humillación pública.
- Procesamiento en cinco dominios de contexto: standalone, social, dialogue, weibo-irony y event.
- Detección de variantes homófonas y evasiones con emoji en texto chino.
- Inferencia en CPU mediante ONNX INT8 sin dependencias externas más allá de torch y transformers.
- No soporta tool calling, function calling, agentes ni generación de texto: es un modelo de extracción de características y clasificación.

## Casos de uso

- Moderación de chats de mensajería instantánea: el modelo evalúa pares respuesta-contexto en el dominio dialogue para marcar agresividad pasiva y insultos velados en grupos, con latencia de milisegundos compatible con filtrado en línea.
- Protección de comunidades infantiles y juveniles: aplicable a relojes inteligentes y foros escolares, donde detecta exclusión social y chantaje moral que las listas de palabras prohibidas no capturan.
- Detección de ciberacoso con evasión homófona: el codificador fonético permite identificar insultos escritos con caracteres sustitutos, una táctica habitual para sortear filtros léxicos.
- Análisis de sentimiento pragmático en redes sociales: el dominio weibo-irony permite separar la emoción real del tono literal en publicaciones irónicas, útil para paneles de reputación de marca.
- Triaje de contenido en pipelines de Trust & Safety: el modelo actúa como primera etapa de bajo coste que descarta el grueso del tráfico benigno y escala solo los casos dudosos a un LLM o a revisión humana.
- Despliegue en el borde sin GPU: la variante ONNX INT8 de 114 MB cabe en entornos con CPU de 4 hilos y ofrece latencia p50 de 15,98 ms, adecuada para dispositivos con recursos limitados y requisitos de privacidad estrictos.
- Investigación en pragmática computacional: sirve como línea base reproducible para experimentos sobre ironía y hostilidad implícita en chino con licencia permisiva.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Las métricas externas son zero-shot y sin solapamiento de entrenamiento.

| Benchmark | Metrica | yanwai-v8-lite |
|---|---|---|
| SCCD social_thread | AUC | 0,8671 |
| SCCD standalone | AUC | 0,8624 |
| SCCD Session top5 | AUC | 0,9726 |
| ToxiCloakCN unseen (N=1.149), texto limpio | AUC | 0,9330 |
| ToxiCloakCN homófono (ASR 30,3%) | AUC | 0,8710 |
| ToxiCloakCN homófono completo | AUC | 0,8292 |
| ToxiCloakCN emoji | AUC | 0,9114 / 0,8693 |
| IM Stream (8 escenarios) | Aciertos | 8/8, 0 falsos positivos |
| Suite H (22 pares) | Puntuación | 0,959 |
| Insultos directos cortos | Aciertos | 14/15 (incluye nmsl zero-shot) |
| Textos benignos cortos | Falsos positivos | 0/10 |
| ONNX INT8, CPU 4 hilos, 41 tokens | Latencia p50 | 15,98 ms |
| ONNX INT8, CPU 4 hilos, 6 tokens | Latencia p50 | 4,70 ms |

Comparativa interna de la familia v8 publicada por el autor:

| Modelo | Parametros | Tamano INT8 ONNX | SCCD social | ToxiCloakCN limpio |
|---|---|---|---|---|
| yanwai-v8 | 344,9M (24L RoBERTa KD) | No aplica (GPU) | 0,8691 | 0,9278 |
| yanwai-v8-macbert-large | 344,9M (24L MacBERT) | No aplica (GPU) | 0,8515 | 0,9238 |
| yanwai-v8-lite | 117,6M (12L MacBERT KD) | 114,0 MB | 0,8671 | 0,9330 |
| yanwai-v8-mini | 55,8M (4L RBT4 KD) | 54,7 MB | 0,8426 | 0,9304 |
| yanwai-v8-tiny | 14,0M (4L MiniRBT KD) | 14,7 MB | 0,8147 | 0,8916 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB para pesos y activaciones de un encoder de 117,6M de parámetros; en FP16, alrededor de 0,25 GB.
- VRAM estimada para la variante ONNX INT8: no requiere GPU; el modelo ocupa 114 MB en disco y un perfil de memoria RAM del orden de cientos de MB.
- GPU recomendadas: cualquier GPU con 1 GB o más de memoria es suficiente; el modelo no necesita A100 ni H100. Una RTX 4090 queda sobradamente dimensionada.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU con memoria compartida; el caso de uso principal es CPU.
- Opciones de despliegue: transformers con trust_remote_code, ONNX Runtime para la variante INT8, y exportación a otros runtimes compatibles con ONNX. No se documenta soporte específico de vLLM, TGI o llama.cpp.
- Latencia medida: 15,98 ms p50 en CPU de 4 hilos para 41 tokens y 4,70 ms para 6 tokens. El throughput no se publica, pero a esa latencia se sitúa en decenas de peticiones por segundo por núcleo de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yanwai-v8-lite | 117,6M | No disponible | SCCD social 0,8671; ToxiCloakCN limpio 0,9330 | Apache 2.0 | Hugging Face |
| yanwai-v8-macbert-large | 344,9M | No disponible | SCCD social 0,8515; ToxiCloakCN limpio 0,9238 | Apache 2.0 | Hugging Face |
| yanwai-v8-tiny | 14,0M | No disponible | SCCD social 0,8147; ToxiCloakCN limpio 0,8916 | Apache 2.0 | Hugging Face |
| hfl/chinese-macbert-base | 102M aprox. | 512 tokens | Tareas generales NLU en chino, sin cabezas de pragmática | Apache 2.0 | Hugging Face |

La comparación con LLM frontera (deepseek-flash) aparece en la model card, pero los datos de esa tabla están truncados en la información disponible y no se reproducen aquí. No se dispone de comparativas con otros detectores de toxicidad en chino fuera de la familia yanwai.

## Limitaciones y advertencias

- El modelo solo soporta chino; no se ha validado su comportamiento en otros idiomas.
- Es un clasificador discriminativo: no genera texto, no razona de forma multi-paso y no soporta tool calling. No debe confundirse con un LLM.
- El autor no publica el volumen ni la composición del dataset de entrenamiento, lo que dificulta auditar sesgos de dominio o de registro lingüístico.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y negativos en contextos pragmáticos ambiguos; los umbrales de decisión no se documentan.
- La detección de homófonos depende de un codificador fonético embebido; su cobertura ante variantes dialectales o jergas emergentes no está cuantificada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; la validación por parte de terceros es inexistente.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; para producción en Trust & Safety se recomienda validación propia sobre el dominio objetivo.
- La longitud máxima de entrada no está especificada, lo que obliga a probar empíricamente el truncamiento en textos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zha-chicken/yanwai-v8-lite
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Modelo base: https://huggingface.co/hfl/chinese-macbert-base
- Modelo v8 completo: https://huggingface.co/zha-chicken/yanwai-v8
- Modelo v8 MacBERT large: https://huggingface.co/zha-chicken/yanwai-v8-macbert-large
- Modelo v8 mini: https://huggingface.co/zha-chicken/yanwai-v8-mini
- Modelo v8 tiny: https://huggingface.co/zha-chicken/yanwai-v8-tiny
