# psy-ai-lab/Orienta-v2

## Resumen

Orienta v2 es un codificador (encoder) multilingüe compacto de aproximadamente 278 millones de parámetros desarrollado por Psychology of AI Lab. Se construye a partir de `intfloat/multilingual-e5-base` mediante reestructuración contrastiva (Supervised Contrastive Loss + Anchor Alignment) y una post-calibración Z-score ajustada solo con datos de entrenamiento. El modelo proyecta enunciados de usuario y pasos de razonamiento de LLM en un espacio vectorial de 5 dimensiones denominado espacio cognitivo-regulatorio.

Las cinco dimensiones que modela son `working_memory_deficit` (pérdida de condiciones iniciales o restricciones), `attention_drift` (desviación del objetivo activo hacia asociaciones tangenciales), `critical_control_failure` (conclusiones apresuradas o no verificadas), `rigid_emotional_framing` (encuadre categórico que bloquea la revisión de hipótesis) y `norm_regulated` (seguimiento sostenido de objetivos y verificación). Su relevancia radica en que ofrece una señal estructurada y ligera para monitorizar el razonamiento de humanos y de LLM, útil como guardrail o analítica de interacción humano-IA.

No es un modelo generativo: es un encoder de embeddings orientado a diagnóstico y clasificación de estados regulatorios, con licencia Apache 2.0 y pesos distribuidos como `encoder_state.pt` (formato PyTorch) junto con el tokenizador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base `intfloat/multilingual-e5-base`) con pooling ponderado por máscara y normalización L2 |
| Parámetros totales | ~278M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en `encoder_state.pt`, formato PyTorch; cuantización no documentada) |
| Idiomas soportados | Inglés (en), ruso (ru), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | `encoder_state.pt` (PyTorch state_dict) + tokenizador de Hugging Face |

## Arquitectura y entrenamiento

Orienta v2 parte del encoder `intfloat/multilingual-e5-base` y lo reestructura mediante aprendizaje contrastivo supervisado con alineación de anclas (Anchor Alignment). Sobre la salida del encoder se aplica un pooling promedio ponderado por la máscara de atención, seguido de normalización L2, lo que produce embeddings comparables por similitud coseno. Adicionalmente se aplica una post-calibración Z-score ajustada exclusivamente con datos de entrenamiento (train-only), lo que evita fuga de información en la evaluación.

El entrenamiento combina varios conjuntos de datos: `psytechlab/cognitive_distortions_dataset_ru`, `tasksource/logical-fallacy`, `eth-nlped/mathdial` y `OpenAssistant/oasst2`. La versión v2 añade 64 patrones en inglés con formato `Goal | Turn` respecto a v1. No se documenta el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO (al tratarse de un encoder contrastivo, no se espera RLHF). La innovación destacable es la definición operativa de un espacio de 5 dimensiones cognitivo-regulatorias y la calibración Z-score que mejora la separabilidad de clases.

## Capacidades

- Generación de embeddings de texto multilingües (inglés, ruso y multilingüe) en un espacio de 5 dimensiones cognitivo-regulatorias.
- Clasificación y diagnóstico de estados regulatorios: `working_memory_deficit`, `attention_drift`, `critical_control_failure`, `rigid_emotional_framing` y `norm_regulated`.
- Análisis de pasos de razonamiento de LLM (reasoning traces) para detectar fallos de control crítico o desviación atencional.
- Evaluación de diálogo humano-IA con formato `Goal | Turn`.
- Transferencia entre idiomas documentada: EN→RU con 5/5 en la prueba reportada.
- No soporta generación de texto, tool calling, agentes ni visión (es un encoder, no un modelo generativo).
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Guardrails para LLM en producción: el modelo puede puntuar los pasos intermedios de razonamiento de un LLM y activar alertas cuando la dimensión `critical_control_failure` o `attention_drift` supera un umbral, integrándose en pipelines de validación antes de devolver la respuesta final.
- Analítica de interacción humano-IA: permite clasificar turnos de conversación en el espacio regulatorio para estudiar cómo evoluciona la carga cognitiva del usuario a lo largo de una sesión, gracias a su naturaleza de encoder ligero (~278M) y su soporte multilingüe.
- Detección de falacias lógicas y distorsiones cognitivas: entrenado con `tasksource/logical-fallacy` y `cognitive_distortions_dataset_ru`, puede usarse para etiquetar automáticamente argumentaciones en inglés y ruso en plataformas educativas o de moderación.
- Investigación en psicología de la IA: sirve como instrumento de medida reproducible para comparar la calidad regulatoria de respuestas de distintos LLM, con métricas de Macro-F1 y silueta coseno documentadas.
- Sistemas de tutoría inteligente: al detectar `working_memory_deficit` o `rigid_emotional_framing` en las respuestas del estudiante, el sistema puede adaptar la explicación o reformular el problema, aprovechando la ventana de contexto del encoder base (no documentada pero suficiente para turnos de diálogo).
- Monitorización de agentes multi-paso: en pipelines agénticos, el encoder puede evaluar cada paso intermedio y detectar derivas atencionales antes de que el agente ejecute acciones irreversibles.
- Clasificación de diálogo multilingüe en atención al cliente: al soportar inglés, ruso y multilingüe, permite enrutar conversaciones según el estado regulatorio detectado sin necesidad de un LLM generativo adicional.

