# Phoonnx/glowtts-ru_ru-nikolaev

## Resumen

Glow-TTS ru_ru-nikolaev es un modelo de sintesis de voz (text-to-speech) en ruso, empaquetado en formato ONNX por el proyecto Phoonnx a partir del modelo original de Rhasspy publicado dentro del ecosistema Larynx. El modelo convierte fonemas IPA en un espectrograma mel, que posteriormente se transforma en audio mediante el vocoder HiFi-GAN multi-VCTK small. Su relevancia radica en que ofrece una voz rusa concreta (nikolaev) lista para su uso en entornos locales y embebidos mediante la libreria phoonnx, sin dependencias de servicios en la nube.

El modelo sigue la arquitectura Glow-TTS, un modelo normalizador de flujo (normalizing flow) que genera espectrogramas de forma no autorregresiva y con alineamiento monotono aprendido, lo que se traduce en una sintesis rapida y estable en comparacion con los modelos autorregresivos tipo Tacotron. El repositorio ocupa aproximadamente 0,1 GB, lo que facilita su despliegue en dispositivos con recursos limitados.

Se trata de un modelo de nicho, orientado a asistentes de voz y aplicaciones de lectura en ruso, con una licencia no especificada que exige verificar los terminos del lanzamiento original de Larynx antes de cualquier uso comercial. No se dispone de informacion sobre el numero de parametros ni sobre resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow) con vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, sin contexto de texto) |
| Tipos de cuantizacion | no disponible; pesos distribuidos en ONNX |
| Idiomas soportados | ruso (ru-RU) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |
| Autor original | Rhasspy (Larynx v1.0) |
| Empaquetado | Phoonnx |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en flujos normalizadores que aprende una transformacion invertible entre la distribucion de espectrogramas mel y una distribucion latente gaussiana. A diferencia de los modelos autorregresivos, emplea un mecanismo de alineamiento monotono (monotonic alignment search) que aprende la correspondencia entre fonemas y frames de audio sin necesidad de alineamientos externos, lo que permite una sintesis paralela y rapida. El modelo se entreno originalmente dentro del proyecto Larynx de Rhasspy, orientado a voces de alta calidad para asistentes de voz de codigo abierto.

El pipeline completo consta de dos etapas: el modelo Glow-TTS genera el espectrograma mel a partir de los fonemas, y el vocoder HiFi-GAN multi-VCTK small lo convierte en forma de onda de audio. La entrada de texto se procesa con la libreria scriptconv, que normaliza el texto y lo convierte a fonemas gruut en alfabeto IPA. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino adicional en la informacion proporcionada.

## Capacidades

- Sintesis de voz en ruso (ru-RU) a partir de texto escrito.
- Conversion de texto a fonemas IPA mediante el fonemizador gruut integrado en scriptconv.
- Generacion de espectrogramas mel con alineamiento monotono aprendido.
- Conversion de espectrograma a audio mediante vocoder HiFi-GAN.
- Integracion con el ecosistema OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecucion local en Python a traves de la libreria phoonnx, sin dependencia de APIs externas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (vision o audio de entrada).

## Casos de uso

- Asistentes de voz locales en ruso: el modelo se integra en OVOS mediante el plugin ovos-tts-plugin-phoonnx y permite dotar de voz a un asistente domestico sin enviar texto a servicios en la nube, lo que preserva la privacidad.
- Lectura de textos y notificaciones: aplicaciones de accesibilidad que convierten articulos o mensajes en audio en ruso, aprovechando la sintesis rapida y no autorregresiva de Glow-TTS.
- Sistemas de megafonia y anuncios automatizados: generacion de avisos pregrabados o dinamicos en entornos como transporte publico o comercios, donde la latencia baja y la ejecucion en CPU son ventajas.
- Pruebas de integracion continua de pipelines TTS: al distribuirse en ONNX y ocupar 0,1 GB, el modelo se puede incluir en contenedores ligeros para validar flujos de sintesis en CI.
- Prototipado de interfaces conversacionales en ruso: desarrolladores que necesitan una voz de referencia para validar un producto antes de invertir en un modelo comercial de mayor calidad.
- Educacion y aprendizaje de idiomas: generacion de pronunciaciones de referencia en ruso para aplicaciones de estudio, con la salvedad de que la calidad depende del vocoder y del fonemizador.
- Investigacion en sintesis de voz: el modelo sirve como linea base reproducible para comparar tecnicas de TTS en ruso dentro de entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0,1 GB) y la naturaleza ONNX del modelo, es plausible su ejecucion en CPU, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el reducido tamano sugiere que podria ejecutarse en GPU de gama baja, pero no hay datos oficiales.
- Opciones de despliegue: libreria phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS, y ejecucion mediante ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Contexto |
|---|---|---|---|---|---|
| glowtts-ru_ru-nikolaev (este modelo) | Glow-TTS + HiFi-GAN | Ruso | ONNX | other (sin registrar) | no aplica |
| Otras voces Larynx ru-RU | Glow-TTS + HiFi-GAN | Ruso | ONNX / tarball | Segun upstream Larynx | no aplica |
| Modelos TTS multilingues comerciales | Variable | Multiples | Variable | Comercial | no aplica |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. Las alternativas dentro del ecosistema Larynx comparten arquitectura y solo difieren en la voz y el idioma, por lo que la comparacion cuantitativa no es posible sin benchmarks publicados.

## Limitaciones y advertencias

- Licencia no registrada: la model card indica explicitamente que no hay licencia registrada y que debe verificarse el lanzamiento original de Larynx antes de cualquier uso; el uso comercial queda en un estado de incertidumbre legal.
- Idioma unico: solo soporta ruso (ru-RU); no se debe esperar calidad en otros idiomas.
- Dependencia del fonemizador: la calidad de la sintesis depende de la correcta conversion a fonemas gruut; textos con abreviaturas, numeros o nombres propios pueden requerir normalizacion adicional.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede producir artefactos, prosodia incorrecta o pronunciaciones erroneas en palabras poco frecuentes.
- Sin datos de sesgos: no se dispone de informacion sobre sesgos de la voz (genero, acento, edad) ni sobre la diversidad del dataset de entrenamiento.
- Vocoder separado: el modelo depende del vocoder hifigan-multi-vctk-small, que phoonnx descarga junto con la voz; un fallo en esa descarga impide la sintesis.
- Modelo de nicho con pocas descargas (94) y sin likes, lo que reduce la probabilidad de soporte comunitario o correccion de errores.
- Sin datos de benchmarks ni de parametros, lo que dificulta evaluar su calidad frente a alternativas antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-ru_ru-nikolaev
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Lanzamiento original de Larynx v1.0: https://github.com/rhasspy/larynx/releases/download/v1.0/ru-ru_nikolaev-glow_tts.tar.gz
