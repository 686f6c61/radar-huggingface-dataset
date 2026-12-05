# RL10x/tiny-voca-indic-30m

## Resumen

Tiny Voca Indic 30M es un modelo de síntesis de voz (text-to-speech) multilingüe desarrollado por RL10x, orientado a 14 lenguas de la India. Con 29,5 millones de parámetros, es un modelo deliberadamente pequeño cuyo objetivo es ejecutarse en CPU sin necesidad de GPU, manteniendo una calidad de voz inteligible y estilos expresivos. Emplea una arquitectura de transformer pequeño que predice timing, tono (pitch) y espectro, junto con un renderizador armónico-más-ruido por bin que genera la forma de onda directamente, sin vocoder neuronal separado.

El modelo forma parte de la familia Tiny Voca, siendo el hermano multilingüe de Tiny Voca Hindi 5M y Tiny Voca Hindi 9.7M. Su principal innovación es un conjunto compartido de fonemas para las 14 lenguas, con un identificador de idioma asociado a cada fonema, lo que permite cambiar de idioma sin cambiar de arquitectura ni de motor de inferencia. Incluye además la capacidad de leer palabras en inglés escritas en alfabeto latino dentro de una frase, usando pronunciación inglesa con la misma voz.

Es relevante para escenarios de despliegue en entornos con recursos limitados (dispositivos embebidos, portátiles, servidores sin GPU) donde se necesite cobertura de lenguas indias con latencia muy baja. El motor C++ incluido reporta una velocidad de síntesis aproximadamente 20 veces superior al tiempo real en un portátil con CPU Intel i5-13450HX. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer pequeño (predicción de timing, pitch y espectro) + renderizador armónico-más-ruido por bin |
| Parámetros totales | 29.481.259 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits (GGUF); otros no disponibles |
| Idiomas soportados | hi, bn, ur, or, ta, kn, te, ml, sa, sd, mni, pa, mr, gu (14 lenguas indias) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue el diseño de la familia Tiny Voca: un transformer de pequeño tamaño predice tres componentes acústicos (timing o duración de fonemas, pitch y espectro), y un renderizador armónico-más-ruido por bin sintetiza la forma de onda directamente a 24 kHz. No hay vocoder neuronal separado, lo que reduce drásticamente el coste computacional y el tamaño del modelo. La novedad respecto a los modelos Hindi previos es un conjunto fonético unificado para las 14 lenguas, con una etiqueta de idioma por fonema, lo que permite una sola red compartida en lugar de 14 modelos independientes.

Los datos de entrenamiento provienen del dataset ai4bharat/Rasa, con una voz femenina por idioma. El volumen de audio de entrenamiento varía entre 16,8 h (guyaratí) y 25,4 h (bengalí), sumando aproximadamente 292 h en total. La fonemización se realiza con distintas fuentes según la lengua: reglas propias del hindi, eSpeak NG, Epitran, o reglas del hindi tras transliteración (para guyaratí y manipurí). No se especifica en la información disponible si hubo RLHF, DPO u otras etapas de alineación. El modelo soporta ocho estilos de habla: neutral, conversacional, happy, sad, anger, fear, surprise y disgust.

## Capacidades

