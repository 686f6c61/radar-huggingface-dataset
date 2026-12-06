# Phoonnx/coqui-vits-nl-css10-vits

## Resumen

Coqui VITS NL CSS10 es un modelo de síntesis de voz (text-to-speech) en neerlandés, desarrollado originalmente por Coqui a partir de su toolkit TTS y empaquetado por Phoonnx en formato ONNX para su librería de inferencia ligera. El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un sistema neuronal end-to-end que convierte texto directamente en forma de onda sin necesidad de un vocoder separado, combinando un encoder de texto, un prior variacional, un decoder generativo y un discriminador adversarial entrenado conjuntamente. El checkpoint se entrenó sobre el corpus CSS10, un conjunto de audiolibros en dominio público con alineaciones a nivel de carácter.

La relevancia de este empaquetado reside en su formato: los pesos originales de Coqui se han convertido a ONNX, lo que permite ejecutar la inferencia sin depender del stack completo de PyTorch ni del repositorio original de Coqui TTS, facilitando el despliegue en entornos ligeros, integraciones embebidas y asistentes de voz como OVOS. El repositorio ocupa aproximadamente 0,1 GB, lo que lo hace adecuado para dispositivos con recursos limitados.

Se trata de un modelo especializado y de alcance acotado: un único idioma (neerlandés), una única voz y una entrada basada en grafemas (caracteres), sin capacidades multilingües ni control prosódico avanzado. Su interés es fundamentalmente práctico para pipelines de TTS en neerlandés dentro del ecosistema Phoonnx/OVOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end, variacional con aprendizaje adversarial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por caracteres) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | neerlandés (`nl`) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |
| Entrada de texto | grafemas (caracteres del texto) |
| Front-end de texto | `GraphemePhonemizer` de scriptconv |
| Tamano del repositorio | ~0,1 GB |
| Libreria de inferencia | phoonnx (Python) / ovos-tts-plugin-phoonnx (OVOS) |

## Arquitectura y entrenamiento

VITS es una arquitectura generativa end-to-end que combina un encoder de texto basado en transformer, un prior variacional condicionado por alineaciones monotónicas (MAS, Monotonic Alignment Search), un decoder de flujo normalizador y un decoder de forma de onda basado en HiFi-GAN, todo entrenado de forma conjunta con un discriminador multiperiodo. Este diseño elimina la necesidad de un vocoder externo y produce audio de forma directa a partir del texto, con una calidad que en su momento superó a los sistemas de dos etapas en métricas de naturalidad.

El entrenamiento se realizó sobre el corpus CSS10 (Common Voice Single Speaker 10), una colección de audiolibros en dominio público con segmentos alineados a nivel de carácter, lo que condiciona el front-end a trabajar con grafemas en lugar de fonemas. No se dispone de información sobre el número exacto de tokens, horas de audio, composición detallada del dataset ni sobre si se aplicaron etapas de RLHF o ajuste fino adicional. El empaquetado de Phoonnx no modifica los pesos del modelo original de Coqui (v0.8.0), sino que los exporta a ONNX y los integra con la librería scriptconv para la normalización de texto.

## Capacidades

- Síntesis de voz en neerlandés a partir de texto plano, generando forma de onda directamente (end-to-end).
- Entrada basada en grafemas: procesa caracteres del texto neerlandés mediante `GraphemePhonemizer`, sin requerir transcripción fonética manual.
- Salida de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integración con asistentes de voz OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en ONNX Runtime, sin dependencia de PyTorch en tiempo de inferencia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni visión: es exclusivamente un modelo TTS.
- No dispone de modo de razonamiento (thinking mode), audio de entrada ni control de emociones o estilos.
- No es multilingüe: únicamente neerlandés.

## Casos de uso

- Asistentes de voz domésticos con OVOS: el modelo se integra como plugin TTS declarándolo en `mycroft.conf`, permitiendo respuestas habladas en neerlandés en un asistente local sin depender de servicios en la nube.
- Lectura de textos y artículos en neerlandés: dado que el front-end trabaja con grafemas, puede sintetizar texto genérico sin preparación fonética previa, útil para aplicaciones de accesibilidad o lectura por voz.
- Sistemas de anuncios automatizados: integración en pipelines que generan avisos hablados (transporte, comercio, domótica) donde el tamaño reducido del modelo (~0,1 GB) permite desplegarlo en dispositivos de borde.
- Prototipado rápido de interfaces de voz: al ejecutarse sobre ONNX Runtime y con instalación vía `pip install --pre phoonnx`, sirve para validar flujos TTS en neerlandés antes de invertir en modelos comerciales.
- Aplicaciones educativas de aprendizaje de neerlandés: generación de audio de pronunciación para vocabulario y frases, aprovechando la síntesis end-to-end.
- Investigación en TTS de bajo recurso: como referencia reproducible de VITS entrenado sobre CSS10, útil para comparar arquitecturas o estudiar el efecto del front-end basado en grafemas frente a fonemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (~0,1 GB), el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 3060 o superior) es más que suficiente. También puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU moderna e incluso en hardware integrado, dado el reducido tamaño de los pesos.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto/Entrada | Licencia | Formato |
|---|---|---|---|---|---|
| Coqui VITS NL CSS10 (este) | VITS | neerlandés | grafemas | BSD-3-Clause | ONNX |
| Coqui VITS (otros idiomas, colección Phoonnx) | VITS | varios | grafemas | según checkpoint | ONNX |
| Piper TTS | VITS (variante) | múltiples | fonemas | MIT (mayoría) | ONNX |
| Modelos TTS comerciales (p. ej. ElevenLabs) | no disponible | múltiples | texto | propietaria | API |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo mono-idioma (neerlandés) y de una sola voz: no permite selección de hablante ni cambio de idioma.
- Entrada basada en grafemas: la calidad de pronunciación puede degradarse con palabras extranjeras, siglas o números que scriptconv no normalice correctamente.
- Riesgo de alucinación acústica: como todo modelo generativo TTS, puede producir artefactos, ruidos o pronunciaciones incorrectas en entradas fuera de distribución.
- Entrenado sobre CSS10 (audiolibros en dominio público): el dominio acústico es limitado y puede no generalizar bien a estilos conversacionales o ruidosos.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; conviene revisar los términos del corpus CSS10 subyacente.
- No apto para clonación de voz, control de emociones ni prosodia fina.
- El paquete requiere `pip install --pre phoonnx`, es decir, una versión preliminar de la librería, lo que implica posible inestabilidad de API.
- No se documentan sesgos específicos del modelo; al ser un TTS, los riesgos de sesgo se manifiestan en la representación de la voz y la pronunciación, no disponibles en la información.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-nl-css10-vits
- Checkpoint original de Coqui: https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--nl--css10--vits.zip
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
