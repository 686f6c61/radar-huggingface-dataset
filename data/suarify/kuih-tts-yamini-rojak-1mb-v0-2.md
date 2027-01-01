# Suarify/kuih-tts-yamini-rojak-1mb-v0.2

## Resumen

kuih-tts-yamini-rojak-1mb-v0.2 es un modelo de sintesis de voz (text-to-speech) desarrollado por Suarify, publicado en Hugging Face el 29 de diciembre de 2026. Se trata de una voz femenina de estilo "rojak" malasio, es decir, capaz de alternar y mezclar ingles local, malayo, mandarin y combinaciones de los tres idiomas dentro de una misma frase. La arquitectura es una red neuronal compacta empaquetada en un unico archivo ONNX de 985 KB y ejecutable en CPU sin GPU.

El modelo deriva del modelo Yamini de 9 MB (v0.1), que se uso como profesor para generar audio sintetico con marcas temporales y de tono conocidas; posteriormente se entreno una parte de audio (0,57 M de pesos) y una parte de texto (0,52 M de pesos) para replicar la salida del modelo grande. El resultado es un modelo de aproximadamente 1 MB que iguala metricas de calidad y reconocimiento del modelo de 9 MB, con velocidades de 34x tiempo real en un hilo de CPU (Ryzen 7 7730U) y 51x en cuatro hilos.

Es relevante ahora por su relacion calidad-tamano: permite integrar sintesis de voz multilingue (en, ms, zh) y code-switching en dispositivos de bajo recurso o servidores sin GPU, con licencia Apache-2.0 apta para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de sintesis de voz derrotada por destilacion del modelo Yamini 9 MB; dos partes (audio ~0,57 M pesos, texto ~0,52 M pesos) empaquetadas en ONNX |
| Parametros totales | ~1,09 M (0,57 M audio + 0,52 M texto); archivo de 985 KB |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo TTS; procesa locuciones por longitud de texto) |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (parte de audio) y mayoritariamente 4 bits (parte de texto), desempaquetados al cargar el archivo |
| Idiomas soportados | Ingles (variante local malasia), malayo (ms), mandarin (zh), ademas de mezclas rojak entre ellos |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (entrada int64 `input_ids` [1,T], controles float32 `speed`, `pitch`, `range`); 24 kHz mono |

## Arquitectura y entrenamiento

La arquitectura parte de un modelo profesor, Yamini 9 MB v0.1, que leyo aproximadamente 12.400 lineas de texto de forma "plana" con velocidad y tono variables, generando audio con marcas temporales y de tono exactas y conocidas. Sobre ese audio se entreno una parte de audio pequeña (0,57 M pesos) primero con perdidas espectrales y luego con una etapa adversarial. Despues se entreno una parte de texto pequeña (0,52 M pesos) para replicar la temporizacion, el tono y las caracteristicas del modelo de 9 MB.

Los pesos se empaquetan a 8 bits en la parte de audio y a 4 bits mayoritariamente en la parte de texto, y se desempaquetan una sola vez al cargar el archivo. El modelo consume IDs de vocabulario Kokoro v1.1 generados por un frontend propio (`frontend/`), con dependencias de runtime `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin`. Es un modelo nuevo, no un reempaquetado del v0.1.

## Capacidades

- Generacion de voz femenina malasia en 24 kHz mono con control de velocidad (`speed`), tono (`pitch` en semitonos) y rango tonal (`range`).
- Soporte de code-switching rojak: alterna ingles local, malayo y mandarin dentro de una misma frase.
- Inferencia en CPU pura mediante ONNX Runtime, sin requisito de GPU.
- Control fino de prosodia mediante entradas float32 de velocidad, tono y rango.
- Ejecucion muy rapida: 34x tiempo real en un hilo de CPU, 51x en cuatro hilos (Ryzen 7 7730U).
- Entrada de texto con IDs de vocabulario Kokoro v1.1 producidos por el frontend incluido.
- No se declaran capacidades de vision, audio a audio, tool calling, agentes ni razonamiento multi-paso (no aplican a un modelo TTS).

## Casos de uso

- Atencion al cliente automatizada en Malasia: gestionar respuestas de voz que mezclan malayo, ingles y mandarin en la misma conversacion, algo comun en entornos reales; el modelo reproduce ese code-switching y corre en CPU sin GPU.
- Anuncios y avisos publicos en comercios: generar locuciones cortas en los tres idiomas y sus mezclas, con control de tono y velocidad para ajustar el estilo, ejecutando la sintesis en dispositivos de bajo coste.
- Sistemas de megafonia y transporte: sintetizar avisos como "Tolong check email dulu, I need the report by petang ni" a velocidad 34x-51x tiempo real, idoneo para generacion bajo demanda en edge.
- Asistentes de voz embebidos en aplicaciones moviles o web de Malasia: el archivo ONNX de 985 KB cabe en cualquier dispositivo y funciona en navegador o movil via ONNX Runtime; permite alternar idiomas segun el usuario.
- Prototipado de IVR y telefonia: generar prompts de voz multilingues en un pipeline CI o servidor sin GPU para pruebas y demostraciones.
- Doblaje de contenido corto y audiolibros localizados: producir locuciones en malayo, mandarin e ingles con tres parametros de prosodia que permiten ajustar velocidad y tono semitono a semitono.
- Educacion de idiomas: crear ejercicios de escucha con frases que alternan idiomas y reflejan el habla real de comunidades multilingues.

