# unilux/whisper-base-v2-luxembourgish

## Resumen

unilux/whisper-base-v2-luxembourgish es un modelo de reconocimiento automatico del habla (ASR) obtenido por ajuste fino de openai/whisper-base sobre el corpus LuxASR, desarrollado por el equipo LuxASR de la Universidad de Luxemburgo. Con 72,6 millones de parametros, es la segunda version de la familia unilux para luxemburgues, sucesora de unilux/whisper-base-v1-luxembourgish, y esta especializada en un unico idioma de bajos recursos: el luxemburgues (codigo ISO `lb`).

El modelo resuelve el problema de la transcripcion automatica de audio en luxemburgues, un idioma germano occidental con escasa representacion en los corpus de entrenamiento de los modelos multilingues generalistas. Al partir de la arquitectura Whisper base de OpenAI (transformer encoder-decoder con 74 M de parametros y ventana de audio de 30 segundos) y reentrenarla sobre datos limpios y verificados del proyecto LuxASR, se obtiene una mejora sustancial del WER respecto al modelo base.

Su relevancia actual radica en que cubre un hueco practico: la mayoria de los sistemas ASR comerciales no ofrecen luxemburgues o lo hacen con calidad deficiente. Este modelo, con licencia openmdw-1.1 y pesos en safetensors, permite desplegar transcripcion en ese idioma en entornos de investigacion, administracion publica o medios de comunicacion luxemburgueses sin depender de servicios propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base) |
| Parametros totales | 72.593.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos (estandar Whisper); contexto de texto de 448 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser Whisper base es compatible con cuantizacion a 8 y 4 bits via herramientas estandar (GGUF, int8) |
| Idiomas soportados | luxemburgues (`lb`) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper base: un transformer encoder-decoder con 6 capas en cada bloque, atencion multi-cabeza y procesamiento de espectrogramas Mel de 80 canales sobre ventanas de 30 segundos. El modelo parte de los pesos de openai/whisper-base y se ajusta de forma supervisada sobre el dataset LuxASR en su version limpia clean_v2.

El entrenamiento consistio en 10 epocas con batch efectivo de 640, sin SpecAugment y sin context prompts, seleccionando el mejor checkpoint segun el WER de validacion. No se menciona en la model card el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion principal respecto a la version v1 es el uso del dataset depurado y una convencion de salida concreta: el apostrofo se separa de la palabra siguiente (`d' Leit`, `D' Kanner`), por lo que tras la decodificacion conviene unir el apostrofo a la palabra contigua para obtener la ortografia habitual (`d'Leit`). El autor proporciona una funcion `glue_dprime` basada en expresion regular para ese postprocesado.

## Capacidades

