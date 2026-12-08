# TobFreeman/email-segmenter-fr

## Resumen

email-segmenter-fr es un modelo de clasificación de tokens (token-classification) especializado en el análisis estructural de correos electrónicos en francés. Desarrollado por TobFreeman, toma como base el modelo encoder jhu-clsp/mmBERT-small (140 millones de parámetros, licencia MIT) y lo afina para una tarea muy concreta: dividir un hilo de correo en mensajes individuales y, dentro de cada mensaje, segmentar cada línea en cuatro zonas (cabecera de cita, saludo, cuerpo y firma).

El modelo no genera texto: clasifica cada línea del correo con una de las cuatro etiquetas disponibles (ENTETE, SALUTATION, CORPS, SIGNATURE). Esta aproximación resuelve un problema clásico en el procesamiento de correo electrónico, donde las herramientas basadas en reglas heurísticas fallan al aislar el cuerpo real de un mensaje cuando hay citas anidadas, firmas variables o formatos HTML heterogéneos.

Su relevancia actual radica en que supera a las alternativas de código abierto más extendidas en la tarea de extraer el cuerpo limpio de un correo: alcanza un 72,9 % de correos completamente correctos en cuerpo solo, frente al 3,7 % de email_reply_parser o el 6,7 % de mail-parser-reply. Está pensado para pipelines de procesamiento de correo en producción donde se necesita separar el contenido sustantivo de los artefactos de formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base mmBERT-small) |
| Parametros totales | 140.643.076 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (ventana de entrenamiento) |
| Tipos de cuantizacion | ONNX cuantizado (model.quantized.onnx); pesos PyTorch en safetensors |
| Idiomas soportados | Frances (principal), algo de ingles; reconocimiento de cabeceras de cita en aleman, espanol, italiano, portugues y neerlandes |
| Licencia | MIT |
| Formato de pesos | Safetensors (raiz del repo), ONNX y ONNX cuantizado (carpeta onnx/) |

## Arquitectura y entrenamiento

El modelo se construye sobre jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT con 140 millones de parámetros. La tarea es de clasificación de tokens a nivel de línea: cada línea del correo recibe una etiqueta entre ENTETE, SALUTATION, CORPS y SIGNATURE. El preprocesamiento HTML forma parte del propio modelo, y este espera un token marcador al inicio de cada línea, por lo que no es compatible con el pipeline estándar de transformers y requiere el paquete email-segmenter del repositorio del autor.

El entrenamiento combina dos fuentes: 7.505 correos sintéticos del dataset TobFreeman/emails-fr-synthetiques, generados por cuatro modelos grandes y formateados como un cliente de correo, con etiquetas conocidas por construcción y un generador ajustado con estadísticas agregadas de correos reales; y 1.312 correos reales de listas de difusión públicas (debian-user-french, talk-fr de OpenStreetMap, ubuntu-fr), etiquetados por un modelo grande y no republicados. Se entrenó durante 3 épocas con tasa de aprendizaje 5e-5, ventanas de 2.048 tokens, en 13 minutos sobre una GPU NVIDIA L4.

## Capacidades

- Segmentación de hilos de correo en mensajes individuales.
- Clasificación de cada línea en cuatro zonas: cabecera de cita, saludo, cuerpo y firma.
- Extracción del cuerpo limpio de un mensaje, sin saludo ni firma.
- Preprocesamiento HTML integrado en el modelo.
- Reconocimiento de cabeceras de cita en varios idiomas europeos (alemán, español, italiano, portugués, neerlandés), aunque el correo completo debe estar en francés.
- Inferencia mediante PyTorch o mediante ONNX Runtime (incluida versión cuantizada).
- No genera texto ni realiza tool calling, agentes ni razonamiento multi-paso: es exclusivamente un clasificador de líneas.

## Casos de uso

- Limpieza de cuerpos de correo para ingesta en sistemas de ticketing: el modelo aísla el cuerpo sustantivo eliminando saludos y firmas, lo que reduce ruido antes de indexar o clasificar el contenido en un helpdesk.
- Archivado y búsqueda corporativa: al segmentar hilos en mensajes y zonas, permite indexar solo el cuerpo de cada intervención y mejorar la precisión de los resultados de búsqueda sobre buzones históricos.
- Extracción de firmas y metadatos de contacto: la etiqueta SIGNATURE permite identificar de forma fiable el bloque de firma para extraer nombres, cargos y datos de contacto de forma estructurada.
- Anonimización y cumplimiento RGPD: separar firma y saludo del cuerpo facilita aplicar reglas de redacción sobre datos personales sin destruir el contenido sustantivo del mensaje.
- Análisis de listas de correo y foros: en hilos de discusión con citas anidadas, el modelo separa cada mensaje y su cuerpo, lo que permite construir hilos conversacionales limpios para análisis de sentimiento o topic modeling.
- Detección de respuestas insertadas y atribución de autoría: al distinguir cabeceras de cita y cuerpos, ayuda a reconstruir quién dijo qué en conversaciones largas con múltiples participantes.
- Preprocesamiento para resúmenes automáticos: entregar al modelo generativo únicamente el cuerpo de cada mensaje mejora la calidad y reduce la longitud de entrada en tareas de summarization de hilos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre correos reales en francés (conjunto privado de 1.217 correos, no usado en entrenamiento):

