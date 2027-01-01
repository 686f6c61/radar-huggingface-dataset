# Suarify/kuih-tts-yvonne-singlish-1mb-fast-0.2

## Resumen
kuih-tts-yvonne-singlish-1mb-fast-0.2 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify, especializado en Singlish (inglés de Singapur) con voz femenina ("Yvonne"). Empaqueta la totalidad de sus pesos en un único archivo ONNX de 992 KB, lo que lo hace apto para despliegue en entornos con recursos muy limitados, incluido navegador o CPU sin GPU.

Resuelve el problema de generar habla natural en Singlish (y con soporte secundario de malayo, mandarín y mezcla) a una velocidad muy alta: 77x tiempo real con un solo hilo de CPU y 95x con cuatro hilos. Es relevante ahora porque demuestra que es posible comprimir un sistema TTS completo (~1 MB) manteniendo una calidad de naturalidad (UTMOS22 3.20) idéntica a la de su versión de 9 MB, con un error de carácter medio de reconocimiento del 10.2%.

La arquitectura interna combina un pequeño módulo de sonido (0.57M pesos) y otro de texto (0.52M pesos), cuantizados a 8 y 4 bits respectivamente, con un frontend basado en el vocabulario de Kokoro v1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal compacta de dos partes (módulo de sonido ~0.57M + módulo de texto ~0.52M), inferencia ONNX |
| Parametros totales | No disponible (pesos empaquetados en 992 KB a 8/4 bits) |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (parte de sonido) y mayoritariamente 4 bits (parte de texto), desempaquetados al cargar |
| Idiomas soportados | Inglés de Singapur (Singlish); verificación parcial de malayo, mandarín y mezcla |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (archivo único de 992 KB) |

## Arquitectura y entrenamiento
El modelo deriva del modelo original de 9 MB "Yvonne v0.2", que leyó unas 11.000 líneas (~23 horas de audio) con tiempos y tono exactamente conocidos. Sobre ese audio se entrenó primero un módulo de sonido pequeño (0.57M pesos) con pérdidas espectrales y una etapa adversarial posterior; después se entrenó un módulo de texto (0.52M pesos) para reproducir los mismos tiempos, tono y características del modelo de 9 MB. No hubo reentrenamiento para esta variante "Fast".

La innovación técnica de "Fast" consiste en realizar el mismo cálculo de sonido con menos operaciones: sustituye 64 ondas sinusoidales por una fórmula cerrada y emplea una transformada de Fourier en dos pasos. El frontend genera `input_ids` con el vocabulario de Kokoro v1.1 a partir del directorio `frontend/`. El modelo acepta además entradas de control de `speed` (float32, 1 normal, >1 más rápido), `pitch` (semitonos, por defecto 0) y `range` (movimiento de tono: 1 normal, 0.5 más plano, 1.5 más vivo). Salida de audio a 24 kHz mono.

## Capacidades
- Síntesis de voz femenina en Singlish a partir de texto usando el frontend incluido (vocabulario Kokoro v1.1).
- Control de velocidad, tono (semitones) y amplitud de movimiento de tono mediante entradas escalares.
- Generación de audio a 24 kHz mono.
- Inferencia exclusivamente en CPU (muy rápida: 77x tiempo real con un hilo, 95x con cuatro), con la posibilidad de ejecutarse vía ONNX Runtime.
- Soporte parcial de malayo, mandarín y mezcla, verificado solo en 10 líneas por idioma.
- No soporta tamil.

## Casos de uso
- Sistemas de atención al cliente en Singapur: generar respuestas de voz en Singlish con una voz femenina estable, integrándolo en pipelines de IVR o chatbots con ONNX Runtime en CPU.
- Aplicaciones móviles o web sin GPU: al ocupar 992 KB y ser ONNX, puede embeberse en dispositivos de bajos recursos y generar audio en tiempo real sobrado (77x tiempo real con un hilo).
- Señales de transporte o megafonía local: locuciones cortas en Singlish o malayo mezclado, generadas dinámicamente a partir de plantillas de texto.
- Prototipado de experiencias de voz para productos destinados a usuarios de Singapur, con control fino de tono (`pitch`) y vivacidad (`range`) sin reentrenar.
- Generación de avisos de pago, recordatorios y notificaciones personalizadas en tono conversacional Singlish (véase el ejemplo "Just to remind you, your payment of sixty-eight dollars is due on Friday").
- Investigación y benchmarking de TTS de ultra-baja huella: sirve como referencia de compresión agresiva (~1 MB frente a 9 MB) con calidad UTMOS idéntica, para estudiar cuantización 4/8 bits en modelos de voz.
- Pruebas de accesibilidad: conversión de texto a voz en dispositivos de asistencia en entornos limitados donde no es viable un modelo con GPU.

