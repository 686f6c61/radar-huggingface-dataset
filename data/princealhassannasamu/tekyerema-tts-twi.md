# PrinceAlhassanNasamu/tekyerema-tts-twi

## Resumen

Tɛkyerɛma TTS Twi (v3) es un modelo de síntesis de voz (text-to-speech) especializado en twi ashanti, desarrollado por Prince Nasamu Alhassan en el contexto del proyecto Tɛkyerɛma, una aplicación y servicio lingüístico para lenguas ghanesas. Se trata de un ajuste fino (fine-tuning) del modelo `facebook/mms-tts-aka` de Meta, que a su vez emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo generativo condicional que produce formas de onda directamente a partir de texto sin necesidad de un vocoder separado.

El modelo resuelve un problema concreto: la práctica ausencia de voces sintéticas de calidad para el twi, una lengua hablada por millones de personas en Ghana y con escasos recursos digitales. Con 83 millones de parámetros, es lo suficientemente pequeño como para ejecutarse en hardware modesto, lo que facilita su integración en aplicaciones móviles y servicios de agentes conversacionales. La versión 3, publicada en octubre de 2026, mejora la inteligibilidad y la naturalidad respecto a la revisión anterior, con una tasa de error de caracteres (CER) de 0,265 medida mediante un reconocedor de twi sobre 40 frases FLORES no vistas durante el entrenamiento.

La relevancia actual del modelo radica en su carácter práctico y en la documentación inusualmente honesta de sus limitaciones: el autor detalla los problemas de cobertura del vocabulario, la necesidad de convertir el texto a minúsculas y verbalizar los números antes de la síntesis, y las restricciones de licencia derivadas tanto de los datos de entrenamiento como de las condiciones de acceso al cómputo. Es, por tanto, una pieza de infraestructura lingüística de código abierto (aunque no comercial) para una lengua de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | 83.014.134 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; la entrada es texto de longitud variable, sin contexto de atención declarado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF u otras) |
| Idiomas soportados | twi (tw), variante ashanti |
| Licencia | CC BY-NC 4.0 (solo uso no comercial) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,5 GB |
| Frecuencia de muestreo | no disponible (accesible vía `model.config.sampling_rate`) |
| Modelo base | facebook/mms-tts-aka |
| Libreria | transformers |
| Descargas | 32 |
| Fecha de creacion | 2026-08-29 |
| Ultima actualizacion | 2026-10-18 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional condicionado por alineamiento monotónico y un decodificador generativo que produce la forma de onda directamente. Esta arquitectura elimina la necesidad de un vocoder externo y permite entrenar el sistema completo con una combinación de pérdidas adversarias y de verosimilitud, lo que se traduce en una síntesis rápida y de calidad razonable con un número de parámetros reducido.

El ajuste fino se realizó sobre `facebook/mms-tts-aka`, el modelo multilingüe de Meta para lenguas africanas, utilizando narración de la Biblia abierta en twi ashanti procedente de un único narrador masculino, seleccionado por etiqueta y por embedding de hablante. El texto de entrenamiento se normalizó con la ortografía correcta del twi (incluyendo los caracteres ɛ y ɔ y manteniendo la puntuación), y los extremos de cada clip se rellenaron para que las frases comenzaran y terminaran de forma limpia. Los datos provienen del conjunto Ghana Speech y corpus ghaneses relacionados, con licencia CC BY-NC 4.0. No se documenta el número exacto de horas de audio ni de tokens de texto empleados, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en TTS).

La innovación técnica destacable no está en la arquitectura, sino en la evaluación: el autor realizó una validación de ida y vuelta sobre 40 frases FLORES no vistas, sintetizando el audio y transcribiéndolo con un reconocedor de twi para medir la tasa de error de caracteres (CER). La versión 3 obtuvo un CER de 0,265 frente a 0,342 de la versión anterior (20.000 pasos), una puntuación de última palabra escuchada de 0,60 frente a 0,48, y una claridad SI-SDR de 23,7 dB frente a 22,0 dB, a costa de una velocidad ligeramente menor (10,9 caracteres por segundo frente a 12,1).

## Capacidades

- Síntesis de voz a partir de texto en twi ashanti, con salida de forma de onda a la frecuencia de muestreo configurada en el modelo.
- Manejo de la ortografía twi con caracteres especiales ɛ y ɔ, siempre que el texto se proporcione en minúsculas.
- Síntesis de frases completas con puntuación, gracias al rellenado de los extremos de los clips durante el entrenamiento.
- Voz única de narrador masculino, adecuada para lectura de textos, narración y respuestas de agentes conversacionales.
- Integración con la librería `transformers` mediante `AutoTokenizer` y `VitsModel`, con una API de inferencia sencilla.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de texto a voz.
- No dispone de modo de pensamiento (thinking mode), visión ni audio de entrada.
- Capacidad multilingüe limitada al twi; no se documentan otras lenguas.
- El tokenizador es a nivel de carácter y descarta silenciosamente los caracteres fuera del vocabulario, lo que exige normalización previa del texto (minúsculas y verbalización de números).

