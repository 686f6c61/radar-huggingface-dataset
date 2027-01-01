# Suarify/kuih-tts-yana-rojak-1mb-fast-0.2

## Resumen

kuih-tts-yana-rojak-1mb-fast-0.2 es un modelo de sintesis de voz (text-to-speech) publicado por Suarify, derivado de su modelo Yana 1 MB v0.2. Ofrece una voz femenina de malasio con acento "rojak" (malayo, ingles local y mandarin, incluido mezclado dentro de una misma frase) a partir de un unico archivo ONNX de 992 KB a 24 kHz mono. Su propuesta es la eficiencia: ejecuta aproximadamente el doble de rapido que Yana 1 MB v0.2 en un solo hilo de CPU (78x tiempo real frente a 36x), con los mismos pesos y sin reentrenamiento.

El modelo combina dos componentes pequenos entrenados por separado: una parte de sonido (0,57 M de pesos) y una parte de texto (0,52 M), empaquetadas a 8 y 4 bits respectivamente y desempaquetadas al cargar el archivo. La inferencia se realiza con onnxruntime y un frontend de fonemas basado en Kokoro v1.1 con soporte de jieba y pypinyin para chino. Es relevante para despliegues en dispositivos con CPU y sin GPU, y para aplicaciones donde el tamano del artefacto y la latencia importan mas que la naturalidad absoluta.

