# Serkan007/openai-whisper-small

## Resumen

Whisper small es un modelo de reconocimiento automático del habla (ASR) y traducción de voz desarrollado originalmente por OpenAI, publicado en el artículo "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022). Este repositorio concreto, `Serkan007/openai-whisper-small`, es una réplica del checkpoint oficial `openai/whisper-small` subida por un usuario particular, con los pesos en formato safetensors y el pipeline configurado para `automatic-speech-recognition`. El modelo cuenta con 241.734.912 parámetros (aproximadamente 244 M) y una arquitectura transformer encoder-decoder de tipo sequence-to-sequence.

El modelo resuelve el problema de la transcripción de audio a texto y de la traducción de voz a texto en más de 90 idiomas, sin necesidad de ajuste fino específico para cada dominio. Se entrenó con 680.000 horas de audio etiquetado mediante supervisión débil a gran escala, lo que le permite generalizar a dominios y acentos no vistos durante el entrenamiento. Es relevante ahora como una opción ligera y de licencia permisiva (Apache 2.0) para tareas de transcripción en producción, donde modelos más grandes como whisper-medium o whisper-large-v2 implican costes de cómputo significativamente mayores.

La versión small ocupa una posición intermedia en la familia Whisper: es cuatro veces más pequeña que medium y aproximadamente seis veces más pequeña que large, pero mantiene la capacidad multilingüe completa (a diferencia de las variantes `.en`, que solo soportan inglés). Su tamaño contenido permite desplegarlo en GPUs de consumo y en entornos con recursos limitados, a costa de una precisión inferior a la de los modelos grandes en acentos marcados y audio con ruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (sequence-to-sequence) |
| Parametros totales | 241.734.912 (aprox. 244 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento; contexto del decoder limitado a 448 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (los pesos se distribuyen en safetensors; existen conversiones comunitarias a GGUF y a otros formatos fuera de este repositorio) |
| Idiomas soportados | 99 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tambien disponibles en pytorch, tf y jax segun los tags del repositorio) |

## Arquitectura y entrenamiento

Whisper small sigue una arquitectura transformer encoder-decoder. El encoder procesa espectrogramas log-Mel de 80 canales extraídos del audio de entrada, y el decoder genera la transcripción token a token de forma autorregresiva. El modelo se entrena con una formulación multitarea: la tarea (transcripción o traducción) y el idioma se especifican mediante tokens de contexto al inicio de la secuencia del decoder, lo que permite que un único conjunto de pesos realice ambas funciones.

El entrenamiento se realizó sobre 680.000 horas de audio etiquetado recopilado de internet y anotado mediante supervisión débil a gran escala, sin un proceso explícito de RLHF o DPO. La familia Whisper se entrenó con datos multilingües (las variantes sin sufijo `.en`) y solo en inglés (las variantes `.en`). El modelo no emplea innovaciones como decodificación especulativa o atención lineal; es un transformer estándar con atención completa. La innovación principal del trabajo original reside en la escala y diversidad del corpus de entrenamiento y en la formulación multitarea, no en la arquitectura.

## Capacidades

- Transcripción de voz a texto en el mismo idioma del audio, con detección automática del idioma de entrada.
- Traducción de voz a texto: transcribe audio en un idioma y genera la salida en otro (habitualmente inglés) mediante el token de tarea correspondiente.
- Soporte multilingüe para 99 idiomas, incluyendo español, catalán, euskera, gallego, inglés, francés, alemán, árabe, hindi, chino, japonés y una larga lista de lenguas de menor recursos.
- Procesamiento de segmentos de audio de hasta 30 segundos por ventana; para audios más largos se requiere segmentación previa o uso de pipelines con chunking.
- Robustez ante ruido y variación de dominio gracias al entrenamiento con supervisión débil a gran escala.
- No soporta tool calling ni function calling: es un modelo puramente de ASR y traducción de voz, sin capacidades de agente ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio de salida; la entrada es audio y la salida es texto.

## Casos de uso

- Transcripción de reuniones y videoconferencias: el modelo convierte el audio de una reunión en texto, y su soporte multilingüe permite transcribir sesiones en las que participan hablantes de distintos idiomas. Para reuniones largas se segmenta el audio en ventanas de 30 segundos y se concatenan las salidas.
- Generación de subtítulos para vídeo: integrado en un pipeline que extrae la pista de audio y la divide en segmentos, el modelo produce subtítulos con marcas de tiempo (usando las utilidades de segmentación de la librería Transformers) para plataformas de vídeo o archivos de accesibilidad.
- Atención al cliente basada en voz: transcripción de llamadas o mensajes de voz entrantes para su posterior análisis, clasificación o enrutamiento. El tamaño reducido del modelo permite desplegarlo en servidores modestos con baja latencia.
- Dictado y accesibilidad: conversión de voz a texto en tiempo casi real para aplicaciones de dictado, personas con discapacidad motriz o interfaces de voz en escritorio y móvil, aprovechando que el modelo cabe en GPUs de consumo.
- Análisis de contenido audiovisual a gran escala: transcripción masiva de archivos de audio (podcasts, archivos de radio, grabaciones de investigación) para su indexación y búsqueda textual. La licencia Apache 2.0 permite uso comercial sin restricciones de atribución.
- Traducción de voz para investigación lingüística: transcripción y traducción de grabaciones en idiomas de bajos recursos (por ejemplo, lenguas africanas o asiáticas incluidas en la lista de 99 idiomas) para su análisis comparativo, aceptando que la calidad varía mucho entre idiomas.
- Preprocesado para pipelines de NLP: transcripción de audio como paso previo a tareas de resumen, análisis de sentimiento o extracción de entidades sobre el texto resultante, usando el modelo como componente de un sistema mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor del repositorio en el model-index de la model card (no verificados por Hugging Face):

