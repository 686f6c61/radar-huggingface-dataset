# Phoonnx/vits-hf_community_kirys79_piper_italiano_it_IT-aurora-medium

## Resumen

El modelo `vits-hf_community_kirys79_piper_italiano_it_IT-aurora-medium` es un modelo de sintesis de voz (text-to-speech) de arquitectura VITS, desarrollado originalmente por kirys79 y empaquetado por Phoonnx para su libreria ONNX de TTS. Convierte texto en italiano (variedad `it-IT`) en audio, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA. Su proposito es ofrecer una voz italiana de calidad media lista para integrarse en aplicaciones de sintesis de voz mediante ONNX Runtime, sin dependencias de frameworks de deep learning pesados.

El modelo deriva del proyecto upstream `kirys79/piper_italiano`, concretamente de la voz Aurora, y ha sido reempaquetado en formato ONNX para su uso con la libreria phoonnx y su plugin para OVOS (OpenVoiceOS). Esto lo hace relevante para desarrolladores que construyen asistentes de voz o sistemas de lectura en italiano sobre infraestructura ligera y desplegable en CPU.

Se trata de un modelo de tamano reducido (el repositorio ocupa aproximadamente 0,1 GB), lo que sugiere un modelo compacto orientado a inferencia rapida y despliegue en dispositivos con recursos limitados. La licencia es CC-BY-4.0, permisiva para uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo no detalla variantes) |
| Idiomas soportados | italiano (`it-IT`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en normalizing flows y un discriminador adversarial entrenado con perdidas de dominio temporal y espectral, junto con un modelo de duracion estocastica. Esta diseno permite generar audio de forma directa desde texto sin necesidad de un vocoder externo, lo que reduce la latencia y simplifica el despliegue.

El modelo fue entrenado originalmente por kirys79 dentro del proyecto `piper_italiano` (voz Aurora) y posteriormente exportado a ONNX por Phoonnx. No se dispone de informacion sobre el numero de tokens de audio, la composicion del dataset de entrenamiento ni sobre el uso de tecnicas de RLHF o DPO, ya que la model card no lo detalla. La entrada de texto se procesa mediante espeak-ng para obtener fonemas IPA, que alimentan el modelo.

## Capacidades

- Sintesis de voz en italiano (`it-IT`) a partir de texto plano.
- Generacion de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Normalizacion de texto y conversion a fonemas mediante la libreria scriptconv (extra `scriptconv[espeak]`).
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador a traves de phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente TTS.
- No dispone de modo thinking ni capacidades multilingues mas alla del italiano.

## Casos de uso

- Lectura de articulos y documentos en italiano: el modelo convierte texto plano en audio WAV, adecuado para sistemas de lectura por voz o accesibilidad en aplicaciones web y moviles.
- Asistentes de voz para OVOS: integrado mediante `ovos-tts-plugin-phoonnx`, permite dotar a un asistente domotico de una voz italiana sin depender de servicios en la nube.
- Sintesis de voz en el navegador: con phoonnx.js se puede generar audio en cliente para aplicaciones web que necesiten leer contenido en italiano sin enviar texto a un servidor.
- Generacion de audiolibros o podcasts automatizados: al ser un modelo ligero en ONNX, se puede ejecutar en lote sobre grandes volumenes de texto en CPU.
- Sistemas de navegacion o anuncios por voz en italiano: la baja latencia esperada de un modelo VITS compacto lo hace apto para avisos en tiempo real.
- Prototipado rapido de interfaces de voz: la instalacion via `pip install --pre phoonnx` y la API sencilla permiten integrar TTS italiano en pocas lineas de codigo.
- Pruebas de accesibilidad en aplicaciones italianas: permite generar audio de referencia para validar interfaces de lectura en italiano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo ONNX de ~0,1 GB, es probable que quepa en memoria de CPU sin GPU dedicada, pero no se confirma en la model card.
- GPU recomendadas: no disponible. Por el tamano del repositorio, es esperable que funcione en CPU y en GPU de gama baja, pero no hay datos oficiales.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repositorio, aunque no se especifica.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, phoonnx.js en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput: no disponibles.
- Dependencia externa: es necesario instalar espeak-ng (`apt install espeak-ng`) o el extra `phoonnx[espeak]` para la fonemizacion.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-hf_community_kirys79_piper_italiano_it_IT-aurora-medium | VITS | it-IT | ONNX | CC-BY-4.0 | Hugging Face (Phoonnx) |
| kirys79/piper_italiano (Aurora, upstream) | VITS | it-IT | Piper | CC-BY-4.0 (segun upstream) | Hugging Face (kirys79) |
| Otros modelos VITS de la coleccion Phoonnx | VITS | varios | ONNX | variable | Hugging Face (coleccion VITS de Phoonnx) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta italiano (`it-IT`); no es multilingue.
- Requiere espeak-ng para la fonemizacion; con el port espyak algunas palabras pueden pronunciarse incorrectamente, segun advierte la model card.
- No se han publicado datos de sesgos, calidad subjetiva (MOS) ni evaluaciones objetivas.
- Riesgo de alucinacion no aplica en el sentido de texto generado, pero si puede producir pronunciaciones erroneas en palabras fuera del dominio de entrenamiento.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es necesario citar al autor original (kirys79) y respetar los terminos del upstream.
- Al ser un modelo empaquetado por un tercero (Phoonnx), la calidad final depende del empaquetado ONNX y de la version de phoonnx utilizada.
- No hay informacion sobre el dataset de entrenamiento ni sobre posibles sesgos de voz (genero, acento, edad).
- El numero de descargas (91) y likes (0) sugiere una adopcion limitada; conviene validar la calidad antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_kirys79_piper_italiano_it_IT-aurora-medium
- Upstream (kirys79/piper_italiano, voz Aurora): https://huggingface.co/kirys79/piper_italiano/tree/main/Aurora
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