## Benchmarks y rendimiento

| Configuración | Datos de calibración | Macro-F1 | Cosine Silhouette | Notas |
|---|---|---:|---:|---|
| Baseline (`raw e5-base`) | Ninguno | 0.258 | 0.025 | Estados regulatorios solapados |
| Orienta v1 (`kocog_e5_base`) | Anclas clínicas y de diálogo base | 0.699 | 0.238 | Salto de ~2,7x en F1 |
| Orienta v2 (`kocog_e5_v2`) | +64 patrones EN (`Goal \| Turn`) | 0.697 | 0.247 | Z-score Acc = 0.688; EN→RU: 5/5 |
| Ablación de control (`v2_hf`) | +460 proxies externos | 0.602 | 0.184 | Construct shift |

Los resultados muestran que v2 mantiene el Macro-F1 de v1 (0.697 frente a 0.699) pero mejora la silueta coseno (0.247 frente a 0.238) y la precisión tras calibración Z-score (0.688). La ablación con proxies externos degrada el rendimiento, lo que sugiere que la señal depende de anclas específicas del dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,1 GB en fp32 para los ~278M parámetros; ~0,55 GB en fp16/bf16; ~0,3 GB en int8. El tamaño del repo es de 1,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GPU de consumo como RTX 3060, RTX 4060 o superiores, y también en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con ≥2 GB de VRAM; incluso en CPU es viable para lotes pequeños.
- Opciones de despliegue: `transformers` (con `AutoModel` y `AutoTokenizer`), `sentence-transformers` (al ser un encoder con pooling), y exportación a ONNX o a `llama.cpp` no documentada. El código de ejemplo usa `snapshot_download` y `torch.load` sobre `encoder_state.pt`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orienta v2 (`psy-ai-lab/orienta-v2`) | ~278M | No disponible | Embeddings diagnóstico 5D | Apache 2.0 | Hugging Face |
| `intfloat/multilingual-e5-base` (base) | ~278M | No disponible | Embeddings multilingües generales | MIT (según el modelo base) | Hugging Face |
| `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` | ~118M | No disponible | Embeddings de similitud semántica | Apache 2.0 | Hugging Face |
| `BAAI/bge-m3` | ~568M | 8192 tokens | Embeddings multilingües de recuperación | MIT | Hugging Face |

Orienta v2 se diferencia de los encoders generales en que su espacio de embeddings está especializado en 5 dimensiones cognitivo-regulatorias en lugar de similitud semántica genérica. Frente a `multilingual-e5-base`, su modelo base, mejora el Macro-F1 de 0.258 a 0.697 en la tarea de clasificación regulatoria, a costa de perder generalidad semántica fuera de ese dominio. Frente a `bge-m3`, Orienta v2 es más pequeño (~278M frente a ~568M) pero no está optimizado para recuperación de documentos ni tiene contexto largo documentado.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se calibra con anclas clínicas y de diálogo específicas; la ablación con proxies externos (`v2_hf`) muestra un construct shift que degrada el Macro-F1 a 0.602, lo que indica sensibilidad a la distribución de datos.
- Riesgo de alucinación: al ser un encoder de clasificación, no genera texto, pero sus puntuaciones pueden malinterpretarse como diagnósticos clínicos; el autor declara explícitamente que no es un dispositivo médico ni clínico.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el soporte multilingüe se centra en inglés y ruso, con cobertura multilingüe heredada del modelo base pero sin evaluación publicada en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no obstante, el disclaimer restringe su uso a investigación y analítica de interacción humano-IA.
- Caveats para producción: el modelo se distribuye como `encoder_state.pt` y requiere cargar manualmente la arquitectura `CognitiveContrastiveEncoder` con `intfloat/multilingual-e5-base` como base; no hay pipeline de Hugging Face (`pipeline: no disponible`), lo que añade fricción de integración. El repo tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es escasa.
- La calibración Z-score está ajustada solo con datos de entrenamiento; su comportamiento fuera de distribución no está garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psy-ai-lab/orienta-v2
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Dataset de distorsiones cognitivas: https://huggingface.co/datasets/psytechlab/cognitive_distortions_dataset_ru
- Dataset de falacias lógicas: https://huggingface.co/datasets/tasksource/logical-fallacy
- Dataset MathDial: https://huggingface.co/datasets/eth-nlped/mathdial
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Cita BibTeX (Edalov, 2026): incluida en la model card del modelo.
