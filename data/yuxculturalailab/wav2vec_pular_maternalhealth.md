# YUXCulturalAILab/wav2vec_pular_maternalhealth

## Resumen

El modelo `wav2vec_pular_maternalhealth` es un sistema de reconocimiento automático del habla (ASR) especializado en pulaar (fula), concretamente en el dialecto fouta toro, y orientado a dominios de salud materna. Lo desarrolla YUX Cultural AI Lab junto con KitalaAI, con el apoyo de GRAIN Network, IPAR, Sunbird AI y el IDRC. El problema que aborda es la ausencia casi total de tecnologías de voz funcionales para lenguas africanas de bajos recursos: el pulaar cuenta con millones de hablantes pero con corpus transcritos muy limitados.

Técnicamente se trata de un ajuste fino mediante LoRA sobre `Leonel-Maia/Wav2Vec2-Fula`, un modelo base wav2vec2 de aproximadamente 315 millones de parámetros. El ajuste se realizó con 607 ejemplos de entrenamiento, 76 de validación y 71 de test, extraídos de un total de 754 grabaciones validadas, con 23 épocas y parada temprana a una tasa de aprendizaje de 1e-5. La relevancia actual reside en que demuestra que el ajuste eficiente con LoRA sobre un corpus muy pequeño puede reducir el WER a casi la mitad en un dominio sanitario concreto.

El resultado principal es una mejora del WER de 0,5249 a 0,2881 y del CER de 0,1351 a 0,079 respecto a la línea base, lo que lo convierte en un recurso útil para investigación en ASR de bajos recursos y para aplicaciones de transcripción en salud materna, siempre con las cautelas propias de un modelo entrenado con datos tan escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder de atención, preentrenado auto-supervisado) |
| Parametros totales | 315.496.120 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de entrada no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | pulaar (fula), código `ff`; dialecto fouta toro |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,3 GB |
| Pipeline | automatic-speech-recognition |
| Modelo base | Leonel-Maia/Wav2Vec2-Fula |
| Metodo de ajuste | LoRA |

## Arquitectura y entrenamiento

El modelo parte de wav2vec2, una arquitectura que combina un extractor de características convolucional sobre la forma de onda cruda con un encoder transformer que procesa las representaciones latentes. El preentrenamiento del modelo base es auto-supervisado, de modo que el ajuste posterior solo necesita pares audio-transcripción. Sobre esa base se aplicó un ajuste fino con LoRA, lo que permite adaptar el modelo con un coste computacional y de memoria reducido y mantener intactos los pesos originales del backbone.

El corpus de ajuste consta de 754 grabaciones validadas de habla pulaar con contenido de salud materna, divididas en 607 ejemplos de entrenamiento, 76 de validación y 71 de test. El entrenamiento se prolongó durante 23 épocas con parada temprana y una tasa de aprendizaje de 1e-5. La model card no detalla el número de tokens de audio, la composición exacta de hablantes, el proceso de recolección ni la licencia del dataset, que el propio autor indica que debería documentarse. Tampoco se especifica si hubo aumentación de datos o técnicas de decodificación particulares en la evaluación.

## Capacidades

- Transcripción automática de voz a texto en pulaar, con especialización en el dialecto fouta toro.
- Reconocimiento de habla en el dominio de salud materna, con vocabulario y expresiones propias de ese contexto.
- Salida a nivel de carácter y de palabra, evaluable mediante CER y WER.
- Uso como base para investigación en ASR de bajos recursos y para experimentos de ajuste con LoRA.
- Evaluación y benchmarking de sistemas ASR en lenguas africanas de bajos recursos.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al pulaar; no hay evidencia de transferencia a otras lenguas en la información disponible.

## Casos de uso

