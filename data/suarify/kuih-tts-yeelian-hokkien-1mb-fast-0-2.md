# Suarify/kuih-tts-yeelian-hokkien-1mb-fast-0.2

## Resumen

kuih-tts-yeelian-hokkien-1mb-fast-0.2 es un modelo de sintesis de voz (text-to-speech) de una unica voz femenina en hokkien (min nan, codigo `nan`), distribuido por el usuario Suarify dentro de la familia Kuih TTS. El modelo se empaqueta en un unico fichero ONNX de 992 KB, genera audio mono a 24 kHz y acepta como entrada caracteres chinos, tanto tradicionales como simplificados.

El modelo es una version "Fast" optimizada del checkpoint 1 MB v0.2: comparte exactamente la misma voz y pesos, pero sustituye el calculo de sintesis por una formula cerrada en lugar de 64 ondas senoidales y por una transformada de Fourier de dos pasos, logrando aproximadamente el doble de velocidad en un solo hilo de CPU (56x tiempo real frente a 32x en un Ryzen 7 7730U). Su relevancia practica esta en ofrecer TTS de hokkien en un dispositivo de menos de 1 MB ejecutable en CPU y en navegador con onnxruntime, un caso poco cubierto por los modelos TTS multilingues convencionales.

Los pesos utilizan un total aproximado de 1,09M parametros (0,57M en la parte de audio y 0,52M en la parte de texto), empaquetados a 8 bits en el modulo de sonido y mayoritariamente a 4 bits en el de texto, y se descomprimen una sola vez al cargar el fichero. La licencia del modelo es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS en dos modulos (texto y sonido) en formato ONNX; sintesis de sonido con formula cerrada y transformada de Fourier de dos pasos, sobre la base de Kokoro v1.1 para el vocabulario de entrada |
| Parametros totales | ~1,09M (0,57M en la parte de sonido + 0,52M en la parte de texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo recibe secuencias de tokens `input_ids` de longitud variable [1,T]; no se declara limite) |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (parte de sonido) y mayoritariamente a 4 bits (parte de texto), descomprimidos al cargar |
| Idiomas soportados | Hokkien (`nan`) unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fichero unico de 992 KB) |

Entradas del grafo ONNX:

| Entrada | Tipo | Significado |
|---|---|---|
| `input_ids` | int64 [1,T] | IDs del vocabulario Kokoro v1.1 generados por `frontend/` |
| `speed` | float32 [1] | 1 normal, >1 mas rapido |
| `pitch` | float32 [1] | Semitonos arriba/abajo; por defecto 0 |
| `range` | float32 [1] | Movimiento de tono: 1 normal, 0,5 mas plano, 1,5 mas vivo |

## Arquitectura y entrenamiento

El modelo se divide en dos modulos pequenos. La parte de sonido (0,57M pesos) parte del modelo Yeeling 1 MB y se adapto a esta voz mediante unas 600 lineas leidas por el modelo de 9 MB; la parte de texto (0,52M pesos) aprendio despues el timing, el tono y las caracteristicas del modelo de 9 MB a partir de 6.000 lineas. Los pesos se empaquetan a 8 bits (sonido) y mayoritariamente a 4 bits (texto) y se descomprimen una sola vez al cargar el fichero. La version "Fast" realiza la misma matematica de sonido con menos operaciones aritmeticas: una formula cerrada en lugar de 64 ondas senoidales y una transformada de Fourier de dos pasos.

El pipeline de texto a fonemas se apoya en `frontend/vendor/paradee_hokkien/hokkien_g2p.py` (Apache-2.0, proyecto sivasub987/paradee-hokkien-tts) y en el lexico Taiwan MoE Dictionary of Frequently-Used Taiwan Minnan, obtenido via g0v/moedict-data-twblg bajo CC BY-SA 4.0. La voz profesora proviene de MERaLiON-OmniVoice-Hokkien-TTS (construido sobre OmniVoice, con licencia de uso confirmada por su propietario el 2026-12-23) y el verificador de calidad es MERaLiON-3-3B-ASR. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Sintesis de voz en hokkien a partir de texto en caracteres chinos, tanto tradicionales como simplificados.
- Voz femenina unica, salida mono a 24 kHz.
- Control de velocidad de habla mediante el parametro `speed` (1 normal, mayor que 1 mas rapido).
- Control de tono mediante `pitch` (en semitonos respecto al valor por defecto 0).
- Control de la amplitud del movimiento tonal mediante `range` (1 normal, 0,5 mas plano, 1,5 mas vivo).
- Ejecucion en CPU con `onnxruntime`, sin GPU ni acceso a red, en un fichero de 992 KB.
- Inferencia rapida en un solo hilo de CPU: 56x tiempo real medida en un Ryzen 7 7730U.
- No soporta tool calling, function calling ni agentes; no es un modelo de lenguaje conversacional.
- No soporta otros idiomas ni vision, audio de entrada ni transcripcion.

