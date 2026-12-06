# Phoonnx/vits-en_us-hifi_tts-low-gruut

## Resumen

vits-en_us-hifi_tts-low-gruut es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su proyecto Mimic 3 y empaquetado por Phoonnx para su librería de TTS sobre ONNX. El modelo convierte texto en inglés estadounidense en audio, tomando como entrada fonemas generados por el fonemizador gruut en alfabeto IPA.

El modelo resuelve el problema de la síntesis de voz local y ligera: al estar exportado a ONNX y ocupar apenas 0,1 GB en el repositorio, puede ejecutarse en entornos con recursos limitados sin depender de servicios en la nube. Es relevante para proyectos de asistentes de voz de código abierto, especialmente dentro del ecosistema OVOS (Open Voice OS), donde se integra mediante el plugin `ovos-tts-plugin-phoonnx`.

La variante "low" hace referencia a una configuración de menor calidad o tamaño dentro de la familia de voces hifi-tts de Mimic 3, orientada a priorizar velocidad y huella reducida frente a la máxima fidelidad de audio. El modelo está limitado al idioma inglés estadounidense y no incorpora capacidades de razonamiento, generación de texto ni visión: es exclusivamente un sintetizador de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (exportado a ONNX; no se documentan variantes de cuantizacion) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas gruut en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un predictor de duración basado en alineamiento monotónico y un decodificador generativo condicionado por variables latentes, entrenado con aprendizaje adversarial (GAN) junto con una pérdida de reconstrucción espectral. Este diseño permite generar audio de forma directa desde texto o fonemas sin un vocoder separado en tiempo de inferencia, lo que simplifica el despliegue.

El modelo original fue entrenado por Mycroft AI para el proyecto Mimic 3 y posteriormente exportado a ONNX por Phoonnx. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino adicional. La entrada de texto no es texto crudo: phoonnx delega en la librería scriptconv, que normaliza el texto y lo convierte a fonemas gruut en alfabeto IPA antes de pasarlo al modelo. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz a partir de texto en inglés estadounidense (en-US).
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Fonemización de entrada mediante gruut (`GruutPhonemizer` de `scriptconv.phonemizers.mul`).
- Integración con el ecosistema OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución local sobre ONNX, sin dependencia de servicios externos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües más allá del inglés estadounidense.
- No incorpora visión, audio de entrada ni modo de razonamiento (thinking mode).

## Casos de uso

- Asistentes de voz de código abierto: el modelo se integra en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurando la voz `mimic3/en_US/hifi-tts_low` en `mycroft.conf`, lo que permite dotar de voz a un asistente local sin enviar texto a la nube.
- Lectura de notificaciones y alertas en sistemas embebidos: al ocupar 0,1 GB y ejecutarse sobre ONNX, es adecuado para dispositivos con almacenamiento y cómputo limitados que necesitan anunciar eventos por voz.
- Accesibilidad para personas con discapacidad visual: puede convertir texto de pantalla o documentos en audio en tiempo real en aplicaciones de escritorio, manteniendo la privacidad al no requerir conexión.
- Pruebas y desarrollo de pipelines TTS: sirve como voz de referencia ligera para validar integraciones con phoonnx y scriptconv antes de migrar a voces de mayor calidad.
- Prototipado de interfaces conversacionales: permite generar respuestas habladas en demos de asistentes o chatbots de voz en inglés sin coste de API.
- Generación de avisos pregrabados en aplicaciones domóticas: útil para sintetizar mensajes dinámicos (temperatura, estado de dispositivos) en un asistente del hogar basado en OVOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,1 GB, por lo que la huella en memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; al ser un modelo ONNX de pequeño tamaño, puede ejecutarse en CPU y en GPUs de gama baja (por ejemplo, GTX 1050 o superiores) sin problema.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del repositorio.
- Opciones de despliegue: phoonnx (Python y OVOS) como vía principal; al ser ONNX, puede ejecutarse con ONNX Runtime de forma directa. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| vits-en_us-hifi_tts-low-gruut (este) | VITS | en-US | 0,1 GB (repo) | CC-BY-SA-4.0 | ONNX |
| Otras voces VITS de Phoonnx (coleccion VITS) | VITS | variable | variable | variable | ONNX |
| Piper (voces VITS) | VITS | multilingue | variable | variable | ONNX |
| Coqui TTS (voces VITS) | VITS | multilingue | variable | variable | varios |

No se dispone de datos de rendimiento comparativo (MOS, latencia, throughput) en la información proporcionada para establecer una comparación cuantitativa con alternativas. La comparativa se limita a características estructurales.

## Limitaciones y advertencias

- Solo soporta inglés estadounidense (en-US); no es multilingüe.
- La variante "low" prioriza ligereza sobre calidad de audio; la fidelidad será inferior a voces de mayor tamaño.
- Requiere entrada fonemizada con gruut; el texto crudo debe pasar por scriptconv, lo que añade una dependencia adicional.
- Riesgo de pronunciación incorrecta en nombres propios, siglas o términos fuera del dominio de entrenamiento.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero exige atribución y que las obras derivadas se distribuyan bajo la misma licencia (share-alike), lo que puede condicionar productos propietarios.
- No se documentan sesgos específicos, pero al ser un modelo entrenado por Mycroft AI, puede heredar sesgos de pronunciación o prosodia del dataset original.
- No apto para tareas de razonamiento, generación de texto, código o visión.
- La información sobre parámetros, cuantización y rendimiento no está disponible, lo que dificulta una evaluación cuantitativa previa a producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-hifi_tts-low-gruut
- Repositorio upstream (MycroftAI/mimic3-voices, voz hifi-tts_low): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/en_US/hifi-tts_low
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