- Transcripción de consultas de salud materna: el modelo convierte grabaciones de conversaciones entre personal sanitario y pacientes en texto, aprovechando su especialización en vocabulario del dominio para reducir errores en términos clínicos frecuentes.
- Digitalización de material formativo en pulaar: permite generar transcripciones de sesiones de formación para matronas y agentes comunitarios de salud, que después pueden revisarse y publicarse como material escrito.
- Triaje asistido por voz en zonas rurales: integrado en una aplicación móvil, transcribe la descripción oral de síntomas en pulaar para que un sistema posterior los clasifique y derive al paciente, con revisión humana obligatoria.
- Investigación lingüística y sociolingüística: sirve para construir corpus anotados de fouta toro y estudiar variación dialectal, dado que el modelo está entrenado específicamente en esa variedad.
- Evaluación comparativa de ASR para lenguas africanas: actúa como referencia en pruebas de WER y CER frente a otros sistemas, con métricas reproducibles sobre el conjunto de test de 71 ejemplos.
- Prototipado de asistentes de voz comunitarios: permite construir demos de respuesta a preguntas frecuentes sobre embarazo y posparto en pulaar, con el modelo ASR como primera etapa del pipeline.
- Análisis de llamadas a líneas de atención: transcripción por lotes de grabaciones para detectar temas recurrentes y mejorar la cobertura de los servicios, siempre con anonimización previa.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las métricas de error sobre el conjunto de evaluación del propio autor:

| Modelo | WER | CER |
|---|---:|---:|
| Línea base (Leonel-Maia/Wav2Vec2-Fula) | 0,5249 | 0,1351 |
| Modelo ajustado (LoRA) | 0,2881 | 0,079 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con sistemas ASR comerciales o con otros modelos de pulaar.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,3 GB solo para pesos, más el estado de activaciones; con 315 millones de parámetros, un presupuesto de 2 a 3 GB es razonable en fp32.
- En fp16 o bf16 los pesos ocupan aproximadamente 0,65 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (RTX 3050, RTX 4060, RTX 4090); para procesamiento por lotes de alto rendimiento, A100 o H100 con vLLM no aplica (vLLM no soporta wav2vec2 de forma nativa) y se recomienda usar frameworks de ASR.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 e incluso en GPUs integradas con suficiente memoria compartida para audio corto.
- Opciones de despliegue: `transformers` con la clase `Wav2Vec2ForCTC`, pipeline `automatic-speech-recognition`, servidores de inferencia basados en TorchServe o FastAPI, y exportación a ONNX para entornos sin GPU. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán de la duración del audio y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YUXCulturalAILab/wav2vec_pular_maternalhealth | 315,5 M | no disponible | Pulaar (fouta toro) | Apache 2.0 | Hugging Face, 53 descargas |
| Leonel-Maia/Wav2Vec2-Fula (modelo base) | ~315 M (wav2vec2 base) | no disponible | Fula | no disponible en la información | Hugging Face |
| Whisper (variantes small/medium) | 244 M / 769 M | 30 s de audio | Multilingüe, pulaar no soportado oficialmente | MIT | Hugging Face, ampliamente desplegado |

La comparación con Whisper es relevante porque, aunque es multilingüe y muy extendido, no incluye pulaar entre sus lenguas soportadas de forma oficial, lo que justifica el desarrollo de modelos específicos como este. No se dispone de métricas comparables de otros modelos ASR de pulaar en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento puede degradarse en otros dialectos del pulaar y con acentos distintos al fouta toro, la única variedad representada en el corpus.
- El modelo está especializado en salud materna; fuera de ese dominio su precisión puede caer de forma notable.
- El corpus de ajuste es muy pequeño (607 ejemplos de entrenamiento), lo que aumenta el riesgo de sobreajuste y de baja generalización a nuevos hablantes.
- Riesgo de alucinación y de transcripciones incorrectas, especialmente en términos médicos, cifras y nombres propios; el WER de 0,2881 implica que aproximadamente una de cada tres palabras puede ser errónea.
- No debe usarse como sustituto del consejo médico profesional; cualquier uso clínico requiere revisión humana.
- La model card no documenta la licencia del dataset, la composición de hablantes ni el proceso de recolección, lo que limita la evaluación de sesgos.
- Posibles sesgos derivados de la sobrerrepresentación de ciertos hablantes, géneros o edades en el corpus, no cuantificados.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y recomienda cautela en despliegues sanitarios por privacidad y errores de transcripción.
- No se documentan mecanismos de puntuación, diarización de hablantes ni marcas de tiempo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YUXCulturalAILab/wav2vec_pular_maternalhealth
- Modelo base: https://huggingface.co/Leonel-Maia/Wav2Vec2-Fula
- Documentación de wav2vec2 en transformers: https://huggingface.co/docs/transformers/model_doc/wav2vec2
- Organización YUX Cultural AI Lab: https://huggingface.co/YUXCulturalAILab
- Sunbird AI: https://sunbird.ai
- GRAIN Network: https://grain.org
- IPAR (Innovation, Policy and Action Research): https://ipar.org
- IDRC: https://idrc-crdi.ca
