# StargateAfrica/Fluister-1.55B

## Resumen

Fluister-1.55B es un modelo de reconocimiento automático del habla (ASR) especializado en afrikáans, desarrollado por Stargate Africa NPC a partir de un ajuste fino de `openai/whisper-large-v3`. Forma parte de la familia Fluister de modelos de voz de Stargate Africa, orientada a ampliar el acceso a tecnología del habla para las lenguas y comunidades de Sudáfrica. El modelo se presenta como la variante afrikáans y el miembro más capaz de la familia.

El modelo tiene aproximadamente 1.550 millones de parámetros, hereda la arquitectura encoder-decoder Transformer de Whisper Large y se distribuye en formato compatible con whisper.cpp (GGML), lo que facilita su ejecución en CPU y GPU de gama media. Su objetivo declarado es la investigación académica y la evaluación comparativa de ASR en afrikáans, con especial atención a acentos y patrones de habla sudafricanos.

Es relevante porque las tecnologías de reconocimiento del habla para lenguas africanas de bajos recursos siguen siendo escasas, y afrikáans —con unos 6-7 millones de hablantes nativos, la tercera lengua materna de Sudáfrica— cuenta con pocos modelos ASR públicos ajustados específicamente. La liberación está sujeta a una licencia de acceso restringido (gated) que limita el uso comercial sin autorización previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder Transformer (Whisper Large) |
| Parametros totales | 1.55B (aproximadamente, segun identificador del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 segundos propia de Whisper) |
| Tipos de cuantizacion | No disponible (se distribuye en formato GGML/bin) |
| Idiomas soportados | Afrikáans (`af`) |
| Licencia | Stargate Africa Research and Academic Licence (uso solo de investigación; comercial con permiso escrito) |
| Formato de pesos | GGML (`ggml-Fluister-1.55B.bin`), compatible con whisper.cpp |

## Arquitectura y entrenamiento

Fluister-1.55B se basa en `openai/whisper-large-v3`, un modelo encoder-decoder Transformer diseñado para ASR con ventanas de audio de 30 segundos y tokens especiales de idioma y tarea. El ajuste fino se orienta a afrikáans y a acentos sudafricanos. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO; esta información no está disponible.

La model card indica que los archivos del modelo de 1.55B se subirán por separado y que los resultados de benchmarks están pendientes de publicación, señalando explícitamente que los resultados de la versión anterior no se trasladan a esta release. No se documentan innovaciones técnicas adicionales más allá del ajuste fino sobre la base Whisper Large.

## Capacidades

- Reconocimiento automático del habla (ASR) en afrikáans, con énfasis en acentos y patrones de habla de Sudáfrica.
- Transcripción de audio a texto mediante la interfaz de whisper.cpp y `pywhispercpp`.
- Soporte de parámetros de inferencia propios de Whisper: selección de idioma (`language="af"`), control de timestamps (`no_timestamps`), segmentación (`single_segment`) y número de hilos (`n_threads`).
- Compatibilidad con el ecosistema Whisper/whisper.cpp, lo que permite conversión y ejecución local.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.

## Casos de uso

- Investigación académica en ASR para afrikáans: uso del modelo como línea base para medir precisión de transcripción y compararlo con otros sistemas ASR en conjuntos de datos de habla afrikáans.
- Evaluación comparativa de modelos ASR: empleo del modelo junto a Whisper Large estándar para cuantificar la mejora específica en afrikáans y en acentos regionales.
- Estudio de variación dialectal y acentos: análisis de cómo el modelo reconoce distintas variantes del afrikáans hablado en el Cabo Occidental, Cabo Septentrional y Gauteng.
- Desarrollo de tecnologías del habla para comunidades subrepresentadas: base para prototipos de transcripción en proyectos educativos o de investigación sin ánimo comercial.
- Transcripción de corpus de investigación: procesamiento offline de grabaciones de entrevistas o encuestas en afrikáans mediante whisper.cpp en CPU, sin necesidad de GPU dedicada.
- Docencia y formación: uso en asignaturas de procesamiento del habla para ilustrar ajuste fino de Whisper y evaluación de ASR en lenguas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de Fluister-1.55B están pendientes de publicación y que los de la versión anterior no son aplicables a esta release.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia para un modelo Whisper Large de 1.55B en formato GGML, la inferencia en CPU es viable con 8 hilos (según el ejemplo de la model card); en GPU, la huella típica de Whisper Large en fp16 ronda los 3-4 GB, aunque este dato no está confirmado para esta release.
- GPU recomendadas: no disponible. El ejemplo oficial usa `pywhispercpp` con CPU (`n_threads=8`).
- Compatibilidad con GPU de consumo: previsiblemente sí en tarjetas con 4-6 GB o más de VRAM, dado el tamaño del modelo y el formato GGML, aunque no está documentado por el autor.
- Opciones de despliegue: whisper.cpp y `pywhispercpp` (documentado en la model card); otras herramientas compatibles con Whisper podrían funcionar, pero no se confirman.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fluister-1.55B | ~1.55B | Ventana Whisper de 30 s | Afrikáans | Stargate Africa Research and Academic Licence (solo investigación) | Gated en Hugging Face; archivos pendientes de subida |
| openai/whisper-large-v3 | 1.55B | Ventana Whisper de 30 s | Multilingüe (99 idiomas) | MIT (según el modelo base de OpenAI) | Público en Hugging Face |
| openai/whisper-large-v3-turbo | 809M | Ventana Whisper de 30 s | Multilingüe | MIT | Público en Hugging Face |

La comparativa se limita al modelo base y su variante turbo, ya que no se dispone de información sobre otros modelos ASR específicos de afrikáans en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la Stargate Africa Research and Academic Licence prohíbe el uso comercial (productos comerciales, servicios de pago o ventaja comercial) sin permiso escrito previo de Stargate Africa NPC. El acceso es gated y requiere aceptar los términos.
- Estado de la release: la model card advierte de que los archivos del modelo de 1.55B se subirán por separado; el repositorio figura con tamaño 0.0 GB, por lo que los pesos pueden no estar disponibles todavía.
- Sin benchmarks publicados: no hay métricas de WER u otras que permitan evaluar su precisión frente a Whisper Large estándar.
- Cobertura lingüística limitada: solo afrikáans; no se documenta soporte para otras lenguas sudafricanas.
- Riesgo de alucinación y errores de transcripción: inherente a los modelos ASR, especialmente en audio ruidoso, acentos no representados en el ajuste o vocabulario técnico; no se documentan análisis específicos.
- Sesgos: no se documentan sesgos conocidos, pero el ajuste a acentos sudafricanos podría degradar el rendimiento en otras variantes del afrikáans fuera de Sudáfrica.
- Uso previsto restringido: el modelo está pensado para investigación, estudio académico y evaluación no comercial; no se recomienda su despliegue en producción sin autorización.

## Enlaces

- Hugging Face: https://huggingface.co/StargateAfrica/Fluister-1.55B
- Términos y condiciones del modelo: https://stargateafrica.org/model-terms
- Contacto para acceso comercial: contact@stargateafrica.org
- pywhispercpp (repositorio): https://github.com/absadiki/pywhispercpp
- Modelo base: https://huggingface.co/openai/whisper-large-v3
