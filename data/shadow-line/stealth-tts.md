# shadow-line/stealth-tts

## Resumen

stealth-tts es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por shadow-line, diseñado para ejecutarse en un único núcleo de CPU sin necesidad de GPU. Con solo 103.076 parámetros y 0,44 MB de pesos, es un modelo extremadamente compacto que prioriza la eficiencia y la baja latencia sobre la expresividad o la variedad de voces.

El modelo resuelve el problema de la síntesis de voz en entornos con recursos muy limitados, como dispositivos embebidos, sistemas en tiempo real o aplicaciones donde el coste computacional y la latencia son críticos. Su arquitectura combina un modelo acústico neuronal compacto con síntesis mediante procesamiento de señal ligero y un front-end de texto basado en reglas y léxico para inglés.

Es relevante porque demuestra que es posible obtener una calidad de voz razonable (UTMOS 4,205) con un modelo de apenas 0,44 MB, un factor de tiempo real de 229x en un solo hilo de CPU y un tiempo hasta el primer audio de 1,5 ms en mediana. Está publicado bajo licencia GPL-3.0 y solo soporta inglés con una única voz fija.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acustico neuronal compacto con sintesis por procesamiento de senal y front-end de texto basado en reglas y lexico |
| Parametros totales | 103.076 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en 0,44 MB, formato nativo) |
| Idiomas soportados | Ingles (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (lectura via checkpoint); runtime en NumPy |
| Frecuencia de muestreo | 24 kHz |
| Voces | Una voz fija |
| Streaming | Si, salida en streaming |
| Tamano de pesos | 0,44 MB |

## Arquitectura y entrenamiento

La model card describe el modelo como un "compacto modelo acustico neuronal con sintesis ligera mediante procesamiento de senal y un front-end de texto basado en reglas y lexico para ingles". El runtime de inferencia es `engine/np_runtime.py`, implementado en NumPy puro, lo que elimina la dependencia de frameworks de deep learning en produccion (aunque se requiere PyTorch solo para leer el checkpoint safetensors).

El front-end de texto convierte numeros, fechas, horas, monedas, unidades y simbolos a palabras habladas mediante reglas y lexico. Para nombres raros y grafias inusuales, el modelo recurre a un "adivinador de pronunciacion aprendido" que puede producir errores. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si la arquitectura emplea transformers, SSM u otra variante, mas alla de la descripcion generica de "modelo acustico neuronal".

## Capacidades

- Sintesis de voz en ingles a 24 kHz con una unica voz fija.
- Salida en streaming con baja latencia (1,5 ms mediana hasta el primer audio).
- Lectura correcta de numeros, fechas, horas, monedas, unidades y simbolos mediante front-end basado en reglas y lexico.
- Ejecucion en un solo nucleo de CPU sin GPU, con un factor de tiempo real de 229x.
- Runtime en NumPy puro, sin dependencias de frameworks de deep learning en inferencia.
- No soporta clonacion de voz.
- No soporta otros idiomas distintos del ingles.
- No dispone de capacidades de razonamiento, codigo, vision ni tool calling (es un modelo TTS puro).

## Casos de uso

- **Sistemas embebidos y dispositivos IoT**: el modelo cabe en 0,44 MB de pesos y se ejecuta en un solo hilo de CPU con runtime NumPy, lo que permite integrarlo en dispositivos con recursos muy limitados (Raspberry Pi, microcontroladores con Linux, etc.) para anuncios de voz locales sin conexion a la nube.
- **Aplicaciones de accesibilidad en tiempo real**: gracias a su latencia de 1,5 ms hasta el primer audio y su capacidad de streaming, puede usarse para leer en voz alta texto de pantalla, notificaciones o mensajes en aplicaciones de asistencia a personas con discapacidad visual, donde la inmediatez es critica.
- **Avisos y notificaciones en produccion**: el front-end basado en reglas convierte correctamente numeros, fechas, horas y monedas a palabras, lo que lo hace adecuado para sistemas de alertas (por ejemplo, "El presupuesto es 2,5 millones de dolares" o "La reunion se movio a las 3:45 pm del 12/18") sin necesidad de preprocesar el texto manualmente.
- **Sintesis de voz en pipelines de bajo coste**: al no requerir GPU y consumir un solo hilo de CPU, puede desplegarse en contenedores ligeros o funciones serverless para generar locuciones bajo demanda en aplicaciones de lectura de articulos, resumenes o correos.
- **Prototipado y demos de TTS**: su instalacion sencilla (NumPy, scipy, safetensors, soundfile) y su runtime sin dependencias pesadas lo hacen util para prototipos rapidos de interfaces habladas o pruebas de concepto de asistentes de voz en entornos de desarrollo con recursos limitados.
- **Generacion de audio para pruebas automatizadas**: en pipelines de CI/CD o tests de integracion de aplicaciones de audio, el modelo puede generar locuciones de referencia de forma rapida y determinista en CPU, sin necesidad de infraestructura GPU.
- **Locucion de contenido en ingles en entornos offline**: aplicaciones de lectura de noticias, manuales o documentacion que deban funcionar sin conexion y con un unico idioma pueden usar el modelo para sintetizar voz localmente.

## Benchmarks y rendimiento

Los datos de evaluacion provienen de los scripts del Open TTS Leaderboard, medidos en un hilo de un Intel Xeon Gold 5317. El WER se obtiene con el modelo ASR del leaderboard y UTMOS es la naturalidad predicha (escala 1-5).

| Conjunto de prueba | WER (%) |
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
| Factor de tiempo real (1 hilo CPU, frases completas) | 229x |
| Tiempo hasta el primer audio en streaming (CV3 en, p50 / p95) | 1,5 / 2,1 ms |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la informacion disponible.

## Requisitos de hardware

- **VRAM**: no requiere GPU; el modelo se ejecuta en CPU con runtime NumPy. Los pesos ocupan 0,44 MB.
- **GPU recomendadas**: no aplica; el modelo esta disenado para CPU. No se han publicado datos de rendimiento en GPU.
- **Consumer GPU**: no es necesario; funciona en cualquier CPU moderna.
- **CPU**: un unico hilo de CPU es suficiente (medido en Intel Xeon Gold 5317). Se recomienda limitar BLAS de NumPy a un hilo (`OMP_NUM_THREADS=1`) para minimizar la latencia.
- **Opciones de despliegue**: runtime propio en NumPy (`engine/np_runtime.py`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de estas caracteristicas).
- **Latencia y throughput**: 229x tiempo real en un hilo de CPU para frases completas; tiempo hasta el primer audio en streaming de 1,5 ms (p50) y 2,1 ms (p95).
- **Dependencias**: numpy, scipy, safetensors, verbalis, soundfile, huggingface_hub; PyTorch solo para leer el checkpoint.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la informacion proporcionada. Como referencia cualitativa, el modelo se posiciona en la categoria de TTS ultraligeros para CPU, donde alternativas habituales como Piper, eSpeak NG o modelos TTS de tamano reducido suelen ocupar ordenes de magnitud mas de espacio (decenas o cientos de MB) y no siempre ofrecen streaming con latencias de milisegundos. Sin embargo, no se han proporcionado numeros de esos modelos en la informacion disponible para una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| stealth-tts | 103.076 | No aplica (TTS) | GPL-3.0 | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Solo ingles**: el modelo no soporta otros idiomas; cualquier texto en otro idioma producira una pronunciacion incorrecta o fallida.
- **Una unica voz fija**: no hay variedad de voces ni control de estilo, emocion o prosodia mas alla de la voz entrenada.
- **Sin clonacion de voz**: no es posible adaptar la voz a un hablante concreto.
- **Pronunciacion de nombres raros**: los nombres poco comunes y grafias inusuales recurren a un adivinador de pronunciacion aprendido y pueden pronunciarse mal.
- **Riesgo de alucinacion**: no aplica en el sentido de generacion de texto, pero el front-end basado en reglas puede producir lecturas erroneas de simbolos o formatos no contemplados.
- **Licencia GPL-3.0**: el uso comercial requiere contactar con el autor (zigglyjack@gmail.com) para obtener otra licencia; la GPL-3.0 impone obligaciones de copyleft sobre el codigo y los pesos.
- **Madurez del proyecto**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor indica que los numeros oficiales del leaderboard se enlazaran cuando se publiquen; conviene tratar los resultados como preliminares.
- **Dependencias de terceros**: existen componentes de terceros con sus propias licencias recogidas en `THIRD_PARTY_NOTICES`, que deben revisarse antes de un uso en produccion.
- **Sin datos de entrenamiento**: no se ha publicado informacion sobre el dataset, el numero de tokens ni el proceso de entrenamiento, lo que dificulta evaluar sesgos o cobertura linguistica.

## Enlaces

- Hugging Face: https://huggingface.co/shadow-line/stealth-tts
- Muestras de audio: https://huggingface.co/shadow-line/stealth-tts/resolve/main/samples/hello.wav
- Muestras de audio (historia): https://huggingface.co/shadow-line/stealth-tts/resolve/main/samples/story.wav
- Muestras de audio (pregunta): https://huggingface.co/shadow-line/stealth-tts/resolve/main/samples/question.wav
- Muestras de audio (numeros): https://huggingface.co/shadow-line/stealth-tts/resolve/main/samples/numbers.wav
- Muestras de audio (tiempo): https://huggingface.co/shadow-line/stealth-tts/resolve/main/samples/weather.wav
- Contacto para licencias comerciales: zigglyjack@gmail.com
