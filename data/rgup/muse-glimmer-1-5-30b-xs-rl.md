# rgup/Muse-Glimmer-1.5-30B-XS-RL

## Resumen

Muse-Glimmer-1.5-30B-XS-RL es un checkpoint cuantizado y optimizado mediante aprendizaje por refuerzo del modelo Glimmer 1.5 30B XS, publicado por el usuario rgup y orientado a ejecución en dispositivo (on-device) bajo el runtime Mirai/Got (ecosistema `uzu`). Su propósito es ofrecer un rendimiento cercano a un modelo de 60 GB en precisión BF16 dentro de un paquete de pesos de 6,5 GB, mediante cuantización Tail-Biting Trellis y un especulador DFlash2 con CandidateSelector.

El checkpoint combina una fusión por vectores de tarea ("Full-Context KL-v2 + Track 1B-v2 S8 task-vector merge", identificada como `klv2_plus_t1bv2s8`) y reporta un 81,92% (639/780) en el conjunto Nebula 2-seed `dev-400`, 3,84 puntos porcentuales por encima de la iteración RL anterior y a 1,67 pp del modelo BF16 de 60 GB (83,59%). Su relevancia radica en que permite desplegar un modelo de ~30B nominales en hardware de consumo, con velocidades declaradas de ~114 tok/s en un Apple M5 Pro y 0,97 s por tarea en seis tareas reales de escritorio Mac.

