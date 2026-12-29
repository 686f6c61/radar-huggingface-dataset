# Suarify/kuih-tts-yvonne-singlish-1mb-fast-0.2

## Resumen

Kuih TTS Yvonne Singlish 1 MB Fast 0.2 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify, empaquetado en un único fichero ONNX de 992 KB. Ofrece una voz femenina en Singlish (inglés de Singapur) a 24 kHz mono, con la misma voz y pesos que la variante Yvonne 1 MB v0.2 pero aproximadamente el doble de rápida en un solo hilo de CPU.

El modelo resuelve el problema de generar voz con acento singapurense en entornos con recursos muy limitados: al ocupar menos de 1 MB y ejecutarse a 77x tiempo real en un hilo de CPU (Ryzen 7 7730U), es adecuado para dispositivos embebidos, navegadores o servicios de bajo coste donde no hay GPU disponible.

Se distribuye bajo licencia Apache-2.0, con soporte declarado para inglés y malayo, y una calidad medida con UTMOS22 de 3,20 sobre 5 y un error de caracteres medio del 10,2% en reconocimiento automático sobre 100 frases no vistas en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal TTS en ONNX con componente de sonido (0,57M pesos) y componente de texto (0,52M pesos) |
| Parametros totales | Aproximadamente 1,09M (0,57M + 0,52M); empaquetados a 8 bits (sonido) y mayoritariamente 4 bits (texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | Empaquetado a 8 bits para el componente de sonido y mayoritariamente 4 bits para el de texto, desempaquetado al cargar |
| Idiomas soportados | Inglés (Singlish), malayo; comprobaciones parciales en mandarín y mezclas |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fichero único de 992 KB) |

## Arquitectura y entrenamiento

El modelo se construye en dos etapas. Primero, el modelo de 9 MB Yvonne se usó para leer unas 11.000 líneas, generando 23 horas de audio con tiempos y tono conocidos con precisión. Sobre ese audio se entrenó un componente de sonido pequeño (0,57M pesos) con pérdidas espectrales y después con una etapa adversarial. Posteriormente se entrenó un componente de texto (0,52M pesos) para reproducir el mismo timing, tono y características del modelo de 9 MB.

La variante "Fast 0.2" no requiere reentrenamiento: emplea los mismos pesos y realiza los mismos cálculos de sonido con menos aritmética, sustituyendo 64 ondas senoidales por una fórmula cerrada y usando una transformada de Fourier en dos pasos. El modelo consume `input_ids` (ids del vocabulario Kokoro v1.1 generados por el frontend incluido) y parámetros flotantes `speed`, `pitch` (semitonos) y `range` (movimiento de tono).

## Capacidades

- Síntesis de voz femenina en Singlish a 24 kHz mono.
- Control de velocidad mediante el parámetro `speed` (1 normal, mayor que 1 más rápido).
- Control de tono mediante `pitch` en semitonos y `range` para la variación melódica.
- Generación de audio desde texto mediante un frontend propio que produce ids del vocabulario Kokoro v1.1.
- Procesamiento en CPU pura con ONNX Runtime, sin necesidad de GPU.
- Soporte declarado para inglés y malayo, con pruebas limitadas en mandarín y frases mixtas.
- No incluye tool calling, capacidades de agente ni visión; es exclusivamente un modelo TTS.

## Casos de uso

- Atención al cliente en Singapur: respuestas de voz con acento local para IVR, confirmaciones de citas o recordatorios de pago, aprovechando la naturalidad del Singlish en frases como "Good morning, your appointment is confirmed".
- Avisos y recordatorios en transporte público: anuncios de parada o retrasos en inglés de Singapur y malayo, con generación a 95x tiempo real en 4 hilos de CPU que permite sintetizar en tiempo real en hardware barato.
- Automatización de voz en dispositivos embebidos: integración en altavoces o terminales con menos de 1 MB de almacenamiento para mensajes hablados en comercios o oficinas.
- Generación de audiolibros o contenido breve con voz local: locución de textos cortos en Singlish para vídeos, podcasts o tutoriales sin coste de nube.
- Pruebas y prototipado de aplicaciones de voz: evaluación rápida de pipelines TTS con control de velocidad y tono para ajustar la prosodia antes de pasar a modelos mayores.
- Síntesis para malayo en servicios bilingües: mensajes de bienvenida o avisos básicos en malayo ("Selamat pagi, apa khabar hari ini?") en aplicaciones que atienden a comunidades de Singapur y Malasia.
- Generación de datos de audio para entrenamiento de ASR: creación masiva de muestras en Singlish e inglés de Singapur a velocidad muy superior a tiempo real para aumentar corpus de reconocimiento de voz.

