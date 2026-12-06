# Phoonnx/matcha-proxectonos_icia-extended-matcha-phonemes

## Resumen

Matcha-gl_es-icia_extended_phonemes-cotovia es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Matcha-TTS, desarrollado originalmente por Proxecto Nos y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo esta especializado en la sintesis de voz en gallego (codigo de idioma `gl-ES`) y toma como entrada texto representado en el alfabeto y fonemas de Cotovia, el estandar de fonemizacion empleado por Proxecto Nos.

El modelo resuelve el problema de la generacion de voz sintetica de calidad para el gallego, un idioma con menor representacion en el ecosistema TTS open source que el castellano o el ingles. Al estar empaquetado en ONNX, puede ejecutarse en entornos de inferencia ligeros sin depender de frameworks de deep learning completos, lo que facilita su integracion en asistentes de voz y aplicaciones de escritorio.

La relevancia actual del modelo radica en su integracion con el ecosistema OVOS (Open Voice OS) mediante el plugin `ovos-tts-plugin-phoonnx`, que permite desplegar voces en gallego en asistentes de voz de codigo abierto. El repositorio ocupa aproximadamente 0,1 GB y esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (modelo acustico no autorregresivo basado en flow matching) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | gallego (`gl-ES`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Matcha-TTS es una arquitectura de sintesis de voz no autorregresiva que combina un encoder de texto, un decoder basado en flow matching y un vocoder neuronal para generar la forma de onda final. El modelo aprende una distribucion de duraciones de fonemas y genera mel-espectrogramas mediante un proceso de integracion de flujo condicionado por el texto, lo que permite una sintesis rapida y de calidad razonable en comparacion con modelos autorregresivos como Tacotron.

El modelo original fue entrenado por Proxecto Nos sobre el corpus Icia-extended, un conjunto de datos de voz en gallego con fonemizacion extendida. La version empaquetada por Phoonnx conserva los pesos del modelo upstream pero los convierte a formato ONNX para su ejecucion con la libreria phoonnx. No se dispone de informacion detallada sobre el numero de horas de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino adicional en la informacion proporcionada.

## Capacidades

- Sintesis de voz en gallego (`gl-ES`) a partir de texto en alfabeto Cotovia.
- Conversion de texto a fonemas mediante el fonemizador `CotoviaPhonemizer` de la libreria scriptconv.
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Integracion con OVOS como plugin TTS (`ovos-tts-plugin-phoonnx`).
- Ejecucion en Python mediante `TTSModelManager` y la interfaz `voice.synthesize_wav`.
- No se documentan capacidades de clonacion de voz, control de emocion, tool calling ni razonamiento multi-paso, al tratarse de un modelo puramente de sintesis.

## Casos de uso

- Asistentes de voz en gallego: el modelo se integra en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo que un asistente de voz de codigo abierto responda en gallego con una voz natural. Es adecuado por su licencia permisiva y su formato ONNX ligero.
- Lectura de contenido web o documentos: se puede usar para convertir articulos, noticias o documentos en audio para usuarios gallegohablantes, aprovechando la fonemizacion Cotovia para una pronunciacion correcta.
- Accesibilidad para personas con discapacidad visual: integrado en lectores de pantalla o aplicaciones de sintesis, permite la lectura en voz alta de texto en gallego en entornos de escritorio o moviles.
- Audiolibros y contenido educativo: generacion de narraciones en gallego para materiales didacticos o libros, con la ventaja de que el modelo es ligero (0,1 GB) y puede ejecutarse en local.
- Sistemas de anuncios publicos o kioscos interactivos: sintesis de mensajes hablados en gallego en entornos como estaciones, aeropuertos o museos, donde se requiere una voz clara y una licencia que permita uso comercial.
- Prototipado de interfaces conversacionales: desarrolladores que necesiten una voz en gallego para pruebas de concepto o demos pueden desplegar el modelo rapidamente con phoonnx sin depender de servicios en la nube.
- Integracion en pipelines de CI/CD para pruebas de audio: al ser un modelo ONNX pequeno, se puede incluir en pruebas automatizadas que verifiquen la generacion de audio en gallego en aplicaciones multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision, pero al tratarse de un modelo ONNX de aproximadamente 0,1 GB, la huella de memoria es muy reducida (del orden de cientos de MB incluyendo el vocoder).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo puede ejecutarse en GPUs de gama baja o incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1050 o superior) e incluso en Raspberry Pi o dispositivos embebidos con CPU.
- Opciones de despliegue: phoonnx (Python y OVOS), ONNX Runtime. No se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Contexto/entrada |
|---|---|---|---|---|---|
| matcha-gl_es-icia_extended_phonemes-cotovia (este modelo) | Matcha-TTS | Gallego | ONNX | Apache 2.0 | Texto en alfabeto Cotovia |
| proxectonos/Nos_TTS-icia-extended-matcha-phonemes | Matcha-TTS | Gallego | no disponible | Apache 2.0 | Texto en alfabeto Cotovia |
| Otros modelos Matcha-TTS de la coleccion Phoonnx | Matcha-TTS | Multiples idiomas | ONNX | Variable | Texto segun fonemizador |

La comparativa detallada con alternativas de otros desarrolladores no esta disponible en la informacion proporcionada. El modelo upstream de Proxecto Nos es la referencia directa, del cual este es un empaquetado ONNX.

## Limitaciones y advertencias

- El modelo solo soporta gallego (`gl-ES`); no es multilingue y no debe esperarse calidad en otros idiomas.
- La entrada debe estar en alfabeto Cotovia y pasar por el fonemizador `CotoviaPhonemizer`; texto sin normalizar puede producir pronunciaciones incorrectas.
- No se dispone de informacion sobre sesgos de generacion de voz (por ejemplo, sesgos de genero o de acento regional) en la documentacion proporcionada.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede generar artefactos o pronunciaciones erroneas en palabras fuera del vocabulario o en nombres propios.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream y del corpus Icia-extended, ya que el empaquetado no altera los terminos del modelo original.
- El modelo esta empaquetado para phoonnx; su uso fuera de esa libreria requiere cargar manualmente los pesos ONNX y gestionar el front-end de texto.
- No se documentan limitaciones de longitud de contexto ni de duracion de audio en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/matcha-proxectonos_icia-extended-matcha-phonemes
- Modelo upstream: https://huggingface.co/proxectonos/Nos_TTS-icia-extended-matcha-phonemes
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Matcha-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/matcha-tts-6af8ea8f6a5b1af4d985d2ad
