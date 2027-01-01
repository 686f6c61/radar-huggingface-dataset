# Suarify/kuih-tts-yashini-rojak-tamil-1mb-v0.2

## Resumen
Kuih TTS Yashini 1 MB v0.2 es un modelo de síntesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify. Simula una voz femenina de Malasia que habla inglés local, malayo, mandarín y sus mezclas (rojak), con tamil experimental, todo en un único archivo ONNX de 985 KB y frecuencia de muestreo de 24 kHz mono que funciona en CPU sin GPU.

Resuelve la necesidad de un TTS ultraligero y multilingüe para contextos de Malasia, capaz de manejar frases con cambio de idioma (code-mixing). Es relevante por su tamaño minimalista (aproximadamente 1,09 millones de parámetros entre las partes de texto y sonido), su empaquetado a 4-8 bits y su velocidad de hasta 24 veces el tiempo real en un solo hilo de CPU.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | TTS de dos módulos (parte de texto y parte de sonido) en ONNX; no se especifica la arquitectura interna del módulo de difusión/acústica |
| Parámetros totales | ~1,09 M (0,52 M en la parte de texto + 0,57 M en la parte de sonido) |
| Parámetros activos | no aplica |
| Longitud de contexto | no disponible (entrada por secuencia de tokens de texto, longitud máxima no documentada) |
| Tipos de cuantización | pesos empaquetados a 8 bits (sonido) y mayoritariamente 4 bits (texto), desempaquetados al cargar |
| Idiomas soportados | inglés, malayo, chino (mandarín), tamil (experimental); tags regionales: malaysian-english, rojak |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (archivo único de 985 KB) |

## Arquitectura y entrenamiento
El modelo se construye reutilizando la parte de sonido de Yamini 1 MB v0.2 (0,57 M de parámetros, sin cambios) y entrenando exclusivamente la parte de texto (0,52 M de parámetros) para la voz Yashini, a partir de 1.200 líneas de entrenamiento que incluyen tamil. Los pesos se cuantizan a 8 bits en el módulo de sonido y mayoritariamente a 4 bits en el de texto, y se desempaquetan una sola vez al cargar el archivo.

La entrada se codifica con los identificadores del vocabulario de Kokoro v1.1 generados por el frontend (`frontend/`), y en inferencia se aceptan parámetros de control de velocidad, tono (pitch) y rango de entonación (range). No se detallan el número total de tokens de entrenamiento, la composición exacta del dataset ni si se usaron técnicas de alineamiento o RLHF/DPO.

## Capacidades
- Síntesis de voz femenina a 24 kHz mono en CPU.
- Multilingüe con mezcla de idiomas (code-mixing): inglés local, malayo, mandarín y tamil experimental dentro de una misma frase.
- Control de velocidad (factor float), tono en semitonos y rango de variación de la entonación.
- Conversión de texto a audio con romanización previa del tamil antes de la síntesis.
- Ejecución en tiempo real o más rápida que real en un único hilo de CPU (hasta 24 veces el tiempo real según el autor).
- Compatibilidad con ONNX Runtime y ecosistema Python (onnxruntime, soundfile, numpy, misaki, jieba, pypinyin).

## Casos de uso
- Locución de avisos y notificaciones para apps de mensajería con frases mixtas inglés-malayo-mandarín: el modelo procesa la secuencia de tokens del frontend y produce audio 24 kHz en CPU, adecuado para entornos sin GPU.
- Atención al cliente automatizada en el sudeste asiático: la capacidad de mezclar idiomas permite respuestas naturales a usuarios que escriben en rojak.
- Integración en dispositivos IoT o edge con recursos limitados: el archivo ONNX de 985 KB cabe en memoria y no requiere GPU.
- Generación de contenido educativo multilingüe con clips cortos de voz consistente (voz Yashini).
- Prototipado de asistentes de voz y prompts hablados en pipelines de pruebas: velocidad de 24x en CPU acelera la iteración.
- Aplicaciones de accesibilidad con lectura de texto en pantalla en inglés local y malayo.
- Reserva la producción con tamil para frases revisadas por hablantes nativos dadas las limitaciones experimentales.

## Benchmarks y rendimiento
| Métrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3.09 | 3.10 | 2.96 | 2.07 |
| UTMOS22, 10 líneas tamil | 2.85 | 2.83 | 2.81 | 1.89 |
| Error de carácter ASR sin tamil (media) | 15.2% | 18.7% | 17.5% | 20.4% |
| Error de carácter ASR líneas tamil (media) | 63% | 61% | 52% | 59% |
| Tamaño de archivo | 992 KB | 985 KB | 9.3 MB | 986 KB |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 50x tiempo real | 24x | 17x | 26x |

La prueba de calidad se realizó con 36 líneas no usadas en entrenamiento (10 inglés local, 3 malayo, 7 mandarín, 6 mezcladas, 10 tamil o mezclas con tamil). El autor advierte que el reconocedor de voz no es fiable para tamil y que UTMOS mide calidad sonora, no acento ni claridad.

## Requisitos de hardware
- VRAM: 0 (ejecución en CPU; ONNX Runtime no requiere GPU).
- GPU recomendadas: no aplica; el autor lo plantea para CPU (referencia: Ryzen 7 7730U).
- Cabe en cualquier CPU consumer, incluso en entornos embebidos, por su tamaño inferior a 1 MB.
- Despliegue: ONNX Runtime en Python; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 24 veces el tiempo real en un único hilo de CPU en la máquina de prueba; la velocidad en navegador no está medida.

## Comparativa con modelos similares
| Modelo | Parámetros | Idiomas | Licencia | Tamaño | Velocidad (1 hilo CPU) | UTMOS22 (sin tamil) |
|---|---|---|---|---|---|---|
| Kuih TTS Yashini 1 MB v0.2 (este) | ~1,09 M | en, ms, zh, ta (exp.) | Apache-2.0 | 985 KB | 24x | 3.10 |
| Kuih TTS Yashini 1 MB Fast 0.2 | no disponible | en, ms, zh, ta (exp.) | Apache-2.0 | 992 KB | 50x | 3.09 |
| Kuih TTS Yashini 9 MB v0.1 | no disponible | en, ms, zh, ta | Apache-2.0 | 9.3 MB | 17x | 2.96 |
| Kuih TTS Yamini 1 MB v0.2 | no disponible (parte de sonido compartida) | no disponible | Apache-2.0 | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El tamil es experimental: el texto se romaniza y se pronuncia con sonidos de estilo malayo, por lo que la claridad es inferior a la de la variante de 9 MB.
- La parte de sonido se comparte con Yamini, así que ambas voces pueden sonar parecidas.
- Las líneas en mandarín y mezcladas pueden contener palabras poco claras.
- Algunas expresiones de jerga (slang) pueden pronunciarse incorrectamente.
- Riesgo de alucinación acústica o errores de pronunciación en texto fuera de dominio; el modelo no está evaluado más allá de las 36 líneas de prueba referidas.
- El autor suministra el modelo «AS IS», sin garantías ni responsabilidad sobre su uso.
- La licencia Apache-2.0 permite uso comercial y no comercial, salvo licencias ascendentes declaradas en el frontmatter.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-1mb-v0.2
- Variante 1 MB Fast 0.2: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-1mb-fast-0.2
- Variante 9 MB v0.1: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-9mb-v0.1
- Voz relacionada Yamini 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-v0.2
- Repositorio GitHub (licencia y créditos): https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-1mb-v0.2/resolve/main/samples/01.wav (patrón `samples/01.wav` a `samples/10.wav`)