| Dataset | Idioma | Metrica | Valor |
|---|---|---|---|
| LibriSpeech (clean), test | en | Test WER | 3,43 % |
| LibriSpeech (other), test | en | Test WER | 7,63 % |
| Common Voice 11.0, test | hi | Test WER | 87,3 % |
| Common Voice 13.0, test | dv | WER | 125,70 % |

Los resultados en LibriSpeech (clean y other) son coherentes con el rendimiento habitual del checkpoint whisper-small en inglés. Los valores en Common Voice para hindi (87,3 %) y dhivehi (125,70 %, superior al 100 %, lo que indica que las sustituciones e inserciones superan el número de palabras de referencia) reflejan el bajo rendimiento del modelo small en idiomas de bajos recursos y con acentos no representados en el entrenamiento. No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, FLEURS, MLS o VoxPopuli) para este repositorio concreto.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (244 M de parámetros × 4 bytes), más overhead de activaciones y espectrogramas; en la práctica, entre 1,5 y 2 GB.
- En fp16: aproximadamente 0,5 GB para los pesos; el modelo completo se ejecuta cómodamente en GPUs con 4 GB o más.
- Cabe en GPUs de consumo: NVIDIA GTX 1650, RTX 3050, RTX 3060, RTX 4060 y superiores; también en Apple Silicon (M1/M2/M3) mediante MPS y en CPU (con mayor latencia).
- Opciones de despliegue: Transformers (pipeline `automatic-speech-recognition`), vLLM (soporte experimental de Whisper), whisper.cpp, faster-whisper (CTranslate2), Ollama (si se dispone de una conversión GGUF), TGI no soporta Whisper de forma nativa.
- Latencia y throughput estimados: no disponibles en la información proporcionada. En una RTX 3090 se puede esperar un throughput del orden de decenas de veces tiempo real para audio segmentado, pero este dato no está confirmado en la documentación del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER LibriSpeech clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small (este repo) | 244 M | 99 | 3,43 % (declarado) | Apache 2.0 | Hugging Face |
| whisper-small.en | 244 M | 1 (ingles) | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| whisper-medium | 769 M | 99 | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| whisper-large-v2 | 1550 M | 99 | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| whisper-base | 74 M | 99 | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación se limita a la familia Whisper porque la información proporcionada no incluye datos de modelos alternativos (Wav2Vec2, Conformer, etc.). En términos generales, whisper-small ofrece un equilibrio entre precisión y coste computacional: es más preciso que base y tiny, y más ligero que medium y large, a costa de un WER superior en idiomas de bajos recursos y en audio con ruido.

## Limitaciones y advertencias

- El modelo puede alucinar texto en segmentos de silencio, ruido o audio ininteligible, generando transcripciones plausibles pero inexistentes. Es recomendable aplicar detección de actividad de voz (VAD) antes de la transcripción.
- El rendimiento varía enormemente entre idiomas: los WER declarados en Common Voice para hindi (87,3 %) y dhivehi (125,70 %) muestran que en idiomas de bajos recursos la calidad es muy inferior a la del inglés.
- Sesgos conocidos: el modelo puede tener peor rendimiento en acentos no representados en el corpus de entrenamiento, en habla con ruido de fondo intenso y en audio de baja calidad (telefonía comprimida, grabaciones amateur).
- Limitación de contexto: solo procesa ventanas de 30 segundos; audios más largos requieren segmentación manual o pipelines con chunking, lo que puede introducir errores en las fronteras entre segmentos.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución sin restricciones de atribución, pero el repositorio es una réplica no oficial; para producción se recomienda usar el checkpoint oficial `openai/whisper-small` para garantizar la integridad de los pesos.
- El repositorio tiene muy pocas descargas (36) y ningún "like", lo que sugiere que no es la referencia canónica; conviene verificar la integridad de los pesos antes de usarlo en producción.
- No soporta tool calling, agentes ni razonamiento multi-paso; es exclusivamente un modelo de ASR y traducción de voz.
- El model-index declara los resultados como no verificados (`verified: false`), por lo que los WER deben tomarse como referencia y no como valores auditados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Serkan007/openai-whisper-small
- Checkpoint oficial de OpenAI: https://huggingface.co/openai/whisper-small
- Artículo original: https://arxiv.org/abs/2212.04356
- Repositorio de código original: https://github.com/openai/whisper
- Documentación de Whisper en Transformers: https://huggingface.co/docs/transformers/model_doc/whisper
- Listado de checkpoints Whisper en el Hub: https://huggingface.co/models?search=openai/whisper
- Implementación faster-whisper (CTranslate2): https://github.com/SYSTRAN/faster-whisper
- Implementación whisper.cpp: https://github.com/ggerganov/whisper.cpp
