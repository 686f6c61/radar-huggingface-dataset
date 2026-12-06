# Phoonnx/glowtts-en-us-mary_ann

## Resumen

`Phoonnx/glowtts-en-us-mary_ann` es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, originalmente desarrollado por Rhasspy dentro del proyecto Larynx y reempaquetado en formato ONNX por Phoonnx para su uso con la libreria de inferencia `phoonnx`. El modelo genera espectrogramas a partir de fonemas IPA del alfabeto gruut y delega la sintesis de forma de onda en el vocoder `hifigan-multi-vctk-small`, tambien distribuido por Phoonnx.

Se trata de una voz concreta en ingles estadounidense (`en-US`, identificada como `mary_ann`) dentro del catalogo de voces Larynx. No es un modelo de lenguaje generalista ni un sistema de razonamiento: es un componente acustico especializado, de tamano reducido (el repositorio ocupa aproximadamente 0,1 GB) y pensado para integrarse en asistentes de voz y pipelines de TTS ligeros.

Su relevancia actual radica en su empaquetado ONNX y su integracion con el ecosistema OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`, lo que permite desplegar sintesis neuronal en entornos con recursos limitados y sin dependencia de frameworks de deep learning pesados. La licencia no esta claramente registrada en el repositorio, lo que obliga a verificar el release original de Larynx antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico normalizing flow) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por frase en fonemas) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes) |
| Idiomas soportados | ingles estadounidense (`en-US`) |
| Licencia | `other` (sin licencia registrada; consultar upstream Larynx) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis neuronal que combina un encoder Transformer con un bloque de normalizing flows (Glow) para modelar la alineacion entre fonemas y frames de espectrograma de forma monotona y sin necesidad de un alineador externo. La salida del modelo acustico es un espectrograma mel que posteriormente se convierte en audio mediante el vocoder HiFi-GAN (`hifigan-multi-vctk-small`), un generador adversarial entrenado sobre el corpus multi-hablante VCTK.

El modelo original fue entrenado por Rhasspy como parte de Larynx v1.0 sobre la voz `mary_ann` en ingles estadounidense. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o fine-tuning especifico. La innovacion practica de este reempaquetado es la conversion a ONNX, que elimina la dependencia de PyTorch en tiempo de inferencia y facilita el despliegue embebido.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, con salida en fichero WAV.
- Conversion de texto a fonemas IPA mediante el fonemizador gruut (`GruutPhonemizer` de `scriptconv`), con normalizacion de texto previa.
- Generacion de espectrogramas mel y sintesis de forma de onda mediante el vocoder HiFi-GAN asociado.
- Integracion como plugin TTS en OVOS/Mycroft (`ovos-tts-plugin-phoonnx`).
- Ejecucion en ONNX Runtime, sin requerir GPU ni framework de deep learning completo.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada.

## Casos de uso

- Asistentes de voz embebidos: el modelo se integra como modulo TTS en OVOS/Mycroft mediante configuracion en `mycroft.conf`, permitiendo respuestas habladas en ingles en dispositivos de bajos recursos gracias a su formato ONNX y su tamano reducido.
- Sintesis por lotes de audiolibros o avisos: al aceptar texto por frase y generar WAV directamente, se puede usar en scripts de pre-generacion de locuciones para sistemas de megafonia o contenidos pregrabados.
- Prototipado de interfaces conversacionales: desarrolladores que necesiten una voz en `en-US` para validar un flujo de dialogo pueden cargar la voz con `TTSModelManager` y sintetizar en pocas lineas de Python.
- Sistemas de accesibilidad: lectura en voz alta de notificaciones o contenido textual en aplicaciones de escritorio o domotica, donde el coste computacional de un TTS neuronal completo seria excesivo.
- Pipelines de datos de voz: generacion de utterances sinteticas en ingles para aumentar datasets de entrenamiento de ASR o para pruebas de regresion de sistemas de reconocimiento.
- Despliegue en contenedores ligeros: al no requerir PyTorch, el modelo cabe en imagenes Docker minimas con ONNX Runtime, util para servicios de TTS en el borde (edge computing).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que la huella en memoria es muy reducida y probablemente inferior a 1 GB en CPU.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime.
- Cabe en GPU de consumo: si, aunque no es necesario; funciona en CPU.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft, y ONNX Runtime directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Phoonnx/glowtts-en-us-mary_ann | Glow-TTS + HiFi-GAN | en-US | ONNX | other (sin registrar) | Voz Larynx reempaquetada, ligera |
| Otras voces Larynx (p. ej. `en-us-*`) | Glow-TTS + HiFi-GAN | en-US y otros | ONNX / tar | otras | Mismo pipeline, distintas voces |
| Piper TTS | VITS | Multiidioma | ONNX | MIT | Alternativa moderna, mas voces y mejor calidad percibida |
| Coqui TTS (XTTS) | VITS/autoregresivo | Multiidioma | PyTorch | MPL/CPML | Mayor calidad y clonacion, pero mas pesado |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense; no hay capacidades multilingues.
- La licencia figura como `other` sin texto registrado; es imprescindible verificar el release original de Larynx antes de un uso comercial.
- El modelo no incluye el vocoder en el mismo repositorio: depende de `hifigan-multi-vctk-small`, que phoonnx descarga por separado.
- Requiere el fonemizador gruut y la libreria `scriptconv` con el extra correspondiente; sin ellos la entrada de texto no se procesa correctamente.
- Al ser un modelo acustico de voz unica, no permite clonacion ni control de estilo mas alla de la entonacion implicita.
- Riesgo de artefactos y pronunciacion incorrecta en palabras fuera del dominio o en siglas no normalizadas por el front-end.
- No apto para tareas de razonamiento, codigo, vision ni agentes; su unico pipeline es `text-to-speech`.
- El repositorio tiene muy pocas descargas (87) y ningun like, lo que sugiere escasa validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-mary_ann
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Release original Larynx v1.0: https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_mary_ann-glow_tts.tar.gz
