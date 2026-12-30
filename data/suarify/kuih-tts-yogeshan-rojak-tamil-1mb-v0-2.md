# Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-v0.2

## Resumen

Kuih TTS, variante Yogeshan 1 MB v0.2, es un modelo de sintesis de voz (text-to-speech) en un unico fichero ONNX de 985 KB, con salida mono a 24 kHz y ejecucion en CPU. Lo desarrolla el usuario Suarify y esta disenado para el registro "rojak" malasio: ingles local, malayo, mandarin y mezclas de los tres, con tamil en estado experimental.

El modelo forma parte de la familia Kuih TTS, orientada a voces de tamano minimo para despliegue en entornos con recursos muy limitados. Su relevancia inmediata es practica: una voz masculina completa cabe en menos de 1 MB, se ejecuta con `onnxruntime` sin GPU y alcanza 27x tiempo real en un solo hilo de CPU (Ryzen 7 7730U).

La arquitectura interna no se detalla en la model card; se describe por separado una parte "de sonido" (0,57 M de pesos) y una parte "de texto" (0,52 M de pesos), con pesos empaquetados a 8 bits y mayoritariamente 4 bits que se desempaquetan al cargar el fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS con entrada `input_ids` del vocabulario Kokoro v1.1; sin detalle del backbone) |
| Parametros totales | aproximadamente 1,09 M (0,57 M en la parte de sonido + 0,52 M en la parte de texto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por `input_ids` de forma [1,T], sin limite publicado) |
| Tipos de cuantizacion | pesos empaquetados a 8 bits (parte de sonido) y mayoritariamente 4 bits (parte de texto), desempaquetados al cargar; fichero ONNX de 985 KB |
| Idiomas soportados | en, ms, zh, ta (tamil experimental) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fichero unico) |

## Arquitectura y entrenamiento

La model card no explicita el tipo de red (transformer, SSM u otro). Si describe una division en dos componentes: la parte de sonido, con 0,57 M de pesos, proviene de Yogesh 1 MB (una voz estrechamente relacionada) y se mantiene sin cambios; la parte de texto, con 0,52 M de pesos, aprendio el timing, la entonacion y las caracteristicas de la variante de 9 MB a partir de 1.700 lineas de entrenamiento.

Los pesos se almacenan empaquetados (8 bits para el sonido y principalmente 4 bits para el texto) y se desempaquetan una sola vez al cargar el fichero, lo que explica que el modelo quepa en 985 KB manteniendo una calidad comparable a la variante de 9,3 MB. No se documenta el numero total de tokens de audio, la composicion del dataset ni el uso de tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Sintesis de voz masculina en ingles local, malayo, mandarin y mezclas "rojak" de los tres idiomas.
- Tamil experimental: genera audio intelligible segun los ejemplos publicados, pero con alta tasa de error.
- Control de velocidad mediante el parametro `speed` (1 normal, >1 mas rapido).
- Control de tono mediante `pitch` (en semitonos, por defecto 0) y de rango tonal mediante `range` (1 normal, 0.5 plano, 1.5 mas animado).
- Salida de audio mono a 24 kHz.
- Ejecucion en CPU sin GPU, con inferencia mediante ONNX Runtime.
- No dispone de tool calling, soporte de agentes, vision ni razonamiento multi-paso (es un modelo especifico de TTS).

## Casos de uso

- Avisos de paqueteria y logistica en Singapur y Malasia: frases cortas mezclando ingles local y malayo ("Eh boss, the parcel already reach or not ah?"), adecuadas por tamano minimo y ejecucion en CPU.
- Sistemas de megafonia o anuncios en tiendas y transporte publico: el modelo cabe en 985 KB y puede empotrarse en dispositivos con memoria reducida.
- Asistentes de voz en kioscos y terminales de bajo coste: la inferencia en CPU a 27x tiempo real permite generar respuestas habladas sin acelerador.
- Atencion al cliente automatizada en malayo, mandarin e ingles local: util para confirmaciones de pedido, recordatorios y estados de servicio en conversaciones breves.
- Prototipado rapido de aplicaciones de texto a voz en navegador o escritorio: el paquete ONNX se integra con `onnxruntime` y dependencias ligeras (`soundfile`, `numpy`, `misaki==0.9.4`, `jieba`, `pypinyin`).
- Accesibilidad y lectura de notificaciones en aplicaciones internas: lectura en voz alta de mensajes en los idiomas soportados en entornos sin GPU.
- Generacion de audio para pruebas automaticas: como generador de locuciones sinteticas en pipelines de test, sin coste de infraestructura.
- Investigacion en TTS de tamano ultrarreducido: base para experimentos de cuantizacion y destilacion, con licencia Apache-2.0 que permite uso comercial.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 83 lineas no usadas en entrenamiento (60 con tamil, 23 sin tamil):

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3,28 | 3,29 | 3,26 | 2,39 |
| Error de caracteres ASR sin tamil (media) | 6,1 % | 5,6 % | 5,8 % | 8,3 % |
| Error de caracteres ASR con tamil (media) | 35,2 % | 34,1 % | 35,9 % | 39,9 % |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 59x tiempo real | 27x | 20x | no ejecutado |
| Tamano de fichero | 992 KB | 985 KB | 9,3 MB | 986 KB |

