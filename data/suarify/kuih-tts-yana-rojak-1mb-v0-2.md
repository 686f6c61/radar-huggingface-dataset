# Suarify/kuih-tts-yana-rojak-1mb-v0.2

## Resumen

kuih-tts-yana-rojak-1mb-v0.2 es un modelo de texto a voz (TTS) en ONNX publicado por Suarify. Genera una voz femenina de malasio "rojak", es decir, una voz que mezcla ingles local, malayo y mandarin, a 24 kHz en mono. El archivo de pesos ocupa 985 KB, se ejecuta en CPU y la licencia es Apache-2.0.

El modelo deriva de la variante Yana de 9 MB (v0.1) del mismo autor. La version de 1 MB reproduce el comportamiento de la de 9 MB (timing, tono y caracteristicas) con un tamano mucho menor. Segun la comparativa que publica el autor, obtiene una naturalidad (UTMOS22) de 2.91 frente a 2.83 de la de 9 MB y un error de caracteres medio del 6.9 % frente al 6.8 %. Es un modelo muy pequeno, pensado para sintetizar voz en local sin GPU.

La relevancia actual es su combinacion de licencia permisiva (Apache-2.0), ejecucion en CPU a velocidades de 36x a 50x tiempo real en un Ryzen 7 7730U y soporte de frases mezcladas en tres idiomas. Todo ello en un paquete de menos de 1 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS por dos componentes: parte de sonido (0.57M pesos) y parte de texto (0.52M pesos); la model card no detalla el tipo exacto de red |
| Parametros totales | Aproximadamente 1.09M (0.57M + 0.52M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no se especifica; la entrada son secuencias de tokens de texto) |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (sonido) y mayoritariamente 4 bits (texto), desempaquetados al cargar el archivo |
| Idiomas soportados | Ingles (local malasio), malayo, mandarin, incluidas mezclas entre ellos |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (archivo de 985 KB) |

## Arquitectura y entrenamiento

El modelo tiene dos partes encadenadas. Primero, una parte de sonido con 0.57M pesos, entrenada sobre audio sintetico generado por la variante de 9 MB (v0.1): unas 12.400 lineas leidas con timing y tono conocidos. El entrenamiento usó primero perdidas espectrales y despues una etapa adversaria. A continuacion se entreno una parte de texto con 0.52M pesos para que produjese el mismo timing, tono y caracteristicas que el modelo de 9 MB. Los pesos se empaquetan a 8 bits (sonido) y mayoritariamente a 4 bits (texto) y se desempaquetan una sola vez al cargar el archivo.

La arquitectura concreta de cada componente (red neuronal, flujo, vocoder, etc.) no se detalla en la model card. La interfaz expone `input_ids` (ids de vocabulario de Kokoro v1.1 generados por `frontend/`), `speed` (1 normal, >1 mas rapido), `pitch` (semitones, por defecto 0) y `range` (movimiento de tono: 1 normal, 0.5 plano, 1.5 mas vivo). El proyecto esta etiquetado con `kuih-tts` y usa un frontend propio con dependencias `misaki==0.9.4`, `jieba` y `pypinyin`.

## Capacidades

- Sintesis de voz femenina malasia ("rojak") a 24 kHz mono.
- Frases en ingles local, malayo y mandarin, y mezclas de los tres dentro de una misma frase.
- Control de velocidad (`speed`), tono (`pitch` en semitonos) y rango melodico (`range`).
- Ejecucion en CPU, sin GPU, con inferencia en ONNX.
- Interfaz programatica directa: `input_ids`, `speed`, `pitch` y `range`.
- No dispone de clonacion de voz, vision, tool calling ni modos de razonamiento: es un modelo TTS puro.

## Casos de uso

- Asistentes de voz para Malasia: el modelo mezcla ingles local, malayo y mandarin en una misma frase, adecuado para usuarios que hablan "rojak". Se ejecuta en CPU y encaja en entornos de borde.
- Mensajes de recordatorio y notificaciones: con `speed` y `pitch` ajustables se pueden generar avisos de entrega, citas o pagos con una voz coherente a 24 kHz.
- Atencion al cliente local: frases como "Terima kasih kerana menghubungi kami..." se sintetizan sin GPU, util para telefono o kioscos.
- Prototipado rapido de TTS en apps moviles: el archivo de 985 KB cabe en apps web (via ONNX Runtime Web) y moviles; la model card advierte que la velocidad en navegador no se ha medido.
- Audio para contenidos multilingues cortos: anuncios o guiones que alternan malayo, ingles y mandarin, por ejemplo cuando no se requiere clonacion de voz.
- Sistemas embebidos y Raspberry Pi: con 36x a 50x tiempo real en CPU (Ryzen 7 7730U), sobra margen para sintetizar en tiempo real sin acelerador.
- Pruebas de pipeline TTS en investigacion: como modelo de 1 MB y Apache-2.0, facilita experimentar con frontends Kokoro v1.1 y cuantizacion de 4/8 bits.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 90 lineas no usadas en entrenamiento (20 ingles local, 20 malayo, 20 mandarin, 15 ingles+malayo, 15 mandarin+ingles):

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 2.93 | 2.91 | 2.83 | 2.39 |
| Error de caracteres (medio) | 6.7 % | 6.9 % | 6.8 % | 9.9 % |
| Error de caracteres solo mandarin+ingles | 13.4 % | 12.7 % | 11.1 % | 20.6 % |
| Tamano de archivo | 992 KB | 985 KB | 9.3 MB | 986 KB |
| Velocidad, 1 hilo CPU (Ryzen 7 7730U) | 78x tiempo real | 36x | 27x | 35x |
| Velocidad, 4 hilos CPU | 90x tiempo real | 50x | 37x | 48x |

