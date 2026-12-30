# Suarify/kuih-tts-yiklun-rojak-1mb-fast-0.2

## Resumen
kuih-tts-yiklun-rojak-1mb-fast-0.2 es un modelo de sintesis de voz (text-to-speech) extremadamente compacto, desarrollado por Suarify, que trabaja en un unico archivo ONNX de 992 KB con salida mono a 24 kHz. Reproduce una voz masculina y está orientado al "rojak" malayo: ingles local, malayo, mandarin y mezclas de los tres idiomas dentro de la misma frase, un fenomeno frecuente en Malasia.

Es la variante "fast" de la version 1 MB v0.2: comparte voz y pesos, pero duplica aproximadamente la velocidad en un solo hilo de CPU (76x tiempo real frente a 27x) gracias a simplificar el calculo del bloque de sonido. El modelo no genera texto ni razona; recibe arrays de identificadores de vocabulario Kokoro v1.1 que debe preparar el usuario a partir del frontend incluido.

Su relevancia practica es la combinacion de tamano inferior a 1 MB, alto factor de tiempo real en CPU y soporte de code-switching local, lo que permite integrar TTS en telefonos, navegadores o dispositivos con recursos muy limitados sin depender de cuerpos globales de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No especificada en detalle (bloque de texto de 0,52 M de pesos y bloque de sonido de 0,57 M de pesos; vocabulario Kokoro v1.1) |
| Parametros totales | Aproximadamente 1,09 M de pesos (0,57 M en la parte de sonido y 0,52 M en la parte de texto) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible (entrada de longitud T variable `input_ids [1,T]`) |
| Tipos de cuantizacion | Pesos empaquetados en 8 bits (parte de sonido) y mayoritariamente 4 bits (parte de texto), desempaquetados al cargar el archivo |
| Idiomas soportados | Ingles (local), malayo, mandarin; sin tamiles |
| Licencia | Apache-2.0 (salvo donde la licencia upstream declarada en el frontmatter prevalezca) |
| Formato de pesos | ONNX (un unico archivo de 992 KB) |

Frecuencia de salida: 24 kHz, mono. Entradas del grafo ONNX: `input_ids` (int64, forma [1,T]), `speed` (float32, [1]), `pitch` (float32, [1], semitonos, por defecto 0) y `range` (float32, [1], movimiento melodico: 1 normal, 0,5 mas plano, 1,5 mas vivo).

## Arquitectura y entrenamiento
El modelo se separa en dos componentes: una parte de sonido de 0,57 M de pesos, inicializada a partir de Yogesh 1 MB (`Suarify/kuih-tts-yogesh-rojak-1mb-v0.2`) y transferida a esta voz con aproximadamente 600 lineas leidas por el modelo de 9 MB (`Suarify/kuih-tts-yiklun-rojak-9mb-v0.1`); y una parte de texto de 0,52 M de pesos, entrenada para imitar la temporizacion, el tono y las caracteristicas del modelo de 9 MB a partir de 5.000 lineas.

La optimizacion "fast" sustituye 96 ondas sinusoidales por una formula cerrada y emplea una transformada de Fourier de dos pasos para hacer las mismas cuentas del bloque de sonido con menos aritmetica. Los pesos se empaquetan al cargarse: 8 bits en la parte de sonido y mayoritariamente 4 bits en la de texto. No se informa en la informacion disponible de uso de RLHF, DPO, tampoco de la composicion exacta del conjunto de entrenamiento mas alla de los datos de evaluacion.

## Capacidades
- Sintesis de voz masculina a 24 kHz en un unico archivo ONNX de 992 KB.
- Soporte de code-switching malayo ("rojak"): frases que mezclan ingles local, malayo y mandarin.
- Control de velocidad (`speed`), tono en semitonos (`pitch`) y rango melodico (`range`).
- Inferencia en CPU con `onnxruntime`; no requiere GPU.
- No incluye frontend de texto a fonemas ni a identificadores Kokoro: el usuario debe preparar `input_ids` con los scripts de `frontend/` y dependencias como `misaki==0.9.4`, `jieba` y `pypinyin`.
- No hay tool calling, ni razonamiento, ni agentes, ni generacion de texto: es exclusivamente un modelo TTS.

## Casos de uso
- Respuestas de voz para atencion al cliente malaya: el modelo sintetiza frases de confirmacion en malayo, ingles o mezcla, por ejemplo "Tolong check email dulu, I need the report by petang ni", listo para insertarse en un IVR o bot.
- Avisos de comercio electronico en Malasia: mensajes como "Eh boss, the parcel already reach or not ah?" se generan en 992 KB de modelo, lo que permite incrustarlos en aplicaciones moviles o kioscos sin subir miles de megas.
- Lectura de notificaciones en navegador: la portabilidad del archivo ONNX y las dependencias minimas permiten ejecutar el modelo en un cliente web (aunque la velocidad en navegador no se ha medido) para leer avisos mixtos en malayo y mandarin.
- Locuciones para dispositivos de bajo consumo: con 76x tiempo real en un hilo de CPU (Ryzen 7 7730U), el modelo puede generar avisos de voz en tiempo casi real en routers, altavoces o Raspberry Pi sin acelerador.
- Prototipos de accesibilidad multilingue: convertir mensajes de texto con mezcla de chino, malayo e ingles en audio para personas con discapacidad visual en contextos urbanos malayos.
- Personajes de voz en aplicaciones interactivas: ajustando `pitch` y `range` (0,5 mas plano, 1,5 mas vivo) se pueden producir variaciones de expresion para dialogos de demo o juegos ligeros.
- Generacion de avisos informativos en comercio: mensajes como "Saya akan sampai dalam lima belas minit, tunggu sekejap ya" pueden pregenerarse por lotes por su baja planeacion computacional.

