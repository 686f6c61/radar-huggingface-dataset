# travis-moore/sema-pulse-v2

## Resumen

Sema Pulse v2 es un modelo de clasificacion de emociones en voz (speech emotion recognition) desarrollado por Angelo Asante bajo el paraguas de Sema (semaink.com). Se trata de un modelo basado en la arquitectura wav2vec2, con 315.702.662 parametros, disenado para escuchar unos segundos de habla y predecir una de seis emociones: happy, sad, neutral, angry, surprised y fearful.

El modelo esta etiquetado como multilingue (12 idiomas, incluyendo varios de bajos recursos como swahili, yoruba, hausa, amharico, zulu y akan) y se distribuye en formato safetensors bajo una licencia propietaria denominada "sema-internal". Su relevancia radica en que aborda la deteccion de emociones en voz para aplicaciones de agentes conversacionales y atencion al cliente, aunque la propia model card documenta limitaciones significativas en condiciones acusticas adversas.

Es importante senalar que el repositorio tiene muy poca traccion en el Hub (6 descargas, 0 likes) y que la model card incluye advertencias explicitas del autor sobre sesgos del modelo, lo que debe considerarse antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformers, audio-classification) |
| Parametros totales | 315.702.662 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, fr, es, pt, de, it, sw, yo, ha, am, zu, ak |
| Licencia | other (sema-internal) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1.3 GB |
| Pipeline | audio-classification |
| Clases de salida | 6 emociones (happy, sad, neutral, angry, surprised, fearful) |

## Arquitectura y entrenamiento

El modelo se basa en wav2vec2, una arquitectura de representacion auto-supervisada de audio que procesa la forma de onda directamente mediante una red convolucional seguida de un transformer. Sobre esta base se anade una cabeza de clasificacion para las seis emociones objetivo. El modelo cuenta con 315,7 millones de parametros y se distribuye en el Hub como un unico checkpoint en safetensors.

Segun la model card, el modelo fue destilado o entrenado tomando como referencia (label teacher) a emotion2vec+ large, un modelo de reconocimiento de emociones en voz publicado en Hugging Face. No se especifican en la informacion disponible el numero de tokens o horas de audio de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. Tampoco se detalla si hubo data augmentation o estrategias de entrenamiento multilingue especificas.

## Capacidades

- Clasificacion de emociones en voz en seis clases: happy, sad, neutral, angry, surprised y fearful.
- Procesamiento de audio de habla directamente (pipeline audio-classification con wav2vec2).
- Soporte multilingue declarado para 12 idiomas: ingles, frances, espanol, portugues, aleman, italiano, swahili, yoruba, hausa, amharico, zulu y akan.
- Capacidad de clasificacion con puntuaciones de confianza por clase.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No se documenta soporte de vision, audio generativo ni modo de razonamiento (thinking).
- Capacidad cross-lingual declarada en los tags (multilingual-speech, cross-lingual, low-resource-languages).

## Casos de uso

- Analisis de satisfaccion en llamadas de atencion al cliente: el modelo puede clasificar la emocion del cliente en segmentos de audio de pocos segundos, permitiendo enrutar llamadas o priorizar casos con alta carga emocional (angry, fearful). Adecuado por su clasificacion en seis clases y su soporte para espanol e ingles.
- Agentes de voz con conciencia emocional: integrado en un pipeline de voice-agent, el modelo puede adaptar la respuesta del asistente segun la emocion detectada en el usuario (por ejemplo, modular el tono si se detecta frustracion). Su tamano de 315M parametros permite inferencia en tiempo real en GPU consumer.
- Moderacion de contenido en audio: deteccion de emociones de alta activacion (angry, fearful) en grabaciones de usuario para sistemas de moderacion o alerta temprana en plataformas de audio.
- Investigacion en computacion afectiva y paralinguistica: el modelo puede usarse como extractor de caracteristicas emocionales en estudios sobre prosodia y habla multilingue, especialmente en idiomas de bajos recursos africanos donde hay pocos modelos disponibles.
- Analisis de contenido audiovisual: clasificacion de la emocion del hablante en clips de video o podcast para indexacion, busqueda semantica o generacion de subtitulos emocionales. Requiere precaucion con musica de fondo segun las advertencias del autor.
- Evaluacion de calidad en centros de contacto: analisis agregado de la emocion en conversaciones grabadas para identificar patrones de insatisfaccion o escalado, siempre que el audio sea limpio y sin ruido de fondo.
- Sistemas de salud mental o bienestar: deteccion de indicadores emocionales en sesiones de voz, como herramienta de apoyo (no diagnostica) para profesionales, con las debidas cautelas eticas y de sesgo.

