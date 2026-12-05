# Phoonnx/vits-bg_bg-cv

## Resumen

Phoonnx/vits-bg_bg-cv es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Coqui y empaquetado por Phoonnx para su libreria de inferencia ONNX. El modelo convierte texto en búlgaro (bg-BG) a audio, empleando una entrada basada en grafemas (caracteres del texto) en lugar de fonemas, lo que simplifica el front-end de procesamiento. El repositorio ocupa aproximadamente 0,1 GB y esta disponible bajo licencia BSD-3-Clause.

La relevancia de este modelo radica en su naturaleza ligera y su formato ONNX, que facilita el despliegue en entornos de produccion y en dispositivos con recursos limitados, ademas de su integracion con el ecosistema OVOS (Open Voice OS) mediante el plugin `ovos-tts-plugin-phoonnx`. Al estar empaquetado especificamente para la libreria phoonnx, el modelo puede ejecutarse tanto en Python como en asistentes de voz basados en OVOS.

No se dispone de informacion publica sobre el numero de parametros, la longitud de contexto ni los detalles del dataset de entrenamiento mas alla de que proviene de Common Voice para el búlgaro. La model card se limita a documentar el uso y el front-end de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX, cuantizacion no especificada) |
| Idiomas soportados | búlgaro (bg-BG) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,1 GB |
| Entrada de texto | grafemas (caracteres del texto) |
| Autor original | Coqui |
| Empaquetador | Phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial para el entrenamiento. Este enfoque permite generar audio de forma directa a partir del texto sin necesidad de un vocoder externo, produciendo waveforms de forma condicional. La variante empaquetada aqui utiliza una entrada basada en grafemas, gestionada por `GraphemePhonemizer` de la libreria scriptconv, lo que evita la necesidad de un diccionario fonetico especifico para el búlgaro.

El modelo original fue entrenado por Coqui y distribuido en la release v0.8.0 de su toolkit TTS. Segun la model card, los datos provienen de Common Voice para búlgaro (bg-BG), aunque no se especifica el numero de horas de audio, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en TTS clasico). No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en búlgaro.
- Generacion de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Procesamiento de texto basado en grafemas, sin necesidad de fonemizacion previa especifica.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en formato ONNX, compatible con entornos Python y potencialmente con otros runtimes ONNX.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo thinking (es un modelo TTS puro).
- Capacidad multilingue limitada exclusivamente al búlgaro.

## Casos de uso

- Asistentes de voz en búlgaro sobre OVOS: el modelo se integra mediante el plugin `ovos-tts-plugin-phoonnx` y permite dotar de voz a asistentes locales configurando la voz `coqui/bg-cv-vits` en `mycroft.conf`.
- Lectura de textos y articulos en búlgaro: sintesis de contenido textual a audio para aplicaciones de accesibilidad o consumo de contenido.
- Sistemas de anuncios automatizados: generacion de mensajes de voz dinamicos en búlgaro para aplicaciones de domotica, transporte o comercio.
- Prototipado rapido de interfaces de voz: al ser un modelo ligero (0,1 GB) en ONNX, permite iterar rapidamente en el desarrollo de productos de voz sin infraestructura pesada.
- Generacion de audiolibros o podcasts automatizados en búlgaro: sintesis por lotes de texto largo mediante la API de phoonnx.
- Integracion en pipelines de CI/CD para pruebas de voz: el formato ONNX y el reducido tamano facilitan su inclusion en entornos de integracion continua para validar funcionalidades de TTS.
- Educacion y aprendizaje de idiomas: generacion de pronunciaciones en búlgaro para aplicaciones de aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0,1 GB, por lo que la huella de memoria es reducida.
- GPU recomendadas: no disponible; al ser un modelo pequeno en ONNX, probablemente funciona en CPU y en GPUs consumer, pero no se especifica.
- Cabe en GPU consumer: muy probablemente si, dado el reducido tamano, aunque no se confirma en la documentacion.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, runtime ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Formato | Tamano |
|---|---|---|---|---|---|---|
| Phoonnx/vits-bg_bg-cv | VITS | bg-BG | no disponible | BSD-3-Clause | ONNX | 0,1 GB |
| Coqui TTS vits-bg-cv (upstream) | VITS | bg-BG | no disponible | BSD-3-Clause | PyTorch | no disponible |
| Otros modelos VITS de Phoonnx | VITS | varios | no disponible | BSD-3-Clause | ONNX | variable |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta búlgaro (bg-BG); no es multilingue.
- Al ser un modelo TTS, no realiza razonamiento, codigo ni tool calling.
- No se documentan sesgos especificos, pero al entrenarse con Common Voice puede heredar sesgos de representacion del corpus (genero, edad, acento).
- Riesgo de alucinacion en el sentido de pronunciacion incorrecta o unnatural para palabras fuera del vocabulario o nombres propios.
- La licencia BSD-3-Clause permite uso comercial, pero se recomienda verificar los terminos del dataset Common Voice subyacente.
- No se especifican limitaciones de longitud de texto de entrada; la sintesis se realiza por frases.
- El modelo depende de la libreria phoonnx (en estado pre-release, `pip install --pre phoonnx`), lo que puede implicar inestabilidad en produccion.
- No hay informacion sobre calidad subjetiva (MOS) ni sobre robustez ante ruido o texto mal formateado.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-bg_bg-cv
- Upstream (Coqui TTS v0.8.0): https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--bg--cv--vits.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
