# Phoonnx/vits-en_us-mikev3

## Resumen

vits-en_us-mikev3 es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx en formato ONNX para su uso con su librería de TTS. El modelo original procede de Da-Bob/piper-mikev3, desarrollado por el autor Da-Bob dentro del ecosistema Piper, y Phoonnx lo redistribuye adaptado a su pipeline de inferencia. Resuelve la conversión de texto en inglés estadounidense a audio inteligible con una huella de almacenamiento muy reducida (0,1 GB en el repositorio).

El modelo está especializado en una única voz y un único idioma (en-US) y no cubre generación de texto, razonamiento ni otras tareas de lenguaje: es exclusivamente un sintetizador acústico. Su relevancia radica en la ligereza y en la integración con el stack de asistentes de voz OVOS, donde puede desplegarse localmente sin dependencia de servicios en la nube.

La entrada de texto no es texto plano directo, sino fonemas en alfabeto IPA generados mediante espeak-ng (o su port espyak), lo que condiciona tanto la calidad de la síntesis como los requisitos de instalación del entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |
| Autor del modelo original | Da-Bob |
| Empaquetado por | Phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de síntesis de voz que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial entrenado con pérdidas de reconstrucción y adversariales. Este enfoque permite generar audio de forma directa desde fonemas sin necesidad de un vocoder externo separado, lo que reduce la complejidad del pipeline de inferencia y el coste computacional en producción.

El modelo concreto deriva de Da-Bob/piper-mikev3, un checkpoint del ecosistema Piper. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni detalles del proceso de entrenamiento en la información proporcionada. La innovación relevante en este empaquetado es la conversión a ONNX y la integración con la librería phoonnx, que gestiona la fonemización mediante espeak-ng y la normalización de texto mediante scriptconv.

## Capacidades

- Síntesis de voz a partir de texto en inglés estadounidense (en-US), con salida en formato WAV.
- Generación de audio a partir de fonemas IPA producidos por espeak-ng o espyak.
- Voz única (single-speaker): no soporta selección de hablante ni clonación de voz.
- Integración con el plugin ovos-tts-plugin-phoonnx para asistentes de voz OVOS.
- Ejecución en navegador mediante phoonnx.js con entrada espeak o unicode.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües más allá del inglés estadounidense.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra mediante el plugin ovos-tts-plugin-phoonnx y permite dotar de voz a un asistente doméstico sin conexión a servicios externos, gracias a su tamaño reducido y a la inferencia ONNX.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: al ser un modelo ligero (0,1 GB), puede cargarse en memoria y sintetizar mensajes cortos de forma rápida en un proceso local.
- Síntesis en el navegador: mediante phoonnx.js, el modelo puede ejecutarse en el cliente para leer contenido web o interfaces de accesibilidad sin enviar texto a un servidor.
- Accesibilidad para personas con discapacidad visual: conversión de texto de documentos o pantallas a audio en inglés estadounidense con una voz consistente.
- Pruebas y desarrollo de pipelines TTS: sirve como voz de referencia para validar integraciones con phoonnx y scriptconv antes de desplegar voces adicionales de la colección VITS.
- Generación de avisos pregrabados en sistemas embebidos: el tamaño compacto del ONNX permite su despliegue en dispositivos con recursos limitados para reproducir mensajes de voz predecibles.
- Prototipado de interfaces conversacionales: permite añadir una capa de voz a un prototipo de chatbot en inglés sin depender de APIs de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,1 GB, por lo que la huella en memoria es muy reducida y cabe en CPU.
- GPU recomendadas: no se especifican; al ser un modelo ONNX de pequeño tamaño, puede ejecutarse en CPU sin GPU dedicada.
- Cabe en cualquier GPU de consumo e incluso en sistemas sin GPU; no requiere A100, H100 ni RTX 4090.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS) y phoonnx.js (navegador).
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Requisito adicional: es necesario instalar espeak-ng (por ejemplo, `apt install espeak-ng`) o el extra `phoonnx[espeak]` para la fonemización.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-en_us-mikev3 (este modelo) | VITS | en-US | ONNX | Apache 2.0 | Hugging Face, via phoonnx |
| Da-Bob/piper-mikev3 (upstream) | VITS | en-US | Piper | Apache 2.0 | Hugging Face |
| Otras voces de la coleccion VITS de Phoonnx | VITS | variable | ONNX | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, latencia, throughput) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de voz única y un solo idioma (en-US); no admite otros idiomas ni cambio de hablante.
- La calidad de la síntesis depende de la fonemización: con espyak algunos fonemas difieren de espeak-ng y el modelo puede pronunciar mal ciertas palabras.
- Requiere espeak-ng instalado o el extra `phoonnx[espeak]`; sin esta dependencia el pipeline no funciona correctamente.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Riesgo de alucinación no aplica en el sentido de texto, pero pueden producirse artefactos acústicos o pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento.
- No se dispone de información sobre sesgos de la voz (género, acento, prosodia) ni sobre la composición del dataset de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento del modelo upstream.
- El modelo está empaquetado para la librería phoonnx; su uso fuera de ese ecosistema requiere adaptar la inferencia ONNX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-mikev3
- Modelo upstream: https://huggingface.co/Da-Bob/piper-mikev3
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