## Casos de uso

- Lectura de avisos publicos en hokkien: el modelo convierte texto administrativo o carteles en caracteres tradicionales o simplificados a audio de 24 kHz, util para senaletica o anuncios en comunidades donde se habla min nan.
- Aplicaciones de aprendizaje de idioma: generar frases modelo en hokkien a velocidad ajustable (`speed`) y con variacion tonal controlada (`pitch`, `range`), de modo que el estudiante pueda comparar pronuntias y ritmos.
- Integracion en aplicaciones moviles o web de bajos recursos: al ocupar 992 KB y ejecutarse sobre `onnxruntime` en CPU, es viable incrustarlo en apps sin dependencias pesadas ni conexion a servidor.
- Audiolibros o narraciones breves de contenido local: narracion de cuentos, canciones infantiles o articulos cortos en hokkien con un unico hilo de CPU a 56x tiempo real, lo que permite procesar lotes en equipos modestos.
- Sistemas de megafonia en tiempo real en entornos con hardware limitado: la velocidad de 56x tiempo real en una CPU Ryzen 7 7730U deja margen para encadenar reconocimiento previo y sintesis sin sobrecargar el dispositivo.
- Prototipado de asistentes de voz en hokkien para investigacion linguistica: por su licencia Apache-2.0 y su tamano reducido, sirve para pruebas de percepcion de tonos, inteligibilidad y comparacion con modelos mayores como el de 9 MB.
- Evaluacion comparativa de TTS en lenguas minoritarias: el modelo incluye muestras publicadas (10 ficheros WAV) y una tabla de metricas (UTMOS22, similitud de voz, error de caracter con ASR) que permite contrastar rapidamente frente a alternativas en el mismo idioma.

## Benchmarks y rendimiento

Metricas declaradas por el autor sobre 125 lineas de hokkien no usadas en entrenamiento (la comprobacion de voz se ejecuto sobre la variante Fast; el fichero estandar contiene los mismos pesos):

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 1,79 | 1,79 | 1,71 |
| Similitud de voz con el 9 MB (1 = identica) | 0,95 | 0,95 | 1 |
| Lineas entendidas por MERaLiON-3-3B-ASR (error de caracter <= 35%) | 22 de 42 | no ejecutado | 18 de 42 |
| Error medio de caracter, mismas lineas | 67% | no ejecutado | 77% |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 56x tiempo real | 32x | 22x |
| Tamano de fichero | 992 KB | 985 KB | 9,3 MB |

Notas del autor: el reconocedor ASR confunde a menudo el hokkien con otro idioma y la comprobacion es pequena, por lo que las dos columnas de ASR deben tratarse como aproximadamente equivalentes. UTMOS mide calidad de sonido, no acento ni tonos. Las puntuaciones dependen de las lineas de prueba, por lo que solo deben compararse dentro de esta tabla. La velocidad en navegador no se ha medido.

## Requisitos de hardware

