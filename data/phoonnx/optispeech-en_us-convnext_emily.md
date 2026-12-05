# Phoonnx/optispeech-en_us-convnext_emily

## Resumen

OptiSpeech en_us ConvNeXt Emily es un modelo de síntesis de voz (text-to-speech) en inglés estadounidense, empaquetado por Phoonnx a partir del trabajo original de mush42 dentro del proyecto OptiSpeech. No se trata de un modelo de lenguaje generativo, sino de un sistema acústico TTS que convierte fonemas IPA en audio, y que se distribuye en formato ONNX para su ejecución en la librería phoonnx, tanto en Python como en el asistente de voz OVOS.

El modelo emplea una arquitectura OptiSpeech con un backbone ConvNeXt, una elección poco habitual en TTS que sustituye los bloques de atención o convolucionales clásicos por bloques tipo ConvNeXt para el modelado acústico. La entrada no es texto plano, sino fonemas generados con espeak-ng en alfabeto IPA, lo que obliga a instalar el fonemizador junto con la librería para que la síntesis sea correcta.

Su relevancia práctica radica en que ofrece una voz inglesa lista para producción en un paquete pequeño (unos 0,1 GB en el repositorio), con licencia MIT y ejecución sobre ONNX Runtime, lo que permite desplegarla en CPU sin depender de GPUs ni de frameworks pesados. Es una pieza adecuada para asistentes de voz locales y pipelines de audio donde el coste computacional y la simplicidad de integración priman sobre la expresividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OptiSpeech con backbone ConvNeXt |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de ejecucion | phoonnx (Python y OVOS) |
| Pipeline | text-to-speech |
| Autor original | mush42 |
| Empaquetado por | Phoonnx |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura OptiSpeech, una familia de sintetizadores acústicos desarrollada por mush42 y publicada en la colección OptiSpeech de Hugging Face. La variante concreta usa un backbone ConvNeXt, es decir, bloques convolucionales con diseño moderno inspirado en las redes visuales del mismo nombre, aplicados al modelado de la secuencia acústica. El modelo original se distribuye en formato ONNX dentro del repositorio mush42/optispeech, en la ruta onnx/convnext-tts/en-us, y Phoonnx lo reempaqueta sin modificar los pesos.

La cadena de inferencia tiene dos etapas: primero, la librería scriptconv normaliza el texto y lo convierte a fonemas mediante EspeakPhonemizer, del módulo scriptconv_copyleft.phonemizers.mul; después, el modelo OptiSpeech recibe esa secuencia de fonemas IPA y genera la forma de onda. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo ajuste por RLHF o DPO, ya que la model card no detalla el proceso de entrenamiento.

## Capacidades

- Sintesis de voz en ingles estadounidense (en-US) a partir de texto plano, con salida en fichero WAV mediante la API voice.synthesize_wav.
- Conversion texto a fonemas IPA mediante espeak-ng o, alternativamente, el port espyak incluido en el extra phoonnx[espeak].
- Integracion nativa con el asistente de voz OVOS a traves del plugin ovos-tts-plugin-phoonnx, configurable en mycroft.conf.
- Ejecucion sobre ONNX Runtime, lo que permite inferencia en CPU sin GPU dedicada.
- Gestion de voces mediante TTSModelManager, con carga y fusion de voces por defecto (merge_default_voices).
- No dispone de tool calling, razonamiento multi-paso, vision, audio de entrada ni modo thinking: es exclusivamente un sintetizador acustico.
- Capacidad multilingue limitada al ingles estadounidense; no se documentan otras lenguas.

## Casos de uso

