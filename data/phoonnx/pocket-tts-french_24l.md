# Phoonnx/pocket-tts-french_24l

## Resumen

Pocket TTS French 24l es un modelo de sintesis de voz (text-to-speech) para frances, desarrollado originalmente por Kyutai y empaquetado en formato ONNX por Phoonnx para su uso con la libreria de TTS homonima. El modelo forma parte de la familia Pocket TTS, una coleccion de modelos TTS ligeros orientados a inferencia en CPU y despliegue en entornos con recursos limitados. Esta variante concreta cubre el idioma frances con 26 voces predefinidas y un front-end de texto basado en puntos de codigo Unicode.

La relevancia de este modelo reside en su eficiencia: la version cuantizada a int8 ocupa 393,9 MB y alcanza un factor de tiempo real (RTF) de 0,556 en una CPU de escritorio AMD Ryzen 5 7600 con 4 hilos, lo que significa que sintetiza audio aproximadamente al doble de velocidad que el tiempo real sin necesidad de GPU. La version fp32, con 1.347,2 MB, ofrece un RTF de 0,862.

El modelo se distribuye como un conjunto de cinco ficheros ONNX (flow_lm_main, text_conditioner, flow_lm_flow, mimi_decoder y mimi_encoder), lo que facilita su integracion en pipelines de inferencia basados en ONNX Runtime. Esta pensado para asistentes de voz, sistemas de lectura en voz alta y aplicaciones de accesibilidad en frances, con licencia CC-BY-4.0 que permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS (Kyutai), compuesta por flow_lm_main, text_conditioner, flow_lm_flow, mimi_decoder y mimi_encoder |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 e int8 (int8 con text_conditioner y mimi_encoder en fp32) |
| Idiomas soportados | frances (fr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (5 ficheros por variante de precision) |
| Tamano del repositorio | 2,4 GB |
| Tamano fp32 | 1.347,2 MB |
| Tamano int8 | 393,9 MB |
| Memoria pico fp32 | 2.453 MiB |
| Memoria pico int8 | 1.603 MiB |
| Factor de tiempo real fp32 | 0,862 |
| Factor de tiempo real int8 | 0,556 |
| Entrada de texto | puntos de codigo Unicode del texto |
| Voces disponibles | 26 (alba, anna, azelma, bill_boerst, caro_davy, charles, cosette, eponine, estelle, eve, fantine, george, giovanni, jane, javert, jean, juergen, lola, marius, mary, michael, paul, peter_yearsley, rafael, stuart_bell, vera) |

## Arquitectura y entrenamiento

La arquitectura Pocket TTS de Kyutai combina un modelo de lenguaje de flujo (flow_lm_main y flow_lm_flow) con un codificador de texto (text_conditioner) y un codec neural Mimi (mimi_encoder y mimi_decoder). El pipeline genera representaciones latentes de audio a partir del texto y las decodifica a forma de onda mediante el decoder Mimi. El front-end de texto de phoonnx delega en la libreria scriptconv, que normaliza el texto y lo convierte en puntos de codigo Unicode mediante `UnicodeCodepointPhonemizer`, sin pasar por un fonemizador linguistico tradicional.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que los ficheros int8 proceden de la release upstream de Kyutai y que la voz int8 supero una comprobacion de calidad frente a la voz fp32: un reconocedor de voz transcribio 5 frases de control con una tasa de error de palabras (WER) de 0,167 para la version int8, frente a 0,167 y 0,125 en dos ejecuciones fp32, lo que sugiere una degradacion minima por cuantizacion.

## Capacidades

- Sintesis de voz en frances a partir de texto plano, con salida en formato WAV.
- 26 voces predefinidas con identificadores estables (`pockettts/fr/<voz>`), lo que permite seleccionar timbre por configuracion.
- Inferencia en CPU sin GPU, con factor de tiempo real inferior a 1 en ambas precisiones sobre un Ryzen 5 7600 de 4 hilos.
- Ejecucion mediante ONNX Runtime a traves de la libreria phoonnx, con soporte de cuantizacion int8 para reducir memoria y latencia.
- Integracion con el asistente de voz OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Normalizacion de texto y conversion a la representacion de entrada del modelo mediante scriptconv.
- No se documentan capacidades de clonacion de voz, control de emocion, multilingueismo ni streaming incremental.

## Casos de uso

- Asistentes de voz en frances sobre OVOS: el plugin `ovos-tts-plugin-phoonnx` permite seleccionar la voz en `mycroft.conf` y sintetizar respuestas en CPU, sin necesidad de GPU en el dispositivo.
- Lectura en voz alta de articulos y documentos: el modelo acepta texto Unicode normalizado por scriptconv y genera WAV directamente, adecuado para pipelines de conversion de texto a audio por lotes.
- Accesibilidad para personas con discapacidad visual: la baja huella de memoria de la variante int8 (1.603 MiB pico) permite ejecutarlo en equipos de escritorio modestos y en servidores compartidos.
- Sistemas de anuncios y notificaciones por voz: el RTF de 0,556 en int8 permite generar mensajes cortos mas rapido que el tiempo real, util para avisos en tiempo casi real.
- Prototipado de interfaces conversacionales en frances: la disponibilidad de 26 voces facilita pruebas de UX con distintos timbres sin entrenar modelos propios.
- Generacion de audio para contenido educativo o de entrenamiento linguistico: la licencia CC-BY-4.0 permite incorporar el audio generado a materiales publicados con atribucion.
- Integracion en aplicaciones de escritorio o moviles mediante ONNX Runtime: los cinco ficheros ONNX pueden cargarse con el runtime estandar sin dependencias de frameworks de deep learning pesados.

## Benchmarks y rendimiento

| Metrica | fp32 | int8 |
|---|---|---|
| Tamano de ficheros | 1.347,2 MB | 393,9 MB |
| Memoria pico (residente) | 2.453 MiB | 1.603 MiB |
| Factor de tiempo real (RTF) | 0,862 | 0,556 |
| WER en 5 frases de control | 0,167 y 0,125 (dos ejecuciones) | 0,167 |

Las mediciones se realizaron en una CPU AMD Ryzen 5 7600 con 4 hilos. El RTF es la mediana de 3 ejecuciones y se define como el tiempo de sintesis dividido por la duracion del audio; un valor menor indica mayor velocidad. La memoria pico corresponde al maximo residente de un proceso nuevo que carga la voz y sintetiza una frase. No se han publicado resultados de benchmarks estandar de TTS (MOS, MCD, SECS) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para inferencia en CPU mediante ONNX Runtime.
- Memoria RAM: aproximadamente 2.453 MiB en fp32 y 1.603 MiB en int8 como pico residente por proceso.
- CPU recomendada: AMD Ryzen 5 7600 o equivalente con al menos 4 hilos; no se documentan requisitos minimos oficiales.
- GPU: no se documenta soporte de aceleracion por GPU en la model card; el rendimiento reportado es exclusivamente en CPU.
- Cabida en hardware de consumo: si, tanto en equipos de escritorio como en portatiles con 4 GB de RAM libre o mas.
- Opciones de despliegue: libreria phoonnx (`pip install --pre phoonnx`), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS.
- Latencia y throughput: RTF de 0,862 en fp32 y 0,556 en int8 sobre Ryzen 5 7600 con 4 hilos; no se documentan mediciones en otras plataformas.

## Comparativa con modelos similares

| Modelo | Idioma | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Phoonnx/pocket-tts-french_24l | fr | no disponible | no disponible | CC-BY-4.0 | ONNX | RTF 0,556 en int8, 26 voces |
| Kyutai/pocket-tts (upstream) | multi | no disponible | no disponible | CC-BY-4.0 | no disponible | Origen del modelo; esta variante es un empaquetado ONNX |
| KevinAHM/pocket-tts-onnx | multi | no disponible | no disponible | no disponible | ONNX | Conversion ONNX de referencia usada como base |
| Otras variantes Phoonnx Pocket TTS | varios | no disponible | no disponible | CC-BY-4.0 | ONNX | Misma arquitectura para otros idiomas en la coleccion Pocket TTS |

No se dispone de datos de benchmarks comparativos con otros sistemas TTS (por ejemplo, Piper, Coqui TTS o VITS) en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de calidad de sintesis.

## Limitaciones y advertencias

- Solo soporta frances; no se documenta cobertura multilingue en esta variante.
- No se han publicado evaluaciones de calidad perceptual (MOS) ni de similitud de hablante; el unico indicador de calidad es un WER de 0,167 sobre 5 frases de control.
- El front-end de texto usa puntos de codigo Unicode sin fonemizacion linguistica, lo que puede afectar a la pronunciacion de palabras ambiguas, siglas o numeros no normalizados por scriptconv.
- La cuantizacion int8 mantiene text_conditioner y mimi_encoder en fp32; no se documenta el impacto de cuantizar esos componentes.
- Riesgo de alucinacion o artefactos acusticos en entradas fuera de dominio no evaluado en la model card.
- La licencia CC-BY-4.0 exige atribucion; es compatible con uso comercial pero requiere citar la autoria de Kyutai y el empaquetado de Phoonnx.
- No se documentan sesgos de voz (genero, acento, edad) ni la procedencia de los datos de entrenamiento de las 26 voces.
- El rendimiento reportado corresponde a una unica CPU; en hardware mas lento el RTF podria superar 1 y dejar de ser tiempo real.
- La version de phoonnx requerida es preliminar (`--pre`), lo que implica posible inestabilidad de API.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/pocket-tts-french_24l
- Modelo upstream de Kyutai: https://huggingface.co/kyutai/pocket-tts/tree/main/languages/french_24l
- Conversion ONNX de referencia: https://huggingface.co/KevinAHM/pocket-tts-onnx/tree/main/onnx/french_24l
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Pocket TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/pocket-tts-6af8ea95fad812f585a5cb91