El propio autor advierte de que el reconocedor de voz no es fiable en tamil, por lo que la fila de tamil es solo orientativa; UTMOS22 mide calidad de sonido, no acento ni tono; las puntuaciones dependen de las lineas de test y solo son comparables dentro de esta tabla; la velocidad en navegador no se ha medido.

## Requisitos de hardware

- Inferencia en CPU: el modelo cabe en 985 KB y se ejecuta sin GPU; el autor indica compatibilidad con CPU y 27x tiempo real en un solo hilo de Ryzen 7 7730U.
- VRAM estimada: no disponible como requisito de GPU; el consumo de RAM en CPU no se publica.
- GPU recomendadas: no disponibles; no se documenta uso de GPU.
- Compatibilidad con GPU de consumo: no aplica segun la informacion disponible (el modelo esta pensado para CPU).
- Opciones de despliegue: ONNX Runtime en Python con `synth.py`; no se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 27x tiempo real en un hilo de CPU en la maquina de referencia; la variante Fast 0.2 alcanza 59x en el mismo equipo. Velocidad en navegador no medida.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Rendimiento y notas |
|---|---|---|---|---|---|
| Kuih TTS Yogeshan 1 MB v0.2 | aprox. 1,09 M | en, ms, zh, ta (tamil experimental) | ONNX | Apache-2.0 | UTMOS 3,29; EC 5,6 % sin tamil; 27x tiempo real en CPU |
| Kuih TTS 1 MB Fast 0.2 | no disponible (misma familia) | en, ms, zh, ta | ONNX | Apache-2.0 | UTMOS 3,28; EC 6,1 % sin tamil; 59x tiempo real en CPU; 992 KB |
| Kuih TTS Yogeshan 9 MB v0.1 | no disponible (9,3 MB de fichero) | en, ms, zh, ta | ONNX | Apache-2.0 | UTMOS 3,26; EC 5,8 % sin tamil; 20x tiempo real en CPU; 9,3 MB |
| Kuih TTS Yogeshan 1 MB v0.1 | no disponible | en, ms, zh, ta | ONNX | Apache-2.0 | UTMOS 2,39; EC 8,3 % sin tamil |

No se han localizado en la informacion disponible modelos externos de TTS para el registro rojak malasio con los que comparar parametros, contexto o licencia.

## Limitaciones y advertencias

- Tamil experimental: el autor recomienda que un hablante nativo revise las lineas o emplear la variante de 9 MB; el error de caracteres ASR en lineas con tamil ronda el 34 %, frente a aproximadamente 5,6 % sin tamil.
- La parte de sonido es compartida con Yogesh, de modo que ambas voces pueden sonar parecidas.
- Algunas expresiones de jerga pueden pronuciarse incorrectamente.
- La evaluacion de tamil depende de un reconocedor poco fiable en ese idioma, por lo que las cifras son orientativas.
- UTMOS22 no captura acento ni tono; la calidad percibida puede diferir de la puntuacion.
- Las puntuaciones dependen de las lineas de test y solo son comparables dentro de la tabla publicada.
- Velocidad en navegador no medida; la medicion de throughput se limita a un hilo de CPU en un Ryzen 7 7730U.
- Licencia Apache-2.0 permite uso comercial y no comercial, salvo donde la model card declare una licencia upstream distinta; los terminos completos estan en `LICENSE` y `NOTICE` del repositorio GitHub.
- El repositorio figura con 0 descargas y 0 likes y un tamano declarado de 0,0 GB, lo que puede indicar que la subida o los metadatos no estan completos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-v0.2
- Variante Fast 0.2 (1 MB): https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-fast-0.2
- Variante 9 MB v0.1: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-9mb-v0.1
- Variante Yogesh 1 MB (voz de origen): https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
