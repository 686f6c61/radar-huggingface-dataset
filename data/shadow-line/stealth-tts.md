# shadow-line/stealth-tts

## Resumen

Stealth TTS es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por el usuario shadow-line, diseñado para funcionar en un único núcleo de CPU sin necesidad de GPU. Con tan solo 103.076 parámetros y 0,44 MB de pesos, el modelo genera audio a 24 kHz con una voz fija y soporte de salida en streaming. Su propuesta principal es la eficiencia extrema: según la model card, procesa audio unas 229 veces más rápido que el tiempo real en un solo hilo de CPU y comienza a emitir audio unos 1,5 ms después de la petición (mediana).

El modelo combina un compacto modelo acústico neuronal con síntesis mediante procesamiento de señal ligero y un front-end de texto en inglés basado en reglas y léxico. Esto le permite leer correctamente números, fechas, horas, divisas, unidades y símbolos como palabras. Es relevante ahora porque demuestra que es posible obtener una calidad de voz razonable (UTMOS de 4,205 sobre 5) con un consumo de recursos mínimo, lo que abre la puerta a despliegues en dispositivos embebidos, entornos sin GPU y aplicaciones de baja latencia.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamaño es de 0,0 GB. La licencia es GPL-3.0, con posibilidad de contactar al autor para usos comerciales u otras licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico neuronal compacto con síntesis por procesamiento de señal y front-end de texto basado en reglas y léxico |
| Parametros totales | 103.076 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (0,44 MB de pesos en precisión original) |
| Idiomas soportados | Inglés (en) |
| Licencia | GPL-3.0 (contacto para uso comercial: zigglyjack@gmail.com) |
| Formato de pesos | No disponible en la información proporcionada; el runtime de Python usa NumPy y el paquete pip incluye kernels C++ para Linux x86-64 |
| Frecuencia de muestreo | 24 kHz |
| Voces | Una voz fija |
| Streaming | Sí |

## Arquitectura y entrenamiento

La model card describe un modelo acústico neuronal compacto acompañado de síntesis mediante procesamiento de señal ligero y un front-end de texto en inglés basado en reglas y léxico. El runtime se ejecuta con NumPy en Python, y el paquete `stealth-tts` incluye kernels C++ para Linux x86-64; en otras máquinas se usa NumPy puro. Para minimizar la latencia se recomienda limitar BLAS de NumPy a un solo hilo (por ejemplo, `OMP_NUM_THREADS=1`).

No se proporcionan detalles sobre el conjunto de datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo técnicas de ajuste como RLHF o DPO. Tampoco se describen innovaciones técnicas concretas más allá de la eficiencia extrema del modelo y el front-end de normalización de texto. La evaluación se realizó con los scripts del Open TTS Leaderboard en un solo hilo de un Intel Xeon Gold 5317.

## Capacidades

- Síntesis de voz en inglés a 24 kHz con una voz fija.
- Salida en streaming con baja latencia (tiempo hasta el primer audio de 1,5 ms en mediana y 2,1 ms en el percentil 95 según la model card).
- Lectura de texto real: números, fechas, horas, divisas, unidades y símbolos se pronuncian como palabras.
- Ejecución en un solo núcleo de CPU, sin GPU.
- Inferencia extremadamente rápida: aproximadamente 229 veces el tiempo real en un solo hilo de CPU.
- No soporta clonación de voz.
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo más allá del inglés.

## Casos de uso

- Asistentes de voz en dispositivos embebidos: el modelo se ejecuta en un solo núcleo de CPU con 0,44 MB de pesos, lo que permite integrarlo en hardware con recursos muy limitados, como Raspberry Pi o microcontroladores con Linux, sin necesidad de GPU.
- Lectura de notificaciones y alertas en tiempo real: la latencia de 1,5 ms hasta el primer audio y el soporte de streaming permiten leer avisos de forma casi instantánea en aplicaciones de monitorización o sistemas de alertas.
- Accesibilidad en aplicaciones de escritorio: se puede integrar como motor de lectura de pantalla para personas con discapacidad visual, ya que el consumo de CPU es mínimo y no requiere hardware especializado.
- Normalización de texto hablado: su front-end basado en reglas y léxico convierte correctamente números, fechas, horas, divisas y unidades en palabras, lo que lo hace adecuado para leer informes financieros, horarios o datos meteorológicos.
- Sistemas de megafonía y anuncios automatizados: en entornos como transporte público o comercios, el modelo puede generar anuncios en inglés en tiempo real sobre hardware de bajo coste.
- Pruebas y prototipado de interfaces de voz: para desarrolladores que necesitan un motor TTS ligero en entornos de CI/CD o entornos de pruebas sin GPU, el paquete pip facilita la integración rápida.
- Aplicaciones de lectura de contenido largo: el streaming permite reproducir texto extenso mientras se sigue generando el audio, con un rendimiento de 229 veces el tiempo real que reduce el tiempo de espera.

