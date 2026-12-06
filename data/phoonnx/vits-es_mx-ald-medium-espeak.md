# Phoonnx/vits-es_mx-ald-medium-espeak

## Resumen

vits-es_mx-ald-medium-espeak es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su librería ONNX de TTS. El modelo original procede de Rhasspy, concretamente de la colección piper-voices en la ruta es/es_MX/ald/medium, y ha sido adaptado para funcionar con el ecosistema phoonnx, que lo integra tanto en Python como en OVOS (Open Voice OS).

El modelo resuelve la conversión de texto a voz para español de México (es-MX) con un tamaño medio (medium), lo que lo sitúa en un equilibrio entre calidad y requisitos de cómputo. Su entrada no es texto plano directo, sino fonemas en alfabeto IPA generados mediante espeak-ng, lo que condiciona su pipeline de uso: es necesario instalar espeak-ng o el port espyak para que phoonnx pueda fonemizar el texto antes de la síntesis.

Es relevante ahora porque forma parte de un ecosistema de voces TTS ligeras y desplegables en ONNX, orientado a asistentes de voz y aplicaciones de síntesis en tiempo real. No obstante, el propio autor indica que este repositorio ha sido reemplazado por una versión retrenada sobre los modelos base de Piper 1.5 (vits-es_mx-ald-medium-espeak-v2), por lo que este modelo debe considerarse una versión heredada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | es-MX (español de México) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,1 GB |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Pipeline | text-to-speech |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina inferencia variacional con aprendizaje adversarial para generar audio directamente a partir de fonemas, sin necesidad de un vocoder separado. El modelo original fue entrenado por Rhasspy dentro del proyecto Piper, y esta versión concreta corresponde a la voz ald en variante medium para es_MX. El autor indica que el modelo upstream fue retrenado sobre los modelos base de Piper 1.5, dando lugar a la versión v2 que reemplaza a este repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en TTS). La innovación técnica destacable es el empaquetado en ONNX para su ejecución con phoonnx, que permite inferencia ligera tanto en Python como en navegador mediante phoonnx.js. La entrada se realiza mediante fonemas IPA generados por espeak-ng, y el front-end de texto utiliza la librería scriptconv para normalizar el texto y convertirlo en la entrada del modelo.

## Capacidades

- Síntesis de voz (text-to-speech) para español de México a partir de texto.
- Generación de audio en formato WAV mediante la API de phoonnx (synthesize_wav).
- Fonemización mediante espeak-ng o el port espyak (con posibles diferencias en algunos fonemas).
- Integración con OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecución en navegador mediante phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un modelo de lenguaje).
- No dispone de visión, audio de entrada ni modo thinking.
- Capacidad multilingüe limitada al español de México.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se integra mediante el plugin ovos-tts-plugin-phoonnx, configurando la voz piper/es_MX-ald-medium en mycroft.conf, lo que permite respuestas habladas en español de México en asistentes domésticos.
- Síntesis en aplicaciones Python: usando TTSModelManager de phoonnx se puede cargar la voz y generar archivos WAV a partir de frases en es-MX, adecuado para prototipos y herramientas de accesibilidad.
- Lectura de textos en aplicaciones web: mediante phoonnx.js se puede ejecutar la voz en el navegador para leer contenido en español de México sin depender de servicios en la nube.
- Generación de avisos y locuciones pregrabadas: útil para crear mensajes de voz para sistemas de megafonía, IVR o notificaciones, dado el tamaño reducido del repositorio (0,1 GB).
- Accesibilidad y lectura de pantalla: integración en lectores de pantalla o herramientas de asistencia para usuarios hispanohablantes de México.
- Pruebas y evaluación de pipelines TTS: al ser un modelo ONNX ligero con licencia MIT, sirve como referencia para comparar calidad y latencia en despliegues locales frente a otras voces Piper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, lo que sugiere requisitos muy bajos, pero no se confirma cifra de VRAM.
- GPU recomendadas: no disponible; al ser un modelo ONNX de tamaño medio, es probable que funcione en CPU, pero no se especifica.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; el tamaño reducido sugiere que cabría en GPUs de consumo, sin datos confirmados.
- Opciones de despliegue: phoonnx (Python), OVOS mediante ovos-tts-plugin-phoonnx, phoonnx.js en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano repo | Licencia | Estado |
|---|---|---|---|---|---|
| vits-es_mx-ald-medium-espeak (este) | VITS | es-MX | 0,1 GB | MIT | Reemplazado por v2 |
| Phoonnx/vits-es_mx-ald-medium-espeak-v2 | VITS (Piper 1.5) | es-MX | no disponible | MIT (upstream) | Versión vigente |
| Otras voces Piper es_MX (ald/medium) | VITS | es-MX | no disponible | MIT | Disponibles en rhasspy/piper-voices |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo reemplazado: el autor indica que la versión v2 (retrenada sobre Piper 1.5) sustituye a este repositorio, por lo que no se recomienda para nuevos despliegues.
- Dependencia de espeak-ng: sin espeak-ng instalado, el uso de espyak puede pronunciar mal algunas palabras debido a diferencias en los fonemas.
- Cobertura lingüística limitada a es-MX; no soporta otros idiomas ni variantes del español de forma nativa.
- Riesgo de errores de pronunciación en palabras con fonemas no cubiertos o en texto no normalizado correctamente por scriptconv.
- No es un modelo de lenguaje: no genera texto, no razona ni soporta tool calling; cualquier expectativa en ese sentido es inaplicable.
- Licencia MIT declarada por el upstream en la model card de rhasspy/piper-voices; conviene verificar los términos del proyecto Piper para uso comercial.
- No se dispone de información sobre sesgos del dataset de entrenamiento ni sobre métricas de calidad objetivas (MOS, WER).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-es_mx-ald-medium-espeak
- Versión v2 que reemplaza a este modelo: https://huggingface.co/Phoonnx/vits-es_mx-ald-medium-espeak-v2
- Upstream (Rhasspy Piper voices, es_MX/ald/medium): https://huggingface.co/rhasspy/piper-voices/tree/main/es/es_MX/ald/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
