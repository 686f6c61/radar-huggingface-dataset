# Suarify/kuih-tts-yiklung-cantonese-1mb-v0.2

## Resumen

kuih-tts-yiklung-cantonese-1mb-v0.2 es un modelo de texto a voz (TTS) en cantonés desarrollado por Suarify, distribuido como un unico fichero ONNX de 985 KB que sintetiza voz masculina a 24 kHz en mono. El modelo acepta caracteres chinos, tanto tradicionales como simplificados, y genera audio a partir de identificadores del vocabulario Kokoro v1.1 producidos por un frontend incluido en el repositorio.

Su relevancia reside en el despliegue: con menos de 1 MB de pesos, se ejecuta en CPU sin GPU y alcanza 29 veces el tiempo real en un solo hilo de un Ryzen 7 7730U, lo que lo hace adecuado para entornos embebidos, navegador o servidores sin acelerador. Es la variante estándar de una familia que incluye una version Fast (992 KB, 67x tiempo real) y un modelo maestro de 9,3 MB.

La arquitectura concreta de la red no se detalla en la model card; se describe como un componente de texto (0,52 M de pesos) y un componente de sonido (0,57 M de pesos) empaquetados a 8 y 4 bits respectivamente. El modelo es solo para cantonés y su evaluacion se basa en metricas automaticas, no en pruebas de escucha humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de dos componentes (texto y sonido); arquitectura concreta no disponible |
| Parametros totales | Aproximadamente 1,09 M (0,52 M texto + 0,57 M sonido) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por linea de texto; `input_ids` int64 [1,T]) |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (sonido) y mayoritariamente 4 bits (texto), desempaquetados al cargar |
| Idiomas soportados | Cantonés (yue) unicamente |
| Licencia | CC-BY-4.0 (pesos); codigo de ejecucion Apache-2.0 |
| Formato de pesos | ONNX (fichero unico de 985 KB) |

## Arquitectura y entrenamiento

El modelo se compone de dos partes: un componente de sonido de 0,57 M de pesos, inicializado desde el modelo Yiklun 1 MB (kuih-tts-yiklun-rojak-1mb-v0.2) y adaptado a esta voz con unas 600 lineas leidas por el modelo de 9 MB (kuih-tts-yiklung-cantonese-9mb-v0.1), y un componente de texto de 0,52 M de pesos que aprendio el timing, el tono y las caracteristicas del modelo de 9 MB a partir de 6.000 lineas. Los pesos se empaquetan a 8 bits en la parte de sonido y mayoritariamente a 4 bits en la de texto, y se desempaquetan una sola vez al cargar el fichero.

La entrada son identificadores del vocabulario Kokoro v1.1 generados por el frontend incluido, junto con tres parametros escalares: `speed` (1 normal, mayor mas rapido), `pitch` (semitonos arriba o abajo, por defecto 0) y `range` (movimiento tonal: 1 normal, 0,5 mas plano, 1,5 mas vivo). El audio de profesor proviene de OmniVoice (k2-fsa/OmniVoice) y el texto de entrenamiento del corpus Multi-purpose Cantonese life-scenarios (leeduckgo/cantonese-life-scenarios-corpus, CC-BY-4.0). La conversion de jyutping y de escritura se realiza con ToJyutping y OpenCC respectivamente. No se menciona uso de RLHF ni DPO.

## Capacidades

- Sintesis de voz masculina en cantonés a 24 kHz en mono, con salida en WAV.
- Entrada de texto en caracteres chinos, tradicionales o simplificados.
- Control de velocidad de habla mediante el parametro `speed`.
- Control de tono en semitonos mediante `pitch` y de rango tonal mediante `range`.
- Ejecucion en CPU sin GPU, con inferencia a 29x tiempo real en un hilo (Ryzen 7 7730U).
- Despliegue en un unico fichero ONNX de 985 KB.
- No soporta otros idiomas, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Avisos y locuciones en aplicaciones moviles o de escritorio: el fichero de 985 KB cabe en el paquete de la aplicacion y se ejecuta en CPU, por lo que se pueden generar frases dinamicas en cantonés sin depender de un servicio externo.
- Sistemas embebidos y dispositivos IoT: la inferencia a 29x tiempo real en un hilo permite sintetizar mensajes cortos en hardware de bajo consumo sin acelerador grafico.
- Lectura de contenido en navegador o aplicaciones web: el formato ONNX y la ausencia de dependencias de GPU facilitan la integracion mediante onnxruntime, con la salvedad de que la velocidad en navegador no ha sido medida.
- Prototipado de asistentes conversacionales en cantonés: sirve para validar flujos de voz en fases tempranas con el control de `speed`, `pitch` y `range` para ajustar la prosodia.
- Generacion de material de aprendizaje de cantonés: la entrada acepta caracteres simplificados y tradicionales, lo que permite producir audio de frases de ejemplo a partir de textos en cualquiera de las dos escrituras.
- Pruebas de accesibilidad y localizacion: permite generar locuciones de interfaz en cantonés para evaluar la experiencia de usuario antes de contratar una voz comercial.
- Benchmarking de despliegue en CPU: al ser un modelo de 985 KB con metricas publicadas de velocidad, sirve como referencia para medir el rendimiento de pipelines ONNX en hardware concreto.

