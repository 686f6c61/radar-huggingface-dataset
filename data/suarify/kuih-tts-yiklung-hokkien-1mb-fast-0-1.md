# Suarify/kuih-tts-yiklung-hokkien-1mb-fast-0.1

## Resumen
Kuih TTS Yiklung Hokkien 1MB Fast 0.1 es un modelo de sintesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify, especializado exclusivamente en hokkien (variantes de Malasia y Singapur). Se trata de una version optimizada del modelo base `Suarify/kuih-tts-yiklung-hokkien-1mb-v0.1`, en la que el grafo ONNX reduce el peso a 987.449 bytes (aproximadamente 0,99 MB) manteniendo los pesos del hablante.

La propuesta del modelo es ofrecer TTS de hokkien extremadamente compacto: el fichero ONNX cabe en menos de 1 MB a 24 kHz mono, pensado para entornos con restricciones de almacenamiento o despliegue ligero. La version Fast sustituye el banco armonico explicito por una suma en forma cerrada, precalcula la normalizacion de solapamiento y simplifica la interpolacion del limitador.

Es relevante porque el hokkien es un idioma con recursos TTS muy escasos, y este modelo publica una alternativa abierta bajo Apache-2.0 con runtime y assets de pronunciacion separados (los diccionarios compartidos anaden unos 10,53 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (grafo ONNX de sintesis de voz; pesos del hablante heredados del modelo base) |
| Parametros totales | no disponible (tamano del fichero ONNX: 987.449 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no lenguaje) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX; sin variantes de cuantizacion declaradas) |
| Idiomas soportados | hokkien (variantes de Malasia y Singapur, segun etiquetas `malaysian-hokkien` y `singapore-hokkien`); campo `language` declarado como `nan` |
| Licencia | Apache-2.0 (con excepciones de licencias upstream en avisos de terceros) |
| Formato de pesos | ONNX (24 kHz, mono) |

## Arquitectura y entrenamiento
El modelo se distribuye como un grafo ONNX de 987.449 bytes derivado del modelo base `Suarify/kuih-tts-yiklung-hokkien-1mb-v0.1` (commit `de155a24e9127a997f1424f8de259fee0116eb2e`). La version Fast 0.1 conserva los pesos del hablante y aplica tres optimizaciones de grafo: reemplaza el banco armonico explicito por una suma en forma cerrada, precalcula la normalizacion de solapamiento y simplifica la interpolacion del limitador.

El pipeline de voz original se apoya en `MERaLiON-OmniVoice-Hokkien-TTS` (A*STAR I2R), y el frontend incorpora `Paradee-Hokkien` de Sivasubramanian Ramanathan. El numero de version Fast es independiente de la version de entrenamiento. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades
- Sintesis de voz (text-to-speech) en hokkien, con salida a 24 kHz mono.
- Control de prosodia basico: pitch en semitonos, rango que escala el movimiento de pitch y velocidad que acorta la lectura.
- Soporte de texto en escritura hokkien (ejemplo de entrada: "汝今仔日欲去佗位食飯？").
- Ejecucion local mediante un script `synth.py` incluido en el repositorio.
- Demo en navegador con gestion de streaming independiente.
- No dispone de tool calling, razonamiento multi-paso, vision ni audio de entrada en la informacion disponible.