## Benchmarks y rendimiento

La model card reporta resultados cross-corpus (evaluacion sobre audio de distinta naturaleza al de entrenamiento):

| Benchmark | Idioma | Tipo de audio | Accuracy | Macro-F1 |
|---|---|---|---|---|
| RAVDESS | Ingles | estudio limpio (actuado) | 57% | 0.53 |
| ASED | Amharico | no disponible en la informacion | no disponible | no disponible |

Ademas, el autor reporta una prueba controlada con seis clips sinteticos TTS (uno por emocion) donde el modelo acierta 6/6 con alta confianza (entre 0.71 y 0.96). Esta prueba no constituye un benchmark de habla humana real.

El autor documenta dos confounds importantes:
- Musica de fondo fuerte: la precision cae a 3/6 cuando se anade musica alta, y las emociones sutiles (happy, neutral) se degradan primero.
- Gritos o voz proyectada: el modelo confunde arousal vocal (volumen) con enfado, clasificando como angry lineas neutras o felices gritadas (0.96 y 0.82 de confianza).

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 315,7M parametros en fp32 se requieren aproximadamente 1,3 GB de pesos, mas overhead de activaciones; en fp16 alrededor de 0,7 GB; en int8 aproximadamente 0,35 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en fp16. GPU de datacenter como A100 o H100 no son necesarias para este tamano, pero pueden usarse para procesamiento por lotes de alto throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers (libreria nativa), potencialmente ONNX Runtime para optimizacion; no se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLMs, no a clasificacion de audio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sema Pulse v2 | 315,7M | No disponible | Clasificacion de emociones en voz (6 clases) | sema-internal (other) | Hugging Face |
| emotion2vec+ large | No disponible en la informacion | No disponible | Clasificacion de emociones en voz | No disponible | Hugging Face (emotion2vec/emotion2vec_plus_large) |
| wav2vec2 base | ~95M | No disponible | Representacion de audio (fine-tuning) | MIT/Apache (segun variante) | Hugging Face |

Sema Pulse v2 se posiciona como un modelo especializado en clasificacion emocional multilingue con enfasis en idiomas africanos de bajos recursos, un nicho poco cubierto. Frente a emotion2vec+ large, del que segun la model card actua como teacher, no se dispone de comparativa numerica directa en la informacion proporcionada. Los modelos wav2vec2 base son genericos y requieren fine-tuning para esta tarea.

## Limitaciones y advertencias

- Sesgo hacia el enfado: el modelo confunde arousal vocal (gritos, volumen alto) con enfado, clasificando como angry lineas neutras o felices gritadas. Es el principal confound documentado por el autor.
- Sensibilidad a musica de fondo: la presencia de musica fuerte degrada la precision hasta 3/6 y puede imponer la emocion de la musica sobre la del hablante.
- Rendimiento limitado en benchmarks reales: 57% de accuracy y 0.53 de macro-F1 en RAVDESS (audio limpio actuado), lo que sugiere un rendimiento modesto en condiciones reales.
- Idiomas de bajos recursos: el autor reconoce explicitamente que los resultados en idiomas africanos (como el amharico en ASED) son bajos y que la causa no es la musica de fondo sino la voz gritada.
- Licencia propietaria: la licencia "sema-internal" (other) no permite asumir uso comercial libre; es necesario contactar con el autor para conocer los terminos exactos.
- Riesgo de alucinacion: en clasificacion, el riesgo se traduce en falsos positivos/negativos con alta confianza (por ejemplo, 0.96 de confianza en una clasificacion erronea de angry).
- Traccion muy baja: 6 descargas y 0 likes en el Hub, lo que limita la validacion comunitaria y el soporte.
- Contexto y datos de entrenamiento no documentados: no se especifican horas de audio, composicion del dataset ni metodologia de entrenamiento, lo que dificulta evaluar su generalizacion.
- No apto para diagnostico clinico ni decisiones de alto riesgo sin validacion externa y supervision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/travis-moore/sema-pulse-v2
- Sema (empresa): https://semaink.com
- Angelo Asante (autor): https://angeloasante.com
- emotion2vec+ large (label teacher): https://huggingface.co/emotion2vec/emotion2vec_plus_large