## Benchmarks y rendimiento

Los datos de evaluación provienen de los scripts del Open TTS Leaderboard ejecutados en un solo hilo de un Intel Xeon Gold 5317. El WER se mide con el modelo ASR del leaderboard y el UTMOS es la naturalidad predicha (escala 1-5).

| Test set | WER (%) |
|---|---|
| Seed-TTS eval (en) | 0,85 |
| CV3 eval (en) | 1,21 |
| MiniMax (en) | 0,26 |
| ZTTS2-Eval Mini, clean (en) | 2,06 |
| Gradium hard sentences (en) | 7,75 |
| **Media** | **2,43** |

| Metrica | Valor |
|---|---|
| UTMOS | 4,205 |
| Factor de tiempo real (1 hilo de CPU, frases completas) | 229x |
| Tiempo hasta el primer audio en streaming (CV3 en, p50 / p95) | 1,5 / 2,1 ms |

No se proporcionan comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MB (no requiere GPU; los pesos ocupan 0,44 MB y se ejecutan en CPU).
- GPU recomendadas: no aplica; el modelo está diseñado para CPU.
- Cabe en cualquier CPU consumer: funciona en un solo núcleo de CPU, incluyendo procesadores de escritorio, portátiles y dispositivos embebidos.
- Opciones de despliegue: paquete pip `stealth-tts` con runtime NumPy y kernels C++ para Linux x86-64; en otras plataformas se usa NumPy puro.
- Latencia y throughput estimados: 229 veces el tiempo real en un solo hilo de CPU; tiempo hasta el primer audio de 1,5 ms (mediana) y 2,1 ms (percentil 95) en streaming.
- Recomendación de rendimiento: limitar BLAS de NumPy a un hilo (`OMP_NUM_THREADS=1`) para obtener la latencia mínima.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No obstante, por su tamaño (103.076 parámetros) y su enfoque en CPU, se diferencia de la mayoría de modelos TTS neuronales, que suelen requerir GPU y tienen millones de parámetros. No se han encontrado datos de benchmarks de alternativas en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- Una única voz fija; no soporta clonación de voz ni selección de hablante.
- Nombres poco comunes y grafías inusuales recurren a un predictor de pronunciación aprendido y pueden pronunciarse incorrectamente.
- El WER en el conjunto Gradium hard sentences es de 7,75 %, notablemente superior a la media de 2,43 %, lo que indica dificultades con frases complejas.
- La licencia GPL-3.0 puede restringir el uso comercial; el autor indica que hay que contactar por correo para usos comerciales u otras licencias.
- No se dispone de información sobre sesgos del modelo, riesgo de alucinación en el sentido de errores de pronunciación o limitaciones de contexto.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que es un proyecto reciente o poco validado por la comunidad.
- Los kernels C++ solo están disponibles para Linux x86-64; en otras plataformas el rendimiento depende de NumPy puro.

## Enlaces

- Hugging Face: https://huggingface.co/shadow-line/stealth-tts
- Muestras de audio: https://huggingface.co/shadow-line/stealth-tts/resolve/main/samples/hello.wav
- Muestras de audio (historia): https://huggingface.co/shadow-line/stealth-tts/resolve/main/samples/story.wav
- Muestras de audio (pregunta): https://huggingface.co/shadow-line/stealth-tts/resolve/main/samples/question.wav
- Muestras de audio (números): https://huggingface.co/shadow-line/stealth-tts/resolve/main/samples/numbers.wav
- Muestras de audio (meteorología): https://huggingface.co/shadow-line/stealth-tts/resolve/main/samples/weather.wav
- Contacto para licencias comerciales: zigglyjack@gmail.com
