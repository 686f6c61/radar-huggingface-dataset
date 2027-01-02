# Suarify/kuih-tts-yiklun-rojak-1mb-v0.2

## Resumen

kuih-tts-yiklun-rojak-1mb-v0.2 es un modelo de sintesis de voz (text-to-speech) en un unico archivo ONNX de 985 KB que produce audio mono a 24 kHz y se ejecuta en CPU. Lo desarrolla Suarify, un proyecto open source centrado en voces para el contexto lingüistico malasio (mecanismo llamado "rojak": mezcla de ingles local, malayo y mandarin). El modelo sintetiza una voz masculina concreta (Yiklun) y acepta entradas mezcladas entre los tres idiomas.

La relevancia tecnica reside en su tamano: 1,09 millones de parametros en total (0,57 M para la parte de audio y 0,52 M para la parte de texto), empaquetados a 8 bits la parte de sonido y mayoritariamente a 4 bits la de texto. Esto permite inferencia muy rapida en CPU (27x tiempo real en un hilo de Ryzen 7 7730U) sin necesidad de GPU, lo que lo hace adecuado para dispositivos de baja potencia y despliegues embebidos.

Se trata de un modelo derivado y destilado: la parte de audio se ajusto desde kuih-tts-yogesh-rojak-1mb-v0.2 con unas 600 lineas leidas por la version de 9 MB, y la parte de texto aprendio el timing, pitch y features de la version de 9 MB a partir de 5.000 lineas. No es un modelo generalista, sino una voz especifica optimizada para el habla code-switching malasia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS en dos partes (frontend de texto + modelo acustico) exportado a ONNX; arquitectura interna no detallada en la model card |
| Parametros totales | 1,09 M aprox. (0,57 M parte de audio + 0,52 M parte de texto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada en `input_ids` de longitud variable `[1,T]`) |
| Tipos de cuantizacion | 8 bits (parte de audio), 4 bits mayoritariamente (parte de texto); se desempaqueta al cargar |
| Idiomas soportados | en, ms, zh (ingles local, malayo, mandarin y mezclas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (archivo unico de 985 KB) |

## Arquitectura y entrenamiento

El modelo se compone de dos modulos: una parte sonora pequena de 0,57 M de pesos y una parte textual de 0,52 M de pesos. La parte sonora arranco desde kuih-tts-yogesh-rojak-1mb-v0.2 y se traslado a la voz Yiklun utilizando aproximadamente 600 lineas leidas por la version kuih-tts-yiklun-rojak-9mb-v0.1. Despues, la parte textual aprendio el timing, el pitch y las features de la version de 9 MB a partir de 5.000 lineas de entrenamiento.

Los pesos se empaquetan a 8 bits para la parte de audio y mayoritariamente a 4 bits para la parte de texto, y se desempaquetan una sola vez al cargar el archivo. La entrada es `input_ids` con ids del vocabulario Kokoro v1.1 generados por el frontend (que usa `misaki==0.9.4`, `jieba` y `pypinyin`), y la salida se controla con los parametros escalares `speed`, `pitch` (en semitonos) y `range` (movimiento de pitch). No se informa de uso de RLHF ni DPO en la model card.

## Capacidades

- Sintesis de voz masculina (voz Yiklun) a partir de texto, mono a 24 kHz.
- Generacion en ingles local, malayo y mandarin, incluidas frases mezcladas (code-switching).
- Control de velocidad mediante el parametro `speed` (1 = normal, >1 = mas rapido).
- Control de pitch en semitonos y de la amplitud de la entonacion (`range`).
- Inferencia en CPU sin GPU, via `onnxruntime`.
- Ejecucion en un archivo ONNX unico de 985 KB, facilmente embebible.
- Frontend de tokenizacion basado en el vocabulario Kokoro v1.1 con soporte de chino (`jieba`, `pypinyin`).

No se documentan capacidades de tool calling, agentes, vision ni audio de otro tipo.

## Casos de uso

- Generacion de audio en dispositivos de baja potencia: al caber en 985 KB y ejecutarse en CPU (27x tiempo real en un hilo), puede integrarse en routers, Raspberry Pi o aplicaciones moviles sin GPU.
- Atencion al cliente en Malasia con habla rojak: el modelo sintetiza respuestas mezclando ingles local, malayo y mandarin, lo que es adecuado para un publico con code-switching frecuente.
- Anuncios y avisos en transporte publico: frases cortas de dos o tres idiomas pueden sintetizarse en un dispositivo embebido en poco tiempo.
- Locuciones para tiendas y servicios: mensajes como "Tolong check email dulu, I need the report by petang ni" se generan sin infraestructura de servidor.
- Accesibilidad en aplicaciones moviles: lecturas en voz alta de notificaciones con una voz masculina natural a 24 kHz.
- Prototipado y demos de TTS: al no necesitar login ni GPU y poder cargarse en unos milisegundos, es util para evaluar TTS multilingue en local.
- Pruebas de voz en navegador: aunque la velocidad en navegador no esta medida, el tamanio permite probarlo en entornos web via ONNX Runtime Web.

## Benchmarks y rendimiento

Calidad evaluada sobre 90 lineas no usadas en entrenamiento (20 en ingles local, 20 en malayo, 20 en mandarin, 15 en ingles + malayo, 15 en mandarin + ingles). Comparativa dentro de la misma familia Kuih TTS (las puntuaciones dependen de las lineas de prueba, por lo que solo son comparables dentro de esta tabla):

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 1,46 | 1,46 | 1,64 | 1,40 |
| Error de caracteres por reconocimiento, media | 7,9 % | 8,7 % | 6,5 % | 9,3 % |
| Solo lineas en mandarin, error de caracteres | 16,3 % | 17,5 % | 12,2 % | 19,3 % |
| Solo lineas en ingles local, error de caracteres | 6,2 % | 6,6 % | 5,4 % | 7,7 % |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 76x tiempo real | 27x | 20x | no medido |
| Tamanio de archivo | 992 KB | 985 KB | 9,3 MB | 986 KB |

No se han publicado resultados de benchmarks fuera de esta tabla en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no requerida; el modelo se ejecuta en CPU. La model card no especifica el consumo de memoria en ejecucion, solo el tamanio del archivo (985 KB).
- GPU recomendadas: ninguna; el modelo esta pensado para CPU. No se reporta compatibilidad ni rendimiento en GPU.
- Cabe en cualquier CPU moderna; se midio 27x tiempo real en un hilo de Ryzen 7 7730U. La velocidad en navegador no se ha medido.
- Opciones de despliegue: `onnxruntime` en Python (`pip install onnxruntime soundfile numpy misaki==0.9.4 jieba pypinyin`), con el script `synth.py` del repositorio. Al ser un unico ONNX, tambien es desplegable via ONNX Runtime Web u otros runtimes compatibles con ONNX.
- Latencia y throughput: 27x tiempo real en un hilo de CPU (Ryzen 7 7730U) segun la model card. Throughput absoluto y latencia por peticion no detallados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Calidad (UTMOS/error) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kuih-tts-yiklun-rojak-1mb-fast-0.2 | no detallado (archivo 992 KB) | `[1,T]` | UTMOS 1,46; error 7,9 %; 76x tiempo real | Apache-2.0 | Hugging Face |
| kuih-tts-yiklun-rojak-1mb-v0.2 | 1,09 M | `[1,T]` | UTMOS 1,46; error 8,7 %; 27x tiempo real | Apache-2.0 | Hugging Face |
| kuih-tts-yiklun-rojak-9mb-v0.1 | no detallado (archivo 9,3 MB) | `[1,T]` | UTMOS 1,64; error 6,5 %; 20x tiempo real | Apache-2.0 | Hugging Face |
| kuih-tts-yogesh-rojak-1mb-v0.2 | no detallado (base de la voz actual) | no detallado | no detallado | Apache-2.0 | Hugging Face |

No se dispone de modelos comparables de la misma categoria (TTS multilingue de menos de 2 MB para contextos de habla malasia) en la informacion proporcionada.

## Limitaciones y advertencias

- Las lineas en mandarin son menos claras que en la version de 9 MB (17,5 % de error de caracteres frente a 12,2 %).
- UTMOS bajo para esta voz (1,46 sobre 5), tambien bajo en la version de 9 MB y ligeramente inferior en esta.
- No soporta tamil; la model card lo indica explicitamente.
- Algunas expresiones slang pueden salir mal.
- UTMOS mide calidad de sonido, no acento ni tonos; las puntuaciones dependen de las lineas de prueba y solo son comparables dentro de la tabla de la model card.
- El frontend de texto depende de versiones concretas (`misaki==0.9.4`, `jieba`, `pypinyin`), lo que puede afectar a la reproducibilidad si cambian esas dependencias.
- Licencia Apache-2.0 en pesos y codigo, salvo donde la model card declare una licencia upstream en el frontmatter; los terminos completos estan en el repositorio de GitHub.
- Sin garantia: el modelo y sus salidas se proporcionan "AS IS", sin garantia de ningun tipo.
- La velocidad en navegador no ha sido medida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-v0.2
- Version Fast 0.2 (misma voz, ~2x mas rapida): https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-fast-0.2
- Version 9 MB v0.1 (voz de referencia): https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-9mb-v0.1
- Version Yogesh 1 MB v0.2 (base de la parte sonora): https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts (`LICENSE` y `NOTICE`)
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-v0.2/resolve/main/samples/01.wav (entre 01 y 10)
