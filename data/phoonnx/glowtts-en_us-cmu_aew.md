# Phoonnx/glowtts-en_us-cmu_aew

## Resumen

Glow-TTS en_us-cmu_aew es un modelo de sintesis de voz (text-to-speech) del tipo Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. Convierte texto en ingles estadounidense en un espectrograma mel, que posteriormente es convertido en audio por el vocoder HiFi-GAN multi-VCTK small. El modelo forma parte de la coleccion de voces Glow-TTS que Phoonnx distribuye para su ecosistema de TTS en Python y en OVOS (Open Voice OS).

El modelo resuelve el problema de la sintesis de voz local y ligera: al estar empaquetado en ONNX y ocupar apenas 0,1 GB en el repositorio, puede ejecutarse en entornos con recursos limitados sin depender de servicios en la nube. La entrada de texto no es texto plano directo, sino fonemas IPA generados por el fonemizador gruut a traves de la libreria scriptconv, lo que aporta control sobre la pronunciacion.

Es relevante para desarrolladores que necesitan un componente TTS integrable en asistentes de voz, sistemas de accesibilidad o pipelines de audio en ingles, con una huella de almacenamiento muy reducida y compatibilidad con el plugin `ovos-tts-plugin-phoonnx`. No se dispone de informacion sobre el numero de parametros ni la longitud de contexto en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico generativo basado en normalizing flows) con vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; consultar el release upstream) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis de voz que emplea normalizing flows para modelar la distribucion del espectrograma mel condicionada al texto, sin necesidad de alineamientos externos durante el entrenamiento (el alineamiento se aprende mediante monotonic alignment search). El modelo acustico genera el espectrograma y un vocoder HiFi-GAN multi-VCTK small lo convierte en forma de onda de audio. La entrada del modelo no es texto directo sino fonemas en alfabeto IPA, producidos por el fonemizador gruut integrado en scriptconv.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo original procede del release v1.0 de Larynx de Rhasspy (`en-us_cmu_aew-glow_tts.tar.gz`), y Phoonnx lo ha reempaquetado en ONNX para su libreria. La voz `cmu_aew` corresponde a una voz concreta del conjunto de voces de Larynx, aunque la documentacion no detalla sus caracteristicas acusticas ni el hablante de origen.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles estadounidense a partir de texto de entrada.
- Conversion de texto a fonemas IPA mediante el fonemizador gruut (`GruutPhonemizer` de `scriptconv.phonemizers.mul`).
- Generacion de espectrogramas mel que se convierten en audio mediante el vocoder HiFi-GAN multi-VCTK small.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion local en Python a traves de la libreria phoonnx.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada.
- No se documenta modo thinking ni capacidades multilingues mas alla del ingles estadounidense.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra como plugin TTS (`ovos-tts-plugin-phoonnx`) y permite que un asistente domotico o de escritorio sintetice respuestas en ingles sin conexion a internet, gracias a su reducido tamano de 0,1 GB.
- Sistemas de accesibilidad: lectura en voz alta de textos en ingles para personas con discapacidad visual o dificultades de lectura, ejecutandose en local en hardware modesto.
- Generacion de avisos y notificaciones por voz: sintesis de mensajes cortos en aplicaciones de escritorio, IoT o domotica donde se requiere baja latencia y no se puede depender de APIs externas.
- Prototipado rapido de interfaces conversacionales: desarrolladores que necesitan un componente TTS funcional en ingles para validar un flujo de voz antes de invertir en soluciones comerciales.
- Pruebas de pipelines de audio en CI: al ser un modelo ONNX pequeno, puede incluirse en tests automatizados que verifiquen la generacion de audio sin coste de infraestructura.
- Educacion e investigacion en sintesis de voz: como referencia de un modelo Glow-TTS empaquetado en ONNX, util para comparar arquitecturas o estudiar el flujo texto-fonema-espectrograma-audio.
- Generacion de contenido de audio para aplicaciones offline: narracion de textos en ingles en entornos sin conectividad, como quioscos o dispositivos embebidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB, por lo que la huella en memoria es reducida y probablemente quepa en GPUs de gama baja o incluso en CPU.
- GPU recomendadas: no se especifican; por el tamano del modelo, es viable en CPU y en GPUs consumer como GTX 1060 o superiores, aunque no hay datos oficiales.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 1-2 GB de memoria libre, aunque no se confirma en la documentacion.
- Opciones de despliegue: libreria phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS; el formato ONNX permite su ejecucion con runtime ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de parametros para comparar con otros modelos de la misma categoria. Como alternativas del mismo ecosistema se pueden citar otras voces Glow-TTS de la coleccion de Phoonnx (por ejemplo, otras voces `en-us` empaquetadas para phoonnx), pero no se dispone de informacion comparativa de rendimiento, contexto ni licencia en la documentacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glowtts-en_us-cmu_aew | no disponible | no disponible | no disponible | other | Hugging Face (Phoonnx) |
| Otras voces Glow-TTS de la coleccion Phoonnx | no disponible | no disponible | no disponible | other | Hugging Face (Phoonnx) |

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (en-US); no es multilingue.
- La entrada debe pasar por el fonemizador gruut; el texto directo no se procesa sin la dependencia `scriptconv[gruut]`.
- La licencia figura como "other" y no hay licencia registrada para el modelo; es imprescindible revisar el release upstream de Larynx antes de cualquier uso, especialmente comercial.
- No se documentan sesgos conocidos, pero al ser una voz sintetica concreta puede presentar limitaciones de naturalidad y prosodia propias de los modelos Glow-TTS.
- Riesgo de alucinacion en el sentido de pronunciacion incorrecta de palabras fuera del vocabulario o nombres propios, al depender del fonemizador.
- No se dispone de informacion sobre el hablante de origen ni sobre la calidad subjetiva (MOS) del audio generado.
- Al ser un modelo pequeno y antiguo (Larynx v1.0), puede quedar por detras de modelos TTS neuronales mas recientes en naturalidad.
- El repositorio tiene muy pocas descargas (81) y ningun like, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-cmu_aew
- Release upstream de Larynx: https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_aew-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
