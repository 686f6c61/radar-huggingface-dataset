# Phoonnx/matcha-cat-multispeaker-hifigan

## Resumen

matcha-cat-multispeaker-hifigan es un modelo de sintesis de voz (text-to-speech) en catalan empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo original, matxa-tts-cat-multispeaker, fue desarrollado por Projecte AINA y este repositorio constituye una conversion del mismo a ONNX con el vocoder HiFi-GAN fusionado, lo que simplifica su despliegue en entornos de produccion sin necesidad de frameworks de deep learning completos.

El modelo emplea la arquitectura Matcha-TTS, un sistema de sintesis basado en flow matching que combina un encoder de texto, un decoder acustico y un vocoder neuronal. La entrada de texto se procesa mediante fonemas espeak-ng en alfabeto IPA, lo que requiere la instalacion de espeak-ng o del port espyak para el front-end de texto.

Su relevancia radica en que ofrece sintesis de voz multihablante en catalan con un pipeline ligero (0,1 GB de repositorio) y una licencia GPL-3.0, orientado a integraciones en asistentes de voz como OpenVoiceOS (OVOS) y aplicaciones que necesiten TTS local sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (flow matching) con vocoder HiFi-GAN fusionado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | catalan (ca) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Multihablante | si (segun el nombre del modelo) |

## Arquitectura y entrenamiento

Matcha-TTS es una arquitectura de sintesis de voz basada en flow matching condicional, que modela la distribucion del mel-espectrograma mediante un proceso de transporte optimo en lugar de difusion iterativa. El modelo consta de un encoder de texto que procesa la secuencia de fonemas, un decoder acustico que genera el mel-espectrograma y un vocoder HiFi-GAN que convierte el espectrograma en forma de onda de audio. En este repositorio, el vocoder HiFi-GAN aparece fusionado con el modelo acustico, lo que reduce la complejidad del pipeline de inferencia a un unico artefacto ONNX.

El modelo original fue entrenado por Projecte AINA para el catalan con soporte multihablante. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o fine-tuning especifico. La conversion a ONNX y el empaquetado para phoonnx han sido realizados por Phoonnx, que mantiene una coleccion de modelos Matcha-TTS convertidos.

El front-end de texto utiliza la libreria scriptconv, concretamente el componente `EspeakPhonemizer` del modulo `scriptconv_copyleft.phonemizers.mul`, que normaliza el texto y lo convierte a fonemas IPA mediante espeak-ng. La model card advierte que el port espyak puede producir diferencias foneticas respecto a espeak-ng y provocar errores de pronunciacion en algunas palabras.

## Capacidades

- Sintesis de voz en catalan a partir de texto escrito, con salida en formato WAV.
- Soporte multihablante: el modelo puede generar voces de distintos hablantes, segun se deduce del nombre y de la arquitectura upstream.
- Conversion de texto a fonemas IPA mediante espeak-ng, con normalizacion de texto a cargo de scriptconv.
- Integracion con OpenVoiceOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion via ONNX Runtime, lo que permite inferencia en CPU y GPU sin dependencias de PyTorch.
- No se ha documentado soporte de tool calling, agentes, vision ni audio de entrada.
- No se ha documentado modo thinking ni capacidades de razonamiento.

## Casos de uso

- Asistentes de voz locales en catalan: el modelo puede integrarse en OpenVoiceOS configurando el plugin `ovos-tts-plugin-phoonnx` en `mycroft.conf`, proporcionando sintesis de voz offline sin enviar texto a servicios externos.
- Lectura de contenido web o documentos: dado que el modelo acepta texto plano y lo normaliza mediante scriptconv, puede emplearse para convertir articulos, noticias o documentacion a audio en catalan.
- Sistemas de accesibilidad: aplicaciones de lectura de pantalla para personas con discapacidad visual que necesiten una voz en catalan con soporte multihablante para distintos contextos.
- Generacion de audiolibros o contenido narrado: el pipeline ONNX ligero (0,1 GB) permite procesar lotes de texto en servidores modestos sin GPU dedicada.
- Integracion en pipelines de CI/CD para pruebas de voz: al ser un artefacto ONNX autocontenido, puede ejecutarse en contenedores ligeros para validar la pronunciacion de cadenas de texto en catalan.
- Prototipado de interfaces conversacionales: desarrolladores que necesiten una voz catalana rapida de integrar en demos o MVPs sin depender de APIs comerciales.
- Educacion y aprendizaje de idiomas: generacion de audio en catalan para materiales didacticos, con la posibilidad de usar distintas voces del modelo multihablante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, lo que sugiere un modelo compacto apto para CPU.
- GPU recomendadas: no disponible; al ejecutarse via ONNX Runtime, puede usar GPU con CUDA o DirectML, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: probable en la mayoria de tarjetas modernas dado el tamano reducido del artefacto, aunque no se confirma en la documentacion.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OpenVoiceOS, ONNX Runtime.
- Latencia y throughput: no disponibles.
- Requiere espeak-ng instalado en el sistema (`apt install espeak-ng`) o el port espyak (`pip install --pre "phoonnx[espeak]"`).

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Multihablante |
|---|---|---|---|---|---|
| matcha-cat-multispeaker-hifigan | Matcha-TTS + HiFi-GAN | ca | GPL-3.0 | ONNX | si |
| projecte-aina/matxa-tts-cat-multispeaker | Matcha-TTS | ca | GPL-3.0 | PyTorch (upstream) | si |
| Otros modelos de la coleccion Matcha-TTS de Phoonnx | Matcha-TTS | varios | variable | ONNX | variable |

La comparativa se limita al modelo upstream y a la coleccion de conversiones de Phoonnx, ya que no se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial requiere cumplir con las obligaciones de copyleft, lo que puede afectar a la distribucion de productos derivados.
- Dependencia de espeak-ng: sin este programa instalado, el modelo no puede generar fonemas correctamente; el port espyak puede introducir errores de pronunciacion.
- Solo soporta catalan: no se ha documentado soporte para otros idiomas.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede producir pronunciaciones incorrectas en palabras fuera del vocabulario de entrenamiento, siglas o nombres propios.
- No se dispone de informacion sobre sesgos de generacion (por ejemplo, sesgos de genero o de variedad dialectal en las voces multihablantes).
- No se han publicado datos de evaluacion objetiva (MOS, WER) en la informacion disponible.
- El modelo esta empaquetado para phoonnx; su uso fuera de esa libreria requiere adaptar el pipeline ONNX manualmente.
- La fecha de creacion del repositorio (2026-11-14) es posterior a la fecha actual de referencia, lo que sugiere que los metadatos pueden ser inconsistentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Phoonnx/matcha-cat-multispeaker-hifigan
- Modelo upstream: https://huggingface.co/projecte-aina/matxa-tts-cat-multispeaker
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Matcha-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/matcha-tts-6af8ea8f6a5b1af4d985d2ad
