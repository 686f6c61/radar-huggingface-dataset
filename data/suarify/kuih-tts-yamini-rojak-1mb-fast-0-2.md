# Suarify/kuih-tts-yamini-rojak-1mb-fast-0.2

## Resumen

kuih-tts-yamini-rojak-1mb-fast-0.2 es un modelo de síntesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify. Se trata de una voz femenina malaya de tipo "rojak" (mezcla de inglés local, malayo, mandarín y combinaciones entre ellos), empaquetada en un único fichero ONNX de 992 KB que sintetiza audio mono a 24 kHz. Forma parte de la familia Kuih TTS y es la variante "Fast 0.2" de la versión Yamini 1 MB v0.2, con los mismos pesos pero aproximadamente el doble de rápida en un solo hilo de CPU.

El modelo resuelve la síntesis de voz multilingüe en entornos con recursos muy limitados: pesa menos de 1 MB y alcanza 72x tiempo real en un hilo de CPU (Ryzen 7 7730U), lo que lo hace adecuado para dispositivos embebidos, navegador o servidores sin GPU. La relevancia actual radica en su tamaño extremo combinado con soporte de code-switching (malayo, inglés y mandarín en una misma frase), algo poco habitual en modelos TTS de este tamaño.

No es un modelo de lenguaje: es un modelo TTS basado en la arquitectura de Kokoro v1.1 (vocabulario de IDs de entrada compatible), con partes separadas de texto y sonido entrenadas de forma destilada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Text-to-speech sobre arquitectura compatible con Kokoro v1.1 (parte de texto y parte de sonido separadas) |
| Parámetros totales | No disponible en número exacto; pesos: 0,57 M (parte de sonido) + 0,52 M (parte de texto) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantización | Pesos empaquetados a 8 bits (sonido) y mayoritariamente 4 bits (texto), desempaquetados al cargar el fichero |
| Idiomas soportados | Inglés (en), malayo (ms), mandarín (zh) y mezclas rojak entre ellos |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fichero único de 992 KB) |

Otros datos: frecuencia de muestreo de 24 kHz, audio mono. Entradas del modelo: `input_ids` (int64 [1,T], IDs del vocabulario Kokoro v1.1 desde `frontend/`), `speed` (float32 [1], 1 normal, >1 más rápido), `pitch` (float32 [1], semitonos arriba/abajo, por defecto 0) y `range` (float32 [1], movimiento de tono: 1 normal, 0,5 más plano, 1,5 más vivo).

## Arquitectura y entrenamiento

El modelo se construye en dos etapas. Primero, el modelo Yamini de 9 MB leyó unas 12.400 líneas, cada una de forma clara y con velocidad y tono variados, generando audio con tiempos y tono exactamente conocidos. Sobre ese audio se entrenó una parte de sonido pequeña (0,57 M de pesos) primero con pérdidas espectrales y después con una etapa adversarial. A continuación se entrenó una parte de texto pequeña (0,52 M de pesos) para reproducir los mismos tiempos, tono y características que el modelo de 9 MB.

Los pesos se empaquetan a 8 bits (parte de sonido) y mayoritariamente a 4 bits (parte de texto), y se desempaquetan una sola vez al cargar el fichero. La variante "Fast" usa los mismos pesos y realiza las mismas operaciones de sonido con menos aritmética: una fórmula cerrada en lugar de 64 ondas senoidales y una transformada de Fourier en dos pasos. No hubo reentrenamiento para la versión Fast.

## Capacidades

- Síntesis de voz (TTS) en inglés local, malayo y mandarín, incluyendo mezclas rojak en una misma frase.
- Voz femenina malaya con control de velocidad (`speed`), tono (`pitch` en semitonos) y rango de tono (`range`).
- Audio de salida mono a 24 kHz.
- Inferencia en CPU muy rápida: 72x tiempo real con un hilo y 79x con cuatro hilos (Ryzen 7 7730U).
- Modelo compacto de 992 KB en un único fichero ONNX, ejecutable con `onnxruntime`.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- No soporta visión, audio de entrada ni thinking mode.

## Casos de uso

- Atención al cliente automatizada en Malasia y Singapur: el modelo puede generar respuestas de voz en malayo, inglés y mandarín, incluyendo mezclas rojak típicas del habla local, con un único fichero de 992 KB que cabe en cualquier servidor.
- Sistemas de megafonía y avisos en comercios: síntesis de anuncios como "Saya akan sampai dalam lima belas minit" o "请问你们几点开门？" en dispositivos embebidos sin GPU, gracias a 72x tiempo real en un hilo de CPU.
- Asistentes de voz en dispositivos de bajo consumo (Raspberry Pi, routers, altavoces inteligentes): el peso de 992 KB y la ejecución con `onnxruntime` permiten desplegar TTS local sin conexión.
- Prototipado rápido de aplicaciones de voz multilingües: la compatibilidad con el vocabulario Kokoro v1.1 y el frontend del repositorio permiten integrar el modelo en pipelines existentes de TTS.
- Generación de audio para contenido educativo en contextos multilingües malayos: lectura de frases mixtas en inglés, malayo y mandarín con control de tono y velocidad para adaptar el ritmo.
- Locuciones para vídeos y podcasts localizados en Malasia: ajustando `speed`, `pitch` y `range` se obtienen variaciones de entonación sin reentrenar.
- Pruebas de accesibilidad y lectura de textos en pantalla en entornos sin GPU: el modelo se ejecuta en CPU con latencia muy baja (72x tiempo real).

