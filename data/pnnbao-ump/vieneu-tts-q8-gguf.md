# pnnbao-ump/VieNeu-TTS-q8-gguf

## Resumen

VieNeu-TTS-q8-gguf es una cuantización de 8 bits en formato GGUF del modelo VieNeu-TTS, un sistema de síntesis de voz (text-to-speech) en vietnamita con clonación de voz instantánea, desarrollado por Phạm Nguyễn Ngọc Bảo (pnnbao-ump). El modelo está diseñado para ejecutarse en dispositivo (on-device), de forma totalmente offline, y genera audio a 24 kHz en tiempo real tanto en CPU como en GPU. Esta variante GGUF concreta está orientada a despliegues ligeros en CPU mediante llama.cpp.

El modelo se apoya en un backbone de lenguaje Qwen 0.5B (552.914.304 parámetros reales según los safetensors del modelo base) en formato de chat, combinado con un códec de audio denominado NeuCodec que soporta ONNX y cuantización. La ventana de contexto es de 2048 tokens compartidos entre texto y habla. Fue entrenado sobre aproximadamente 1000 horas de voz vietnamita de alta calidad, con preentrenamiento en el dataset Emilia.

Es relevante porque demuestra que la clonación de voz con calidad de producción puede ejecutarse en hardware modesto sin conexión, algo poco habitual en modelos TTS multilingües de gran tamaño. Conviene señalar que la model card marca esta versión como obsoleta (deprecated) y recomienda migrar a VieNeu-TTS v3 Turbo, que ofrece audio a 48 kHz y clonación de voz instantánea en tiempo real sobre CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen 0.5B (LM en formato chat) + codec NeuCodec (ONNX + cuantizacion) |
| Parametros totales | 552.914.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (compartidos entre texto y habla) |
| Tipos de cuantizacion | Q8 (GGUF); el codec NeuCodec soporta cuantizacion y ONNX |
| Idiomas soportados | Vietnamita (vi), con soporte de code-switching vietnamita-ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 1.2 GB) |
| Frecuencia de salida | 24 kHz |
| Watermark | Activado |
| Modelo base | pnnbao-ump/VieNeu-TTS |

## Arquitectura y entrenamiento

El modelo sigue un esquema de speech language model: un backbone de lenguaje Qwen 0.5B en formato chat procesa la secuencia compartida de texto y tokens de habla, y un codec de audio (NeuCodec) se encarga de la síntesis de la forma de onda a 24 kHz. La ventana de contexto de 2048 tokens se comparte entre la entrada textual y la representación del habla, lo que condiciona la longitud máxima de audio generable por pasada. El codec admite exportación a ONNX y cuantización, lo que facilita el despliegue en CPU.

El entrenamiento se realizó sobre aproximadamente 1000 horas de voz vietnamita de alta calidad (datasets VieNeu-TTS-1000h y VieNeu-TTS-140h), con preentrenamiento sobre el dataset Emilia y datos de VieNeuCodec-dataset. La model card no detalla el uso de RLHF o DPO ni el número exacto de tokens de entrenamiento. Entre las mejoras respecto a VieNeu-TTS-140h se citan una pronunciación vietnamita más estable, soporte de code-switching vietnamita-ingles, mayor fidelidad en la clonación de voz y síntesis en tiempo real o más rápida. El modelo incorpora watermark en el audio generado.

## Capacidades

- Síntesis de voz en vietnamita de alta calidad a 24 kHz, totalmente offline.
- Clonación de voz instantánea a partir de una referencia de 3 a 5 segundos de audio.
- Soporte de múltiples voces de referencia (10 voces incluidas: masculinas y femeninas, acentos del norte y del sur).
- Code-switching entre vietnamita e inglés dentro de una misma locución.
- Síntesis en tiempo real o más rápida tanto en CPU como en GPU.
- Interfaz mediante API de Python, CLI y aplicación Gradio.
- Watermark integrado en el audio generado.
- No dispone de tool calling, function calling ni capacidades de agente; es un modelo especializado en TTS.

## Casos de uso

