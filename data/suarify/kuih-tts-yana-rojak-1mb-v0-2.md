# Suarify/kuih-tts-yana-rojak-1mb-v0.2

## Resumen
kuih-tts-yana-rojak-1mb-v0.2 es un modelo de sintesis de voz (text-to-speech) desarrollado por Suarify que genera una voz femenina malaya de estilo "rojak" (mezcla de ingles local, malayo y mandarin, incluidas frases que combinan los tres idiomas en una misma linea). El modelo se distribuye como un unico fichero ONNX de 985 KB que funciona en CPU sin GPU, con salida de audio mono a 24 kHz.

Es relevante porque demuestra que es posible comprimir un sistema TTS multilingue a menos de 1 MB manteniendo una calidad objetiva (UTMOS22 de 2,91 sobre 5, y tasa de error de caracteres del reconocimiento de voz del 6,9 %) practicamente identica a la de un modelo de 9,3 MB del mismo autor, con una velocidad de 36x tiempo real en un solo hilo de CPU (Ryzen 7 7730U) y 50x con cuatro hilos.

La arquitectura deriva de Kokoro v1.1 (vocabulario de identificadores de entrada comun) y se compone de un modulo de audio de 0,57 M de pesos y un modulo de texto de 0,52 M de pesos, empaquetados a 8 y 4 bits respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en dos modulos (texto y audio) sobre el vocabulario de Kokoro v1.1; pesos empaquetados a 8 bits (audio) y mayoritariamente 4 bits (texto), descomprimidos al cargar |
| Parametros totales | Aproximadamente 1,09 M de pesos (0,57 M audio + 0,52 M texto) antes de empaquetar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS por linea de texto, no autoregresivo de contexto largo) |
| Tipos de cuantizacion | Empaquetado interno a 8 bits (audio) y mayoritariamente 4 bits (texto); no se ofrecen variantes GGUF ni cuantizaciones externas |
| Idiomas soportados | Ingles (local malayo), malayo y mandarin, incluidas mezclas entre ellos ("rojak"). Sin tamil |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fichero unico de 985 KB) |

## Arquitectura y entrenamiento
El modelo se construyo a partir del modelo Yana de 9 MB del mismo autor, que leyo aproximadamente 12.400 lineas con velocidad y tono variados, generando audio con tiempos y alturas conocidos con exactitud. Sobre ese audio se entreno primero el modulo de audio (0,57 M de pesos) con perdidas espectrales y despues una etapa adversaria. A continuacion, un modulo de texto (0,52 M de pesos) se entreno para reproducir los mismos tiempos, tono y caracteristicas que el modelo de 9 MB. Los pesos se empaquetan a 8 bits (audio) y mayoritariamente 4 bits (texto) y se descomprimen una sola vez al cargar el fichero.

No es un reempaquetado de v0.1, sino un modelo nuevo. Las entradas del modelo ONNX son `input_ids` (int64 [1,T], identificadores del vocabulario de Kokoro v1.1 generados por el frontend), `speed` (float32 [1]), `pitch` (float32 [1], en semitonos, 0 por defecto) y `range` (float32 [1], movimiento de tono: 1 normal, 0,5 mas plano, 1,5 mas vivo).

## Capacidades
- Sintesis de voz femenina malaya con acento local en ingles, malayo y mandarin.
- Generacion de frases mezcladas "rojak": ingles + malayo, mandarin + ingles y combinaciones de los tres idiomas en una misma linea.
- Control de velocidad (`speed`), tono en semitonos (`pitch`) y rango de movimiento tonal (`range`).
- Inferencia en CPU pura mediante ONNX Runtime, sin necesidad de GPU.
- Audio de salida mono a 24 kHz.
- Frontend de texto con `misaki==0.9.4`, `jieba` y `pypinyin` para la tokenizacion multilingue.
- No soporta tool calling, agentes, vision ni razonamiento multi-paso (es un modelo TTS).

