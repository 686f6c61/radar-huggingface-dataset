# Ronochieng/lost-in-transcription-spanish-english

## Resumen

`lost-in-transcription-spanish-english` es un adaptador LoRA sobre el modelo de reconocimiento automático del habla Qwen/Qwen3-ASR-1.7B, desarrollado por el usuario Ronochieng para la pista Spanish-English del certamen Lost in Transcription. Su objetivo es mejorar la transcripción de habla conversacional con alternancia de código (code-switching) entre español e inglés, un escenario en el que los sistemas ASR multilingües genéricos suelen degradarse por los cambios frecuentes de idioma dentro de una misma intervención.

El adaptador se entrena en dos etapas sobre el corpus Bangor Miami y un conjunto de desarrollo propio (spen_dev), con un total declarado de 40.109 filas y 30,218 horas de audio. Según la model card, el WER sobre hablantes retenidos baja de 0,20106 en el modelo base sin ajuste (zero-shot) a 0,15096 con el adaptador seleccionado, una mejora relativa de aproximadamente el 25 % medida con el normalizador oficial de la competición.

El modelo es relevante para equipos que necesitan ASR bilingüe español-inglés en dominios conversacionales (entrevistas, atención al cliente, reuniones) y que quieran partir de una base de 1.700 millones de parámetros con licencia MPL-2.0. El repositorio ocupa 14,9 GB e incluye pesos en safetensors, un checkpoint fusionado para inferencia y artefactos de entrenamiento en TensorBoard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-ASR-1.7B, modelo ASR basado en transformer |
| Parametros totales | 1.700 millones en el modelo base; el adaptador LoRA añade un subconjunto no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el checkpoint fusionado se distribuye en safetensors |
| Idiomas soportados | Español (es) e inglés (en), con foco en alternancia de código |
| Licencia | MPL-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT y checkpoint fusionado en el subdirectorio `merged`) |

## Arquitectura y entrenamiento

El sistema es un adaptador LoRA entrenado con la librería PEFT sobre el modelo Qwen3-ASR-1.7B, un ASR de 1.700 millones de parámetros. El entrenamiento sigue un currículo de dos etapas: la primera (s1-bangor) usa exclusivamente el corpus Bangor Miami durante 1 época con una tasa de aprendizaje de 8e-05; la segunda (s2-dev) entrena sobre spen_dev durante 3 épocas con una tasa de 3e-05. El conjunto total suma 40.109 filas y 30,218 horas de audio, con hash de contenido `80a60a95f02717a6`.

La reproducibilidad está documentada de forma explícita: semilla 3407, huella de configuración `98b768f3d2dbf6bf` y un entorno fijado con `torch==2.9.1+cu130`, `transformers==4.57.6`, `peft==0.20.0`, `vllm==0.14.0+cu130` y `accelerate==1.12.0`, entre otras versiones. El autor advierte de que cambiar de GPU o de tamaño de lote altera el orden de reducción y desplaza ligeramente el WER. El hardware de entrenamiento fue una NVIDIA GB10. La decodificación en producción combina varios pases (`p1-glossary`, `p2-noglossary`, `p3-freelid`) con un combinador MBR (minimum Bayes risk) y dos reglas de post-procesado.

## Capacidades

- Reconocimiento automático del habla en español, inglés y habla con alternancia de código entre ambos idiomas.
- Transcripción de habla conversacional multi-turno, incluyendo cambios de idioma dentro de una misma frase.
- Decodificación con múltiples hipótesis y combinación MBR, que agrega varios pases de reconocimiento para reducir errores.
- Post-procesado configurable con reglas y un pase específico de glosario (`p1-glossary`) para términos controlados.
- Integración con vLLM como backend de inferencia preferente, según el ejemplo de uso de la model card.
- Soporte de inferencia por lotes mediante el ecosistema transformers/PEFT.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del propio ASR.

## Casos de uso

- Transcripción de entrevistas bilingües: el adaptador está entrenado sobre Bangor Miami, un corpus de entrevistas sociolingüísticas con alternancia español-inglés, por lo que encaja en la transcripción de entrevistas de investigación con hablantes que mezclan idiomas.
- Subtitulado de reuniones y llamadas de equipos mixtos: permite generar transcripciones donde los participantes cambian de idioma a mitad de frase, un escenario frecuente en empresas con equipos en España y Estados Unidos.
- Atención al cliente en centros de contacto bilingües: el modelo puede transcribir conversaciones de soporte donde el cliente alterna español e inglés, alimentando sistemas de análisis de calidad y búsqueda sobre las grabaciones.
- Generación de actas y resúmenes de reuniones: la transcripción resultante sirve como entrada a un modelo de lenguaje posterior para resumir acuerdos y tareas, aprovechando la mejora de WER en hablantes no vistos.
- Investigación en lingüística de contacto: el pase de glosario y el combinador MBR permiten adaptar la salida a convenciones ortográficas concretas, útil para corpus anotados académicamente.
- Evaluación comparativa de ASR: al incluir una línea base zero-shot medida con el mismo normalizador, sirve como referencia reproducible para comparar otros adaptadores sobre Qwen3-ASR en la misma tarea.
- Transcripción de material audiovisual con términos técnicos: el pase `p1-glossary` permite forzar la grafía de nombres propios, marcas o terminología de dominio.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre hablantes de desarrollo retenidos (sin solapamiento de hablante ni conversación con el conjunto de test), calculados con el normalizador oficial `lit_jv.scoring`:

