# niksedk/Haas-ja-v1.0-dialogue-GGUF

## Resumen

Haas-ja v1.0 Dialogue es un modelo de reconocimiento automático del habla (ASR) especializado en japones, desarrollado originalmente por DeNA a partir de un fine-tune del modelo Haas-ja v1.0 de Third Intelligence. Este repositorio concreto, publicado por el usuario niksedk, contiene conversiones a formato GGUF del checkpoint original en formato NeMo, pensadas para su uso con el runtime CrispASR y el backend Parakeet. El objetivo del fine-tune de DeNA fue mejorar la deteccion de respuestas breves y cifras, y reducir las transcripciones falsas generadas por ruido de fondo en conversaciones reales.

El modelo cuenta con aproximadamente 616 millones de parametros (615.896.096 segun los pesos en safetensors del modelo base) y esta disenado exclusivamente para japones. Su publicacion como GGUF facilita el despliegue local en herramientas de subtitulado como Subtitle Edit, sin necesidad de infraestructura GPU dedicada. La licencia Apache 2.0 se preserva en la conversion.

Es relevante ahora porque cubre un nicho practico: la transcripcion y el subtitulado de dialogos japoneses en entornos de escritorio y flujos de postproduccion, donde los modelos ASR genericos tienden a producir falsos positivos con ruido ambiental. No se trata de un modelo de lenguaje generativo, sino de un sistema ASR puro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR derivado de NeMo, backend Parakeet en CrispASR) |
| Parametros totales | 615.896.096 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (referencia), Q8_0, Q4_K |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversion desde `.nemo`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original. Se sabe que el checkpoint fuente es `Haas-ja-v1.0-dialogue.nemo`, un formato asociado a NVIDIA NeMo, y que el modelo base es un fine-tune de Third Intelligence's Haas-ja v1.0 realizado por DeNA. El fine-tune se oriento especificamente a reconocer respuestas breves y numeros, y a reducir transcripciones erroneas de ruido de fondo. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La conversion a GGUF la realizo el publicador mediante el conversor CrispASR Haas, adaptado para cargar unicamente los pesos e identificar el checkpoint de dialogo en los metadatos. Posteriormente, los archivos F16 se cuantizaron a Q8_0 y Q4_K con `crispasr-quantize` v0.8.59. No se realizo entrenamiento adicional durante la conversion.

## Capacidades

- Reconocimiento automatico del habla en japones sobre audio de entrada.
- Deteccion mejorada de respuestas breves y cifras en dialogos.
- Reduccion de transcripciones falsas provocadas por ruido de fondo.
- Generacion de subtitulos con marcas de tiempo (salida SRT) a traves del runtime CrispASR.
- Integracion con la herramienta Subtitle Edit mediante el backend Crisp ASR / Parakeet.
- Ejecucion local en escritorio, incluidos sistemas macOS arm64.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling, al ser un modelo ASR puro.

## Casos de uso

- Subtitulado de dialogos japoneses en Subtitle Edit: seleccionando Crisp ASR con backend Parakeet y el archivo `haas-ja-v1.0-dialogue-q8_0.gguf`, el modelo transcribe audio japones y genera subtitulos SRT con marcas de tiempo.
- Postproduccion de video y series: la mejora en la deteccion de respuestas breves y cifras reduce las correcciones manuales en escenas de conversacion con intervenciones cortas.
- Transcripcion de entrevistas y podcasts: el modelo mitiga falsos positivos por ruido ambiental, lo que resulta util en grabaciones de campo o con musica de fondo.
- Generacion automatizada de subtitulos desde linea de comandos: mediante `crispasr --backend parakeet -m haas-ja-v1.0-dialogue-q8_0.gguf -l ja -f speech.wav -osrt` se puede integrar en pipelines de procesamiento por lotes.
- Archivado y busqueda de contenido audiovisual japones: la transcripcion local permite indexar material sin enviar audio a servicios en la nube.
- Prototipado de aplicaciones de accesibilidad: transcripcion en tiempo casi real en entornos de escritorio con recursos limitados, al caber en equipos de consumo gracias a sus ~616 M de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la evaluacion original de DeNA para el alcance de las mejoras, pero no reproduce cifras. La unica verificacion reportada es un smoke test en macOS arm64 con CrispASR 0.8.59: los tres archivos (F16, Q8_0, Q4_K) produjeron salida SRT identica para una muestra sintetica de 5,5 segundos de habla japonesa y salida SRT vacia para cinco segundos de silencio. La precision sobre dialogo real no se ha medido para estas conversiones.

## Requisitos de hardware

- VRAM estimada: con ~616 M de parametros, la inferencia en F16 requiere aproximadamente 1,2 GB solo para pesos; Q8_0 alrededor de 0,7 GB y Q4_K alrededor de 0,4 GB, mas overhead del runtime.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso es viable en CPU.
- Opciones de despliegue: CrispASR (backend Parakeet) y Subtitle Edit con Crisp ASR. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este runtime ASR.
- Latencia y throughput: no disponibles. El smoke test confirma compatibilidad, pero no se aportan metricas de velocidad.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos ASR alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Solo soporta japones; no es multilingue.
- La precision sobre dialogo real no se ha medido para estas conversiones GGUF; el smoke test solo verifica compatibilidad del runtime.
- Al ser una cuantizacion, puede existir una perdida de precision respecto al checkpoint F16 original, aunque no cuantificada.
- Riesgo de alucinacion y de transcripciones erroneas inherente a los modelos ASR; el autor recomienda revisar los subtitulos generados.
- No se detallan sesgos conocidos del modelo original.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y revisarse las condiciones del modelo base.
- Las conversiones son de la comunidad y no estan respaldadas oficialmente por DeNA ni por Third Intelligence.
- No dispone de contexto conversacional ni de capacidades de agente; su unico cometido es la transcripcion de audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/niksedk/Haas-ja-v1.0-dialogue-GGUF
- Modelo base (DeNA): https://huggingface.co/dena-ai/Haas-ja-v1.0-dialogue
- Modelo original (Third Intelligence): https://huggingface.co/third-intelligence/Haas-ja-v1.0
- Evaluacion original de DeNA: https://huggingface.co/dena-ai/Haas-ja-v1.0-dialogue#results
- Conversor CrispASR Haas: https://github.com/CrispStrobe/CrispASR/blob/a3dafab7cebd51a34309610ace538211f6b825c3/models/convert-haas-to-gguf.py
- Licencia Apache 2.0: https://huggingface.co/niksedk/Haas-ja-v1.0-dialogue-GGUF/blob/main/LICENSE