## Casos de uso
- Atencion al cliente automatizada en Malasia: el modelo puede leer respuestas de un bot en malayo, ingles local o mandarin, e incluso en frases mixtas como "Tolong check email dulu, I need the report by petang ni", gracias a su capacidad de mezclar idiomas y a la baja huella de recursos (985 KB, CPU).
- Anuncios y avisos en comercios: generacion de mensajes de megafonia o locuciones para tiendas y servicios que atienden a poblacion multilingue (por ejemplo, "请问你们几点开门?" o "Saya akan sampai dalam lima belas minit").
- Integracion en aplicaciones moviles o edge: al ocupar menos de 1 MB y ejecutarse a 36x tiempo real en un hilo de CPU, cabe en dispositivos con recursos muy limitados y sin acelerador grafico.
- Sistemas de navegacion o transporte: locuciones de trayecto y avisos de conductor en ingles local y malayo ("Can you call me back later? I'm driving now").
- Accesibilidad y lectura de texto: conversion de notificaciones, correos o mensajes a voz para usuarios con discapacidad visual en entornos multilingues.
- Generacion de contenido y prototipado: creacion rapida de voces en off para videos, podcasts o demos con acentos locales y mezcla de idiomas, con control de tono y velocidad para ajustar la locucion.
- Pruebas de pipelines TTS en CI: su tamano minimo y su velocidad permiten incluirlo en tests automatizados de sintesis sin coste de GPU.

## Benchmarks y rendimiento
Evaluacion sobre 90 lineas no usadas en entrenamiento (20 ingles local, 20 malayo, 20 mandarin, 15 ingles + malayo, 15 mandarin + ingles):

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 2,93 | 2,91 | 2,83 | 2,39 |
| Error de caracteres del reconocimiento de voz, media | 6,7 % | 6,9 % | 6,8 % | 9,9 % |
| Solo lineas mandarin + ingles, error de caracteres | 13,4 % | 12,7 % | 11,1 % | 20,6 % |
| Tamano de fichero | 992 KB | 985 KB | 9,3 MB | 986 KB |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 78x tiempo real | 36x | 27x | 35x |
| Velocidad, 4 hilos de CPU | 90x tiempo real | 50x | 37x | 48x |

Comprobacion adicional sobre 28 lineas no vistas (error de caracteres medio): mandarin + malayo (14 lineas) 9,9 % para Fast 0.2 y 16,1 % para el 9 MB; tres idiomas en una linea (14 lineas) 11,9 % y 10,3 % respectivamente.

## Requisitos de hardware
- VRAM: no requiere GPU; el modelo ONNX ocupa 985 KB y se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. El autor midio en un Ryzen 7 7730U.
- Cabe en cualquier dispositivo consumer, incluidos moviles y sistemas embebidos, dado el tamano inferior a 1 MB.
- Despliegue: ONNX Runtime (`onnxruntime`), con dependencias `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin`; el repositorio incluye `synth.py` como ejemplo de inferencia.
- Rendimiento: 36x tiempo real en 1 hilo de CPU y 50x con 4 hilos (Ryzen 7 7730U). La velocidad en navegador no ha sido medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | UTMOS22 | Error de caracteres | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kuih-tts-yana-rojak-1mb-v0.2 | ~1,09 M | No disponible | 2,91 | 6,9 % | Apache-2.0 | ONNX, 985 KB |
| kuih-tts-yana-rojak-1mb-fast-0.2 | No disponible | No disponible | 2,93 | 6,7 % | No indicada en la ficha | ONNX, 992 KB |
| kuih-tts-yana-rojak-9mb-v0.1 | No disponible (~9 MB empaquetado) | No disponible | 2,83 | 6,8 % | No indicada en la ficha | ONNX, 9,3 MB |
| kuih-tts-yana-rojak-1mb-v0.1 | No disponible | No disponible | 2,39 | 9,9 % | No indicada en la ficha | ONNX, 986 KB |

Los tres modelos comparables son del mismo autor y familia; todos comparten voz Yana y enfoque multilingue malayo/ingles/mandarin.

## Limitaciones y advertencias
- Las lineas que mezclan mandarin e ingles presentan algo mas de errores de reconocimiento que el modelo de 9 MB (12,7 % frente a 11,1 % en el subconjunto correspondiente).
- Una palabra suelta en malayo dentro de una frase en mandarin puede resultar poco clara.
- No soporta tamil.
- Algunas expresiones de jerga pueden pronunciarse de forma incorrecta.
- UTMOS mide calidad de sonido, no acento; la leve mejoria sobre el 9 MB no implica que suene mejor. El 9 MB se midio sin su filtro tonal opcional.
- Las puntuaciones dependen de las lineas de prueba, por lo que solo deben compararse dentro de la tabla del autor.
- La velocidad en navegador no se ha medido.
- Licencia Apache-2.0 para pesos y codigo, salvo donde se declare una licencia upstream en el frontmatter; el modelo se ofrece "tal cual", sin garantia de ningun tipo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yana-rojak-1mb-v0.2
- Modelo de referencia 9 MB: https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1
- Version Fast 0.2: https://huggingface.co/Suarify/kuih-tts-yana-rojak-1mb-fast-0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yana-rojak-1mb-v0.2/resolve/main/samples/01.wav (y 02.wav a 10.wav en la misma carpeta)
