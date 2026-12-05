# Phoonnx/vits-piper_en_US-ljspeech-high

## Resumen

vits-piper_en_US-ljspeech-high es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su biblioteca ONNX homonima. El modelo original procede del proyecto Rhasspy, concretamente de la coleccion piper-voices, en la variante en_US/ljspeech/high, y ha sido reempaquetado para integrarse en el ecosistema phoonnx, una libreria Python de TTS basada en ONNX Runtime. El modelo convierte texto en ingles estadounidense a audio mediante fonemas generados con espeak-ng.

El modelo resuelve el problema de la sintesis de voz local y ligera: al estar en formato ONNX y ocupar apenas 0,1 GB en el repositorio, puede ejecutarse en CPU sin GPU dedicada, lo que lo hace adecuado para asistentes de voz embebidos, sistemas domoticos y aplicaciones de escritorio. La variante "high" de Piper emplea un modelo de mayor calidad que las variantes "low" o "medium" del mismo conjunto de voces.

Es relevante para desarrolladores que necesitan TTS offline, sin dependencia de servicios en la nube, con licencia MIT y con integracion directa en OVOS (Open Voice OS) mediante el plugin ovos-tts-plugin-phoonnx. El modelo esta especializado en un unico idioma (en-US) y en una unica voz (LJSpeech), lo que limita su alcance pero simplifica su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo distribuye el modelo empaquetado) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-to-speech |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial multiple durante el entrenamiento. El modelo genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado en tiempo de inferencia, lo que reduce la latencia y simplifica el pipeline.

El modelo original fue entrenado por Rhasspy sobre el corpus LJSpeech, un conjunto de datos de dominio publico compuesto por grabaciones de una unica hablante femenina en ingles estadounidense (aproximadamente 24 horas de audio). La variante "high" corresponde a la configuracion de mayor calidad de Piper para esta voz. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que estos datos no aparecen en la model card proporcionada. El texto de entrada se procesa mediante espeak-ng (o el port espyak) para obtener fonemas en alfabeto IPA, que constituyen la entrada real del modelo.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (en-US), con salida en formato WAV.
- Conversion texto-a-fonemas mediante espeak-ng o espyak, con normalizacion de texto a cargo de la libreria scriptconv.
- Generacion de audio de calidad "high" segun la clasificacion de Piper, adecuada para lectura de frases y parrafos.
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx, configurable en mycroft.conf.
- Ejecucion en navegador mediante phoonnx.js, con demo en vivo disponible.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje: es exclusivamente un modelo TTS.
- No soporta vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada a un unico idioma (en-US) y una unica voz.

## Casos de uso

- Asistentes de voz embebidos: el modelo puede integrarse en dispositivos con recursos limitados (Raspberry Pi, routers, altavoces inteligentes) gracias a su formato ONNX y su tamano reducido, generando respuestas habladas en ingles sin conexion a internet.

- Lectura de notificaciones y alertas: en sistemas de monitorizacion o domotica, el modelo puede convertir mensajes de texto en audio para alertas por voz, con latencia baja al no requerir GPU.

- Accesibilidad para personas con discapacidad visual: integrado en lectores de pantalla o aplicaciones de escritorio, permite leer en voz alta contenido en ingles estadounidense de forma local y gratuita.

- Pruebas y desarrollo de pipelines TTS: al ser un modelo empaquetado para phoonnx, sirve como referencia para validar integraciones de TTS en Python antes de desplegar voces en produccion.

- Integracion en OVOS: el plugin ovos-tts-plugin-phoonnx permite seleccionar esta voz en la configuracion de Mycroft/OVOS, habilitando respuestas habladas en asistentes de codigo abierto.

- Generacion de audiolibros o contenido narrado en ingles: para textos largos en en-US, el modelo puede sintetizar parrafos de forma secuencial, aunque la calidad y naturalidad dependen de la variante "high" de Piper.

- Demos web de TTS: mediante phoonnx.js, el modelo puede ejecutarse en el navegador para demostraciones interactivas de sintesis de voz sin backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la mayoria de despliegues; el modelo ONNX de 0,1 GB puede ejecutarse en CPU. En GPU, el consumo de memoria es minimo (inferior a 1 GB en la mayoria de configuraciones).
- GPU recomendadas: no se requiere GPU. Cualquier GPU con soporte ONNX Runtime (por ejemplo, GTX 1060 o superior) puede acelerar la inferencia, pero no es necesaria.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna, e incluso en CPU sin aceleracion.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), OVOS mediante ovos-tts-plugin-phoonnx. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS VITS.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un modelo VITS de 0,1 GB, se espera inferencia en tiempo real o cercano en CPU moderna, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Tamano repo | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-piper_en_US-ljspeech-high (este) | VITS | en-US | MIT | ONNX | 0,1 GB | Hugging Face, phoonnx, OVOS |
| Otras voces Piper en_US (low/medium) | VITS | en-US | MIT | ONNX | menor | rhasspy/piper-voices |
| Coqui TTS (modelos VITS) | VITS / Tacotron | multi | MPL-2.0 / otras | varios | variable | Coqui TTS |
| Kokoro TTS | StyleTTS2 | multi | Apache-2.0 | ONNX/PyTorch | variable | Hugging Face |

La comparativa se limita a categorias generales, ya que no se dispone de datos de rendimiento comparativos en la informacion proporcionada. La principal ventaja de este modelo frente a alternativas es su licencia MIT, su formato ONNX ligero y su integracion directa en phoonnx y OVOS; su principal limitacion es el soporte de un unico idioma y una unica voz.

## Limitaciones y advertencias

- Modelo monoidioma (en-US) y monovoz (LJSpeech): no soporta otros idiomas ni cambio de hablante.
- Dependencia de espeak-ng o espyak para la fonemizacion: si no se instala, el modelo no puede procesar texto; ademas, algunos fonemas de espyak difieren de espeak-ng y pueden producir palabras mal pronunciadas.
- Riesgo de pronunciacion incorrecta en palabras fuera del dominio de LJSpeech (nombres propios, terminos tecnicos, siglas) debido a la fonemizacion automatica.
- No es un modelo de lenguaje: no razona, no responde preguntas ni mantiene conversaciones; solo sintetiza voz.
- La licencia MIT del upstream se declara en la model card de rhasspy/piper-voices; se recomienda verificar los terminos del corpus LJSpeech para uso comercial, aunque LJSpeech es de dominio publico.
- Alucinacion no aplica en el sentido de modelos de lenguaje, pero puede generar audio defectuoso o silencios ante entradas anomalas o texto muy largo.
- El repositorio tiene solo 115 descargas y 0 likes, lo que indica poca validacion comunitaria; conviene probar exhaustivamente antes de usarlo en produccion.
- No se dispone de informacion sobre cuantizaciones alternativas ni sobre el numero exacto de parametros, lo que dificulta estimar con precision el rendimiento en hardware muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-piper_en_US-ljspeech-high
- Repositorio upstream (rhasspy/piper-voices, en_US/ljspeech/high): https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_US/ljspeech/high
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
