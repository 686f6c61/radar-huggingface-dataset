# Suarify/kuih-tts-yvonne-singlish-9mb-v0.1

## Resumen

Kuih TTS Yvonne v1 es un modelo de síntesis de voz (text-to-speech) de tipo estudiante, desarrollado por Suarify, que reproduce una voz femenina con acento singapurense (singlish). Su paquete de pesos ocupa 9,3 MB en formato ONNX cuantizado a int8 y genera audio mono a 24 kHz, con inferencia pensada para ejecutarse íntegramente en CPU. Se distribuye bajo licencia Apache-2.0 y está publicado en Hugging Face como `Suarify/kuih-tts-yvonne-singlish-9mb-v0.1`.

El modelo resuelve un problema muy concreto: la mayoría de los motores TTS generalistas no capturan las particularidades fonéticas y léxicas del inglés de Singapur (partículas como "lah", "leh" o "ah", préstamos del malayo y del mandarín). Yvonne v1 se entrenó específicamente sobre 2.000 líneas de singlish y expone controles de velocidad, tono y rango de entonación, lo que permite ajustar la prosodia sin reentrenar.

Su relevancia radica en la combinación de tamaño mínimo (apto para dispositivos sin GPU), licencia permisiva para uso comercial y un nicho lingüístico poco cubierto por los modelos TTS dominantes. La información pública disponible es escasa: el modelo no tiene descargas ni valoraciones registradas en el momento de redactar esta ficha, y la arquitectura interna no se detalla más allá de referencias a un "modelo estudiante" y a una etapa de vocabulario v1.1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de tipo estudiante para TTS; se desconoce si es transformer, VITS u otra) |
| Parámetros totales | No disponible (tamaño de pesos 9,3 MB en int8 ONNX) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantización | int8 (ONNX) |
| Idiomas soportados | Inglés (singlish) y malayo; mandarín no entrenado pero comprensible en pruebas puntuales según el autor |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (runtime `onnxruntime`); código de inferencia en `synth.py` |

## Arquitectura y entrenamiento

El autor describe el proceso en dos fases: primero se clonó una voz de referencia sobre 2.000 líneas de inglés de Singapur, se filtraron las grabaciones mediante comprobaciones automáticas de reconocimiento de voz y, a continuación, se entrenó un modelo estudiante pequeño sobre ese corpus, con una fase de texto seguida de una fase de entrenamiento acústico. No se especifica el conjunto de datos base, el número de tokens de texto ni si se empleó RLHF o DPO; para un TTS esas técnicas no son el estándar habitual, pero la card no lo aclara.

La entrada del modelo tiene una peculiaridad técnica relevante: no consume texto directamente, sino `input_ids` int64 de forma `[1,T]` procedentes de un vocabulario "v1.1" que vive en el directorio `frontend/` del repositorio. Además de los tokens de texto, el modelo acepta tres controles numéricos de tipo float32 con forma `[1]`: `speed` (1 = normal, mayor que 1 = más rápido), `pitch` (semitonos arriba o abajo, por defecto 0) y `range` (movimiento de tono: 1 normal, 0,5 más plano, 1,5 más vivaz). El audio de salida es mono a 24 kHz y el paquete de pesos ocupa 9,3 MB en int8 ONNX.

## Capacidades

- Síntesis de voz femenina en singlish: genera audio a 24 kHz mono a partir de texto, con la voz "Yvonne v1".
- Control prosódico ajustable: velocidad, tono en semitonos y rango de entonación se pasan como parámetros escalares en cada llamada.
- Ejecución en CPU: el formato ONNX int8 y el tamaño de 9,3 MB permiten inferencia sin GPU.
- Vocabulario propio: el modelo espera identificadores del vocabulario v1.1 del directorio `frontend/`, no texto crudo.
- Multilingüe limitado: entrenado solo en singlish; tiene suficiente cobertura para malayo y líneas cortas de mandarín en pruebas puntuales, pero no fue entrenado ni evaluado para esos idiomas.
- Frases de ejemplo incluidas en la card con la terminología local (por ejemplo, "Can or not? Can lah, no problem." o "Alamak, walao eh, why you like that one?").
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento multi-paso; es un modelo exclusivamente de síntesis de voz.

## Casos de uso