## Benchmarks y rendimiento

Evaluación sobre 90 líneas no usadas en entrenamiento (20 inglés local, 20 malayo, 20 mandarín, 15 inglés + malayo, 15 mandarín + inglés):

| Métrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3,20 | 3,19 | 3,14 | 2,25 |
| Error de carácter ASR (media) | 7,7% | 7,7% | 7,5% | 13,3% |
| Error de carácter solo mandarín + inglés | 12,9% | 13,3% | 10,3% | 28,1% |
| Tamaño de fichero | 992 KB | 985 KB | 9,3 MB | 986 KB |
| Velocidad, 1 hilo CPU (Ryzen 7 7730U) | 72x tiempo real | 34x | 23x | 32x |
| Velocidad, 4 hilos CPU | 79x tiempo real | 51x | 37x | 47x |

Comprobación adicional sobre 28 líneas no vistas: error de carácter medio de 10,2% para Fast 0.2 y 12,9% para el de 9 MB en mandarín + malayo (14 líneas), y 16,1% frente a 17,0% en líneas con tres idiomas (14 líneas).

Nota del autor: UTMOS mide calidad de sonido, no acento; la ligera mejora sobre el de 9 MB no implica que suene mejor. El modelo de 9 MB se midió sin su filtro de tono opcional. Los resultados dependen de las líneas de prueba y solo deben compararse dentro de la tabla.

## Requisitos de hardware

- VRAM: no disponible; el modelo está pensado para CPU, sin necesidad de GPU.
- GPU recomendadas: no aplica; funciona en CPU con `onnxruntime`.
- Cabe en cualquier CPU consumer; medido en Ryzen 7 7730U con 1 y 4 hilos.
- Opciones de despliegue: `onnxruntime` con `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo TTS).
- Latencia y throughput: 72x tiempo real con 1 hilo y 79x con 4 hilos. La velocidad en navegador no se ha medido.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Idiomas | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| kuih-tts-yamini-rojak-1mb-fast-0.2 | 992 KB (0,57M + 0,52M) | en, ms, zh y rojak | Apache-2.0 | UTMOS 3,20; ASR CER 7,7%; 72x RT (1 hilo) | Hugging Face, abierto |
| kuih-tts-yamini-rojak-1mb-v0.2 | 985 KB | en, ms, zh y rojak | Apache-2.0 | UTMOS 3,19; ASR CER 7,7%; 34x RT (1 hilo) | Hugging Face, abierto |
| kuih-tts-yamini 9 MB v0.1 | 9,3 MB | en, ms, zh y rojak | Apache-2.0 | UTMOS 3,14; ASR CER 7,5%; 23x RT (1 hilo) | Hugging Face, abierto |
| kuih-tts-yamini-rojak-1mb-v0.1 | 986 KB | en, ms, zh y rojak | Apache-2.0 | UTMOS 2,25; ASR CER 13,3%; 32x RT (1 hilo) | Hugging Face, abierto |

## Limitaciones y advertencias

- Las líneas mixtas de mandarín e inglés tienen más errores de reconocimiento que el modelo de 9 MB (12,9% frente a 10,3%).
- Una palabra malaya dentro de una frase en mandarín puede resultar poco clara.
- No soporta tamil.
- Algunas jergas (slang) pueden pronunciarse incorrectamente.
- UTMOS mide calidad de sonido, no acento; la mejora sobre el modelo de 9 MB no implica mejor acento.
- Los resultados de benchmark dependen de las líneas de prueba y solo son comparables dentro de la tabla proporcionada.
- La velocidad en navegador no se ha medido.
- Licencia Apache-2.0 (uso comercial y no comercial permitido), salvo donde una licencia upstream esté declarada en el frontmatter de la model card.
- Sin garantía: el modelo y sus salidas se proporcionan "AS IS", sin garantía de ningún tipo; Suarify no ofrece cobertura de responsabilidad.
- Riesgo de alucinación: no aplica en el sentido de un LLM, pero el modelo puede generar pronunciaciones incorrectas en jerga o mezclas complejas.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-fast-0.2
- Modelo de referencia Yamini 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-fast-0.2/resolve/main/samples/01.wav (y del 01 al 10 en la carpeta `samples/`)