## Benchmarks y rendimiento

Evaluación sobre 100 líneas no vistas en entrenamiento (60 en Singlish y 40 en malayo, mandarín y mezclas):

| Metrica | 1 MB Fast 0.2 (este modelo) | 1 MB v0.2 | 9 MB v0.2 |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3,20 | 3,20 | 3,20 |
| Error de caracteres ASR, media | 10,2% | 10,4% | 10,4% |
| Error de caracteres ASR, mediana | 8,3% | 8,0% | 6,9% |
| Tamano de fichero | 992 KB | 985 KB | 9,3 MB |
| Velocidad, 1 hilo CPU (Ryzen 7 7730U) | 77x tiempo real | 37x | 27x |
| Velocidad, 4 hilos CPU | 95x tiempo real | 56x | 42x |

En las 60 líneas de Singlish, el error medio de caracteres es del 11,6% frente al 9,8% del modelo de 9 MB. El autor advierte de que UTMOS mide calidad de sonido, no acento, y que las puntuaciones solo son comparables dentro de esta tabla. La velocidad en navegador no ha sido medida.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo es de 992 KB en disco y se ejecuta en CPU con ONNX Runtime.
- GPU recomendadas: no requiere GPU; el autor lo optimiza específicamente para CPU.
- Cabe en cualquier CPU consumer, incluidos portátiles integrados: 77x tiempo real en un hilo (Ryzen 7 7730U) y 95x en cuatro hilos.
- Despliegue: ONNX Runtime con `pip install onnxruntime soundfile numpy misaki==0.9.4 jieba pypinyin`; script `synth.py` incluido. No se mencionan integraciones con vLLM, Ollama o TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: 77x tiempo real con 1 hilo de CPU, 95x con 4 hilos; velocidad en navegador no medida.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yvonne Singlish 1 MB Fast 0.2 | 992 KB | No aplica (TTS) | UTMOS 3,20; CER medio 10,2% | Apache-2.0 | ONNX, Hugging Face |
| Kuih TTS Yvonne Singlish 1 MB v0.2 | 985 KB | No aplica (TTS) | UTMOS 3,20; CER medio 10,4%; 37x/56x | Apache-2.0 | ONNX, Hugging Face |
| Kuih TTS Yvonne Singlish 9 MB v0.2 | 9,3 MB | No aplica (TTS) | UTMOS 3,20; CER medio 10,4%; mediana 6,9% | Apache-2.0 | ONNX, Hugging Face |

No se han identificado otros modelos TTS en Singlish comparables en la información proporcionada.

## Limitaciones y advertencias

- Diseñado específicamente para Singlish; malayo, mandarín y frases mixtas solo se comprobaron con 10 líneas cada uno.
- No soporta tamil.
- Algunas expresiones de jerga pueden pronunciarse de forma incorrecta.
- El error de caracteres medio en Singlish (11,6%) es peor que en el modelo de 9 MB (9,8%), relevante si se necesita máxima inteligibilidad.
- El tamaño de 1 MB implica pérdida de fidelidad acústica respecto a un modelo de 9 MB; no usar para locuciones de alta fidelidad sin evaluar primero.
- La medición UTMOS de 3,20 no refleja acento ni adecuación cultural, solo calidad del sonido.
- La velocidad en navegador no está medida; no asumir el mismo rendimiento que en CPU nativa.
- Depende de `misaki==0.9.4`, `jieba` y `pypinyin` para el frontend, lo que añade dependencias externas.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse los términos y créditos del repositorio `suarify/kuih-tts` (LICENSE y NOTICE).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-1mb-fast-0.2
- Modelo base de voz (1 MB v0.2): https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-1mb-v0.2
- Repositorio GitHub del proyecto: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-1mb-fast-0.2/resolve/main/samples/01.wav
