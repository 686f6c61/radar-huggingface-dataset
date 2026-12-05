# Phoonnx/matcha-cat-multiaccent-wavenext

## Resumen

matcha-cat-multiaccent-wavenext es un modelo de sintesis de voz (text-to-speech) en catalan empaquetado en formato ONNX para la libreria phoonnx. El modelo original, matxa-tts-cat-multiaccent, fue desarrollado por Projecte AINA y este repositorio lo redistribuye el proyecto Phoonnx como parte de su coleccion de voces Matcha-TTS listas para usar en produccion. Resuelve el problema de disponer de una voz catalana con acentos multiples ejecutable en inferencia local sin depender de frameworks de entrenamiento pesados.

La arquitectura subyacente es Matcha-TTS, un modelo de sintesis neuronal no autorregresivo basado en flow matching que combina un codificador de fonemas, un decoder de duracion y un generador acustico condicionado por difusion de flujo. El repositorio pesa aproximadamente 0,1 GB, lo que refleja un modelo compacto orientado a despliegue en CPU y dispositivos con recursos limitados. La entrada de texto se realiza mediante fonemas espeak-ng en alfabeto IPA, lo que exige un front-end de fonemizacion previo.

Su relevancia actual radica en que ofrece una via practica para integrar TTS catalan en asistentes de voz open source (OpenVoiceOS) y en pipelines de audio sin GPU dedicada. La licencia GPL-3.0 condiciona su uso comercial, y el modelo esta disenado especificamente para el catalan con variacion de acentos, un nicho poco cubierto por los sistemas TTS multilingues generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (flow matching, no autorregresivo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos empaquetados en ONNX) |
| Idiomas soportados | catalan (ca) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Matcha-TTS es un modelo de sintesis de voz no autorregresivo que emplea flow matching para generar espectrogramas mel a partir de una secuencia de fonemas. La arquitectura incluye un codificador de texto sobre fonemas IPA, un predictor de duraciones y un decoder generativo condicionado por un proceso de flujo continuo, lo que permite sintesis en pocos pasos y con baja latencia comparado con modelos autorregresivos o de difusion clasicos. El modelo original de Projecte AINA esta entrenado para catalan con multiples acentos, aunque el repositorio no detalla el volumen de horas de audio, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino adicional.

La innovacion principal de este empaquetado es la conversion a ONNX y la integracion con el front-end de phoonnx y scriptconv, que normaliza el texto y lo convierte a fonemas mediante espeak-ng (o su port espyak). Esta separacion entre fonemizacion y generacion acustica permite sustituir el front-end sin reentrenar el modelo, aunque introduce dependencia de la calidad de espeak-ng para el catalan. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre detalles del dataset en la documentacion proporcionada.

## Capacidades

