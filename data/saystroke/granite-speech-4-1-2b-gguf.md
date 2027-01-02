# Saystroke/granite-speech-4.1-2b-gguf

## Resumen

Granite Speech 4.1 2B en formato GGUF es una redistribución de la cuantización Q8_0 del modelo de reconocimiento automático de voz ibm-granite/granite-speech-4.1-2b, publicada por el usuario Saystroke para su uso con el motor de inferencia transcribe.cpp dentro de la aplicación Saystroke. El modelo original lo desarrolla IBM y resuelve el problema de transcripción de audio a texto en seis idiomas (inglés, francés, alemán, español, portugués y japonés), con capacidad adicional de traducción.

La ficha corresponde a un empaquetado orientado a inferencia local en el escritorio del usuario: el repositorio ocupa 2,6 GB y el archivo principal es un único GGUF Q8_0 de 2,56 GB. Los metadatos del Hub indican 2.313.228.092 parámetros en los pesos completos y una licencia Apache 2.0 heredada del modelo base.

Es relevante ahora porque permite ejecutar un modelo de voz de 2,3B parámetros sin GPU dedicada ni servicios en la nube, integrándolo en flujos de transcripción tras la grabación. No obstante, se trata de una cuantización redistribuida sin verificación independiente por parte del publicador: las métricas de calidad proceden de mediciones upstream y el autor declara explícitamente que no las ha reproducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de IBM Granite Speech; el repositorio no detalla la arquitectura) |
| Parametros totales | 2.313.228.092 (2,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (única cuantización publicada en este repositorio) |
| Idiomas soportados | en, fr, de, es, pt, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo granite-speech-4.1-2b-Q8_0.gguf, 2,56 GB) |

## Arquitectura y entrenamiento

El repositorio no incluye información sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO. Los únicos datos técnicos disponibles son que se trata de una cuantización Q8_0 de un modelo base de 2,3B parámetros, con pipeline automatic-speech-recognition y capacidades declaradas de transcripción y traducción.

El proceso de conversión documentado es el siguiente: el modelo original ibm-granite/granite-speech-4.1-2b fue convertido a GGUF por handy-computer y posteriormente redistribuido sin cambios por Saystroke, que lo publica como archivo único de 2,56 GB. El modelo base mantiene su propia licencia, distinta de la licencia MIT de la aplicación Saystroke. No hay información disponible sobre innovaciones técnicas específicas de esta cuantización.

## Capacidades

- Reconocimiento automático de voz (transcripción de audio a texto) en seis idiomas: inglés, francés, alemán, español, portugués y japonés.
- Traducción, según la tabla de especificaciones de la model card.
- Ejecución local en el ordenador del usuario mediante transcribe.cpp, sin envío de audio a servicios externos.
- Integración en la aplicación Saystroke: selección del modelo, descarga y transcripción tras detener la grabación.
- Número de descargas y "likes" en el Hub: 0 en el momento de la consulta (publicado el 2027-01-01).

## Casos de uso

- Transcripción de reuniones y notas de voz en escritorio: grabación local que se transcribe al detener la captura mediante transcribe.cpp, sin subir el audio a la nube; adecuado porque el modelo ocupa 2,56 GB y funciona en equipos sin GPU dedicada.
- Distado y toma de notas en varios idiomas: el soporte de en, fr, de, es, pt y ja permite alternar entre seis idiomas en un mismo flujo de trabajo local con un único archivo.
- Subtitulado rápido de material propio: transcripción de grabaciones de audio del usuario para generar textos base de subtítulos, con la salvedad de que no se documentan marcas de tiempo ni segmentación.
- Transcripción y traducción de contenido audiovisual multilingüe: la función de traducción declarada permite obtener texto en otro idioma a partir del audio original, útil para material en inglés, francés o alemán.
- Investigación cualitativa con entrevistas: transcripción local de entrevistas para análisis posterior, evitando la transferencia de datos personales a terceros.
- Prototipos de reconocimiento de voz desconectado: base para integraciones que requieren funcionamiento sin conexión, embebiendo el GGUF en herramientas propias compatibles con transcribe.cpp.
- Archivado y búsqueda de audio en dispositivos con recursos limitados: al ser un único archivo de 2,56 GB con licencia Apache 2.0, es desplegable en equipos modestos sin infraestructura de servidor.

## Benchmarks y rendimiento

Los únicos datos disponibles son las mediciones upstream citadas en la model card para esta cuantización. Menor WER es mejor. Saystroke advierte de que no ha reproducido de forma independiente estas puntuaciones y de que deben compararse resultados sobre el mismo idioma y conjunto de evaluación.

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 1,32% |

No se han publicado resultados de benchmarks para otros idiomas ni para tareas de traducción en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo Q8_0 ocupa 2,56 GB y requiere memoria adicional para el motor y los búferes de audio según la model card.
- GPU recomendadas: no disponibles; el empaquetado está orientado a transcribe.cpp y a inferencia local.
- Cabe en GPU de consumo: no se especifican modelos concretos; el tamaño de 2,56 GB es compatible con GPUs de consumo con memoria suficiente, pero no hay confirmación en la documentación.
- Opciones de despliegue: transcribe.cpp (runtime declarado) y aplicación Saystroke; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Cuantización redistribuida sin verificación independiente: el publicador declara que no ha reproducido los WER upstream.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación en transcripción: no se documenta; aplicar las precauciones habituales de ASR en audio ruidoso o con acentos fuera del dominio de entrenamiento.
- Limitaciones de contexto: la longitud de contexto no está documentada, por lo que se desconoce el límite de duración de audio por transcripción.
- Idiomas: solo se garantizan en, fr, de, es, pt y ja; no se documenta soporte para castellano con variantes regionales ni para otras lenguas.
- Licencia: el modelo base se distribuye bajo Apache 2.0, distinta de la licencia MIT de la aplicación Saystroke; verificar el archivo NOTICE y las obligaciones de atribución antes de uso comercial.
- Quality y madurez: publicación con 0 descargas y 0 "likes"; se recomienda evaluar con datos propios antes de producción.
- Métrica de referencia: el 1,32% de WER corresponde únicamente a LibriSpeech test-clean (inglés), no a los demás idiomas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/granite-speech-4.1-2b-gguf
- Descarga del GGUF: https://huggingface.co/Saystroke/granite-speech-4.1-2b-gguf/resolve/main/granite-speech-4.1-2b-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/granite-speech-4.1-2b-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/granite-speech-4.1-2b-gguf/blob/main/NOTICE
- Modelo original: https://huggingface.co/ibm-granite/granite-speech-4.1-2b
- Conversión GGUF de handy-computer: https://huggingface.co/handy-computer/granite-speech-4.1-2b-gguf/blob/58e7710fd7039ded5a185668eef5f71ca5d9d919/README.md
- Perfil del autor: https://huggingface.co/Saystroke
- Catálogo de modelos de voz: https://huggingface.co/Saystroke/speech-models