Comprobacion adicional sobre 28 lineas no vistas, error de caracteres medio: mandarin+malayo (14 lineas) 9.9 % para Fast 0.2 y 16.1 % para el de 9 MB; tres idiomas en una linea (14 lineas) 11.9 % y 10.3 %.

La model card aclara que UTMOS mide calidad de sonido, no acento; la ligera mejora sobre el modelo de 9 MB no implica que suene mejor. El de 9 MB se midio sin su filtro de tono opcional. Los resultados dependen de las lineas de prueba y solo son comparables dentro de esta tabla. No se ha medido la velocidad en navegador.

## Requisitos de hardware

- VRAM: no requiere GPU; el archivo de pesos ocupa 985 KB y la parte de sonido/texto se desempaqueta en memoria al cargar.
- GPU recomendadas: no aplica; el modelo esta pensado para CPU. Cualquier GPU compatible con ONNX Runtime puede ejecutarlo, pero la model card no publica datos de GPU.
- Cabe en cualquier CPU moderna; el autor da como referencia 36x a 78x tiempo real en un Ryzen 7 7730U segun el numero de hilos y la variante.
- Despliegue: ONNX Runtime (`onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, `jieba`, `pypinyin`). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a TTS, y la model card no las cita).
- Latencia y throughput: 36x tiempo real con 1 hilo y 50x con 4 hilos en el Ryzen 7 7730U para esta variante v0.2. La velocidad en navegador no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idiomas | UTMOS22 | Error de caracteres (medio) | Velocidad (CPU) | Licencia |
|---|---|---|---|---|---|---|
| kuih-tts-yana-rojak-1mb-v0.2 | 985 KB (1.09M pesos) | en (local), ms, zh | 2.91 | 6.9 % | 36x (1 hilo), 50x (4 hilos) | Apache-2.0 |
| kuih-tts-yana-rojak-1mb-fast-0.2 | 992 KB | en (local), ms, zh | 2.93 | 6.7 % | 78x (1 hilo), 90x (4 hilos) | Apache-2.0 |
| kuih-tts-yana-rojak-9mb-v0.1 | 9.3 MB | en (local), ms, zh | 2.83 | 6.8 % | 27x (1 hilo), 37x (4 hilos) | Apache-2.0 |
| kuih-tts-yana-rojak-1mb-v0.1 | 986 KB | en (local), ms, zh | 2.39 | 9.9 % | 35x (1 hilo), 48x (4 hilos) | Apache-2.0 |

Los tres modelos comparados son del mismo autor y mismo proyecto; no se han publicado comparativas con otros modelos externos en la informacion disponible.

## Limitaciones y advertencias

- Mayor tasa de error de reconocimiento en frases mezcladas de mandarin e ingles respecto al modelo de 9 MB (12.7 % frente a 11.1 %).
- Una sola palabra en malayo dentro de una frase en mandarin puede resultar poco clara.
- No soporta tamil.
- Parte del argot puede pronunciarse incorrectamente.
- UTMOS mide calidad de sonido, no acento; el autor advierte de que la ligera mejora sobre el de 9 MB no garantiza mejor sonido.
- Los resultados de benchmark dependen de las lineas de prueba y solo son comparables dentro de la tabla del autor; no se ha medido la velocidad en navegador.
- Licencia Apache-2.0 (uso comercial y no comercial permitido), salvo que en el frontmatter se declare alguna licencia upstream. Los terminos y creditos completos estan en el repositorio GitHub del proyecto (`LICENSE` y `NOTICE`).
- La arquitectura concreta de las dos partes no esta documentada en la model card; no hay informacion sobre sesgos del voice dataset original ni sobre el rendimiento fuera de los casos de prueba publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yana-rojak-1mb-v0.2
- Variante de 9 MB (v0.1): https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1
- Variante Fast 0.2: https://huggingface.co/Suarify/kuih-tts-yana-rojak-1mb-fast-0.2
- Repositorio GitHub del proyecto: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yana-rojak-1mb-v0.2/tree/main/samples
- Kit de frontend Kokoro v1.1 / dependencias: `misaki==0.9.4`, `jieba`, `pypinyin` (instalables via pip; sin enlaces adicionales en la informacion disponible)