| Conjunto | Correos | Lineas correctas | Correos completamente correctos |
|---|---|---|---|
| Correos reales en frances (privado) | 1.217 | 93 % | 58 % |
| Listas de difusion publicas | 163 | 98,9 % | 82 % |
| Test sintetico | 872 | 99,9 % | 97 % |

Comparación con herramientas existentes sobre los 1.217 correos reales del conjunto privado (porcentaje de correos con resultado exacto):

| Herramienta | Ultimo mensaje | Cuerpo solo | Sin la firma |
|---|---|---|---|
| email_reply_parser 0.5.12 | 74,9 % | 3,7 % | 7,6 % |
| quotequail 0.5.4 | 95,2 % | no gestionado | no gestionado |
| mail-parser-reply 1.36 | 98,0 % | 6,7 % | 54,6 % |
| email-segmenter | 99,1 % | 72,9 % | 73,3 % |

El autor advierte que los resultados sobre listas de difusión y test sintético son optimistas por compartir origen con los datos de entrenamiento, y que las etiquetas de las listas públicas provienen de un modelo grande con aproximadamente un 2 % de errores.

## Requisitos de hardware

- Inferencia en CPU viable: el modelo tiene 140 millones de parámetros y el autor reporta latencias de unos cientos de milisegundos por correo en procesador.
- VRAM estimada para inferencia en GPU: inferior a 1 GB en fp32 (unos 560 MB de pesos), holgadamente dentro de cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una NVIDIA L4, lo que indica que una RTX 3060 o superior es suficiente para reentrenamiento o ajuste.
- Cabe en cualquier GPU consumer (GTX 1650, RTX 3050, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: PyTorch con transformers, ONNX Runtime (incluida la variante cuantizada, cuatro veces más pequeña), y el paquete email-segmenter del autor que encapsula el preprocesamiento HTML y el token marcador de línea.
- Throughput: no se publican cifras de throughput; el cuello de botella es el preprocesamiento y la clasificación línea a línea, no la GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|---|
| email-segmenter-fr | Encoder ModernBERT afinado | 140 M | 2.048 tokens | Segmentacion de correo frances | MIT |
| jhu-clsp/mmBERT-small | Encoder ModernBERT base | 140 M | No disponible | Representaciones multilingues | MIT |
| email_reply_parser | Herramienta basada en reglas | No aplica | No aplica | Corte de citas en respuestas | No disponible |
| mail-parser-reply | Herramienta basada en reglas | No aplica | No aplica | Corte de citas en respuestas | No disponible |
| quotequail | Herramienta basada en reglas | No aplica | No aplica | Corte de citas | No disponible |

Frente a las herramientas basadas en reglas, email-segmenter es sustancialmente más preciso en la extracción del cuerpo solo (72,9 % frente a 3,7-6,7 %) y en la eliminación de firma (73,3 % frente a 7,6-54,6 %), a costa de mayor latencia. Para la sola eliminación de citas, quotequail y mail-parser-reply son competitivos y mucho más rápidos.

## Limitaciones y advertencias

- Casi todos los errores se concentran en la frontera entre cuerpo y firma, a una o dos líneas de la fórmula de despedida.
- El modelo está pensado para francés y algo de inglés; reconoce cabeceras de cita en otros idiomas europeos, pero no procesa correctamente correos escritos en esos idiomas.
- No gestiona respuestas insertadas entre las líneas de un mensaje citado.
- Es lento frente a herramientas basadas en reglas: cientos de milisegundos por correo en CPU.
- La versión ONNX cuantizada es cuatro veces más pequeña pero pierde aproximadamente 4 puntos de correos completamente correctos sobre correos reales.
- El conjunto de evaluación privado no se publica, por lo que la reproducibilidad de la métrica principal es limitada.
- Los resultados sobre listas de difusión y test sintético son optimistas por solapamiento con el entrenamiento.
- No es compatible con el pipeline estándar de transformers: requiere el paquete email-segmenter y un token marcador al inicio de cada línea.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero el modelo base y los datos sintéticos deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TobFreeman/email-segmenter-fr
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset sintético: https://huggingface.co/datasets/TobFreeman/emails-fr-synthetiques
- Repositorio de código y entrenamiento: https://github.com/TobenFreeman/email-segmenter