## Benchmarks y rendimiento

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 1,53 | 1,52 | 1,66 |
| Coincidencia de voz con el 9 MB (1 = igual) | 0,95 | 0,95 | 1 |
| Lineas entendidas por SenseVoice (error de caracteres <= 35%) | 108 de 125 | no ejecutado | 104 de 125 |
| Error de caracteres medio, mismas lineas | 16% | no ejecutado | 19% |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 67x tiempo real | 29x | 20x |
| Tamano de fichero | 992 KB | 985 KB | 9,3 MB |

Las metricas se obtuvieron sobre 125 lineas de cantonés no usadas en entrenamiento. La prueba de inteligibilidad con SenseVoice se ejecuto sobre la version Fast; la version estandar contiene los mismos pesos. UTMOS mide calidad de sonido, no acento ni tonos, y las puntuaciones dependen de las lineas de prueba, por lo que solo son comparables dentro de esta tabla. La velocidad en navegador no ha sido medida.

## Requisitos de hardware

- VRAM: no requiere GPU; el fichero de pesos ocupa 985 KB en disco y se desempaqueta al cargar en memoria.
- GPU recomendadas: ninguna; el modelo esta disenado para ejecucion en CPU.
- Cabe en cualquier equipo consumer, incluidos portatiles y dispositivos embebidos, al no necesitar acelerador grafico.
- Opciones de despliegue: onnxruntime (libreria declarada por el autor), con dependencias Python `soundfile`, `numpy`, `opencc-python-reimplemented` y `ToJyutping`.
- Latencia y throughput: 29x tiempo real en un solo hilo de CPU (Ryzen 7 7730U) para la version estandar; 67x para la variante Fast. No se han medido otros procesadores ni el rendimiento en navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kuih-tts-yiklung-cantonese-1mb-v0.2 | Aprox. 1,09 M | no disponible | UTMOS22 1,52; 29x tiempo real en 1 hilo | CC-BY-4.0 | Hugging Face, ONNX |
| kuih-tts-yiklung-cantonese-1mb-fast-0.2 | Aprox. 1,09 M (mismos pesos) | no disponible | UTMOS22 1,53; 67x tiempo real en 1 hilo | CC-BY-4.0 | Hugging Face, ONNX |
| kuih-tts-yiklung-cantonese-9mb-v0.1 | no disponible | no disponible | UTMOS22 1,66; 20x tiempo real en 1 hilo | no disponible en la informacion proporcionada | Hugging Face |
| kuih-tts-yiklun-rojak-1mb-v0.2 | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |

## Limitaciones y advertencias

- El modelo habla exclusivamente cantonés; no soporta otros idiomas ni mezcla de idiomas.
- Las frases cortas y las palabras poco frecuentes pueden salir poco claras.
- Las puntuaciones de calidad proceden de evaluacion automatica (UTMOS22 y SenseVoice), no de pruebas de escucha humana.
- UTMOS22 es bajo para esta voz tambien en el modelo de 9 MB (1,66), por lo que la naturalidad objetiva es limitada.
- La licencia CC-BY-4.0 obliga a mantener la atribucion del texto de entrenamiento (leeduckgo/cantonese-life-scenarios-corpus) al usar o compartir el modelo; el codigo de ejecucion es Apache-2.0.
- La velocidad en navegador no ha sido medida, por lo que no hay garantia de rendimiento en ese entorno.
- No se han publicado datos sobre sesgos, comportamiento con entradas fuera de dominio ni tasas de alucinacion o artefactos en produccion.
- El estado del repositorio en el momento de la consulta muestra 0 descargas y 0 likes, lo que indica que el modelo no cuenta con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-1mb-v0.2
- Variante Fast: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-1mb-fast-0.2
- Modelo de 9 MB: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-9mb-v0.1
- Modelo base Yiklun 1 MB: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Corpus de texto de entrenamiento: https://huggingface.co/leeduckgo/cantonese-life-scenarios-corpus
- Audio de profesor OmniVoice: https://huggingface.co/k2-fsa/OmniVoice
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-1mb-v0.2/resolve/main/samples/01.wav (01 a 10 en la misma ruta)