- Síntesis de voz en 14 lenguas indias: hindi, bengalí, urdu, odia, tamil, kannada, telugu, malayú, sánscrito, sindhi, manipurí, panyabí, maratí y guyaratí.
- Una voz femenina por idioma (voz y lengua están ligadas en este modelo).
- Ocho estilos de habla: neutral, conversacional, happy, sad, anger, fear, surprise y disgust.
- Normalización de números, fechas, horas y moneda a palabras antes de la síntesis.
- Pronunciación de palabras inglesas en alfabeto latino dentro de una frase, con pronunciación inglesa y la misma voz.
- Salida de audio a 24 kHz.
- Inferencia en CPU con motor C++ incluido.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz para lenguas indias en dispositivos sin GPU: el modelo cabe en CPU y sintetiza a ~20x tiempo real, adecuado para altavoces inteligentes, terminales de punto de venta o quioscos en regiones con hardware limitado.
- Lectura de notificaciones y alertas en aplicaciones móviles: con 29,5M de parámetros y formato GGUF de 8 bits, puede integrarse en apps Android o iOS que necesiten TTS offline en varias lenguas indias sin descargar modelos de cientos de MB.
- Accesibilidad para personas con discapacidad visual: lectura de pantalla en 14 lenguas con normalización de números, fechas y moneda, lo que evita errores de pronunciación en contenido financiero o de agenda.
- Audiolibros y contenido educativo de bajo coste: la ventana de contexto no está documentada, pero los ejemplos de la model card incluyen pasajes de 37,6 s de audio generados en 1,13 s, lo que permite narrar párrafos largos con latencia baja.
- Atención al cliente automatizada en lenguas regionales: el estilo conversacional y los estilos emocionales permiten respuestas habladas con entonación adecuada en sistemas IVR o chatbots de voz.
- Localización de contenido multimedia: doblaje de vídeos o podcasts a las 14 lenguas con una sola infraestructura, usando el estilo neutral o conversacional según el registro.
- Sistemas de megafonía y anuncios públicos en estaciones o aeropuertos: la velocidad de síntesis en CPU permite generar anuncios en tiempo real sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de velocidad de inferencia: 570 s de audio generados en 21,1 s con el GGUF de 8 bits en un Intel i5-13450HX con 12 hilos, lo que equivale a aproximadamente 27x tiempo real en ese hardware (el autor indica ~20x en términos generales). Los ejemplos individuales muestran latencias de 0,12 a 0,32 s para clips de 4,6 a 11,7 s, y de 1,13 s para un pasaje de 37,6 s.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el modelo en GGUF de 8 bits ocupa aproximadamente 0,3 GB en disco.
- GPU recomendadas: no son necesarias; el modelo está diseñado para CPU. No se documentan requisitos de GPU.
- Cabe en cualquier CPU moderna: el autor lo ejecuta en un Intel i5-13450HX con 12 hilos.
- Opciones de despliegue: motor C++ incluido en el repositorio; el formato GGUF es compatible con llama.cpp en principio, aunque la arquitectura TTS personalizada puede requerir el motor específico del autor.
- Latencia y throughput: ~20-27x tiempo real en CPU de portátil; clips cortos en 0,12-0,32 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Tiny Voca Indic 30M | 29,5M | 14 indias | No disponible | CC-BY-4.0 | GGUF | CPU, 8 estilos, 24 kHz |
| Tiny Voca Hindi 9.7M | 9,7M | 1 (hindi) | No disponible | No disponible en la información | No disponible | Mismo diseño, solo hindi |
| Tiny Voca Hindi 5M | 5M | 1 (hindi) | No disponible | No disponible en la información | No disponible | Mismo diseño, solo hindi |

No se dispone de datos de benchmarks comparativos con otros modelos TTS (por ejemplo, Coqui TTS, Piper o VITS) en la información proporcionada.

## Limitaciones y advertencias

- Una sola voz por idioma: no hay selección de hablante ni clonación de voz; voz y lengua están acopladas.
- El modelo está entrenado únicamente con voces femeninas de Rasa, lo que puede introducir sesgo de género en la percepción del asistente.
- El volumen de audio de entrenamiento es reducido (16,8-25,4 h por lengua), lo que puede limitar la naturalidad y cobertura prosódica en dominios específicos.
- Riesgo de errores de pronunciación en palabras fuera del vocabulario o en textos con mezcla de escrituras no contempladas.
- No se documenta la longitud máxima de texto de entrada; los ejemplos más largos son de 37,6 s de audio, por lo que textos muy extensos pueden requerir segmentación.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige citar al autor y la licencia; conviene revisar los términos del dataset Rasa para usos derivados.
- El motor de inferencia es C++ propietario del autor; la integración en pipelines Python no está documentada en la información disponible.
- No hay datos publicados sobre alucinaciones, sesgos demográficos o robustez ante texto ruidoso; se recomienda evaluación propia antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RL10x/tiny-voca-indic-30m
- Tiny Voca Hindi 5M: https://huggingface.co/RL10x/tiny-voca-hindi-5m
- Tiny Voca Hindi 9.7M: https://huggingface.co/RL10x/tiny-voca-hindi
- Dataset Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Ejemplos de audio: https://huggingface.co/RL10x/tiny-voca-indic-30m/resolve/main/samples/style_neutral.wav (y demás archivos en la carpeta samples del repositorio)