- Atención al cliente en Singapur y Malasia: el modelo genera respuestas habladas con la entonación y las partículas locales (por ejemplo, "Can lah, no problem"), lo que hace que la interacción con usuarios locales resulte más natural que con un TTS neutro de inglés estándar.
- Sistemas de anuncios y confirmaciones automáticas: la card incluye ejemplos de confirmación de citas ("your appointment is confirmed for three thirty this afternoon") y de recordatorios de pago, casos típicos de centralitas telefónicas o notificaciones de facturación.
- Integración en aplicaciones web o móviles en el borde: al ocupar 9,3 MB en ONNX int8 y ejecutarse en CPU, puede embeberse en apps sin depender de servicios en la nube, reduciendo costes y latencia de red.
- Prototipado de asistentes de voz: investigadores que necesiten una voz local con acento singapurense pueden generar clips de prueba con los parámetros `speed`, `pitch` y `range` sin infraestructura GPU.
- Generación de audio para contenidos de educación o entretenimiento: locuciones con sabor local para vídeos, podcasts o audiolibros ambientados en Singapur, donde un TTS genérico sonaría fuera de lugar.
- Pruebas de accesibilidad y localización: sustituir voces sintéticas de inglés británico o estadounidense por una voz local en productos destinados al mercado singapurense, con licencia Apache-2.0 para uso comercial.

## Benchmarks y rendimiento

El autor publica una evaluación sobre 120 líneas no utilizadas durante el entrenamiento, con dos métricas: UTMOS22 (naturalidad, escala 1-5) y error de caracteres mediano del reconocimiento automático de voz.

| | UTMOS22 (naturalidad, 1-5) | Error de caracteres mediano del ASR |
|---|---|---|
| Yvonne v1 (este modelo) | 3,27 | 0,09 |
| Audio de entrenamiento clonado (56 de las líneas) | 3,86 | 0,05 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar de LM, al ser un modelo de TTS. Tampoco se reportan mediciones de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB de VRAM en GPU; el modelo está diseñado para ejecutarse en CPU con `onnxruntime` y los pesos ocupan 9,3 MB en int8.
- GPU recomendadas: no se requiere ninguna; el modelo es de CPU por diseño. Cualquier GPU, si se usa, solo aportaría la ejecución de ONNX Runtime sobre ella.
- Cabe en GPU consumer: sí, pero es irrelevante, porque el objetivo es la CPU.
- Opciones de despliegue: Python con `onnxruntime`, `soundfile`, `numpy` y `misaki==0.9.4`, invocando `synth.py`. El modelo no está preparado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a TTS.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

No se han identificado modelos comparables directamente en la información proporcionada. Los TTS multilingües populares (como los de la familia XTTS o Kokoro) no aparecen en la model card ni se han evaluado contra Yvonne v1. Tampoco hay datos de otros modelos de singlish para TTS de código abierto que permitan una comparación rigurosa. Por tanto, la comparativa con alternativas queda: no disponible.

## Limitaciones y advertencias

- Entrenado únicamente en singlish: el malayo y el mandarín solo se comprobaron en unas pocas pruebas puntuales y no fueron un objetivo de entrenamiento ni se midieron con benchmark.
- Sin tamil: la card lo declara explícitamente; si el producto necesita tamil, este modelo no sirve.
- Errores con jerga: el autor advierte de que algunas expresiones pueden producirse mal (cita "wah siao" como ejemplo).
- Riesgo de alucinación en la prosodia o en la pronunciación: al ser un modelo estudiante con UTMOS22 de 3,27 frente a 3,86 del audio de entrenamiento, la naturalidad es notablemente inferior al material de referencia.
- Puede heredar sesgos de la voz clonada y del corpus de 2.000 líneas, aunque el autor no documenta audios de sesgo.
- Dependencia de un vocabulario y un código de inferencia concretos: el `input_ids` debe generarse con el vocabulario v1.1 de `frontend/`, por lo que cambiar de frontend puede romper la compatibilidad.
- Licencia Apache-2.0 con cláusula "AS IS" y sin garantía: legalmente permisiva para uso comercial, pero Suarify no asume responsabilidad por los resultados.
- Ecosistema pequeño y sin adopción aparente: 0 descargas y 0 likes registrados en el momento de la consulta; el modelo es reciente (creado el 27 de diciembre de 2026) y no tiene comunidad que lo respalde.
- No se documenta el tamaño de la arquitectura ni el número de parámetros, lo que dificulta estimar costes de entrenamiento o reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-9mb-v0.1
- Repositorio GitHub de Kuih TTS: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-9mb-v0.1/resolve/main/samples/01.wav (y en adelante hasta `09.wav`, más `10.wav` con la frase en malayo)
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