- Audiolibros y narración en vietnamita: el modelo convierte texto largo en voz natural con voces del norte o del sur, y la clonación permite mantener una voz de narrador consistente a lo largo de capítulos.
- Asistentes de voz offline para dispositivos sin conexión: al ejecutarse en CPU en tiempo real, puede integrarse en aplicaciones de escritorio o embebidas que necesiten TTS sin depender de la nube.
- Localización de contenidos al vietnamita: para empresas que doblan vídeos, cursos o material formativo, la clonación de 3 a 5 segundos permite preservar la identidad vocal del hablante original.
- Accesibilidad: lectura en voz alta de textos para usuarios con discapacidad visual o dificultades de lectura, con la ventaja de funcionar en local y proteger la privacidad del contenido.
- Atención al cliente automatizada en vietnamita: generación de respuestas habladas en sistemas IVR o chatbots de voz, usando una voz de marca clonada y consistente.
- Prototipado rápido de productos de voz: gracias al despliegue ligero en GGUF y a la demo Gradio, permite validar ideas de TTS en vietnamita sin infraestructura GPU dedicada.
- Investigación en TTS y clonación de voz: sirve como base reproducible (Apache 2.0) para experimentos con codecs neuronales y modelos de lenguaje aplicados al habla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que el modelo sintetiza en tiempo real o más rápido en CPU y GPU, sin cifras de latencia, throughput ni métricas de calidad (MOS, WER, similitud de hablante).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 552,9 millones de parámetros en Q8 el peso ronda los 0,6 GB, por lo que la inferencia cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) es suficiente; el modelo está pensado para CPU, por lo que no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos pocos GB de VRAM; también en CPU.
- Opciones de despliegue: llama.cpp y ecosistema GGUF; el repositorio oficial ofrece API de Python, CLI y Gradio. El codec NeuCodec soporta ONNX.
- Latencia y throughput: la model card afirma tiempo real o más rápido en CPU o GPU, pero no proporciona cifras concretas.
- Dependencia del sistema: requiere eSpeak NG (libespeak) instalado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| VieNeu-TTS-q8-gguf | 552,9 M | 2048 tokens | Vietnamita (+ code-switching EN) | Apache 2.0 | TTS on-device con clonacion, formato GGUF, version obsoleta |
| NeuTTS Air (neuphonic) | no disponible | no disponible | no disponible | no disponible | Modelo base citado por el autor; TTS on-device con clonacion instantanea |
| VieNeu-TTS v3 Turbo | no disponible | no disponible | Vietnamita | no disponible | Sucesor recomendado: audio 48 kHz, clonacion instantanea, tiempo real en CPU |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos alternativos en la informacion proporcionada, por lo que la comparacion se limita a parametros y caracteristicas declaradas.

## Limitaciones y advertencias

- Modelo marcado como obsoleto (deprecated) por el autor: no recibe mantenimiento y se recomienda migrar a VieNeu-TTS v3 Turbo.
- Especializado exclusivamente en vietnamita; el resto de idiomas no están soportados salvo el code-switching con inglés.
- La ventana de contexto de 2048 tokens compartida entre texto y habla limita la longitud de audio generable por pasada.
- Riesgo de alucinación y de artefactos de pronunciación en textos con nombres propios, siglas o dominios muy específicos.
- La calidad de la clonación depende de la referencia: muestras ruidosas o poco claras degradan la similitud de la voz.
- Riesgo de uso indebido de la clonación de voz (suplantación); el watermark activado ayuda a la trazabilidad, pero no impide el abuso.
- No se documentan sesgos específicos de acento, género o edad en la model card; las 10 voces de referencia cubren solo acentos del norte y del sur.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento (Emilia y VieNeuCodec-dataset) antes de un despliegue en producción.
- Requiere eSpeak NG instalado en el sistema; su ausencia provoca fallos de ejecución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pnnbao-ump/VieNeu-TTS-q8-gguf
- Modelo base: https://huggingface.co/pnnbao-ump/VieNeu-TTS
- Sucesor recomendado (v3 Turbo): https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo
- Repositorio GitHub: https://github.com/pnnbao97/VieNeu-TTS
- Dataset VieNeu-TTS-1000h: https://huggingface.co/datasets/pnnbao-ump/VieNeu-TTS-1000h
- Dataset VieNeu-TTS-140h: https://huggingface.co/datasets/pnnbao-ump/VieNeu-TTS-140h
- Modelo base citado (NeuTTS Air): https://huggingface.co/neuphonic/neutts-air
- Apoyo al autor: https://buymeacoffee.com/pnnbao