## Benchmarks y rendimiento
Resultados publicados en la model card sobre 90 lineas no usadas en entrenamiento (20 de ingles local, 20 de malayo, 20 de mandarin, 15 de ingles + malayo, 15 de mandarin + ingles):

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 1,46 | 1,46 | 1,64 | 1,40 |
| Error de caracteres por reconocimiento (media) | 7,9% | 8,7% | 6,5% | 9,3% |
| Lineas de mandarin, error de caracteres | 16,3% | 17,5% | 12,2% | 19,3% |
| Lineas de ingles local, error de caracteres | 6,2% | 6,6% | 5,4% | 7,7% |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 76x tiempo real | 27x | 20x | no ejecutado |
| Tamano de archivo | 992 KB | 985 KB | 9,3 MB | 986 KB |

EL UTMOS mide calidad de sonido, no acento ni tonos. Las puntuaciones dependen de las lineas de prueba y el autor recomienda comparar solo dentro de esta tabla. La velocidad en navegador no se ha medido.

## Requisitos de hardware
- Inferencia en CPU: 76x tiempo real en un hilo con Ryzen 7 7730U; archivo de 992 KB y grafo ONNX pequeno, por lo que cabe en practicamente cualquier dispositivo.
- GPU: no requerida ni se informa de despliegue en GPU; el modelo esta disenado para `onnxruntime` en CPU.
- GPU de consumidor: no aplica de forma especifica; el modelo cabe en memoria por debajo de 1 MB de pesos, incluso en microcontroladores con memoria suficiente.
- Despliegue: `onnxruntime` con los scripts incluidos (`synth.py`); dependencias `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin`. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: 76x tiempo real en un solo hilo de CPU (Ryzen 7 7730U); no hay datos de latencia individual ni de velocidad en navegador.

## Comparativa con modelos similares
No se dispone de comparativas fuera de la familia Suarify. Dentro de la propia familia, la model card ofrece estos datos:

| Modelo | Tamano | UTMOS22 | Error de caracteres (media) | Velocidad 1 CPU (Ryzen 7 7730U) |
|---|---|---|---|---|
| kuih-tts-yiklun-rojak-1mb-fast-0.2 | 992 KB | 1,46 | 7,9% | 76x |
| kuih-tts-yiklun-rojak-1mb-v0.2 | 985 KB | 1,46 | 8,7% | 27x |
| kuih-tts-yiklun-rojak-9mb-v0.1 | 9,3 MB | 1,64 | 6,5% | 20x |
| kuih-tts-yiklun-rojak-1mb-v0.1 | 986 KB | 1,40 | 9,3% | no ejecutado |
| kuih-tts-yogesh-rojak-1mb-v0.2 | no disponible | no disponible | no disponible | no disponible |

Para alternativas de otros autores no hay datos en la informacion disponible. Los modelos Kokoro de referencia tampoco aparecen evaluados en la model card, por lo que no se ofrece una comparativa fuera de la familia.

## Limitaciones y advertencias
- Las lineas en mandarin son menos claras que en el modelo de 9 MB; el error de caracteres en mandarin es del 16,3% frente al 12,2% del 9 MB.
- El UTMOS es bajo para esta voz incluso en el modelo de 9 MB, y aqui es ligeramente inferior.
- No soporta tamil.
- Algunas expresiones de jerga ("slang") pueden salir mal pronunciadas.
- No es un modelo de lenguaje: no genera texto ni comprende la consulta, unicamente convierte identificadores de vocabulario en audio; requiere preparar `input_ids` con el frontend y dependencias concretas (`misaki==0.9.4`, `jieba`, `pypinyin`).
- Licencia Apache-2.0, salvo donde una licencia upstream declarada en el frontmatter prevalezca; conviene revisar `LICENSE` y `NOTICE` en `suarify/kuih-tts` antes de uso comercial.
- Las puntuaciones de calidad dependen de las lineas de prueba; el autor recomienda no comparar con otras tablas.
- La velocidad en navegador no esta medida.
- El repositorio declara un tamano de 0,0 GB en la ficha de Hugging Face y un unico archivo ONNX de 992 KB; el modelo acaba de publicarse (creado el 2026-12-30) y no tiene descargas ni likes, por lo que la validacion comunitaria es minima.

## Enlaces
- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-fast-0.2
- Modelo base de la voz (9 MB v0.1): https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-9mb-v0.1
- Variante 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-v0.2
- Variante original de la voz (Yogesh 1 MB v0.2): https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-v0.2
- Repositorio GitHub (codigo, `LICENSE` y `NOTICE`): https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-fast-0.2/resolve/main/samples/01.wav (01 a 10 en la misma ruta)
