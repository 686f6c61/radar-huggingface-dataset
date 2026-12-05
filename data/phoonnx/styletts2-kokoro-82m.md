# Phoonnx/styletts2-kokoro-82m

## Resumen

styletts2-kokoro-82m es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura StyleTTS2, derivado del modelo Kokoro-82M desarrollado originalmente por hexgrad. El repositorio lo publica Phoonnx, que lo empaqueta en formato ONNX para su uso con su propia librería de inferencia TTS, también llamada phoonnx. El modelo original cuenta con 82 millones de parámetros, lo que lo sitúa en la gama ligera y lo hace apto para despliegue en CPU y en hardware modesto.

El modelo resuelve el problema de la síntesis de voz multilingüe de calidad con un coste computacional bajo. Soporta ocho idiomas (inglés en variantes británica y estadounidense, español, francés, hindi, italiano, japonés, portugués brasileño y chino) mediante fonemización con espeak-ng y phonemizers específicos (misaki) para inglés, japonés y chino. La entrada no es texto crudo, sino fonemas en alfabeto IPA que la librería phoonnx genera a partir del texto.

Es relevante ahora porque ofrece una alternativa ligera y de licencia Apache 2.0 para integrar TTS en asistentes de voz, sistemas de accesibilidad y aplicaciones de lectura en tiempo real, con un catálogo amplio de voces predefinidas (más de 50 identificadores de voz). Su empaquetado ONNX facilita el despliegue multiplataforma sin depender de frameworks de deep learning pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 |
| Parametros totales | 82 millones (82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en-GB, en-US, es, fr, hi, it, ja-JP, pt-BR, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura StyleTTS2, un sistema de síntesis de voz neuronal que combina un modelo acústico basado en difusión con un decodificador de estilo y un vocoder integrado. StyleTTS2 se caracteriza por su capacidad de generar habla natural con control de estilo y prosodia, y por su eficiencia en comparación con modelos de mayor tamaño. El modelo subyacente, Kokoro-82M de hexgrad, es una variante compacta de esta familia.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a ONNX la realiza onnx-community (Kokoro-82M-v1.0-ONNX), y Phoonnx la reempaqueta para su librería. La entrada del modelo son fonemas en alfabeto IPA generados por espeak-ng o por los phonemizers misaki (inglés, japonés y chino), lo que implica que la calidad de la síntesis depende en gran medida del front-end de fonemización.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de fonemas IPA en ocho idiomas: inglés (GB y US), español, francés, hindi, italiano, japonés, portugués brasileño y chino.
- Catálogo amplio de voces predefinidas: más de 50 identificadores (por ejemplo, kokoro/af, kokoro/am_adam, kokoro/ef_dora, kokoro/jf_alpha, kokoro/zf_xiaobei), con voces masculinas y femeninas en varios idiomas.
- Generación de audio en formato WAV mediante la API de phoonnx (método synthesize_wav).
- Integración con OVOS mediante el plugin ovos-tts-plugin-phoonnx, configurable en mycroft.conf.
- Front-end de texto con normalización y conversión de script mediante la librería scriptconv.
- Soporte de fonemización con espeak-ng y con phonemizers misaki para inglés, japonés y chino.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo exclusivamente de síntesis de voz.
- No dispone de modo thinking ni capacidades de visión o audio de entrada.

## Casos de uso

- Asistentes de voz para OVOS: el modelo se integra mediante el plugin ovos-tts-plugin-phoonnx y se selecciona la voz en mycroft.conf, lo que permite dotar de voz a un asistente doméstico sin infraestructura GPU dedicada gracias a sus 82M de parámetros.
- Lectura de textos largos y accesibilidad: conversión de artículos, documentos o notificaciones a audio en tiempo real en aplicaciones de lectura para personas con discapacidad visual, usando las voces en español (ef_dora, em_alex) o inglés.
- Sistemas de anuncios y megafonía: generación de mensajes pregrabados o dinámicos en múltiples idiomas para aeropuertos, estaciones o comercios, aprovechando el soporte de ocho idiomas con un único modelo.
- Audiolibros y contenido bajo demanda: síntesis de narraciones con voces consistentes (por ejemplo, kokoro/af_heart o kokoro/bf_emma) y control de estilo propio de StyleTTS2 para mantener una prosodia natural en pasajes largos.
- Localización de vídeos y podcasts: doblaje automático a español, francés, italiano, portugués o hindi generando pistas de voz a partir de guiones de texto, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Prototipado e investigación en TTS: al estar empaquetado en ONNX y ser ejecutable en Python, sirve como base para experimentar con fonemización (espeak-ng frente a misaki) y evaluar el impacto en la calidad de la voz.
- Aplicaciones de aprendizaje de idiomas: pronunciación de frases en inglés, japonés o chino con voces nativas (kokoro/jf_alpha, kokoro/zf_xiaobei) para ejercicios de escucha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 82M de parámetros en formato ONNX, el peso de los pesos ronda los 0,3-0,5 GB (el repositorio completo ocupa 0,5 GB), por lo que la inferencia puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican en la documentación; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es sobradamente suficiente, y también es viable en CPU.
- Cabe en GPU consumer: sí, con margen amplio; incluso en GPUs de gama baja o en CPU.
- Opciones de despliegue: librería phoonnx (Python) y plugin ovos-tts-plugin-phoonnx para OVOS; el modelo se distribuye en ONNX, por lo que puede ejecutarse con ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| styletts2-kokoro-82m (este) | 82M | 8 (en-GB, en-US, es, fr, hi, it, ja-JP, pt-BR, zh) | Apache 2.0 | ONNX | Empaquetado para phoonnx; más de 50 voces |
| hexgrad/Kokoro-82M (upstream) | 82M | mismos idiomas | Apache 2.0 | safetensors/PyTorch | Modelo original de hexgrad; este repositorio es un derivado ONNX |
| onnx-community/Kokoro-82M-v1.0-ONNX | 82M | mismos idiomas | Apache 2.0 | ONNX | Conversión ONNX de referencia; este repositorio se basa en ella |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La calidad de la síntesis depende del front-end de fonemización: con espyak (el port de espeak-ng incluido en phoonnx) algunos fonemas difieren de espeak-ng y el modelo puede pronunciar mal ciertas palabras; se recomienda instalar espeak-ng nativo.
- El modelo recibe fonemas IPA, no texto crudo; requiere un paso previo de normalización y fonemización (scriptconv) que puede introducir errores en números, siglas o texto no estándar.
- No se documentan sesgos específicos del modelo en la información disponible; al derivar de Kokoro-82M, hereda los posibles sesgos de sus datos de entrenamiento, no detallados aquí.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí puede producirse una pronunciación incorrecta o prosodia inadecuada en frases ambiguas o fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream (hexgrad/Kokoro-82M) y de las dependencias (espeak-ng, misaki) antes de producción.
- El soporte de idiomas está limitado a los ocho indicados; no hay cobertura de otras lenguas.
- No se documentan requisitos de latencia ni límites de longitud de texto por síntesis.
- El repositorio tiene pocas descargas (232) y ningún like, lo que sugiere una adopción limitada y menor validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/styletts2-kokoro-82m
- Modelo upstream: https://huggingface.co/hexgrad/Kokoro-82M
- Conversión ONNX: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección StyleTTS2 de Phoonnx: https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7
