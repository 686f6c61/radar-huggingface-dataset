# Saystroke/whisper-medium.en-gguf

## Resumen

Whisper Medium English en formato GGUF es una cuantización del modelo de reconocimiento automático de voz `openai/whisper-medium.en`, redistribuida por Saystroke para su uso en la aplicación de transcripción local del mismo nombre a través del motor `transcribe.cpp`. El modelo original lo desarrolla OpenAI y está especializado exclusivamente en inglés: transcribe audio a texto con marcas de tiempo, sin soporte multilingüe.

La versión publicada pesa 831,5 MB en disco (cuantización Q8_0) y contiene 764 millones de parámetros. Al estar en GGUF, puede ejecutarse en CPU y GPU sin dependencias de Python ni de infraestructura en la nube, lo que lo hace adecuado para transcripción local de audio grabado. La redistribución se hace sin cambios respecto a la conversión de Handy, bajo licencia Apache 2.0 heredada del modelo base.

Su relevancia radica en que ofrece una alternativa de transcripción offline en inglés con un WER del 2,72% en LibriSpeech test-clean según las mediciones upstream citadas por el autor, sin necesidad de servicios externos. No incluye innovaciones propias: es una cuantización de un modelo ya existente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper de OpenAI) |
| Parametros totales | 763.873.376 (764M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 segundos por segmento en Whisper) |
| Tipos de cuantizacion | Q8_0 (única publicada en este repo) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`whisper-medium.en-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo subyacente es `openai/whisper-medium.en`, un transformer encoder-decoder de 764 millones de parámetros diseñado para reconocimiento automático de voz. La variante `.en` está entrenada y ajustada solo para inglés, lo que elimina el soporte multilingüe pero concentra la capacidad en un único idioma. Esta publicación no aporta entrenamiento adicional: es una conversión a GGUF Q8_0 redistribuida sin modificar respecto a la conversión original de Handy.

No se dispone en la información proporcionada de detalles sobre el corpus de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO del modelo original. Tampoco se documentan innovaciones técnicas específicas en esta cuantización más allá del propio formato GGUF para inferencia local con `transcribe.cpp`. El autor indica que la cuantización conserva la funcionalidad de marcas de tiempo (timestamps).

## Capacidades

- Transcripción de voz a texto en inglés (automatic-speech-recognition).
- Generación de marcas de tiempo (timestamps) asociadas al texto transcrito.
- Inferencia local en el ordenador del usuario mediante `transcribe.cpp`, sin conexión a servicios en la nube.
- Integración directa en la aplicación Saystroke: descarga del modelo desde la sección Models y uso tras detener la grabación.
- Ejecución en formato GGUF Q8_0, portable entre CPU y GPU según el runtime.
- No soporta otros idiomas distintos del inglés.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y notas de voz en inglés: el modelo convierte grabaciones locales en texto con marcas de tiempo, sin enviar audio a servidores externos, lo que reduce riesgos de privacidad.
- Subtitulado de vídeos en inglés: los timestamps permiten generar ficheros de subtítulos alineados temporalmente con el audio.
- Actas y documentación de entrevistas: transcripción offline de entrevistas o sesiones de investigación para su posterior análisis textual.
- Accesibilidad en aplicaciones de escritorio: conversión de audio a texto para usuarios con dificultades auditivas dentro de herramientas locales.
- Dictado en entornos sin conectividad: uso en equipos aislados o con requisitos de confidencialidad donde no se permite acceso a la nube.
- Procesamiento por lotes de archivos de audio en inglés: automatización de transcripciones de carpetas completas mediante el runtime `transcribe.cpp`.
- Archivado y búsqueda de contenido hablado: transcripción previa para indexar y buscar por texto en grabaciones antiguas.

## Benchmarks y rendimiento

El autor cita mediciones upstream para esta cuantización, indicando que no las ha reproducido de forma independiente.

| Evaluación | Word error rate |
|---|---:|
| LibriSpeech test-clean | 2,72% |

No se han publicado en la información disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa 831,5 MB; hay que añadir memoria para el motor `transcribe.cpp` y los buffers de audio, por lo que se recomienda al menos 1,5-2 GB de memoria disponible.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, dado el tamaño inferior a 1 GB del fichero de pesos.
- Opciones de despliegue: `transcribe.cpp` a través de la aplicación Saystroke (runtime documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/whisper-medium.en-gguf (Q8_0) | 764M | No disponible (segmentos de 30 s en Whisper) | WER 2,72% en LibriSpeech test-clean (upstream) | Apache 2.0 | GGUF, vía Saystroke / transcribe.cpp |
| openai/whisper-medium.en | 764M | No disponible (segmentos de 30 s en Whisper) | No disponible en la información aportada | Apache 2.0 | Pesos originales en Hugging Face |
| handy-computer/whisper-medium.en-gguf | 764M | No disponible | WER 2,72% en LibriSpeech test-clean (fuente upstream) | Apache 2.0 | GGUF, conversión original |
| openai/whisper-medium (multilingüe) | 764M | No disponible | No disponible en la información aportada | Apache 2.0 | Soporte multilingüe, no solo inglés |

Los tres primeros son esencialmente el mismo modelo base en distintos formatos o distribuciones; las diferencias se limitan al empaquetado y al runtime.

## Limitaciones y advertencias

- Solo admite inglés: no transcribe otros idiomas, por lo que no es adecuado para audio multilingüe.
- Riesgo de errores de transcripción en audio con ruido, acentos marcados, jerga o nombres propios; el WER de 2,72% corresponde a LibriSpeech test-clean, un conjunto limpio y controlado.
- Los resultados de evaluación citados son mediciones upstream no reproducidas de forma independiente por Saystroke.
- La cuantización Q8_0 puede introducir pequeñas diferencias frente a los pesos originales, aunque el autor no documenta una comparación cuantitativa.
- Licencia Apache 2.0 en el modelo; la aplicación Saystroke tiene su propia licencia MIT, separada de la del modelo.
- No se documentan sesgos conocidos en la información proporcionada, aunque al ser un modelo entrenado solo en inglés puede presentar sesgos propios del corpus de entrenamiento original de Whisper.
- Para producción conviene validar el modelo con audio del dominio concreto (canal, micrófono, ruido) antes de desplegarlo, dado que no hay datos de latencia ni throughput publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Saystroke/whisper-medium.en-gguf
- Descarga directa GGUF: https://huggingface.co/Saystroke/whisper-medium.en-gguf/resolve/main/whisper-medium.en-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/whisper-medium.en-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/whisper-medium.en-gguf/blob/main/NOTICE
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Perfil del autor: https://huggingface.co/Saystroke
- Modelo base original: https://huggingface.co/openai/whisper-medium.en
- Conversión GGUF de Handy: https://huggingface.co/handy-computer/whisper-medium.en-gguf/blob/f25c70d9095dcfdad187ebb3b113d157b414aee8/README.md