## Casos de uso

- **Aplicaciones de accesibilidad para hablantes de twi**: lectura en voz alta de textos, noticias o documentos para personas con discapacidad visual, aprovechando que el modelo funciona con 83 millones de parámetros y puede ejecutarse en dispositivos de gama media sin conexión.
- **Agentes conversacionales de atención al cliente**: integración en un pipeline de agente que recibe comandos o consultas en twi y responde con voz sintetizada; el modelo está diseñado para este escenario, como demuestra la evaluación sobre 6.945 comandos reales del agente Tɛkyerɛma.
- **Sistemas de pago y confirmación por voz**: verbalización de confirmaciones de transacciones (por ejemplo, "send Kwame 50 cedis") siempre que se aplique la normalización de números y minúsculas documentada; el autor advierte que sin ella se pierden caracteres de forma invisible.
- **Educación y aprendizaje de la lengua**: generación de material audio para la enseñanza del twi, con pronunciación consistente gracias al único narrador y a la ortografía normalizada.
- **Locución automatizada de contenido digital**: narración de artículos, blogs o publicaciones en twi para medios locales, con la salvedad de que la licencia CC BY-NC 4.0 impide el uso comercial directo.
- **Investigación en lenguas de bajos recursos**: punto de partida para experimentos de TTS en otras lenguas ghanesas, dado que el modelo base `mms-tts-aka` y la metodología de ajuste fino son reutilizables; el propio autor documenta la familia de modelos derivados (ASR y TTS para ewe, hausa, kusaal, etc.).
- **Prototipado de interfaces de voz para servicios públicos**: dado su reducido tamaño y su integración con `transformers`, permite desplegar rápidamente un servicio de lectura de información administrativa en twi en entornos con recursos limitados.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card corresponden a una evaluación de ida y vuelta sobre 40 frases FLORES no vistas, comparando la versión 3 con la versión anterior (20.000 pasos, revisión `8d30caf`):

| Metrica | Version anterior (20.000 pasos) | Version 3 |
|---|---|---|
| CER (menor es mejor) | 0,342 | 0,265 |
| Ultima palabra escuchada | 0,48 | 0,60 |
| Claridad (SI-SDR) | 22,0 dB | 23,7 dB |
| Velocidad | 12,1 caracteres/s | 10,9 caracteres/s |

Además, se midió la cobertura del vocabulario sobre 6.945 comandos reales del agente (`tekyerema-distill-agent-v2`), con los siguientes resultados para el modelo twi:

| Tratamiento del texto | Porcentaje de caracteres descartados |
|---|---|
| Texto en bruto | 10,4 % |
| Tras `.lower()` | 5,5 % |
| Tras `.lower()` + verbalización de números | 0,01 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no son aplicables a un modelo de síntesis de voz.

## Requisitos de hardware

- **VRAM estimada para inferencia**: al tratarse de un modelo de 83 millones de parámetros en precisión FP32, los pesos ocupan aproximadamente 332 MB; en FP16, unos 166 MB. La inferencia completa, incluyendo activaciones y buffers de audio, requiere menos de 1 GB de VRAM en la mayoría de configuraciones.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM es suficiente. Funciona en tarjetas de gama baja como GTX 1050 Ti, GTX 1650 o RTX 3050, así como en A100, H100 o RTX 4090 sin aprovechar su capacidad.
- **Cabe en GPU de consumo**: sí, en prácticamente cualquier GPU de consumo moderna e incluso en CPU, dado el reducido tamaño del modelo.
- **Opciones de despliegue**: `transformers` con PyTorch (la vía documentada por el autor), exportación a ONNX para inferencia en CPU o dispositivos edge, y potencialmente `vLLM` o `TGI` no están orientados a TTS y no se documentan para este modelo; `llama.cpp` y `Ollama` no soportan la arquitectura VITS.
- **Latencia y throughput estimados**: no se publican cifras de latencia ni de throughput en la información disponible; la velocidad de síntesis medida (10,9 caracteres por segundo) es una métrica de producción de audio, no de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tɛkyerɛma TTS Twi (v3) | 83 M | no aplica (TTS) | twi | CC BY-NC 4.0 | Hugging Face |
| facebook/mms-tts-aka | no disponible | no aplica (TTS) | akan (aka) | CC BY-NC 4.0 | Hugging Face |
| Tɛkyerɛma TTS Ewe | no disponible | no aplica (TTS) | ewe | no disponible | Hugging Face (misma familia) |
| Tɛkyerɛma TTS Hausa | no disponible | no aplica (TTS) | hausa | no disponible | Hugging Face (misma familia) |

