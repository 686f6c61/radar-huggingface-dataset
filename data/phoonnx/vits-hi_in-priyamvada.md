# Phoonnx/vits-hi_in-priyamvada

## Resumen

vits-hi_in-priyamvada es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx en formato ONNX para su uso con su librería de TTS. El modelo original proviene de PravalX, concretamente de la colección de voces Piper para hindi (hi_IN) con la voz denominada "priyamvada" en calidad media. Phoonnx se limita a repaquetar el modelo para que funcione con su stack de inferencia basado en ONNX Runtime.

El modelo resuelve el problema de convertir texto en hindi (hi-IN) a audio inteligible, empleando fonemas generados por espeak-ng como entrada. VITS combina un codificador de texto, un decodificador basado en flujos normalizadores y un discriminador adversarial durante el entrenamiento, lo que permite generar audio de forma no autorregresiva en una sola pasada, con latencia baja comparada con modelos TTS autorregresivos.

Es relevante para desarrolladores que necesiten una voz en hindi ligera (el repositorio ocupa 0,1 GB) que pueda ejecutarse en CPU o GPU modesta dentro de entornos Python u OVOS. No obstante, la información pública disponible es muy limitada: no se detallan parámetros, datos de entrenamiento ni benchmarks, y la licencia es ambigua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end, no autorregresiva, con flujos normalizadores) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase; sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | hindi (hi-IN) |
| Licencia | other (upstream declara "cc" según la model card; sin especificar variante) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz condicional variacional que integra en un único modelo el codificador de texto, el predictor de duración (basado en alineamiento monotónico), el decodificador generativo con flujos normalizadores y un discriminador adversarial multiperiodo durante el entrenamiento. La inferencia es no autorregresiva y produce la forma de onda directamente, lo que reduce la latencia frente a pipelines en cascada (Tacotron + vocoder).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino. La entrada de texto se convierte a fonemas IPA mediante espeak-ng (o el port espyak), y el modelo consume esos fonemas. La model card advierte que algunos fonemas de espyak difieren de los de espeak-ng, lo que puede provocar pronunciaciones incorrectas en determinadas palabras.

## Capacidades

- Síntesis de voz a partir de texto en hindi (hi-IN).
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Fonemización de entrada mediante espeak-ng (o espyak como alternativa).
- Integración con OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante phoonnx.js (según los proyectos relacionados).
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de los LLM: es exclusivamente un modelo TTS.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz en hindi: el modelo puede integrarse en OVOS como módulo TTS para responder a comandos de usuario en hindi, gracias a su tamaño reducido (0,1 GB) y a la inferencia no autorregresiva de VITS.
- Lectura de contenido en aplicaciones móviles o web: se puede usar para convertir artículos o notificaciones en audio hindi dentro de un pipeline Python con phoonnx.
- Audiolibros y podcasts automatizados: la síntesis por frase permite generar narraciones largas concatenando fragmentos WAV.
- Accesibilidad: conversión de texto en pantalla a voz para usuarios con discapacidad visual que consuman contenido en hindi.
- Sistemas de atención al cliente con respuesta de voz: integrado en un backend que reciba texto de un LLM y lo sintetice en hindi para interactuar por teléfono o chat de voz.
- Pruebas y demos de TTS en navegador: mediante phoonnx.js se puede desplegar una demo interactiva de síntesis en hindi sin backend.
- Localización de contenidos: generación de pistas de audio en hindi para vídeos o tutoriales a partir de guiones de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; por el tamaño del repositorio (0,1 GB) se estima que la inferencia cabe en menos de 1 GB de memoria, aunque no se confirma en la información proporcionada.
- GPU recomendadas: no disponible; por el tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, pero no se confirma.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del modelo, aunque no se especifica.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, phoonnx.js en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| vits-hi_in-priyamvada (este) | VITS | hi-IN | 0,1 GB (repo) | other | ONNX |
| Otras voces Piper hi_IN (PravalX/piper-voices) | VITS | hi-IN | no disponible | cc (según upstream) | ONNX |
| Modelos TTS multilingües (p. ej. Coqui XTTS) | no disponible en esta ficha | multilingüe | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados; al ser un modelo entrenado con una voz concreta, puede presentar sesgos de género, acento o prosodia asociados a esa voz.
- Riesgo de alucinación: en TTS se traduce en pronunciaciones incorrectas o artefactos de audio, especialmente con fonemas de espyak distintos a espeak-ng.
- Limitaciones de idioma: solo soporta hindi (hi-IN); no se ha validado para otros idiomas o variantes dialectales.
- Restricciones de licencia: la licencia declarada es "other" y el upstream indica "cc" sin especificar la variante (CC-BY, CC-BY-NC, etc.), lo que genera incertidumbre sobre el uso comercial. Se recomienda verificar la licencia upstream antes de producción.
- Dependencia de espeak-ng: sin esta herramienta instalada, la fonemización puede fallar o requerir el port espyak, con posibles errores de pronunciación.
- Información técnica escasa: no se publican parámetros, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- Calidad "medium": la voz es de calidad media según la ruta upstream, por lo que la naturalidad puede ser inferior a modelos TTS de mayor tamaño.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-hi_in-priyamvada
- Upstream (PravalX/piper-voices): https://huggingface.co/PravalX/piper-voices/tree/main/hi/hi_IN/priyamvada/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