- Transcripcion de audio a texto en luxemburgues, tarea principal del modelo.
- Traduccion de audio a texto (task `translate` de Whisper) hacia ingles, heredada del modelo base, aunque no se documenta su calidad en la model card.
- Deteccion implicita del idioma mediante el token de idioma de Whisper; se recomienda forzar `language="luxembourgish"` en la llamada.
- Procesamiento de clips de hasta 30 segundos por inferencia; para audio mas largo es necesario segmentar o usar pipelines con chunking.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de capacidades de vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de archivos de audio de hasta 30 segundos en luxemburgues: el modelo se invoca mediante el pipeline `automatic-speech-recognition` de transformers y devuelve texto listo para publicar tras aplicar el postprocesado del apostrofo.
- Subtitulado de contenido audiovisual luxemburgues: segmentando el audio en ventanas de 30 segundos y aplicando el modelo por tramos, se pueden generar subtitulos para television, radio o videos institucionales en un idioma sin buena cobertura en ASR comerciales.
- Digitalizacion de archivos orales de la administracion publica luxemburguesa: entrevistas, sesiones parlamentarias o registros historicos pueden transcribirse localmente sin enviar audio a servicios en la nube, lo que facilita el cumplimiento del RGPD.
- Investigacion linguistica y corpus: el modelo sirve para generar transcripciones iniciales de grabaciones dialectales o de habla espontanea que luego se corrigen manualmente, acelerando la creacion de corpus anotados en luxemburgues.
- Accesibilidad en entornos educativos: transcripcion en tiempo casi real de clases o seminarios impartidos en luxemburgues, integrada en herramientas de subtitulado para estudiantes con discapacidad auditiva.
- Prototipado y evaluacion comparativa: por su tamano reducido (0,3 GB de repositorio) y su licencia abierta, es adecuado como linea base en experimentos de ajuste fino adicional o en comparativas de WER entre modelos ASR para idiomas de bajos recursos.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|
| LuxASR validation set (1.865 clips, 9,1 h) | WER normalizado, decodificacion greedy | 27,33 % |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, comparativas con whisper-base original ni con otros modelos ASR para luxemburgues). No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,3 GB de pesos mas activaciones y buffers de audio; en la practica cabe en cualquier GPU con 2 GB o mas.
- En cuantizacion int8 o 4 bits la huella se reduce por debajo de 200 MB, por lo que puede ejecutarse en CPU con latencia aceptable para audio corto.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; A100 o H100 solo tienen sentido para servir en lote a gran escala.
- Cabe en GPU consumer y en placas integradas con suficiente RAM; tambien en entornos edge.
- Opciones de despliegue: transformers con pipeline `automatic-speech-recognition`, vLLM no aplica de forma nativa a ASR, llama.cpp/Ollama solo si se convierte a GGUF con soporte Whisper, y servidores tipo faster-whisper o WhisperX para mayor throughput.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en decenas de milisegundos por clip de 30 segundos en GPU y de orden de segundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unilux/whisper-base-v2-luxembourgish | 72,6 M | 30 s | luxemburgues | openmdw-1.1 | Hugging Face |
| openai/whisper-base | 74 M | 30 s | multilingue (99 idiomas) | MIT | Hugging Face, OpenAI |
| unilux/whisper-base-v1-luxembourgish | ~74 M | 30 s | luxemburgues | no disponible en la informacion | Hugging Face |

El modelo base de OpenAI ofrece cobertura multilingue pero un WER en luxemburgues notablemente peor, ya que el idioma apenas aparece en sus datos de entrenamiento; la version v2 de unilux corrige parte de ese sesgo con datos especificos. Frente a v1, la mejora declarada por el autor es el uso del dataset clean_v2 y la convencion de salida del apostrofo. No se dispone de datos publicados de WER para whisper-base original ni para v1 en la informacion proporcionada, por lo que no se puede cuantificar la diferencia exacta.

## Limitaciones y advertencias

- El WER del 27,33 % en el conjunto de validacion es alto en terminos absolutos; en audio con ruido, acentos marcados o solapamiento de hablantes el error puede crecer considerablemente.
- Entrenado exclusivamente en luxemburgues: su uso con otros idiomas producira transcripciones incorrectas o traducciones de baja calidad.
- La convencion de salida separa el apostrofo de la palabra siguiente; sin aplicar el postprocesado `glue_dprime` el texto resultante no sigue la ortografia estandar.
- Ventana de audio limitada a 30 segundos por inferencia; requiere segmentacion para audios largos, con riesgo de cortes en palabras si la segmentacion no respeta limites.
- Riesgo de alucinacion tipico de Whisper en segmentos silenciosos o con musica, donde puede generar texto inventado.
- Sesgos derivados del corpus LuxASR: la representatividad de acentos, edades y registros depende de la composicion del dataset, no detallada en la model card.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; no se documentan en la informacion disponible las condiciones exactas de atribucion y redistribucion.
- No se documentan limitaciones especificas de genero, dialecto ni dominio; se recomienda evaluar con un conjunto propio antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unilux/whisper-base-v2-luxembourgish
- Modelo predecesor v1: https://huggingface.co/unilux/whisper-base-v1-luxembourgish
- Modelo base: https://huggingface.co/openai/whisper-base
- Proyecto LuxASR, Universidad de Luxemburgo: https://luxasr.uni.lu/
