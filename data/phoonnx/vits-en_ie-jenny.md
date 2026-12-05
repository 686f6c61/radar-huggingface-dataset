# Phoonnx/vits-en_ie-jenny

## Resumen

Phoonnx/vits-en_ie-jenny es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado en formato ONNX para su uso con la libreria phoonnx. El modelo original procede de agentvibe y forma parte del repositorio agentvibes/piper-custom-voices; el empaquetado y la distribucion corren a cargo de Phoonnx, que mantiene una coleccion de voces VITS listas para ejecutar en Python y en el ecosistema OVOS.

Se trata de una voz concreta (jenny) para ingles de Irlanda (en-IE), no de un modelo de lenguaje generativo. Su funcion es convertir texto en audio inteligible a partir de fonemas generados por espeak-ng en alfabeto IPA, lo que la hace adecuada para asistentes de voz, lectores de pantalla y sistemas de respuesta por voz. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja el tamano compacto tipico de los modelos VITS frente a los sistemas TTS neuronales de mayor escala.

Por su licencia Apache 2.0 y su formato ONNX, el modelo es relevante para proyectos que necesitan una voz ligera, ejecutable localmente y sin dependencias de servicios en la nube. La integracion con phoonnx y con el plugin ovos-tts-plugin-phoonnx permite desplegarla en asistentes de voz basados en OpenVoiceOS con una configuracion minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por fonemas) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | ingles de Irlanda (en-IE) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un sistema de sintesis de voz neuronal de extremo a extremo que combina un codificador de texto, un decodificador generativo y un discriminador adversarial en el entrenamiento. VITS emplea inferencia variacional para modelar la distribucion acustica y genera la forma de onda directamente, sin necesidad de un vocoder separado. Esta orientacion prioriza la calidad perceptual y la naturalidad del habla frente a la simplicidad de los sistemas concatenativos.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino especifico. El autor original es agentvibe, y el modelo se distribuye empaquetado para phoonnx. La entrada de texto se procesa mediante espeak-ng, que convierte el texto en fonemas en alfabeto IPA; el modelo consume esos fonemas, no texto crudo, lo que implica que la calidad de la fonemizacion afecta directamente a la pronunciacion.

## Capacidades

- Sintesis de voz a partir de texto en ingles de Irlanda (en-IE).
- Generacion de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Entrada basada en fonemas IPA generados por espeak-ng.
- Integracion con OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante phoonnx.js con entrada espeak o unicode.
- No incluye capacidades de razonamiento, codigo, vision ni tool calling, al ser un modelo exclusivamente TTS.

## Casos de uso

- Asistentes de voz locales: el modelo puede integrarse en OVOS configurando el plugin `ovos-tts-plugin-phoonnx` y seleccionando la voz `piper_community/agentvibe/en-IE_jenny`, lo que permite respuestas habladas sin conexion a servicios externos.
- Lectura de contenido en ingles irlandes: util para convertir articulos, notificaciones o mensajes en audio con una voz especifica de esa variante regional, adecuada para aplicaciones dirigidas a usuarios irlandeses.
- Sistemas de accesibilidad: lectura en voz alta de texto en pantalla para personas con discapacidad visual, aprovechando el formato ONNX ligero y la ejecucion local.
- Automatizacion de avisos y alertas: generacion de mensajes de voz pregrabados o dinamicos en entornos de domotica, con bajo coste computacional.
- Pruebas y desarrollo de pipelines TTS: el modelo sirve como voz de referencia para validar integraciones con phoonnx y scriptconv antes de desplegar otras voces de la coleccion.
- Demos web interactivas: mediante phoonnx.js se puede ofrecer sintesis en el navegador con la demo publica de TigreGotico, sin backend dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0,1 GB) se trata de un modelo muy ligero, apto para CPU.
- GPU recomendadas: no disponible; al ser un modelo ONNX de baja huella, no requiere GPU dedicada.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer e incluso en CPU, aunque no se aportan cifras oficiales.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vits-en_ie-jenny | VITS | en-IE | ONNX | Apache 2.0 | Hugging Face, phoonnx |
| Otras voces VITS de la coleccion Phoonnx | VITS | varios | ONNX | segun modelo | Hugging Face, phoonnx |
| agentvibes/piper-custom-voices (origen) | VITS | varios | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo limitado a sintesis de voz en ingles de Irlanda; no soporta otros idiomas ni tareas de lenguaje.
- La calidad de pronunciacion depende de espeak-ng; con el port espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Requiere instalar espeak-ng o el extra `phoonnx[espeak]` para el front end de fonemas.
- No se han publicado datos de sesgos, alucinacion acustica ni evaluaciones de calidad subjetiva (MOS).
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del repositorio upstream agentvibes/piper-custom-voices antes de uso comercial.
- El numero de descargas (117) y la ausencia de likes sugieren una adopcion limitada; no hay evidencia de validacion extensa en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_ie-jenny
- Repositorio upstream: https://huggingface.co/agentvibes/piper-custom-voices
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