La comparación con modelos de la misma categoría se limita a la familia Tɛkyerɛma y al modelo base de Meta, ya que no se dispone de datos de otros sistemas TTS para twi en la información proporcionada. El modelo base `facebook/mms-tts-aka` está entrenado para akan, una lengua emparentada con el twi, y sirve como punto de partida; el ajuste fino mejora la adecuación al twi ashanti y la calidad de pronunciación. Las variantes de ewe y hausa de la misma familia comparten arquitectura y metodología, pero no se dispone de sus especificaciones completas.

## Limitaciones y advertencias

- **Licencia no comercial**: CC BY-NC 4.0, heredada de los datos de entrenamiento y exigida por las condiciones de acceso al cómputo; queda prohibido el uso comercial del modelo o de sus derivados.
- **Tokenizador a nivel de carácter con descarte silencioso**: los caracteres fuera del vocabulario se eliminan sin error ni aviso, lo que puede producir audio incorrecto de forma invisible. Es obligatorio aplicar `.lower()` y verbalizar los números antes de la síntesis.
- **Cobertura de vocabulario limitada**: el vocabulario no contiene letras mayúsculas A-Z; los dígitos son escasos (solo `2` y `3` en twi), lo que provoca pérdidas de hasta el 10,4 % de caracteres en texto en bruto y del 5,5 % tras aplicar minúsculas.
- **Sesgos de hablante**: el modelo se entrenó con un único narrador masculino, por lo que la voz sintetizada presenta las características de ese hablante y no representa la diversidad de acentos y géneros del twi.
- **Riesgo de alucinación acústica**: como todo modelo generativo, puede producir pronunciaciones incorrectas o artefactos en palabras poco frecuentes o fuera de dominio, especialmente en textos con code-switching o préstamos lingüísticos.
- **Evaluación limitada**: las métricas se obtuvieron sobre texto leído y traducido automáticamente, no sobre grabaciones reales de hablantes; los resultados son optimistas en cuanto a fraseo y pesimistas en cuanto a cambio de código, y no deben interpretarse como rendimiento de campo.
- **Limitaciones de contexto e idioma**: el modelo solo soporta twi; no se documentan otras lenguas ni variantes dialectales distintas del ashanti.
- **Proyecto de investigación**: se trata de un trabajo surgido de un hackathon, no de un producto con soporte; el autor lo califica explícitamente como investigación y no como producto mantenido.
- **Advertencia sobre datos de la model card**: la propia card contiene correcciones y rectificaciones de afirmaciones anteriores (por ejemplo, sobre el reconocedor de dagbani), lo que indica que algunas cifras históricas del proyecto deben tomarse con cautela.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/PrinceAlhassanNasamu/tekyerema-tts-twi)
- [Modelo base facebook/mms-tts-aka](https://huggingface.co/facebook/mms-tts-aka)
- [Dataset Ghana Speech](https://huggingface.co/datasets/ghananlpcommunity/ghana-speech)
- [Tɛkyerɛma TTS English](https://huggingface.co/PrinceAlhassanNasamu/tekyerema-tts-eng)
- [Tɛkyerɛma TTS Hausa](https://huggingface.co/PrinceAlhassanNasamu/tekyerema-tts-hau)
- [Tɛkyerɛma TTS Kusaal](https://huggingface.co/PrinceAlhassanNasamu/tekyerema-tts-kus)
- [Tɛkyerɛma TTS Ewe](https://huggingface.co/PrinceAlhassanNasamu/tekyerema-tts-ewe)
- [Reconocedor Twi tekyerema-asr-ctc](https://huggingface.co/PrinceAlhassanNasamu/tekyerema-asr-ctc)
- [Reconocedor Ewe tekyerema-asr-mms-ewe](https://huggingface.co/PrinceAlhassanNasamu/tekyerema-asr-mms-ewe)
- [Whisper Large v3 Turbo Ghanaian English](https://huggingface.co/PrinceAlhassanNasamu/whisper-large-v3-turbo-tekyerema-eng-foundation)
- [Kusaal Whisper Small LoRA](https://huggingface.co/PrinceAlhassanNasamu/kusaal-whisper-small-lora)
- [KASA-42 ASR](https://huggingface.co/PrinceAlhassanNasamu/kasa42-asr)
