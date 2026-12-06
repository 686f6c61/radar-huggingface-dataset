# Phoonnx/outetts-multi-outeai-0.6b

## Resumen

outetts-multi-outeai-0.6b es un modelo de síntesis de voz (text-to-speech) empaquetado en formato ONNX para la librería phoonnx, desarrollado por el usuario Phoonnx a partir del modelo original OuteTTS-1.0-0.6B de OuteAI. Se trata de un modelo de 0,6 mil millones de parámetros que convierte texto en audio en 14 idiomas, entre ellos el castellano (es-ES), y que se distribuye con licencia Apache-2.0.

El modelo resuelve el problema de la síntesis de voz multilingüe en entornos de producción donde se requiere un formato de pesos portátil y un runtime ligero. Al estar convertido a ONNX, puede ejecutarse sin depender de frameworks de deep learning pesados, lo que facilita su integración en asistentes de voz, sistemas embebidos y plataformas de agentes conversacionales como OVOS (Open Voice OS).

Su relevancia actual radica en que ofrece una alternativa abierta y con licencia permisiva frente a servicios TTS propietarios, con soporte nativo para castellano de España y un tamaño de repositorio de 2,6 GB que lo hace desplegable en hardware moderado. La entrada de texto se realiza mediante puntos de código Unicode, normalizados por la librería scriptconv antes de pasarlos al modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OuteTTS (modelo de síntesis de voz basado en transformer, convertido a ONNX) |
| Parametros totales | 0,6 mil millones (0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | de-DE, en-US, es-ES, fr-FR, hu-HU, it-IT, ja-JP, ka-GE, ko-KR, lv-LV, nl-NL, pl-PL, ru-RU, zh-CN (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model.onnx + model.onnx_data) y tokenizer.json |

## Arquitectura y entrenamiento

El modelo original OuteTTS-1.0-0.6B de OuteAI es un sistema de síntesis de voz que genera audio a partir de texto. La información disponible no detalla la composición interna de la arquitectura más allá de su nombre y del hecho de que ha sido convertida a ONNX para su ejecución con phoonnx. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable en este empaquetado es la conversión a ONNX y la integración con la cadena de procesamiento de phoonnx: el texto se normaliza mediante scriptconv (con el fonemizador `UnicodeCodepointPhonemizer`) y se convierte en puntos de código Unicode que alimentan al modelo. Esta separación entre front-end de texto y modelo acústico permite sustituir o adaptar la normalización sin reentrenar el modelo. No se dispone de información sobre innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto escrito en 14 idiomas, incluido castellano de España (es-ES).
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Soporte multilingüe con voces separadas por idioma (`outetts/0.6B/de`, `outetts/0.6B/es`, etc.).
- Integración como plugin de TTS en OVOS mediante `ovos-tts-plugin-phoonnx`.
- Normalización y conversión de texto a entrada del modelo mediante scriptconv.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz en castellano: el modelo ofrece una voz es-ES lista para usar en asistentes domésticos o de escritorio, integrándose en OVOS con una configuración mínima en `mycroft.conf`.
- Síntesis de voz en aplicaciones de accesibilidad: lectura de textos en pantalla para usuarios con discapacidad visual, con soporte de 14 idiomas que permite cambiar de voz según el idioma del contenido.
- Generación de audiolibros y contenido narrado: la API `synthesize_wav` permite volcar texto a ficheros WAV de forma programática, adecuada para pipelines de producción de audio.
- Sistemas de atención al cliente con respuesta hablada: el modelo puede sintetizar respuestas generadas por un LLM en tiempo de ejecución, siempre que el texto se normalice previamente con scriptconv.
- Integración en dispositivos embebidos y edge computing: al estar en formato ONNX y pesar 2,6 GB, puede desplegarse en entornos con recursos limitados sin un stack de deep learning completo.
- Localización de aplicaciones multilingües: las 14 voces disponibles permiten ofrecer interfaces habladas en alemán, francés, japonés, coreano, ruso, chino, etc., desde un único paquete.
- Prototipado rápido de interfaces de voz: la instalación vía `pip install --pre phoonnx` y la carga de voces por nombre simplifican la experimentación en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,6B parámetros y pesos ONNX de 2,6 GB, se estima un consumo en torno a 3-4 GB en precisión nativa, aunque no se confirma en la documentación.
- GPU recomendadas: no se especifican; por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo, aunque no se confirma oficialmente.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y runtime ONNX genérico.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| outetts-multi-outeai-0.6b (este) | 0,6B | no disponible | 14 | Apache-2.0 | ONNX |
| OuteAI/OuteTTS-1.0-0.6B (upstream) | 0,6B | no disponible | 14 | Apache-2.0 | safetensors (original) |
| OuteAI/OuteTTS-1.0-0.6B-ONNX | 0,6B | no disponible | 14 | Apache-2.0 | ONNX |

La comparativa se limita a las variantes del mismo modelo original, ya que la información proporcionada no incluye otros modelos TTS comparables con datos verificables. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- El modelo es una conversión de un modelo upstream; cualquier sesgo o limitación del OuteTTS-1.0-0.6B original se hereda.
- Riesgo de alucinación acústica: como todo modelo TTS, puede generar pronunciaciones incorrectas o artefactos en textos con nombres propios, siglas o dominios especializados.
- La entrada de texto debe pasar por scriptconv; un texto mal normalizado puede degradar la calidad del audio.
- La información sobre el entrenamiento es escasa: no se conocen la composición del dataset ni posibles sesgos de género, acento o dialecto.
- La licencia Apache-2.0 permite uso comercial, pero se advierte que las dos variantes de tamaño del modelo original (0.6B y otra mayor) tienen licencias distintas; solo la de 0.6B es Apache-2.0.
- El modelo está empaquetado para phoonnx y no se garantiza su funcionamiento con otros runtimes sin conversión adicional.
- No se documentan límites de longitud de texto por síntesis ni latencia en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/outetts-multi-outeai-0.6b
- Modelo upstream: https://huggingface.co/OuteAI/OuteTTS-1.0-0.6B
- Conversión ONNX upstream: https://huggingface.co/OuteAI/OuteTTS-1.0-0.6B-ONNX
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección OuteTTS para phoonnx: https://huggingface.co/collections/Phoonnx/outetts-6af8ecbd9994d1dfbb97f9fa