La información pública disponible es escasa: la model card no detalla arquitectura, datos de entrenamiento, idiomas ni conjunto completo de benchmarks, por lo que varios campos de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre indica Glimmer 1.5 30B XS; no se detalla tipo de transformer ni si es MoE) |
| Parametros totales | ~30B nominales segun el nombre del modelo; los metadatos del Hub declaran 2.244.176.848 parametros en los tensores de pesos publicados (versión cuantizada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Tail-Biting Trellis cuantizado (pesos de 6,5 GB); el checkpoint se identifica como "S8 task-vector merge" |
| Idiomas soportados | No disponible |
| Licencia | other (licencia personalizada; no se detallan términos) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,4 GB |
| Especulador incluido | DFlash2 (851 MB) + CandidateSelector |
| Runtime objetivo | Mirai / Got (`uzu`), arm64 |

## Arquitectura y entrenamiento

No se dispone de descripción detallada de la arquitectura base de Glimmer 1.5 30B XS en la información proporcionada. El checkpoint publicado es una versión cuantizada con codificación Tail-Biting Trellis que reduce los pesos a 6,5 GB, acompañada de un módulo especulador DFlash2 de 851 MB con CandidateSelector para acelerar la decodificación.

El proceso de entrenamiento reportado consiste en una optimización por refuerzo (RL) combinada con una fusión de vectores de tarea denominada `klv2_plus_t1bv2s8` ("Full-Context KL-v2 + Track 1B-v2 S8 task-vector merge"). No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF o DPO. El resultado declarado es una mejora de 3,84 pp sobre la iteración RL previa en Nebula 2-seed `dev-400`.

## Capacidades

- Generación de texto y razonamiento: el checkpoint se evalúa en el conjunto Nebula 2-seed `dev-400` con un 81,92% de acierto.
- Ejecución de tareas de escritorio: la model card cita 0,97 s/tarea en seis tareas reales de escritorio Mac, lo que implica soporte de agentes o ejecución multi-paso orientada a acciones.
- Decodificación especulativa: incluye DFlash2 (851 MB) y CandidateSelector para acelerar la generación.
- Ejecución on-device: optimizado para el runtime Mirai/Got (`uzu`) en arm64 (probado en Apple M5 Pro).
- Tool calling / function calling: no disponible.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Asistentes de escritorio locales en macOS: el modelo está diseñado para ejecutarse en dispositivo con el runtime `uzu` (arm64) y se ha medido en tareas reales de escritorio Mac a 0,97 s/tarea, lo que lo hace adecuado para automatización de acciones en el sistema operativo sin depender de la nube.
- Automatización de flujos de trabajo en portátiles Apple Silicon: con ~114 tok/s en un Apple M5 Pro sobre `mirai-mixture-fast`, permite generar respuestas interactivas en local para agentes personales o scripts de productividad.
- Prototipado de agentes con presupuesto de memoria reducido: al ocupar 6,5 GB de pesos cuantizados más 851 MB de especulador, encaja en equipos con 16-32 GB de memoria unificada donde un modelo BF16 de 60 GB no cabría.
- Evaluación de técnicas de RL y fusión de vectores de tarea: el checkpoint `klv2_plus_t1bv2s8` sirve como referencia reproducible para comparar iteraciones RL sobre Glimmer 1.5 30B XS (81,92% frente a 83,59% del BF16).
- Investigación en decodificación especulativa: la inclusión de DFlash2 y CandidateSelector permite estudiar el compromiso entre velocidad (~114 tok/s) y precisión en hardware de consumo.
- Despliegue de inferencia privada sin conexión: al ejecutarse completamente en local con safetensors y el runtime `uzu`, es apto para entornos con requisitos de privacidad donde no se puede enviar datos a servicios externos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| Nebula 2-seed `dev-400` | 81,92% (639/780) | +3,84 pp sobre la iteración RL previa; a 1,67 pp del BF16 de 60 GB (83,59%) |
| Velocidad en Apple M5 Pro (`uzu` arm64, `mirai-mixture-fast`) | ~114 tok/s | — |
| Latencia en tareas de escritorio Mac (6 tareas reales) | 0,97 s/tarea | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 6,5 GB de pesos cuantizados más 851 MB del especulador DFlash2, es decir, aproximadamente 7,4 GB de artefactos; el consumo real de memoria en ejecución no está disponible.
- GPU recomendadas: el único hardware de referencia citado es Apple M5 Pro (arm64) con el runtime `uzu`; no se indican GPUs NVIDIA o AMD compatibles.
- Cabe en GPU de consumo: sí, por tamaño de pesos (7,4 GB) cabría en GPUs de 8-12 GB, aunque no se ha validado con el runtime `uzu` en esos entornos según la información disponible.
- Opciones de despliegue: runtime Mirai/Got (`uzu`) en arm64; no se menciona soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ~114 tok/s en Apple M5 Pro sobre `mirai-mixture-fast` y 0,97 s por tarea en seis tareas de escritorio Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-XS-RL | ~30B nominales (2.244.176.848 en pesos publicados) | No disponible | 81,92% en Nebula 2-seed `dev-400` | other | Hugging Face (rgup) |
| Glimmer 1.5 30B XS BF16 (referencia citada) | ~30B nominales | No disponible | 83,59% en Nebula 2-seed `dev-400` | No disponible | No disponible en la información |
| Iteración RL previa de Glimmer 1.5 30B XS | ~30B nominales | No disponible | 78,08% implícito (81,92% - 3,84 pp) | No disponible | No disponible en la información |

No se han identificado modelos comparables externos en la información proporcionada.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos ni evaluación de seguridad; el riesgo de alucinación en tareas abiertas no está cuantificado.
- La longitud de contexto no está publicada, lo que impide evaluar su idoneidad para conversaciones o documentos largos.
- No se especifican los idiomas soportados; no hay evidencia de rendimiento en castellano.
- La licencia es "other" sin términos publicados en la información disponible: es imprescindible revisar el texto completo de la licencia antes de cualquier uso comercial.
- El rendimiento se ha medido en un único conjunto (Nebula 2-seed `dev-400`) y en hardware Apple M5 Pro; no hay validación independiente ni en otros entornos.
- El modelo depende del runtime Mirai/Got (`uzu`) en arm64; no se documenta compatibilidad con stacks de inferencia estándar como vLLM, llama.cpp u Ollama.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y los metadatos del Hub (2.244.176.848 parámetros) no coinciden con el tamaño nominal de 30B del nombre, lo que sugiere que los tensores publicados corresponden a la versión cuantizada.
- La cuantización Tail-Biting Trellis implica una pérdida de precisión respecto al BF16 (1,67 pp en el benchmark citado); en tareas sensibles puede ampliarse la brecha.

## Enlaces

- Hugging Face: https://huggingface.co/rgup/Muse-Glimmer-1.5-30B-XS-RL
