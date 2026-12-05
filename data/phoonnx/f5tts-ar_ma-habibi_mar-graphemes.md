# Phoonnx/f5tts-ar_ma-habibi_mar-graphemes

## Resumen

f5tts-ar_ma-habibi_mar-graphemes es un modelo de sintesis de voz (text-to-speech) en formato ONNX, empaquetado por Phoonnx a partir del modelo original F5-TTS de SWivid, concretamente de la rama especializada `Specialized/MAR` del repositorio Habibi-TTS. El modelo esta orientado al dialecto arabe marroqui (codigo `ar-MA`) y acepta como entrada los caracteres del texto (front end basado en graphemes), sin conversion fonetica intermedia.

La relevancia practica del modelo reside en su empaquetado: los pesos originales de F5-TTS se han convertido a ONNX y se distribuyen en dos precisiones (fp32 e int8), lo que permite ejecutar sintesis de voz en CPU sin dependencias de GPU ni de frameworks de aprendizaje profundo. El repositorio ocupa 1,9 GB y el modelo int8 reduce el tamano a 483,4 MB con un pico de memoria de 1126 MiB.

F5-TTS es una arquitectura de sintesis basada en flow matching con decodificacion no autorregresiva, y este paquete expone tres grafos ONNX (`F5_Preprocess`, `model` y `F5_Decode`) que cubren el pipeline completo de inferencia. La licencia del modelo empaquetado es Apache 2.0, aunque el repositorio upstream declara `cc-by-nc-sa-4.0` a nivel global por contener otros submodelos con esa licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | F5-TTS (flow matching, decodificacion no autorregresiva) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 e int8 (cuantizacion dinamica de onnxruntime sobre nodos MatMul y Gemm) |
| Idiomas soportados | arabe marroqui (`ar-MA`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, `F5_Preprocess.onnx`, `F5_Decode.onnx`; variantes `_int8`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura F5-TTS, un sistema de sintesis de voz basado en flow matching que genera mel-espectrogramas de forma no autorregresiva a partir de una representacion textual y una referencia de voz. El pipeline se divide en tres grafos ONNX: un preprocesador (`F5_Preprocess`), el modelo principal de flow matching (`model`) y un decodificador (`F5_Decode`) que produce la forma de onda final. El front end textual es de tipo graphemes, implementado mediante `GraphemePhonemizer` de la libreria scriptconv, de modo que el texto se normaliza y se convierte directamente en la secuencia de entrada sin pasar por un fonemizador especifico del arabe.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la model card proporcionada. La cuantizacion int8 se genero con cuantizacion dinamica de onnxruntime aplicada unicamente a los nodos MatMul y Gemm, y segun el autor la voz int8 supero la comprobacion de calidad frente a la fp32: en cinco frases de prueba, la distancia mel-cepstral del audio int8 respecto al fp32 es 1,08 veces la distancia entre dos ejecuciones fp32 entre si.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en arabe marroqui.
- Entrada basada en caracteres (graphemes), sin requerir transcripcion fonetica manual.
- Generacion de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Ejecucion en CPU sin GPU, gracias a los grafos ONNX y a la variante int8.
- Integracion con el asistente OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- No soporta tool calling, function calling, agentes, vision ni audio de entrada.
- Capacidad multilingue limitada al dialecto `ar-MA`; no se documentan otros idiomas.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se selecciona como modulo TTS en `mycroft.conf` con la voz `habibi/ar-mar`, lo que permite dotar a un asistente domestico de sintesis en arabe marroqui sin GPU.
- Lectura de contenido en aplicaciones moviles o de escritorio: al ejecutarse en CPU con un pico de 1126 MiB en int8, puede integrarse en aplicaciones de lectura de noticias o articulos para usuarios marroquies.
- Accesibilidad para personas con discapacidad visual: la sintesis local en arabe marroqui permite leer pantallas o documentos sin depender de servicios en la nube.
- Sistemas de anuncios publicos o kioscos interactivos: el modelo puede generar avisos pregrabados o dinamicos en dialecto marroqui para entornos con hardware modesto.
- Prototipado de interfaces conversacionales: la API de phoonnx permite generar audio de prueba en pipelines de desarrollo de asistentes de voz sin infraestructura dedicada.
- Investigacion en TTS dialectal: al estar empaquetado en ONNX con variantes fp32 e int8, sirve como base reproducible para comparar calidad y latencia en dialectos arabes.
- Generacion de voces para contenido educativo o divulgativo dirigido a hablantes de dariya, con la ventaja de que el modelo es Apache 2.0 y permite uso comercial.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MOS, WER, MCD frente a otros sistemas). Si se documentan metricas de tamano, memoria y velocidad medidas en una CPU AMD Ryzen 5 7600 con 4 hilos:

| Precision | Ficheros | Tamano | Pico de memoria | Factor de tiempo real (RTF) |
|---|---|---|---|---|
| fp32 | `model.onnx`, `F5_Preprocess.onnx`, `F5_Decode.onnx` | 1453,5 MB | 2741 MiB | 15,232 |
| int8 | `model_int8.onnx`, `F5_Preprocess_int8.onnx`, `F5_Decode_int8.onnx` | 483,4 MB | 1126 MiB | 7,018 |

El RTF es el cociente entre el tiempo de sintesis y la duracion del audio, mediana de 3 ejecuciones; un valor menor indica mayor velocidad. El pico de memoria corresponde al maximo residente de un proceso nuevo que carga la voz y sintetiza una frase. No se han publicado resultados de benchmarks de calidad subjetiva u objetivos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para inferencia en CPU mediante onnxruntime.
- RAM: pico de 2741 MiB en fp32 y de 1126 MiB en int8 por proceso que carga la voz y sintetiza una frase.
- GPU recomendadas: no se documentan; el paquete no requiere GPU. Cualquier GPU compatible con onnxruntime podria ejecutarlo, pero no hay datos de rendimiento.
- Cabe en cualquier equipo de consumo con al menos 1,2 GB de RAM libre para la variante int8; la variante fp32 requiere unos 2,7 GB.
- Opciones de despliegue: phoonnx (Python y plugin OVOS `ovos-tts-plugin-phoonnx`); al ser ONNX, es compatible con onnxruntime en otros entornos, aunque no se documentan integraciones adicionales.
- Latencia y throughput: con RTF de 15,232 en fp32 y 7,018 en int8 sobre Ryzen 5 7600 a 4 hilos, la sintesis es mas lenta que el tiempo real en ese hardware; el int8 es aproximadamente 2,17 veces mas rapido que el fp32.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas con otros sistemas TTS en la informacion proporcionada. Como referencia estructural, se puede comparar con el modelo upstream y con otros empaquetados de la misma coleccion:

| Modelo | Idiomas | Formato | Licencia | Contexto / notas |
|---|---|---|---|---|
| f5tts-ar_ma-habibi_mar-graphemes | ar-MA | ONNX (fp32, int8) | Apache 2.0 | Empaquetado por Phoonnx; RTF 7,018 en int8 |
| SWivid/Habibi-TTS Specialized/MAR | ar-MA | pesos originales (no ONNX) | Apache 2.0 | Modelo upstream; requiere el stack original de F5-TTS |
| Otros F5-TTS de la coleccion Phoonnx | varios | ONNX | segun modelo | Misma arquitectura y empaquetado, distinto idioma |

No se dispone de informacion sobre alternativas como XTTS, VITS o Bark en esta ficha, por lo que no se comparan parametros ni rendimiento con ellas.

## Limitaciones y advertencias

- El modelo solo cubre arabe marroqui (`ar-MA`); no se documenta soporte para arabe estandar moderno ni otros dialectos.
- El front end basado en graphemes puede producir pronunciaciones incorrectas en palabras con ortografia ambigua o sin vocales cortas, algo habitual en arabe.
- No se han publicado evaluaciones de calidad subjetiva (MOS) ni de inteligibilidad (WER) en la informacion disponible.
- El RTF superior a 1 en el hardware de referencia implica que la sintesis no es en tiempo real en CPU de consumo; para aplicaciones interactivas puede requerir hardware mas rapido o aceptar latencia.
- La licencia Apache 2.0 del submodelo MAR permite uso comercial, pero el repositorio upstream declara `cc-by-nc-sa-4.0` a nivel global por otros submodelos; conviene verificar el alcance exacto antes de redistribuir.
- La cuantizacion int8 introduce una degradacion medible (distancia mel-cepstral 1,08 veces la variabilidad entre ejecuciones fp32); en produccion conviene validar la calidad con el dominio concreto.
- Riesgo de alucinacion acustica y artefactos en textos largos o fuera de dominio, comun en modelos TTS no autorregresivos.
- No se documentan sesgos especificos, pero al entrenarse en un dialecto concreto puede reproducir sesgos de prosodia o de registro del corpus original.

## Enlaces

- [Hugging Face: Phoonnx/f5tts-ar_ma-habibi_mar-graphemes](https://huggingface.co/Phoonnx/f5tts-ar_ma-habibi_mar-graphemes)
- [Modelo upstream: SWivid/Habibi-TTS Specialized/MAR](https://huggingface.co/SWivid/Habibi-TTS/tree/main/Specialized/MAR)
- [Coleccion F5-TTS empaquetada por Phoonnx](https://huggingface.co/collections/Phoonnx/f5-tts-6af8ea7f407234f6f1f08b30)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