- Asistentes de voz locales: el modelo se integra en OVOS mediante el plugin ovos-tts-plugin-phoonnx y se selecciona en mycroft.conf, de modo que un asistente doméstico puede sintetizar respuestas en ingles sin conexión a servicios en la nube.
- Lectura de notificaciones y alertas en sistemas embebidos: al ejecutarse sobre ONNX Runtime y ocupar unos 0,1 GB, cabe en dispositivos tipo Raspberry Pi o mini-PC y puede generar avisos hablados en tiempo de ejecución.
- Generación de audiolibros o contenido narrado en inglés: la API synthesize_wav permite volcar texto a ficheros WAV por lotes, útil para pipelines de publicación de contenido en inglés.
- Pruebas de accesibilidad: conversión de texto de interfaces o documentos a voz para usuarios con discapacidad visual, en entornos donde no se quiere depender de APIs externas.
- Prototipado de aplicaciones TTS en Python: la instalación con pip install --pre phoonnx y la carga de la voz mediante TTSModelManager permiten tener un sintetizador funcional en pocas líneas, adecuado para validar productos de voz antes de escalar.
- Generación de voces para videojuegos o demos interactivas: la licencia MIT facilita incorporar la voz a prototipos y productos comerciales, siempre que se cumplan las condiciones de atribución.
- Investigación en TTS con arquitecturas ConvNeXt: sirve como referencia reproducible en ONNX para comparar frentes acústicos convolucionales frente a alternativas basadas en atención.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad (MOS, WER, MCD) ni comparativas con otros sintetizadores.

## Requisitos de hardware

- VRAM estimada: no aplica en el escenario principal, ya que el modelo se ejecuta sobre ONNX Runtime y está pensado para CPU; el repositorio ocupa 0,1 GB.
- GPU recomendadas: no se documentan; al ser un modelo ONNX pequeño, cualquier GPU compatible con ONNX Runtime podría acelerar la inferencia, pero no hay datos de rendimiento publicados.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, aunque no se especifican requisitos mínimos.
- Opciones de despliegue: phoonnx en Python, plugin ovos-tts-plugin-phoonnx en OVOS y ejecución directa con ONNX Runtime.
- Dependencias: espeak-ng instalado en el sistema (por ejemplo, apt install espeak-ng) o el extra phoonnx[espeak] con el port espyak.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OptiSpeech en_us ConvNeXt Emily (este modelo) | TTS OptiSpeech + ConvNeXt | en-US | ONNX | MIT | Empaquetado para phoonnx, 0,1 GB |
| Otros modelos de la coleccion OptiSpeech de Phoonnx | TTS OptiSpeech | segun variante | ONNX | MIT (upstream) | Misma libreria de ejecucion, distintas voces y arquitecturas |
| Modelos TTS genericos de espeak-ng | TTS por concatenacion/formantes | multiples | binario del sistema | GPL | Mucho mas ligero, calidad mas roboticista |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas como Piper, VITS o Coqui TTS; la comparativa anterior es cualitativa y basada en la información disponible.

## Limitaciones y advertencias

- Solo sintetiza ingles estadounidense; el texto en otros idiomas producira una pronunciacion incorrecta o ininteligible.
- Requiere espeak-ng o espyak para la fonemizacion; si se usa espyak, algunos fonemas difieren de espeak-ng y el modelo puede pronunciar mal ciertas palabras, tal como advierte la model card.
- No es un modelo de lenguaje: no razona, no responde preguntas ni mantiene conversaciones; solo convierte fonemas en audio.
- No se documentan sesgos acusticos concretos, pero al derivar de un corpus en ingles estadounidense es previsible un sesgo de acento y de registro.
- No hay información sobre la calidad subjetiva (MOS) ni sobre el dataset de entrenamiento, lo que dificulta evaluar su robustez ante texto atipico (siglas, numeros, nombres propios).
- La licencia MIT del upstream permite uso comercial, pero conviene conservar la atribucion a mush42 y a Phoonnx segun los terminos de la licencia.
- El proyecto phoonnx se distribuye como pre-release (pip install --pre phoonnx), por lo que la API puede cambiar entre versiones.
- No se dispone de datos de latencia ni de throughput para planificar dimensionamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/optispeech-en_us-convnext_emily
- Upstream original (mush42/optispeech, ruta onnx/convnext-tts/en-us): https://huggingface.co/mush42/optispeech/tree/main/onnx/convnext-tts/en-us
- Coleccion OptiSpeech de Phoonnx: https://huggingface.co/collections/Phoonnx/optispeech-6af8ea9492a4f8f4e0f1cf30
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