## Benchmarks y rendimiento
Evaluación sobre 100 líneas no usadas en entrenamiento (60 Singlish, 40 malayo/mandarín/mezcla), comparando con las versiones 1 MB v0.2 y 9 MB v0.2:

| Metrica | 1 MB Fast 0.2 (este) | 1 MB v0.2 | 9 MB v0.2 |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3.20 | 3.20 | 3.20 |
| Error de carácter (media) | 10.2% | 10.4% | 10.4% |
| Error de carácter (mediana) | 8.3% | 8.0% | 6.9% |
| Tamanio del archivo | 992 KB | 985 KB | 9.3 MB |
| Velocidad, 1 hilo CPU (Ryzen 7 7730U) | 77x tiempo real | 37x | 27x |
| Velocidad, 4 hilos CPU | 95x tiempo real | 56x | 42x |

En las 60 líneas de Singlish por separado, el error de carácter medio es del 11.6% (frente al 9.8% de la versión de 9 MB). UTMOS mide calidad de sonido, no acento; los puntajes dependen de las líneas de prueba y solo son comparables dentro de esta tabla. La velocidad en navegador no se ha medido.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible (inferencia en CPU; los pesos se desempaquetan al cargar; archivo de 992 KB).
- GPU recomendadas: no aplica estrictamente; al ser ONNX con apenas ~1 MB de pesos, cualquier GPU o incluso CPU sirve. No se especifican GPUs concretas.
- Cabe en consumer GPU: sí; también en CPU modestos; validado en un Ryzen 7 7730U.
- Opciones de despliegue: ONNX Runtime (`onnxruntime`); se instalan además `soundfile`, `numpy`, `misaki==0.9.4` (frontend Kokoro), `jieba` y `pypinyin`. Uso típico: `pip install onnxruntime soundfile numpy misaki==0.9.4 jieba pypinyin` y ejecutar `python synth.py "Can or not? Can lah, no problem." out.wav`.
- Latencia y throughput: 77x tiempo real con un hilo de CPU; 95x con cuatro hilos (Ryzen 7 7730U). Velocidad en navegador no medida.

## Comparativa con modelos similares

| Modelo | Tamaño | Velocidad (1 hilo CPU) | Error de carácter medio | Licencia |
|---|---|---|---|---|
| kuih-tts-yvonne-singlish-1mb-fast-0.2 | 992 KB | 77x tiempo real | 10.2% | Apache-2.0 |
| kuih-tts-yvonne-singlish-1mb-v0.2 | 985 KB | 37x tiempo real | 10.4% | Apache-2.0 |
| kuih-tts-yvonne-singlish-9mb-v0.2 | 9.3 MB | 27x tiempo real | 10.4% | Apache-2.0 |

No se conocen otros modelos comparables en la información disponible. Las tres filas pertenecen a la misma familia del mismo autor; frente a modelos TTS genéricos de otros autores no hay datos comparativos disponibles.

## Limitaciones y advertencias
- Sesgos conocidos: voz única (Yvonne, femenina), orientada a Singlish; puede fallar con jerga específica.
- Riesgo de alucinación / errores de pronunciación: el error de carácter medio de reconocimiento es del 10.2% (12% en Singlish); la mediana en 9 MB (6.9%) es mejor que en la versión de 1 MB (8.3%), indicando mayor variabilidad en líneas difíciles.
- Limitaciones de contexto o idioma: no soporta tamil; malayo, mandarín y mezcla se verificaron con solo 10 líneas cada uno.
- Restricciones de licencia: Apache-2.0, uso comercial y no comercial permitido, salvo licencias upstream indicadas en el frontmatter y en `LICENSE`/`NOTICE` del repositorio GitHub `suarify/kuih-tts`.
- Caveat importante: sin garantía (AS IS); el autor no asume responsabilidad. UTMOS mide calidad de sonido, no acento; la velocidad en navegador no se ha medido.

## Enlaces
- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-1mb-fast-0.2
- Modelo base: https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-1mb-v0.2
- Repositorio GitHub (licencias y créditos): https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-1mb-fast-0.2/resolve/main/samples/01.wav (01 a 10 en la carpeta `samples/`)
