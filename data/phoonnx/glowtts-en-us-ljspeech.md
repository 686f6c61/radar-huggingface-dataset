# Phoonnx/glowtts-en-us-ljspeech

## Resumen

GlowTTS en-US LJSpeech es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte texto en ingles estadounidense, representado como fonemas gruut en alfabeto IPA, en un espectrograma que posteriormente se transforma en audio mediante el vocoder HiFi-GAN multi-VCTK small.

El modelo resuelve el problema de la sintesis de voz local y ligera: con un tamano de repositorio de aproximadamente 0,1 GB, esta pensado para ejecutarse en entornos con recursos limitados, como asistentes de voz embebidos, sistemas domoticos o el ecosistema OVOS (Open Voice OS). No es un modelo de lenguaje generativo, sino un componente acustico especializado dentro de un pipeline TTS completo.

Su relevancia actual radica en su integracion con phoonnx y scriptconv, que gestionan la normalizacion de texto, la fonemizacion y la descarga automatica del vocoder. Al estar exportado a ONNX, puede ejecutarse sin dependencias de frameworks de deep learning pesados, lo que facilita su despliegue en produccion y en dispositivos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico generativo basado en flujos normalizadores) con vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX) |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | other (sin licencia registrada; consultar la release upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder asociado | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis de voz que combina flujos normalizadores (normalizing flows) con un mecanismo de alineamiento monotono y dinamico, lo que permite generar espectrogramas a partir de secuencias de fonemas sin necesidad de un alineador externo entrenado por separado. El modelo original fue entrenado por Rhasspy sobre el corpus LJSpeech, un conjunto de audio en ingles estadounidense de una unica hablante, y distribuido como parte de las releases de Larynx v1.0.

La version empaquetada por Phoonnx no incluye el vocoder en el mismo repositorio: el espectrograma generado por Glow-TTS se convierte en audio mediante el vocoder HiFi-GAN multi-VCTK small, que phoonnx descarga automaticamente junto con la voz. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion del dataset mas alla de LJSpeech ni sobre el uso de tecnicas de RLHF o DPO, que no aplican a este tipo de modelo acustico.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, con salida en formato WAV.
- Conversion de texto a fonemas mediante el fonemizador gruut de scriptconv (alfabeto IPA).
- Generacion de espectrogramas que se transforman en audio mediante el vocoder HiFi-GAN integrado en el pipeline de phoonnx.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion local en formato ONNX, sin necesidad de GPU para inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni vision: es un modelo exclusivamente acustico.
- Capacidad multilingue limitada al ingles estadounidense.

## Casos de uso

- Asistentes de voz embebidos: el modelo puede integrarse en dispositivos con recursos limitados gracias a su tamano reducido (0,1 GB) y a su formato ONNX, generando respuestas habladas en ingles estadounidense sin conexion a servicios en la nube.
- Sistemas domoticos con OVOS: mediante el plugin `ovos-tts-plugin-phoonnx`, se selecciona la voz `larynx/en-us-ljspeech-glow_tts` en `mycroft.conf` para que el asistente sintetice respuestas de voz de forma local.
- Lectura de notificaciones y alertas: el modelo puede convertir mensajes cortos de sistema en audio para aplicaciones de monitorizacion o paneles de control que requieran avisos hablados.
- Accesibilidad: sintesis de texto a voz para aplicaciones de lectura de pantalla o asistencia a personas con discapacidad visual, siempre que el contenido este en ingles estadounidense.
- Prototipado de pipelines TTS: al ser un modelo ligero y facil de instalar via pip, sirve para validar arquitecturas de sintesis antes de migrar a modelos de mayor calidad.
- Generacion de audio para pruebas automatizadas: util para crear ficheros WAV de referencia en tests de integracion de sistemas de voz, dado su bajo coste computacional.
- Kioscos y terminales de informacion: sintesis de mensajes pregrabados o dinamicos en entornos con hardware modesto, sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ejecutarse en ONNX y con un repositorio de 0,1 GB, es probable que funcione en CPU, aunque no se especifican requisitos oficiales.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecucion local y no requiere GPU dedicada.
- Compatibilidad con GPU de consumo: no confirmada, pero el tamano reducido sugiere que cabria en cualquier GPU de consumo si se optara por aceleracion.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Contexto / notas |
|---|---|---|---|---|---|
| GlowTTS en-US LJSpeech (este modelo) | Glow-TTS + HiFi-GAN | en-US | ONNX | other | Empaquetado para phoonnx, 0,1 GB |
| Otros modelos Glow-TTS de la coleccion Phoonnx | Glow-TTS + vocoder | segun voz | ONNX | variable | Misma libreria, distintas voces e idiomas |
| Modelos TTS de Rhasspy Larynx v1.0 | Glow-TTS / otros | varios | varios | variable | Origen upstream de este modelo |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense; no es multilingue.
- La licencia figura como "other" y no hay licencia registrada para este empaquetado; es imprescindible revisar la release upstream de Rhasspy antes de cualquier uso comercial.
- Al ser un modelo entrenado sobre LJSpeech (una unica hablante), la voz generada esta limitada a esa identidad vocal y puede presentar sesgos de pronunciacion propios del corpus.
- Riesgo de errores de pronunciacion en palabras fuera del vocabulario o en textos no normalizados correctamente; depende de la calidad de la fonemizacion de gruut.
- No es un modelo de lenguaje: no razona, no sigue instrucciones complejas ni genera texto; solo sintetiza audio a partir de fonemas.
- No se dispone de informacion sobre latencia, calidad perceptual (MOS) ni pruebas de robustez en produccion.
- El vocoder se descarga por separado; en entornos sin red o con proxies restrictivos puede requerir configuracion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-ljspeech
- Release upstream de Rhasspy Larynx v1.0: https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_ljspeech-glow_tts.tar.gz
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
