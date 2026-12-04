# shri171981/whisper-small-hi-disfluency-nppe2-v2

## Resumen

whisper-small-hi-disfluency-nppe2-v2 es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla openai/whisper-small, desarrollado por el usuario shri171981. Su proposito concreto no es la transcripcion limpia convencional, sino generar transcripciones verbatim (literales) en hindi que preservan las disfluencias del habla espontanea, es decir, muletillas y rellenos como हम्म, अ o हां que la mayoria de sistemas ASR eliminan por defecto.

El modelo parte de la arquitectura Whisper-small de OpenAI, un transformer encoder-decoder de tipo seq2seq con 241,7 millones de parametros, y se ha reentrenado sobre las 900 grabaciones del concurso de Kaggle "Automatic Disfluency Restoration" del curso IITM BS Deep Learning Practice NPPE-2. El resultado es un modelo especializado que trabaja en tandem con otro modelo v2 del mismo autor: los rellenos se insertan en los huecos de una transcripcion limpia dada solo cuando ambos modelos coinciden.

Es relevante para investigadores que trabajen en normalizacion de habla espontanea, evaluacion de fluidez, analisis de corpus orales o sistemas de restauracion de disfluencias, donde la transcripcion literal es un requisito previo. Su licencia Apache 2.0 y su tamano reducido lo hacen facil de desplegar, aunque su alcance esta limitado a un unico idioma y a un dominio de entrenamiento muy concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-small de OpenAI) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio tipica de Whisper-small, 30 s de audio) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion a traves de herramientas externas) |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper-small: un transformer seq2seq con encoder de audio y decoder de texto, disenado originalmente para transcripcion y traduccion multilingue. El ajuste fino conserva esa estructura y adapta los pesos al dominio del hindi hablado con disfluencias. El modelo base es openai/whisper-small, con 241,7 millones de parametros, lo que lo situa en la gama ligera de la familia Whisper.

El entrenamiento se realizo sobre las 900 grabaciones del concurso de Kaggle "Automatic Disfluency Restoration" del curso IITM BS Deep Learning Practice NPPE-2. Segun la model card, los identificadores se leen como cadenas de texto para que los clips con ceros iniciales encuentren correctamente su audio. El objetivo es generar transcripciones verbatim que conserven rellenos como हम्म, अ y हां. No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset, ni si hubo RLHF o DPO; el ajuste se orienta a una tarea supervisada de restauracion de disfluencias. El modelo se usa junto con otro modelo v2 del mismo autor: las muletillas se insertan en los huecos de la transcripcion limpia dada solo cuando ambos modelos coinciden, lo que actua como mecanismo de consenso para reducir falsos positivos.

## Capacidades

- Reconocimiento automatico del habla (ASR) en hindi con salida verbatim.
- Preservacion de disfluencias y rellenos (हम्म, अ, हां) en la transcripcion.
- Generacion de transcripciones literales que reflejan el habla espontanea, no normalizada.
- Trabajo en tandem con otro modelo v2 del mismo autor mediante consenso para insertar rellenos en huecos de una transcripcion limpia.
- Procesamiento de audio de entrada segun el formato estandar de Whisper-small.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al hindi.
- Capacidades especiales: modo de transcripcion con disfluencias (verbatim), no thinking mode ni vision ni audio generativo.

## Casos de uso

- Investigacion en linguistica de corpus orales: el modelo permite obtener transcripciones literales de entrevistas y conversaciones en hindi, conservando muletillas necesarias para estudiar fluidez, pausas y patrones de habla espontanea.
- Restauracion de disfluencias en pipelines de transcripcion: combinado con el otro modelo v2 del autor, se insertan rellenos en los huecos de una transcripcion limpia solo cuando ambos coinciden, lo que reduce falsos positivos en la reconstruccion.
- Evaluacion de sistemas ASR: sirve como referencia para medir cuanto elimina un ASR convencional las disfluencias y para comparar estrategias de normalizacion.
- Analisis de fluidez en logopedia o ensenanza de idiomas: la transcripcion verbatim permite detectar patrones de duda y relleno en hablantes de hindi y disenar materiales de practica.
- Creacion de datasets etiquetados: el modelo puede preanotar audio hindi con disfluencias para su posterior revision humana, acelerando la construccion de corpus.
- Investigacion academica sobre el concurso NPPE-2: permite reproducir y comparar resultados sobre las 900 grabaciones del dataset de referencia.
- Prototipado de sistemas de subtitulado literal: para contextos donde se requiere reflejar el habla real, como documentales o transcripciones judiciales en hindi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB en fp32 para los 241,7 millones de parametros; menos de 0,5 GB en cuantizacion de 8 bits o inferior.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4090, A100 o H100 no son necesarias para este tamano, pero funcionan sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (Hugging Face), llama.cpp no aplica directamente por ser Whisper, faster-whisper, WhisperX, vLLM con soporte de audio, TGI si el backend lo permite, o despliegue directo con la API de transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera inferencia en tiempo real o superior en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-hi-disfluency-nppe2-v2 | 241,7 M | audio de 30 s (tipico Whisper-small) | hindi | Apache 2.0 | Hugging Face |
| openai/whisper-small | 241,7 M | audio de 30 s | multilingue | Apache 2.0 | Hugging Face |
| whisper-small (variantes hindi limpias) | ~241 M | audio de 30 s | hindi | variable | Hugging Face |

La diferencia principal frente a openai/whisper-small es la especializacion: el modelo base transcribe de forma normalizada y multilingue, mientras que este ajuste produce transcripciones verbatim en hindi con disfluencias. Frente a otras variantes de whisper-small afinadas para hindi con transcripcion limpia, la propuesta de este modelo es la conservacion de rellenos y su uso en consenso con un segundo modelo. No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado sobre 900 clips de un unico concurso academico, por lo que la generalizacion a otros dominios, acentos o calidades de audio no esta garantizada.
- Un solo idioma: solo soporta hindi; no es util para otros idiomas.
- Dependencia de un segundo modelo: el mecanismo de consenso para insertar rellenos requiere el otro modelo v2 del autor, lo que complica el despliegue autonomo.
- Riesgo de alucinacion y de falsos rellenos: al forzar la salida verbatim, puede insertar muletillas donde no las hay o distorsionar el texto.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad (WER, tasa de deteccion de disfluencias) en la informacion disponible.
- Sesgos desconocidos: no se documentan sesgos demograficos, de acento o de genero en la model card.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo en el dominio objetivo antes de produccion.
- Fecha de creacion futura en los metadatos (2026-11-29): conviene verificar la procedencia y vigencia del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shri171981/whisper-small-hi-disfluency-nppe2-v2
- Modelo base: https://huggingface.co/openai/whisper-small
- Concurso de referencia: Kaggle "Automatic Disfluency Restoration" (IITM BS Deep Learning Practice NPPE-2), sin URL directa en la informacion disponible.
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Repositorio de OpenAI Whisper: https://github.com/openai/whisper