- Sintesis de voz en catalan a partir de texto escrito, con salida en fichero WAV.
- Variacion de acentos del catalan, heredada del modelo upstream multiaccent.
- Entrada basada en fonemas IPA generados por espeak-ng, lo que permite control fino de la pronunciacion si se manipulan los fonemas.
- Integracion con OpenVoiceOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecucion en CPU mediante ONNX Runtime, sin requerir GPU.
- Normalizacion de texto y conversion de script a traves de scriptconv.
- Soporte de multiples voces dentro de la coleccion Matcha-TTS de phoonnx.
- No soporta tool calling, razonamiento multi-paso ni otras capacidades de modelos de lenguaje; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz locales en OpenVoiceOS: el modelo se selecciona mediante configuracion en mycroft.conf y sintetiza respuestas en catalan en tiempo real gracias a su formato ONNX y su ejecucion en CPU.
- Lectura de articulos y notificaciones en catalan: integrado en un pipeline de texto a audio, permite convertir boletines o alertas en voz sin depender de servicios en la nube, con la ventaja de que los datos no salen del dispositivo.
- Accesibilidad para personas con discapacidad visual: un lector de pantalla puede enviar el texto seleccionado al modelo y reproducir la sintesis en catalan con acentos regionales, cubriendo necesidades de usuarios de distintas variantes dialectales.
- Generacion de audiolibros y contenido editorial: el modelo puede narrar textos largos divididos en fragmentos, manteniendo una voz consistente y permitiendo elegir el acento segun el publico objetivo.
- Pruebas de pronunciacion y aprendizaje de idiomas: al aceptar fonemas IPA directamente, se puede usar para comparar la pronunciacion generada con la esperada y construir ejercicios de fonetica catalana.
- Prototipado de interfaces conversacionales: equipos que desarrollan asistentes en catalan pueden integrar la voz en fases tempranas sin coste de API, sustituyendo el front-end de fonemas si necesitan otro idioma o acento.
- Generacion de avisos y locuciones para sistemas embebidos: el reducido tamano del repositorio (0,1 GB) y la inferencia ONNX permiten desplegarlo en dispositivos de recursos limitados para anuncios automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en modo CPU; en GPU, el modelo es lo bastante pequeno como para caber en cualquier GPU moderna con menos de 1 GB de memoria, aunque no se especifica el consumo exacto.
- GPU recomendadas: no se detallan; al ejecutarse via ONNX Runtime puede usar CPU o GPU compatible con ONNX Runtime (CUDA, DirectML, CoreML).
- Cabe en GPU de consumo: si, practicamente cualquier GPU de consumo reciente, aunque el caso de uso principal es CPU.
- Opciones de despliegue: phoonnx (Python), OpenVoiceOS mediante ovos-tts-plugin-phoonnx, y ONNX Runtime directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto / entrada | Licencia | Formato |
|---|---|---|---|---|---|
| matcha-cat-multiaccent-wavenext | Matcha-TTS (flow matching) | Catalan | Fonemas espeak IPA | GPL-3.0 | ONNX |
| projecte-aina/matxa-tts-cat-multiaccent | Matcha-TTS (flow matching) | Catalan | Fonemas espeak IPA | GPL-3.0 | Pesos originales (no ONNX) |
| Otras voces Matcha-TTS de la coleccion Phoonnx | Matcha-TTS | Segun cada voz | Fonemas espeak IPA | Segun cada voz | ONNX |

La comparativa se limita a la familia Matcha-TTS porque no se dispone de datos de rendimiento de alternativas como VITS o XTTS en la informacion proporcionada. El modelo upstream es funcionalmente equivalente, pero este empaquetado anade compatibilidad ONNX y el front-end de phoonnx.

## Limitaciones y advertencias

- Licencia GPL-3.0: cualquier uso comercial o distribucion derivada debe cumplir las obligaciones de copyleft de la GPL, lo que puede ser incompatible con productos propietarios.
- Dependencia de espeak-ng: la calidad de la sintesis depende de la fonemizacion; el uso del port espyak puede producir pronunciaciones incorrectas en algunas palabras, segun advierte el autor.
- Solo catalan: no soporta otros idiomas, y la cobertura de acentos depende del modelo upstream.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede generar pronunciaciones erroneas o artefactos en palabras fuera de dominio, siglas o numeros mal normalizados.
- Sin datos de benchmarks ni de evaluacion subjetiva (MOS) en la informacion disponible, por lo que la calidad percibida no esta cuantificada.
- El repositorio tiene pocas descargas (117) y cero likes, lo que sugiere una validacion comunitaria limitada.
- No se detallan sesgos de generacion por acento o genero; la variacion de acentos puede no representar todas las variantes dialectales del catalan.
- En produccion conviene monitorizar la normalizacion de texto de scriptconv, ya que errores en esa fase degradan directamente la salida de audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/matcha-cat-multiaccent-wavenext
- Modelo upstream: https://huggingface.co/projecte-aina/matxa-tts-cat-multiaccent
- Coleccion Matcha-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/matcha-tts-6af8ea8f6a5b1af4d985d2ad
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