La calidad reportada por el autor es modesta en terminos de naturalidad (UTMOS22 de 2,93 sobre 5) pero con una tasa de error de reconocimiento de voz media del 6,7 % en lineas no vistas, lo que la situa ligeramente por encima de su version de 9 MB (2,83 y 6,8 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neural con partes de sonido (0,57 M) y texto (0,52 M); inferencia en ONNX |
| Parametros totales | Aproximadamente 1,09 M (0,57 M + 0,52 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (parte de sonido) y mayoritariamente 4 bits (parte de texto); desempaquetado al cargar |
| Idiomas soportados | Ingles, malasio y mandarin (incluidas mezclas "rojak" dentro de una frase) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (un unico archivo de 992 KB) |

## Arquitectura y entrenamiento

El modelo se construyo por destilacion en dos fases a partir de Yana 9 MB v0.1. Primero, el modelo grande genero aproximadamente 12.400 lineas con velocidad y tono variados y conocidos; con ese audio se entreno la parte de sonido (0,57 M de pesos), primero con perdidas espectrales y despues con una etapa adversarial. A continuacion se entreno la parte de texto (0,52 M de pesos) para reproducir la temporizacion, el tono y las caracteristicas de la salida del modelo de 9 MB. No se indica el numero de tokens de entrenamiento ni la composicion exacta del dataset.

La innovacion de la variante "Fast" es puramente de inferencia: usa los mismos pesos y el mismo calculo acustico pero con menos operaciones aritmeticas, sustituyendo 64 ondas senoidales por una formula cerrada y aplicando una transformada de Fourier en dos pasos. El frontend toma ids del vocabulario de Kokoro v1.1 y expone cuatro entradas: `input_ids` (int64 [1,T]), `speed` (float32 [1], donde 1 es normal), `pitch` (float32 [1], semitonos, 0 por defecto) y `range` (float32 [1], movimiento de tono: 1 normal, 0,5 mas plano, 1,5 mas vivo).

## Capacidades

- Sintesis de voz a partir de texto en ingles local de Malasia, malasio y mandarin, incluido cambio de idioma dentro de una misma frase.
- Control de velocidad, tono (en semitonos) y rango de entonacion mediante parametros escalares de inferencia.
- Salida de audio mono a 24 kHz.
- Ejecucion en CPU pura con onnxruntime, sin requerir GPU ni entorno CUDA.
- Voz femenina unica con acento "rojak"; no se documenta seleccion de voces.
- No admite fonemas fuera de los idiomas declarados; no incluye tamil segun las limitaciones del autor.

## Casos de uso

- Contact center y atencion al cliente en Malasia: respuestas grabadas por voz en frases que mezclan malayo, ingles y mandarin, ejecutadas en CPU de bajo coste con latencia muy reducida (78x tiempo real).
- Anuncios o mensajes de transporte y logistica: locuciones cortas tipo "el paquete ya ha llegado", con la naturalidad suficiente para avisos automaticos en aplicaciones de reparto.
- Asistentes de voz embebidos en aplicaciones moviles o de escritorio: el archivo de 992 KB cabe en practicamente cualquier dispositivo y no consume memoria significativa.
- Sistemas de lectura de notificaciones y correos en entornos multiidioma: alternancia entre ingles, malasio y mandarin sin cambio de modelo.
- Prototipado rapido de interfaces conversacionales: el lo que se puede ejecutar solo con `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin` permite iterar en local sin infraestructura de GPU.
- Generacion de locuciones para contenido educativo en Malasia: frases cortas y claras aun con calidad UTMOS moderada, adecuada para material informativo mas que para locucion publicitaria.

## Benchmarks y rendimiento

Datos proporcionados por el autor sobre 90 lineas no vistas en entrenamiento (20 ingles local, 20 malasio, 20 mandarin, 15 ingles + malasio, 15 mandarin + ingles):

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 2,93 | 2,91 | 2,83 | 2,39 |
| Error de caracteres ASR, media | 6,7 % | 6,9 % | 6,8 % | 9,9 % |
| Error de caracteres, solo lineas mandarin + ingles | 13,4 % | 12,7 % | 11,1 % | 20,6 % |
| Tamano de archivo | 992 KB | 985 KB | 9,3 MB | 986 KB |
| Velocidad, 1 hilo CPU (Ryzen 7 7730U) | 78x tiempo real | 36x | 27x | 35x |
| Velocidad, 4 hilos CPU | 90x tiempo real | 50x | 37x | 48x |

En una segunda comprobacion con 28 lineas adicionales no vistas, el error medio de caracteres fue de 9,9 % en lineas mandarin + malasio (14 lineas), frente al 16,1 % de la version de 9 MB; en lineas con tres idiomas (14 lineas), 11,9 % frente al 10,3 %.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU con onnxruntime; el archivo ocupado es de 992 KB y los pesos se desempaquetan al cargar, por lo que la huella en memoria es minima (no se proporciona cifra exacta).
- Rendimiento medido por el autor: 78x tiempo real en un hilo y 90x en cuatro hilos de un Ryzen 7 7730U.
- No requiere GPU; funciona igualmente en CPU consumer.
- Opciones de despliegue: onnxruntime con Python (entorno referenciado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- La velocidad en navegador no ha sido medida por el autor.
- Latencia y throughput en GPU no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Tamano de archivo | UTMOS22 (1-5) | Error ASR medio | Velocidad 1 hilo CPU | Licencia |
|---|---|---|---|---|---|---|---|
| kuih-tts-yana-rojak-1mb-fast-0.2 | ~1,09 M | en, ms, zh | 992 KB | 2,93 | 6,7 % | 78x | Apache-2.0 |
| kuih-tts-yana-rojak-1mb-v0.2 | ~1,1 M (no disponible) | en, ms, zh | 985 KB | 2,91 | 6,9 % | 36x | Apache-2.0 |
| kuih-tts-yana 9 MB v0.1 | No disponible | en, ms, zh | 9,3 MB | 2,83 | 6,8 % | 27x | Apache-2.0 |
| kuih-tts-yana 1 MB v0.1 | No disponible | en, ms, zh | 986 KB | 2,39 | 9,9 % | 35x | Apache-2.0 |

No se dispone de comparacion con modelos TTS de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Las lineas que mezclan mandarin e ingles presentan un ligero aumento de errores de reconocimiento frente a la version de 9 MB (13,4 % frente a 11,1 %).
- Una palabra aislada de malasio dentro de una frase en mandarin puede resultar poco inteligible.
- No soporta tamil.
- Cierto argot o jerga puede pronunciarse de forma incorrecta.
- UTMOS mide calidad de sonido, no acento; la mejora frente a la version de 9 MB no debe interpretarse como una mejor percepcion de acento.
- La comparacion de puntuaciones solo es valida dentro de la tabla publicada por el autor, ya que los resultados dependen de las lineas de prueba.
- Voz femenina unica; no hay control de hablante ni de emocion mas alla de tono y rango.
- El modelo se distribuye "AS IS", sin garantia de ningun tipo, y el autor declina responsabilidad por cualquier uso.
- Licencia Apache-2.0, salvo las excepciones declaradas por licencias upstream en el frontmatter y en el repositorio (archivos `LICENSE` y `NOTICE`); conviene revisar ambas antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yana-rojak-1mb-fast-0.2
- Modelo base Yana 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yana-rojak-1mb-v0.2
- Repositorio GitHub de Suarify: https://github.com/suarify/kuih-tts
- Muestras de audio en el repositorio del modelo (carpeta `samples/`): https://huggingface.co/Suarify/kuih-tts-yana-rojak-1mb-fast-0.2/tree/main/samples
