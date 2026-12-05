# Phoonnx/vits-tdt_tl-joao

## Resumen

vits-tdt_tl-joao es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo original procede de raphaelmerx, concretamente de su coleccion de voces Piper (raphaelmerx/piper-voices), y ha sido reconvertido al formato ONNX para su uso con la libreria phoonnx, que lo ejecuta tanto en Python como en el ecosistema OVOS (Open Voice OS).

El modelo esta especializado en la variante linguistica `tdt-TL`, que corresponde al tetun (tdt) en su variante TL, un idioma hablado principalmente en Timor Oriental. La entrada de texto no es texto plano directo, sino fonemas IPA generados mediante espeak-ng, lo que implica que el pipeline de inferencia requiere un front-end de fonemizacion antes de alimentar la red neuronal.

La relevancia de este modelo radica en su caracter de recurso de bajo nivel para lenguas de bajos recursos: el tetun tiene muy pocos sistemas TTS disponibles, y esta voz permite integrar sintesis en aplicaciones de accesibilidad, asistentes de voz o sistemas de lectura para hablantes de esta lengua. El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia MIT, lo que facilita su adopcion en proyectos comerciales y de codigo abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | tdt-TL (tetun, variante TL) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,1 GB |
| Entrada de texto | Fonemas espeak-ng en alfabeto IPA |
| Pipeline | text-to-speech |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en normalizing flows y un discriminador adversarial entrenado con perdidas GAN, junto con un modelado de duracion y alineamiento monotono. Este diseno permite generar audio de forma directa a partir de fonemas sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el despliegue. El modelo concreto corresponde a la variante "medium" de la voz joao dentro de la coleccion Piper de raphaelmerx.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (habitualmente no aplicables a modelos TTS). El entrenamiento original fue realizado por raphaelmerx; Phoonnx unicamente ha realizado el empaquetado y la conversion a ONNX. La innovacion tecnica principal en este empaquetado es la integracion con el front-end de fonemizacion espeak-ng a traves de la libreria scriptconv, que normaliza el texto y lo convierte a fonemas IPA antes de la inferencia.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de fonemas IPA en tetun (tdt-TL).
- Generacion de audio en formato WAV mediante la API de phoonnx (`voice.synthesize_wav`).
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador a traves de phoonnx.js (con entrada espeak o unicode).
- Fonemizacion mediante espeak-ng o mediante el port espyak incluido en el extra `phoonnx[espeak]`.
- No soporta tool calling, agentes, razonamiento multi-paso ni vision; es exclusivamente un modelo TTS.
- Capacidad multilingue limitada al idioma para el que fue entrenado (tdt-TL).

## Casos de uso

- Lectura por voz para personas con discapacidad visual: el modelo permite convertir texto en tetun a audio inteligible, integrándose en lectores de pantalla o aplicaciones de accesibilidad mediante la API de phoonnx y el plugin de OVOS.
- Asistentes de voz en Open Voice OS: al instalarse como plugin `ovos-tts-plugin-phoonnx`, permite que un asistente domotico responda en tetun, seleccionando la voz en `mycroft.conf` sin desarrollo adicional.
- Locucion automatica de contenidos educativos: escuelas y organismos de Timor Oriental pueden generar narraciones de materiales didacticos en tetun de forma automatizada, reduciendo costes de grabacion.
- Sistemas de anuncios publicos y senaletica hablada: integracion en paneles o altavoces que reproducen mensajes en tetun a partir de texto dinamico, usando la sintesis WAV de baja latencia del modelo.
- Aplicaciones web de sintesis en el navegador: mediante phoonnx.js, se puede ofrecer TTS en tetun del lado del cliente sin enviar texto a un servidor, util para privacidad y para conexiones lentas.
- Preservacion linguistica y corpus orales: el modelo facilita la generacion de audio de referencia en tetun para proyectos de documentacion linguistica o para aumentar datasets de ASR con datos sinteticos.
- Prototipado rapido de interfaces conversacionales: gracias a la licencia MIT y al formato ONNX, equipos de desarrollo pueden incorporar la voz en demos y pruebas de concepto sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,1 GB, por lo que el modelo cabe holgadamente en cualquier GPU consumer moderna e incluso puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre es suficiente; no se requiere A100 ni H100. Una RTX 3060 o superior ofrece margen de sobra.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales, asi como en CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, phoonnx.js en navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-tdt_tl-joao (este) | VITS | tdt-TL | ONNX | MIT | Hugging Face (Phoonnx) |
| raphaelmerx/piper-voices tdt/tdt_TL/joao/medium | VITS | tdt-TL | Piper (ONNX) | no disponible | Hugging Face (raphaelmerx) |
| Otras voces VITS de la coleccion Phoonnx | VITS | varios | ONNX | MIT (segun coleccion) | Hugging Face (Phoonnx) |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la informacion proporcionada, por lo que la comparativa se limita a parametros estructurales y de disponibilidad.

## Limitaciones y advertencias

- El modelo solo sintetiza voz en tetun (tdt-TL); no es multilingue y producira resultados incorrectos con texto en otros idiomas.
- Requiere un front-end de fonemizacion espeak-ng; sin el instalado, la inferencia falla o produce fonemas incorrectos. El port espyak puede generar diferencias foneticas y palabras mal pronunciadas.
- Riesgo de alucinacion no aplica en el sentido textual, pero si puede haber artefactos acusticos, prosodia incorrecta o pronunciacion erronea en palabras fuera del dominio de entrenamiento.
- No se dispone de informacion sobre sesgos de generacion (por ejemplo, sesgos de genero o de variedad dialectal dentro del tetun).
- La licencia es MIT, lo que permite uso comercial, pero la model card indica que "the upstream release states its terms", por lo que conviene verificar las condiciones del repositorio original de raphaelmerx antes de un despliegue comercial.
- Al ser un modelo de 0,1 GB y variante "medium", la calidad de voz sera inferior a la de modelos TTS de mayor tamano; es adecuado para aplicaciones de bajo consumo pero no para locucion profesional de alta fidelidad.
- No soporta control de emocion, estilo ni hablante multiple; es una voz unica.
- La fecha de creacion del repositorio (2026-11-14) y la de actualizacion (2026-11-25) deben tratarse con cautela si se compara con el estado actual del ecosistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-tdt_tl-joao
- Repositorio upstream (Piper voices de raphaelmerx): https://huggingface.co/raphaelmerx/piper-voices/tree/main/tdt/tdt_TL/joao/medium
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