- VRAM para inferencia en GPU: no disponible; el modelo esta disenado y validado para CPU con `onnxruntime`.
- GPU recomendadas: no disponible; no se declara soporte ni pruebas en GPU.
- GPU de consumo: no se reporta ningun caso probado en GPU de consumo. El modelo cabe en cualquier equipo con CPU y ~1 MB de disco, incluidos moviles y navegadores (aunque la velocidad en navegador no se ha medido).
- Velocidad medida: 56x tiempo real en un hilo de CPU sobre Ryzen 7 7730U, frente a 32x del 1 MB v0.2 y 22x del 9 MB.
- Opciones de despliegue: `onnxruntime` (Python, con dependencias `onnxruntime`, `soundfile`, `numpy` y `opencc-python-reimplemented`). No se declara soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo el dato de velocidad relativa anterior; no se proporcionan valores absolutos de latencia en milisegundos ni throughput en caracteres por segundo.
- Requisitos de driver o versiones minimas de biblioteca: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kuih-tts-yeelian-hokkien-1mb-fast-0.2 | ~1,09M | 992 KB | Secuencia `input_ids` [1,T] | UTMOS 1,79; 56x tiempo real en 1 hilo CPU | Apache-2.0 | HF + repo GitHub suarify/kuih-tts |
| kuih-tts-yeelian-hokkien-1mb-v0.2 | No disponible (mismos pesos que Fast) | 985 KB | Igual | UTMOS 1,79; 32x tiempo real en 1 hilo CPU | Apache-2.0 | Hugging Face |
| kuih-tts-yeelian-hokkien-9mb-v0.1 | No disponible | 9,3 MB | Igual | UTMOS 1,71; 18 de 42 lineas ASR; 22x tiempo real | Apache-2.0 | Hugging Face |
| kuih-tts-yeeling-rojak-1mb-v0.2 | No disponible | No disponible | Igual | No disponible | Apache-2.0 | Hugging Face |
| MERaLiON-OmniVoice-Hokkien-TTS (modelo profesor) | No disponible | No disponible | No disponible | No disponible | No disponible (uso confirmado por el propietario) | No disponible |

La comparacion cuantitativa pasarela solo esta publicada dentro de la familia Kuih TTS; no se han encontrado otros modelos TTS de hokkien con las mismas metricas (UTMOS22, similitud de voz frente a professor, error de caracter con ASR). Para el resto de modelos TTS de hokkien de la ecosfera abierta, no hay datos disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo habla hokkien; no genera audio en mandarin estandar ni en otras lenguas chinas, aunque el texto de entrada se escriba en caracteres chinos.
- Frases cortas y palabras raras pueden salir poco claras, segun el propio autor.
- El modelo aun no ha sido validado por un hablante nativo de hokkien.
- UTMOS22 es bajo (1,79) y ya es bajo en el modelo de 9 MB de la misma voz, por lo que no debe esperarse naturalidad comparable a TTS multilingues de mayor tamano.
- La calidad de los tonos y el acento no queda cubierta por UTMOS; el autor lo advierte explicitamente.
- La evaluacion con ASR sobre 42 lineas tiene un error medio de caracter del 67%, lo que indica que el reconocimiento de hokkien es fragil y que estas cifras deben interpretarse con cautela.
- La velocidad en navegador no se ha medido; no hay datos de latencia absoluta ni de throughput en caracteres por segundo.
- El modelo no dispone de garantia ("AS IS") y Suarify no ofrece cobertura de responsabilidad por el uso.
- La licencia Apache-2.0 cubre los pesos y el codigo del runtime, salvo donde se declara una licencia de origen (frontmatter). Existen componentes de origen con licencia distinta: el lexico Taiwan MoE (CC BY-SA 4.0 via g0v/moedict-data-twblg) y el modulo G2P (Apache-2.0); revisar `LICENSE` y `NOTICE` en el repositorio antes de un uso comercial.
- El audio profesor proviene de MERaLiON-OmniVoice-Hokkien-TTS cuyo uso fue confirmado por su propietario el 2026-12-23; conviene comprobar esa confirmacion antes de distribuciones derivadas.
- No soporta tool calling, agentes, vision, transcripcion ni generacion de texto: no es un modelo de proposito general.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-1mb-fast-0.2
- Modelo 1 MB v0.2 referenciado: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-1mb-v0.2
- Modelo Yeeling Rojak 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-v0.2
- Modelo 9 MB v0.1: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-9mb-v0.1
- Repositorio del proyecto kuih-tts: https://github.com/suarify/kuih-tts
- G2P de hokkien y lexico (paradee-hokkien-tts): proyecto sivasub987/paradee-hokkien-tts; fichero referenciado en el modelo: `frontend/vendor/paradee_hokkien/hokkien_g2p.py` y `frontend/vendor/paradee_hokkien/NOTICE`
- Diccionario Taiwan MoE de min nan via g0v/moedict-data-twblg (CC BY-SA 4.0)
- Muestras de audio del modelo: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-1mb-fast-0.2/resolve/main/samples/01.wav (y análogos 02.wav a 10.wav)
- Modelo profesor MERaLiON-OmniVoice-Hokkien-TTS y verificador MERaLiON-3-3B-ASR: referenciados en la model card; no se proporcionan URL directas en la informacion disponible
