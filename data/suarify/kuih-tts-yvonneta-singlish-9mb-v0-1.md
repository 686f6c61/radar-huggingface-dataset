# Suarify/kuih-tts-yvonneta-singlish-9mb-v0.1

## Resumen

kuih-tts-yvonneta-singlish-9mb-v0.1 es un modelo de síntesis de voz (text-to-speech) en inglés singapurense ("Singlish") y malayo ("Manglish") con capacidad de alternancia de idiomas (*code-switching*) hacia malayo, mandarín y tamil. Lo publica Suarify en Hugging Face y se distribuye como un archivo ONNX cuantizado en int8 de 9,3 MB, con salida mono a 24 kHz y ejecución sobre CPU. Su punto fuerte es el tamaño reducido y la ligereza de dependencias (`onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, `jieba`, `pypinyin`).

El modelo resuelve un problema concreto: la locución en contextos donde el discurso real mezcla inglés con malayo, mandarín o tamil en una misma frase (comúnicaciones de atención al cliente, avisos en transporte, mensajería de voz en Singapur y Malasia). A diferencia de los TTS monolingües, está entrenado con frases que alternan idiomas, de modo que mantiene una voz consistente a lo largo de los cambios de lengua sin cortes ni cambios de timbre.

Es relevante ahora por su relación entre tamaño y capacidades: 9,3 MB en int8 permiten desplegarlo en dispositivos de borde, CPUs modestas o entornos sin GPU, un caso de uso que los TTS de varios cientos de MB no cubren. Se trata de la versión v0.1, publicada el 28 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (archivo ONNX; el modelo card no especifica la topología, solo que es un "small student model") |
| Parámetros totales | no disponible (el tamaño del repo es de 9,3 MB en int8; el número de parámetros no se declara) |
| Parámetros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no aplica (modelo TTS; no se especifica longitud máxima de texto de entrada) |
| Tipos de cuantización | int8 |
| Idiomas soportados | en (inglés, variante Singlish), ms (malayo), zh (mandarín), ta (tamil, en forma romanizada) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

El modelo card indica únicamente que se clonó una voz de referencia sobre líneas en inglés de Singapur, malayo, mandarín y tamil romanizado, y que a partir de esos clips se entrenó un "small student model". No se especifica la arquitectura del modelo (transformer, difusión, VITS, flow matching ni otra), ni el número de tokens o de horas de audio de entrenamiento, ni la composición del dataset, ni si se aplicó RLHF, DPO u otra fase de ajuste por preferencias. Tampoco se informa de longitud de contexto, ventana de entrada ni de innovaciones técnicas como decodificación especulativa o atención lineal.

Los únicos datos verificables sobre el proceso son el pipeline de inferencia (ONNX Runtime con `misaki==0.9.4`, `jieba` y `pypinyin`, lo que sugiere un frontend de fonemización con dependencias de la familia Kokoro/Misaki) y la salida a 24 kHz mono. Para el tamil, el texto en escritura tamil se convierte a forma romanizada antes de la síntesis, lo que implica una pérdida de distinciones fonéticas propias de la escritura original.

## Capacidades

- Síntesis de voz en inglés singapurense con marcadores léxicos locales ("can lah", "makan", "machan").
- Alternancia de idiomas (*code-switching*) intraoracional entre inglés, malayo, mandarín y tamil en una misma emisión.
- Voz femenina única ("Yvonneta"); no se documenta capacidad de cambio de hablante ni de control de emociones.
- Salida de audio mono a 24 kHz en formato WAV mediante `soundfile`.
- Ejecución en CPU con ONNX Runtime, sin requisito de GPU.
- Conversión de texto mandarín mediante `jieba` y `pypinyin`; el modelo card no detalla el tratamiento de la segmentación en otros idiomas.
- No se documenta soporte de *tool calling*, agentes, razonamiento multietapa ni control por etiquetas de estilo o de prosodia.

## Casos de uso

- Avisos automáticos de atención al cliente en Singapur y Malasia: el modelo pronuncia frases mixtas como "Kalau sampai sebelum pukul lima petang, telefon saya dulu je" con una voz coherente, adecuado para mensajes de confirmación de citas y recordatorios de pago en entornos de call center de bajo coste.
- Mensajería de voz en aplicaciones de transporte y logística: avisos de retraso que mezclan inglés y malayo ("jam gila kat Federal Highway") para conductores y clientes bilingües, con despliegue en el propio dispositivo o en un servidor sin GPU.
- Anuncios de megafonía en comercio minorista y restauración: locuciones de menú y promociones que pasan del inglés al mandarín o al malayo en una misma frase, con un tiempo de generación bajo porque el modelo de 9,3 MB int8 no requiere acelerador.
- Sistemas embebidos y dispositivos de borde: el archivo ONNX de 9,3 MB cabe en memoria de dispositivos con recursos limitados, por lo que sirve para altavoces inteligentes, terminales de mostrador o equipos industriales que deben locutar mensajes sin conectividad.
- Accesibilidad en interfaces multilingües: lectura en voz alta de formularios y resultados de aplicaciones usadas por comunidades que alternan inglés y mandarín o tamil, con la salvedad de que el tamil tiene menor calidad (UTMOS 2,91 y error de carácter 0,29).
- Generación de audio para contenidos educativos y prototipos de asistentes de voz: permite sintetizar diálogos de ejemplo en variantes locales del sudeste asiático con fines de demostración, pruebas de usabilidad o prototipado rápido sin depender de servicios de TTS en la nube.
- Preproducción de doblaje para publicidad local: borradores de locución en Singlish para validar guiones antes del rodaje o de la locución profesional, con coste marginal nulo por licencia Apache-2.0.

## Benchmarks y rendimiento

El modelo card publica una evaluación objetiva sobre 120 líneas no utilizadas en entrenamiento: la naturalidad es una estimación automática (UTMOS22, escala 1-5) y el error de carácter proviene de ASR automático (mediana).

| Líneas | Naturalidad (UTMOS22) | Error de carácter |
|---|---|---|
| Todas (120) | 3,14 | 0,11 |
| Singlish (60) | 3,24 | 0,09 |
| Mandarín (18) | 3,24 | 0,15 |
| Tamil (23) | 2,91 | 0,29 |

No se publican resultados de MMLU, HumanEval, GSM8K ni de otras pruebas de referencia, ni comparativas con otros modelos TTS en la información disponible.

## Requisitos de hardware

- Inferencia sobre CPU: el modelo card afirma explícitamente que el modelo ONNX int8 de 9,3 MB "runs on CPU", sin requisito de GPU.
- VRAM estimada: no disponible; el cálculo aplicable es el tamaño de la memoria del proceso, que ronda los 9,3 MB de pesos más el coste de `onnxruntime`, sin cifras declaradas por el autor.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de ONNX Runtime Accelerator sería compatible, pero el modelo está optimizado para CPU.
- Cabe en cualquier GPU de consumo y en dispositivos sin GPU. No se documenta el comportamiento en Apple Silicon ni en aceleradores de borde específicos.
- Opciones de despliegue: ONNX Runtime en Python (es el único runtime documentado, con `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un TTS.
- Latencia y throughput estimados: no disponibles. El autor no publica tiempos de generación ni factores de tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kuih-tts-yvonneta-singlish-9mb-v0.1 | 9,3 MB (int8, ONNX); parámetros no disponibles | No aplica | UTMOS22 3,14; CER 0,11 | Apache-2.0 | Hugging Face (ONNX) |
| Alternativas TTS multilingües del sudeste asiático | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativas TTS multilingües de código abierto (por ejemplo, Kokoro, Piper, XTTS) | No disponible en la información proporcionada | No aplica | No disponible | No disponible | No disponible |

El autor no publica comparativas con otros sistemas TTS. En la información obtenida en la búsqueda web no se ha identificado un modelo directamente comparable de voz Singlish con *code-switching* y menos de 10 MB.

## Limitaciones y advertencias

- El tamil es el idioma más débil y, según el propio autor, no ha sido revisado por un hablante nativo. Se aprendió a partir de texto romanizado y la escritura tamil se convierte a forma romanizada antes de la síntesis, por lo que se pierden diferencias fonéticas propias del tamil.
- Algunas jergas y nombres propios pueden pronunciarse incorrectamente.
- Es un modelo v0.1 con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de mantenimiento continuo.
- Solo hay una voz documentada (femenina, Yvonneta); no se informa de capacidad de cambiar de hablante, de idioma de acento ni de control de prosodia.
- No se detalla la composición del dataset de entrenamiento ni el origen de la voz de referencia, por lo que la evaluación de sesgos y de identidad de la voz no es verificable con la información disponible.
- Riesgo de mala prosodia y de errores de pronunciación en nombres propios y en tramos largos; no se publican métricas de estabilidad ni de longitud máxima de texto.
- La licencia Apache-2.0 permite uso comercial, pero el autor excluye cualquier garantía ("AS IS") y no asume responsabilidad por el uso del modelo ni de sus salidas; conviene revisar `LICENSE` y `NOTICE` en el repositorio de GitHub para términos completos y créditos.
- El modelo no es apto para generación de texto, razonamiento ni tareas de lenguaje natural: es exclusivamente un TTS.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonneta-singlish-9mb-v0.1
- Repositorio GitHub (código, licencia y créditos): https://github.com/suarify/kuih-tts
