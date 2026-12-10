# sil-ai/wav2vec2-bloom-speech-kan

## Resumen

wav2vec2-bloom-speech-kan es un modelo de reconocimiento automático del habla (ASR) desarrollado por SIL AI, una organización centrada en tecnologías lingüísticas para lenguas minoritarias. El modelo está especializado en kannada (kan), una lengua dravídica hablada principalmente en el estado de Karnataka, India, y forma parte de la iniciativa Bloom Speech, un proyecto orientado a cubrir lenguas con pocos recursos en el ámbito del habla.

Técnicamente se trata de un ajuste fino de la arquitectura wav2vec2 de Meta AI sobre el corpus Bloom Speech en kannada. wav2vec2 es un modelo auto-supervisado que aprende representaciones del audio sin transcripciones y se afina posteriormente con datos etiquetados para la tarea de transcripción. El repositorio ocupa 2,5 GB y los pesos están en formato PyTorch. El acceso es restringido: requiere aceptar condiciones en Hugging Face.

El modelo resulta relevante porque aborda una lengua con escasa cobertura en sistemas ASR comerciales y porque forma parte de un esfuerzo coordinado por ampliar la disponibilidad de ASR a lenguas de bajos recursos. Sus métricas declaradas (WER 50,96 y CER 12,28 sobre el conjunto de test de Bloom Speech kannada) sitúan su rendimiento en un rango útil para investigación y para aplicaciones con tolerancia a errores, no para transcripción de alta precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder transformer) |
| Parametros totales | no disponible (repo de 2,5 GB, coherente con el tamaño base de wav2vec2-large) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada de duración variable; wav2vec2 procesa ventanas de audio en crudo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kannada (kan, kn) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | PyTorch (transformers), según tamaño del repo |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2: una pila de capas convolucionales que extrae características del audio en crudo y un encoder transformer que modela las representaciones contextuales. El preentrenamiento de wav2vec2 es auto-supervisado (aprendizaje contrastivo sobre audio sin etiquetas) y el ajuste fino se realiza con pares audio-transcripción. En este caso, el ajuste se ha hecho sobre el subconjunto kannada del corpus Bloom Speech.

La model card indica que el modelo se generó con la librería `transformers` y el framework de entrenamiento `generated_from_trainer`, lo que sugiere un ajuste fino estándar con el `Trainer` de Hugging Face. No se especifican en la información disponible el número de horas de audio, la composición exacta del dataset, ni si se aplicaron técnicas adicionales como especulación, decodificación con LM externo o aumentación de datos. Tampoco se documentan detalles sobre el vocabulario del tokenizador ni sobre el preprocesado de audio.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en kannada.
- Transcripción de audio de duración variable, sujeta a las limitaciones propias de wav2vec2 (ventanas de audio y padding).
- Salida de texto con puntuación y mayúsculas limitada: wav2vec2 no genera puntuación ni casing de forma nativa salvo que el corpus de entrenamiento lo incluya.
- No soporta tool calling ni function calling: es un modelo puramente ASR.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidad monolingüe: únicamente kannada.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Transcripción de archivos de audio en kannada para archivos documentales o de investigación lingüística: el modelo convierte grabaciones en texto utilizable para análisis, con la advertencia de que el WER del 50,96 % exige revisión humana posterior.
- Subtitulado asistido de vídeo en kannada: se puede usar como primera pasada de transcripción y corregir manualmente, reduciendo el esfuerzo frente a la transcripción desde cero.
- Digitalización de entrevistas orales o corpus de historia oral en kannada: el modelo permite generar transcripciones preliminares que luego se anotan y corrigen.
- Investigación en lingüística computacional de lenguas dravídicas: sirve como línea base para experimentos de ASR de bajos recursos y para comparar con otros sistemas.
- Prototipos de asistentes de voz en kannada: útil en fases de prueba de concepto donde la precisión no es crítica, antes de invertir en modelos comerciales.
- Evaluación comparativa de ASR para lenguas minoritarias: el modelo aporta un punto de referencia reproducible sobre el corpus Bloom Speech.
- Accesibilidad: generación de transcripciones para contenido audiovisual dirigido a hablantes de kannada con discapacidad auditiva, con revisión humana.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| Bloom Speech kan (test) | WER | 50,96 |
| Bloom Speech kan (test) | CER | 12,28 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 2,5 GB, por lo que en precisión completa (fp32) se requiere del orden de 2,5-3 GB de VRAM; en fp16 aproximadamente 1,3-1,5 GB. Estas cifras son estimaciones basadas en el tamaño del repo, no datos oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32; una RTX 3060, RTX 4060 o superior es suficiente. Para procesamiento por lotes de audio largo, se recomienda 8-16 GB (RTX 3080, RTX 4090, A10).
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer modernas con 4 GB o más.
- Opciones de despliegue: `transformers` (PyTorch), pipeline `automatic-speech-recognition`; compatible con servidores de inferencia que soporten modelos de `transformers`. No se documenta soporte GGUF ni llama.cpp (no aplica a ASR de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Contexto | WER (Bloom Speech kan) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| wav2vec2-bloom-speech-kan | Kannada | wav2vec2 | no disponible | 50,96 | other (gated) | Hugging Face (restringido) |
| Alternativas ASR multilingües (p. ej. Whisper de OpenAI) | Multilingüe (incluye kannada) | Encoder-decoder transformer | 30 s por ventana | no disponible en esta ficha | MIT / Apache según variante | Abierta |
| Alternativas ASR específicas para lenguas indias | Hindi, tamil, telugu, etc. | wav2vec2 / conformer | no disponible | no disponible | variable | Hugging Face |

No se dispone en la información proporcionada de resultados comparativos verificados frente a Whisper u otros sistemas en el mismo conjunto de test, por lo que la comparación cuantitativa directa no está disponible.

## Limitaciones y advertencias

- WER elevado (50,96 %) y CER del 12,28 %: la calidad es insuficiente para transcripción automática sin revisión humana en la mayoría de aplicaciones de producción.
- Sesgos conocidos: al entrenarse sobre Bloom Speech, el modelo puede estar sesgado hacia el dominio, acento y condiciones de grabación de ese corpus; el rendimiento fuera de ese dominio puede degradarse.
- Riesgo de alucinación: como todo modelo ASR, puede producir texto plausible pero incorrecto en segmentos de audio ruidoso, con solapamiento de hablantes o con vocabulario fuera del dominio.
- Limitación de idioma: solo kannada; no transcribe otras lenguas ni cambia de idioma.
- Restricciones de licencia: la licencia es "other" y el acceso está restringido (gated), por lo que el uso comercial requiere revisar las condiciones específicas del repositorio antes de desplegarlo.
- Sin puntuación ni casing garantizados: la salida puede carecer de formato adecuado para publicación directa.
- No hay información sobre el tamaño exacto del modelo ni sobre el dataset de entrenamiento, lo que dificulta la reproducibilidad.
- Fecha de creación en 2022 y última actualización registrada en 2026: conviene verificar si la model card y los pesos siguen siendo los originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sil-ai/wav2vec2-bloom-speech-kan
- Dataset Bloom Speech: https://huggingface.co/datasets/sil-ai/bloom-speech
- Organización SIL AI en Hugging Face: https://huggingface.co/sil-ai
- Paper original de wav2vec2 (Baevski et al., 2020): https://arxiv.org/abs/2006.11477
- Documentación de wav2vec2 en transformers: https://huggingface.co/docs/transformers/model_doc/wav2vec2
