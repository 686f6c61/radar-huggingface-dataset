# Phoonnx/styletts2-eu_es-hitz-ahotts

## Resumen

styletts2-eu_es-hitz-ahotts es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura StyleTTS2, desarrollado originalmente por el centro HiTZ (Universidad del Pais Vasco) y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo esta especializado en euskera (codigo de idioma eu-ES) y convierte texto en audio inteligible mediante un front-end fonemico basado en AhoTTS que transforma la entrada textual en fonemas IPA antes de la sintesis.

El modelo resuelve el problema de la sintesis de voz de calidad en una lengua de bajos recursos como el euskera, donde las opciones comerciales son escasas. Al estar empaquetado en ONNX, permite inferencia sin dependencias de frameworks de deep learning pesados, lo que facilita su despliegue en entornos de produccion, asistentes de voz embebidos y sistemas como OVOS (Open Voice OS).

Con un tamano de repositorio de 0,3 GB y licencia Apache-2.0, el modelo esta pensado para integraciones en pipelines de TTS dentro de asistentes personales y aplicaciones de voz en euskera. La relevancia actual radica en la escasez de modelos TTS open source de calidad para lenguas minoritarias y en la posibilidad de ejecutarlo en infraestructura modesta gracias a su formato ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | euskera (eu-ES) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,3 GB |
| Entrada de texto | fonemas ahotts (alfabeto IPA) |
| Front-end fonemico | AhoTTSPhonemizer (scriptconv[eu]) |
| Voces incluidas | hitz/eu-antton, hitz/eu-maider |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo se basa en StyleTTS2, una arquitectura de sintesis de voz neuronal que combina un generador de audio con un discriminador de estilo y modulos de difusion para producir habla natural. StyleTTS2 se caracteriza por separar el contenido linguistico del estilo prosodico, lo que permite generar voces con entonacion natural y control sobre el estilo. El modelo original fue entrenado por HiTZ Center sobre corpus de euskera, aunque la model card no detalla el numero de horas de audio, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino especifico.

El empaquetado de Phoonnx convierte los pesos originales a ONNX y anade un front-end de texto basado en scriptconv, que normaliza el texto de entrada y lo transforma en fonemas IPA mediante el fonemizador AhoTTS. Esta separacion entre front-end fonemico y modelo acustico permite que el modelo reciba directamente fonemas, lo que simplifica el pipeline de inferencia y mejora la consistencia en la pronunciacion del euskera. No se dispone de informacion sobre innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Sintesis de voz a partir de texto en euskera (eu-ES) con salida en formato WAV.
- Conversion texto a fonemas IPA mediante el fonemizador AhoTTS integrado en scriptconv.
- Dos voces disponibles: hitz/eu-antton y hitz/eu-maider.
- Generacion de audio con estilo prosodico natural propio de StyleTTS2.
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Inferencia en formato ONNX, sin necesidad de PyTorch en tiempo de ejecucion.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo TTS).
- No soporta vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada exclusivamente al euskera.

## Casos de uso

- Asistentes de voz en euskera: el modelo puede integrarse en OVOS o en asistentes personalizados para leer respuestas y notificaciones en euskera, aprovechando el plugin ovos-tts-plugin-phoonnx y su formato ONNX ligero.
- Lectura de contenido web y articulos: un pipeline que extraiga texto de paginas en euskera y lo sintetice con el modelo permite crear lectores de pantalla o aplicaciones de accesibilidad para hablantes de euskera.
- Sistemas de navegacion y avisos hablados: la baja latencia esperada de un modelo ONNX de 0,3 GB permite generar avisos cortos en tiempo real para aplicaciones de transporte o movilidad.
- Audiolibros y podcast automatizados: el modelo puede narrar textos largos en euskera, con la posibilidad de alternar entre las dos voces disponibles para dar variedad a la narracion.
- Educacion y aprendizaje de euskera: aplicaciones de aprendizaje de idiomas pueden usar el modelo para generar pronunciaciones de referencia de palabras y frases, apoyandose en la salida fonemica IPA para mostrar la transcripcion.
- Accesibilidad para personas con discapacidad visual: integracion en lectores de pantalla que necesiten sintesis de voz en euskera, con despliegue local gracias al formato ONNX y a la licencia Apache-2.0.
- Generacion de locuciones para contenidos multimedia: creadores de video o audio pueden generar voces en euskera para doblaje o narracion sin depender de servicios comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un repositorio de 0,3 GB en ONNX, se estima un consumo de memoria en el rango de 1-2 GB, aunque no se confirma en la model card.
- GPU recomendadas: no especificadas; al ser un modelo ONNX de 0,3 GB, deberia ejecutarse en GPU consumer como RTX 3060, RTX 4060 o superiores, asi como en CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2 GB de VRAM, aunque no se confirma.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS, y ONNX Runtime para inferencia directa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| styletts2-eu_es-hitz-ahotts | StyleTTS2 | eu-ES | Apache-2.0 | ONNX | Hugging Face (Phoonnx) |
| HiTZ/StyleTTS2-eu | StyleTTS2 | eu-ES | Apache-2.0 | no disponible | Hugging Face (HiTZ) |
| Otros modelos StyleTTS2 de la coleccion Phoonnx | StyleTTS2 | varios | Apache-2.0 | ONNX | Hugging Face (Phoonnx) |

La comparativa con modelos de otros idiomas o arquitecturas no esta disponible en la informacion proporcionada. El modelo upstream HiTZ/StyleTTS2-eu es la referencia directa, del que este empaquetado deriva.

## Limitaciones y advertencias

- El modelo solo soporta euskera (eu-ES); no genera voz en otros idiomas.
- Al ser un modelo TTS, no realiza razonamiento, generacion de texto ni tool calling.
- No se dispone de informacion sobre sesgos en la voz generada, aunque al entrenarse con corpus de euskera podria reflejar sesgos de los hablantes del dataset original.
- Riesgo de errores de pronunciacion en palabras extranjeras, siglas o neologismos no presentes en el corpus de entrenamiento, ya que el front-end fonemico AhoTTS puede no cubrirlos correctamente.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream HiTZ/StyleTTS2-eu y de las dependencias (scriptconv, phoonnx) antes de un despliegue en produccion.
- La model card no detalla el numero de parametros, la composicion del dataset ni los resultados de evaluacion, lo que limita la evaluacion rigurosa de su calidad.
- El modelo requiere instalar la extra scriptconv[eu] y el fonemizador AhoTTS, lo que anade dependencias al pipeline.
- No se han publicado metricas de latencia ni throughput, por lo que el rendimiento en produccion debe validarse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/styletts2-eu_es-hitz-ahotts
- Modelo upstream HiTZ/StyleTTS2-eu: https://huggingface.co/HiTZ/StyleTTS2-eu
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion StyleTTS2 de Phoonnx: https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7