| Sistema | WER | Substituciones | Borrados | Inserciones | Palabras de referencia |
|---|---|---|---|---|---|
| qwen-zero-shot | 0,20106 | 358 | 209 | 39 | 3014 |
| Adaptador seleccionado (hablante retenido) | 0,15096 | 269 | 117 | 69 | 3014 |

La mejora se concentra en substituciones (de 358 a 269) y borrados (de 209 a 117), mientras que las inserciones aumentan de 39 a 69. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo que es esperable en un modelo de ASR.

## Requisitos de hardware

- El modelo base tiene 1.700 millones de parámetros; en FP16 requiere aproximadamente 3,4 GB solo para los pesos, más memoria para activaciones y caché de audio.
- El repositorio completo ocupa 14,9 GB, aunque la inferencia solo necesita el adaptador o el checkpoint fusionado del subdirectorio `merged`.
- Cabe en GPU de consumo con al menos 8 GB de VRAM en precisión reducida; una RTX 4090 (24 GB) o RTX 3090 (24 GB) deja margen amplio para lotes mayores.
- Para despliegue en servidor se recomiendan A100, H100 o L40S, especialmente si se usa vLLM con procesamiento por lotes continuo.
- Opciones de despliegue documentadas: vLLM como backend preferente (`decode.build_backend(path, prefer="vllm")`) a través del paquete `lit_jv`; también es posible cargar el adaptador con transformers y PEFT. No se documenta soporte de llama.cpp u Ollama.
- El autor entrenó en una NVIDIA GB10. No se publican cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| lost-in-transcription-spanish-english | 1,7 B (base) | No disponible | es, en | MPL-2.0 | LoRA ASR para code-switching |
| Qwen/Qwen3-ASR-1.7B (base) | 1,7 B | No disponible | Multilingüe | No disponible en la información proporcionada | ASR generalista |
| Whisper large-v3 | 1,55 B | 30 s de audio por ventana | Multilingüe | MIT (según el proyecto original) | ASR generalista |
| SeamlessM4T v2 | Aproximadamente 2,3 B | No disponible | Multilingüe | CC-BY-NC 4.0 | ASR y traducción speech-to-text |

La comparación con Whisper y SeamlessM4T se ofrece como referencia de categoría; no se dispone de resultados de esos sistemas medidos con el normalizador de la competición, por lo que no es posible una comparación numérica directa de WER.

## Limitaciones y advertencias

- El adaptador está especializado en español-inglés con alternancia de código; su rendimiento en otros idiomas o en habla monolingüe no está documentado y podría degradarse respecto al modelo base.
- El conjunto de evaluación es pequeño (3.014 palabras de referencia) y procede de hablantes de desarrollo, lo que limita la significación estadística de la mejora de WER.
- El aumento de inserciones (de 39 a 69) sugiere que el adaptador puede generar palabras espurias en pasajes con ruido o silencios.
- La licencia MPL-2.0 permite uso comercial, pero impone obligaciones de compartir modificaciones de los archivos cubiertos; conviene revisar la compatibilidad con la licencia del modelo base Qwen3-ASR, no detallada en la información disponible.
- El pipeline de decodificación depende del paquete `lit_jv` y de un combinador MBR con varios pases, lo que añade latencia y complejidad operativa frente a una decodificación simple.
- El autor advierte de que los resultados son sensibles al hardware y al tamaño de lote; reproducir exactamente el WER publicado requiere el mismo entorno de software.
- No se documentan sesgos demográficos ni evaluaciones de robustez frente a acentos distintos de los presentes en Bangor Miami.
- Riesgo de alucinación en pasajes ininteligibles: como todo modelo ASR generativo, puede producir texto plausible donde el audio no es claro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ronochieng/lost-in-transcription-spanish-english
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio de PEFT: https://github.com/huggingface/peft
- vLLM: https://github.com/vllm-project/vllm
- Corpus Bangor Miami: no disponible en la información proporcionada
- Certamen Lost in Transcription: no disponible en la información proporcionada
