# RL10x/tiny-voca-indic-30m

## Resumen

Tiny Voca Indic 30M es un modelo de síntesis de voz (text-to-speech) multilingüe desarrollado por RL10x, diseñado específicamente para 14 lenguas de la India. Con 29,5 millones de parámetros, es un modelo extremadamente compacto que prioriza la eficiencia sobre la calidad máxima, hasta el punto de que puede ejecutarse en CPU a aproximadamente 20 veces la velocidad de tiempo real según el motor C++ incluido por el autor. Es el hermano multilingüe de Tiny Voca Hindi 5M, del mismo desarrollador.

El modelo cubre hindi, bengalí, urdu, odia, tamil, kannada, telugu, malayo, sánscrito, sindhi, manipuri, punyabí, maratí y guyaratí, con una voz femenina por idioma y ocho estilos de habla (neutral, conversacional, alegre, triste, enfadado, asustado, sorprendido y asqueado). Además, procesa números, fechas y cantidades monetarias convirtiéndolos a palabras antes de la síntesis, y lee las palabras en inglés intercaladas en una frase con pronunciación inglesa.

Su relevancia actual radica en la combinación de tres factores: cobertura lingüística amplia para el subcontinente indio, un tamaño que permite despliegue en hardware muy modesto (incluso sin GPU) y una licencia CC-BY-4.0 que facilita su adopción comercial con atribución. Está publicado en formato GGUF de 8 bits, lo que refuerza su orientación a inferencia ligera.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; no se detalla la topología interna en la información proporcionada) |
| Parámetros totales | 29.481.259 (29,5 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF de 8 bits (única cuantización mencionada) |
| Idiomas soportados | hi, bn, ur, or, ta, kn, te, ml, sa, sd, mni, pa, mr, gu (14 lenguas indias); lectura de palabras en inglés dentro de frases |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (librería gguf); tamaño del repositorio 0,3 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (no se especifica si es un transformer, un modelo acústico basado en difusión, un vocoder neuronal o una combinación). Lo que sí se indica es que se distribuye como GGUF de 8 bits y que el autor incluye un motor de inferencia en C++ optimizado para CPU, con el que se generan las muestras publicadas en la model card. El modelo está entrenado sobre el dataset ai4bharat/Rasa, un corpus de habla india multilingüe.

No se han publicado en la información proporcionada datos sobre el número de tokens o horas de audio de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá del pipeline de normalización de texto (conversión de números, fechas y moneda a palabras) y del motor C++ de inferencia en CPU.

## Capacidades

- Síntesis de voz en 14 lenguas indias con una voz femenina por idioma.
- Ocho estilos de habla controlables: neutral, conversacional, alegre, triste, enfadado, asustado, sorprendido y asqueado.
- Normalización de texto: convierte números, fechas, horas y cantidades monetarias (por ejemplo, ₹24.999) a palabras antes de sintetizar.
- Pronunciación de palabras en inglés insertadas en frases en lenguas indias.
- Generación de audio de duración variable: las muestras publicadas van de 4,3 s a 67,8 s de audio.
- Inferencia en CPU con el motor C++ incluido, sin necesidad de GPU.
- No se documentan capacidades de clonación de voz, control de prosodia fino por fonema, tool calling ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- Lectura de noticias y boletines en lenguas regionales: el modelo puede sintetizar pasajes largos (se documentan muestras de hasta 67,8 s de audio generadas en 1,86 s) con normalización automática de cifras y fechas, adecuado para portales de noticias que publican en varias lenguas indias.
- Atención al cliente por voz en centros de contacto: con 14 idiomas y estilos conversacionales, permite generar respuestas habladas en la lengua del usuario sin depender de servicios cloud, lo que reduce costes y latencia en despliegues on-premise.
- Accesibilidad para personas con discapacidad visual: al ejecutarse en CPU a unas 20 veces tiempo real, puede integrarse en lectores de pantalla de bajo consumo o en dispositivos sin GPU para leer contenido en hindi, tamil, bengalí u otras lenguas.
- Sistemas de megafonía y anuncios automatizados: en estaciones, aeropuertos o comercios, la generación rápida en CPU permite anuncios dinámicos en la lengua local con conversión de horarios y precios a palabras.
- Audiolibros y contenido educativo: la disponibilidad de ocho estilos permite narrar material didáctico con entonación neutra o expresiva según el contexto, y el tamaño reducido (0,3 GB de repositorio) facilita su empaquetado en aplicaciones móviles o dispositivos embebidos.
- Localización de vídeos y pódcasts: el soporte de 14 lenguas y la lectura de términos en inglés intercalados simplifican el doblaje de contenido técnico que mezcla inglés e idiomas locales.
- Prototipado rápido de interfaces de voz: al ser un GGUF de 8 bits con motor C++ y licencia CC-BY-4.0, un equipo puede validar un producto de voz multilingüe en horas sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son tiempos de generación medidos con el motor C++ en CPU de portátil y el GGUF de 8 bits, según las muestras de la model card:

| Muestra | Duración del audio | Tiempo de generación | Factor tiempo real aproximado |
|---|---|---|---|
| Hindi neutral (7,8 s) | 7,8 s | 0,20 s | ~39x |
| Hindi conversacional (5,4 s) | 5,4 s | 0,14 s | ~39x |
| Hindi enfadado (4,8 s) | 4,8 s | 0,12 s | ~40x |
| Hindi neutral, pasaje largo (37,6 s) | 37,6 s | 1,13 s | ~33x |
| Hindi neutral, pasaje largo (67,8 s) | 67,8 s | 1,86 s | ~36x |

El autor afirma una velocidad de aproximadamente 20 veces tiempo real; las muestras individuales superan ese valor, lo que sugiere que la cifra de 20x es una estimación conservadora para uso sostenido.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el motor C++ incluido, que funciona en CPU; el repositorio completo ocupa 0,3 GB, por lo que la memoria necesaria es del orden de cientos de megabytes.
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU. Cualquier GPU con soporte de GGUF podría ejecutarlo, pero no hay datos de rendimiento en GPU.
- Cabe en GPU de consumo: sí, con enorme margen, dado su tamaño de 29,5 M de parámetros, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: motor C++ incluido por el autor; al estar en formato GGUF, es compatible con el ecosistema llama.cpp/Ollama para el formato, si bien la información no confirma soporte específico de estos runners para la tarea TTS.
- Latencia y throughput: según las muestras, entre 0,11 s y 1,86 s por clip en CPU de portátil, con factores de tiempo real de aproximadamente 33x a 40x.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Tiny Voca Indic 30M | 29,5 M | 14 lenguas indias | no disponible | CC-BY-4.0 | GGUF | Voz femenina, 8 estilos, motor C++ CPU |
| Tiny Voca Hindi 5M (mismo autor) | 5 M | hindi | no disponible | no disponible en la información | no disponible | Hermano monolingüe, menor tamaño |
| Alternativas TTS multilingües de gran escala | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información sobre modelos comparables de la misma categoría (TTS indio de tamaño reducido) en los datos proporcionados; la comparativa queda limitada al hermano monolingüe del mismo autor.

## Limitaciones y advertencias

- Una sola voz femenina por idioma: no hay voces masculinas ni variedad de hablantes, lo que limita aplicaciones que requieran diversidad vocal.
- Calidad esperable de un modelo de 29,5 M de parámetros: la model card no publica métricas objetivas (MOS, WER) que permitan evaluar la naturalidad frente a modelos mayores.
- Sin datos sobre sesgos: no se documenta el equilibrio de acentos, dialectos o registros dentro de cada lengua; el dataset ai4bharat/Rasa puede no representar toda la variación dialectal.
- Riesgo de errores en la normalización de texto: aunque el modelo convierte números, fechas y moneda a palabras, no se especifica la cobertura de formatos ni su robustez ante entradas ambiguas.
- Cobertura de contexto no documentada: se desconoce la longitud máxima de texto que el modelo puede sintetizar de una vez; las muestras más largas alcanzan 67,8 s de audio.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero exige acreditar al autor y no impone restricciones adicionales; conviene revisar los términos del dataset ai4bharat/Rasa para usos derivados.
- Despliegue: el motor de referencia es C++ y está orientado a CPU; no se confirma compatibilidad con runners TTS estándar del ecosistema GGUF, lo que puede requerir integración a medida.
- Idiomas: aunque cubre 14 lenguas, no se detalla la calidad relativa entre ellas; lenguas con menos recursos como mni o sa podrían presentar peor rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RL10x/tiny-voca-indic-30m
- Modelo hermano monolingüe (Tiny Voca Hindi 5M): https://huggingface.co/RL10x/tiny-voca-hindi-5m
- Dataset de entrenamiento (ai4bharat/Rasa): https://huggingface.co/datasets/ai4bharat/Rasa
- Muestras de audio: disponibles en el repositorio del modelo bajo la ruta `samples/` (por ejemplo, https://huggingface.co/RL10x/tiny-voca-indic-30m/resolve/main/samples/style_neutral.wav)
