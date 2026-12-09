# palli23/wav2vec2-base-samromur2105-20h

## Resumen

wav2vec2-base-samromur2105-20h es un modelo de reconocimiento automático del habla (ASR) desarrollado por Páll Rúnarsson en el HUMI Laboratory (Language and Voice Laboratory) de la Universidad de Reikiavik. Se trata de un ajuste fino de la arquitectura wav2vec2-base sobre 20 horas del corpus Samrómur 21.05, un conjunto de datos de habla islandesa. El modelo forma parte de un conjunto de checkpoints de escalado ("samromur-21.05 scaling checkpoint set") creado para el artículo "Scaling Smaller ASR Models Against Multilingual ASR Giants", actualmente en revisión para ICASSP 2027.

El problema que aborda es el de ASR para lenguas de bajos recursos, en este caso el islandés, donde los corpus anotados son escasos en comparación con lenguas mayoritarias. La propuesta del trabajo es evaluar hasta qué punto modelos pequeños entrenados específicamente superan a modelos multilingües de gran tamaño en una lengua concreta. Con 94,4 millones de parámetros, el modelo está pensado para despliegue ligero y experimentación académica más que para producción a gran escala.

Es relevante ahora porque ejemplifica una línea de investigación activa: la especialización por idioma con presupuestos de datos reducidos (20 horas) frente a la tendencia de modelos multilingües masivos. La licencia CC BY-SA 4.0 permite uso comercial con atribución y compartir igual, lo que facilita su reutilización en investigación y productos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-base (transformer convolucional + encoder transformer, preentrenamiento auto-supervisado) |
| Parametros totales | 94.403.241 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada típica de wav2vec2 de ~10-30 s según configuración) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | islandés (is) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2-base: un extractor de características convolucional que procesa la forma de onda de audio en bruto, seguido de un encoder transformer con atención. El preentrenamiento original de wav2vec2 es auto-supervisado sobre audio sin transcripción, y en este caso el checkpoint se ha ajustado de forma supervisada para transcripción ASR sobre 20 horas del corpus Samrómur 21.05 en islandés.

No se dispone de información detallada sobre hiperparámetros de entrenamiento, composición exacta del dataset, número de épocas ni técnicas de regularización aplicadas en el ajuste fino. El autor enmarca el modelo en un conjunto de checkpoints de escalado, lo que sugiere que existen variantes con distintos volúmenes de datos (las 20 horas del nombre indican el tamaño del subconjunto empleado), pero los detalles de esas variantes no están disponibles en la información proporcionada. No se menciona uso de RLHF, DPO ni innovaciones de decodificación específicas.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en islandés.
- Procesamiento de forma de onda de audio en bruto, sin necesidad de extractores de características externos.
- Especialización monolingüe en islandés, lo que puede ofrecer ventajas frente a modelos multilingües en esta lengua concreta.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio más allá del ASR.
- No se documentan capacidades multilingües: el modelo está etiquetado únicamente para islandés.
- No se documenta modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Transcripción de reuniones y entrevistas en islandés: el modelo convierte audio en texto con un presupuesto de cómputo bajo, adecuado para procesar grabaciones largas en servidores modestos gracias a sus 94 millones de parámetros.
- Subtitulado automático de contenido audiovisual islandés: puede integrarse en pipelines de generación de subtítulos para vídeo educativo o institucional, donde la especialización monolingüe reduce errores frente a modelos multilingües genéricos.
- Investigación en ASR para lenguas de bajos recursos: sirve como punto de referencia en experimentos de escalado de datos, permitiendo comparar el rendimiento con 20 horas de entrenamiento frente a otros volúmenes del conjunto samromur-21.05.
- Prototipado de asistentes de voz en islandés: al ser un modelo pequeño, puede desplegarse en entornos de desarrollo con GPU de gama media para validar flujos de voz a texto antes de invertir en modelos mayores.
- Accesibilidad y dictado: aplicaciones de dictado por voz para usuarios islandeses, ejecutables en hardware de consumo si se confirma una ruta de despliegue eficiente.
- Archivística y preservación digital: transcripción de archivos sonoros en islandés (entrevistas, registros históricos) para hacerlos buscables, con la ventaja de una licencia que permite compartir derivados bajo la misma licencia.
- Evaluación comparativa académica: uso como baseline pequeño y especializado en estudios que comparan modelos monolingües pequeños con gigantes multilingües, tal como propone el artículo asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de WER, CER ni comparaciones numéricas con otros modelos; únicamente referencia el artículo en revisión para ICASSP 2027, cuyos resultados no están accesibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 94,4 millones de parámetros en precisión completa (fp32) el modelo ocupa aproximadamente 0,38 GB; en fp16 alrededor de 0,19 GB. La VRAM real dependerá del tamaño del lote y de la longitud del audio de entrada, pero debería mantenerse por debajo de 1-2 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque para este tamaño las GPU de gama media son más que suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en CPU para inferencia de audio corto.
- Opciones de despliegue: el formato safetensors es compatible con la librería transformers de Hugging Face; también puede exportarse a ONNX o ejecutarse con frameworks de inferencia como PyTorch nativo. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje y no a ASR.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-base-samromur2105-20h | 94,4 M | no disponible | no disponible | CC BY-SA 4.0 | Hugging Face |
| wav2vec2-base (original, Facebook/Meta) | ~95 M | no disponible | no disponible | MIT (según checkpoint original) | Hugging Face |
| Modelos multilingües tipo Whisper large | cientos de millones a >1.500 M | ventana de audio de 30 s | no disponible para islandés en esta ficha | MIT (Whisper) | Hugging Face / OpenAI |

La comparación numérica de rendimiento no está disponible en la información proporcionada. La diferencia principal frente a alternativas es la especialización monolingüe en islandés con un presupuesto de datos muy reducido (20 horas) y un tamaño que permite despliegue en hardware modesto; frente a Whisper, la ventaja potencial es la especialización, y la desventaja, la falta de capacidades multilingües y de datos públicos de evaluación comparativa.

## Limitaciones y advertencias

- Entrenado únicamente con 20 horas de audio islandés: la cobertura de acentos, dominios y condiciones acústicas es limitada, lo que puede degradar el rendimiento fuera del dominio de Samrómur.
- Modelo monolingüe: no transcribe otras lenguas y puede producir salidas incorrectas si se le alimenta audio en otro idioma.
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede generar texto plausible pero incorrecto en segmentos con ruido, solapamiento de hablantes o audio de baja calidad.
- Sesgos potenciales derivados de la composición demográfica del corpus Samrómur, no documentados en la información disponible.
- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribución y que las obras derivadas se compartan bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- Sin datos publicados de benchmarks ni de evaluación independiente: no se puede verificar su rendimiento frente a alternativas sin consultar el artículo en revisión.
- No se documentan limitaciones de longitud de audio ni de contexto; conviene validar el comportamiento con grabaciones largas antes de usarlo en producción.
- El modelo está vinculado a un artículo en revisión, por lo que su estado y posibles actualizaciones dependen del proceso de publicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palli23/wav2vec2-base-samromur2105-20h
- Glóð (financiador): https://glod.ai
- Repositorio del corpus Samrómur: no disponible en la información proporcionada
- Artículo asociado (ICASSP 2027, en revisión): no disponible en la información proporcionada
- Paper original de wav2vec2: no disponible en la información proporcionada