## Casos de uso
- Sintesis de voz en aplicaciones moviles o embebidas: el grafo ONNX ocupa menos de 1 MB, lo que permite incluirlo en apps con poco espacio de almacenamiento para generar avisos o locuciones en hokkien sin depender de la nube.
- Accesibilidad para hablantes de hokkien: lectura en voz alta de texto en hokkien para personas con discapacidad visual o dificultades de lectura, con control de pitch y velocidad para ajustar la locucion.
- Generacion de audios para contenido educativo de preservacion linguistica: producir clips de pronunciacion de frases en hokkien para materiales didacticos, dado el escaso soporte de TTS para esta lengua.
- Prototipado de asistentes conversacionales en hokkien: integrar el modelo en un pipeline local de STT + TTS para pruebas de concepto de asistencia por voz, aprovechando el runtime ligero.
- Locucion de contenidos culturales o historicos: generacion de narraciones en hokkien para videos o podcasts de divulgacion, ajustando prosodia con los parametros de pitch, rango y velocidad.
- Sistemas de anuncios en espacios publicos o comercios de comunidades hokkien: preparar mensajes pregrabados o dinamicos en hokkien con un despliegue ONNX sin GPU dedicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es interna: 60 comprobaciones de sintesis produjeron salidas finitas y no silenciosas por debajo del maximo de escala, y las longitudes de las demos coincidieron con las del modelo compacto de origen. El autor aclara que estas comprobaciones no establecen precision de pronunciacion, equivalencia perceptual ni velocidad especifica por dispositivo.

## Requisitos de hardware
- VRAM estimada: no disponible; el modelo es un grafo ONNX de menos de 1 MB, por lo que la inferencia puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no disponibles en la informacion proporcionada; al tratarse de un modelo de ~1 MB no se requiere GPU de datacenter.
- Cabe en GPU consumer y en CPU: si, por el tamano del grafo y el formato ONNX; la memoria adicional depende del runtime y de los diccionarios compartidos (unos 10,53 MB).
- Opciones de despliegue: runtime ONNX; script local `synth.py` con dependencias de `requirements.txt`; demo en navegador con soporte de streaming.
- Latencia y throughput: no disponibles; el autor indica que las pruebas no establecen velocidad especifica por dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Suarify/kuih-tts-yiklung-hokkien-1mb-fast-0.1 | no disponible (ONNX de 987.449 bytes) | no aplica (TTS) | sin benchmarks publicados | Apache-2.0 (con avisos upstream) | Hugging Face, ONNX |
| Suarify/kuih-tts-yiklung-hokkien-1mb-v0.1 | no disponible | no aplica (TTS) | sin benchmarks publicados | no disponible en la informacion | Hugging Face (modelo base) |
| MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS | no disponible | no aplica (TTS) | no disponible | no disponible | Hugging Face (usado en el pipeline original) |

## Limitaciones y advertencias
- Solo soporta hokkien; no es un modelo multilingue ni de proposito general.
- La validacion publicada no acredita precision de pronunciacion ni equivalencia perceptual frente al modelo compacto de origen.
- Riesgo de alucinacion o errores de pronunciacion no cuantificado; no hay benchmarks publicados.
- La licencia Apache-2.0 del modelo no cubre algunos activos de terceros: el frontend `Paradee-Hokkien` incluye terminos upstream no comerciales, y el repositorio menciona licencias CC BY-SA 4.0 (Wiktionary o lexicos de hokkien) y CC BY 4.0 (fuentes de cantonés). Es necesario revisar `LICENSE` y `NOTICE` en el repositorio de GitHub antes de un uso comercial.
- El peso ONNX no incluye el runtime ni los assets de pronunciacion: los diccionarios compartidos anaden unos 10,53 MB, por lo que el despliegue completo supera el megabyte.
- El campo `language` aparece como `nan`, lo que puede complicar el filtrado y la integracion en pipelines automatizados.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- El autor advierte que la demo de navegador gestiona el streaming de forma independiente y que la velocidad depende del dispositivo.

## Enlaces
- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-fast-0.1
- Modelo base: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-v0.1/tree/de155a24e9127a997f1424f8de259fee0116eb2e
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- MERaLiON-OmniVoice-Hokkien-TTS: https://huggingface.co/MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS
- Fichero ONNX: kuih-tts-yiklung-hokkien-1mb-fast-0.1.onnx
- Muestras de audio: samples/preview.wav y samples/comparison.wav
- Validacion: validation.json