## Benchmarks y rendimiento

Evaluacion del autor sobre 90 lineas no usadas en entrenamiento (20 ingles local, 20 malayo, 20 mandarin, 15 ingles + malayo, 15 mandarin + ingles):

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3,20 | 3,19 | 3,14 | 2,25 |
| Error de caracteres en reconocimiento (media) | 7,7% | 7,7% | 7,5% | 13,3% |
| Solo lineas mandarin + ingles, error de caracteres | 12,9% | 13,3% | 10,3% | 28,1% |
| Tamano de archivo | 992 KB | 985 KB | 9,3 MB | 986 KB |
| Velocidad, 1 hilo CPU (Ryzen 7 7730U) | 72x tiempo real | 34x | 23x | 32x |
| Velocidad, 4 hilos CPU | 79x tiempo real | 51x | 37x | 47x |

Comprobacion adicional sobre 28 lineas no vistas: error de caracteres medio en mandarin + malayo (14 lineas) de 10,2% para Fast 0.2 y 12,9% para el 9 MB; en lineas con tres idiomas (14 lineas) de 16,1% y 17,0% respectivamente.

Nota del autor: UTMOS mide calidad de sonido, no acento; la pequena ganancia frente al 9 MB no implica que suene mejor. El 9 MB se midio sin su filtro tonal opcional. La velocidad en navegador no se ha medido.

## Requisitos de hardware

- VRAM estimada: 0 GB (modelo ONNX de 985 KB, ejecutable en CPU).
- GPU recomendadas: no requiere GPU; funciona en CPU estandar. No se han publicado pruebas especificas en GPU (A100, H100, RTX 4090), aunque ONNX Runtime puede ejecutarse tambien sobre GPU.
- Cabe en cualquier CPU de consumer, incluidos portatiles y dispositivos de bajo recurso.
- Opciones de despliegue: ONNX Runtime (`onnxruntime`, `soundfile`, `numpy`) con el script `synth.py` incluido y las dependencias `misaki==0.9.4`, `jieba`, `pypinyin`.
- Latencia y throughput: 34x tiempo real en 1 hilo y 51x en 4 hilos en una Ryzen 7 7730U; 72x y 79x en la variante Fast 0.2. Velocidad en navegador no medida.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| kuih-tts-yamini-rojak-1mb-v0.2 | ~1,09 M / 985 KB | en, ms, zh (rojak) | Apache-2.0 | Modelo de la ficha; 34x-51x tiempo real en CPU |
| kuih-tts-yamini-rojak-1mb-fast-0.2 | ~1 MB / 992 KB | en, ms, zh (rojak) | Apache-2.0 | Variante mas rapida (72x-79x); UTMOS 3,20 |
| kuih-tts-yamini-rojak-9mb-v0.1 | ~9 MB | en, ms, zh (rojak) | Apache-2.0 | Modelo profesor; menor error en mandarin+ingles (10,3%) |
| kuih-tts-yamini-rojak-1mb-v0.1 | ~1 MB / 986 KB | en, ms, zh (rojak) | Apache-2.0 | Version anterior; UTMOS 2,25, error 13,3% |

No se dispone en la informacion proporcionada de comparaciones con modelos TTS de terceros.

## Limitaciones y advertencias

- Las lineas que mezclan mandarin e ingles tienen mas errores de reconocimiento que en el modelo 9 MB (13,3% frente a 10,3%).
- Una sola palabra malaya dentro de una frase en mandarin puede salir poco clara.
- No soporta tamil.
- Algunas jergas o slang pueden pronunciarse de forma incorrecta.
- UTMOS mide naturalidad del sonido y no acento; no debe interpretarse la puntuacion como superioridad de acento.
- Los resultados dependen de las lineas de prueba: solo son comparables dentro de la tabla del autor.
- La velocidad de ejecucion en navegador no ha sido medida.
- El modelo se distribuye "AS IS", sin garantia ni responsabilidad por parte de Suarify.
- Puede existir licencia upstream declarada en el frontmatter; consultar `LICENSE` y `NOTICE` en el repositorio GitHub para los terminos completos.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-v0.2
- Modelo Yamini 9 MB v0.1: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-9mb-v0.1
- Variante Fast 0.2: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-fast-0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-v0.2/resolve/main/samples/01.wav (y muestras 01 a 10 en la misma ruta)
