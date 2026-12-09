# nextgenaimx/osadia-3.5b-core

## Resumen

OSADÍA 3.5B Core es un modelo de generación de texto desarrollado por Next Gen AI Mexico (The Data Factory México), presentado como un entrenamiento desde cero sobre una arquitectura propia denominada Axiom 5-Pillar Neural Core. El autor declara explícitamente que no deriva de Qwen, Llama ni Gemma, y que requiere código nativo (`trust_remote_code=True`) para su ejecución correcta. Está orientado a un caso de uso de "IA soberana" con foco declarado en español mexicano y latinoamericano, además de inglés.

El modelo se distribuye bajo la licencia Sovereign Open Community License 1.0 (SOCL-1.0) y un repositorio de 13,8 GB. La model card presenta una discrepancia relevante: el nombre del modelo indica 3.5B, pero las dimensiones declaradas en la ficha técnica suman 2.058.981.376 parámetros (2,06B), con 24 capas, dimensión oculta 2048, 16 cabezas de consulta y 4 de clave/valor, y una ventana de contexto de 16.384 tokens.

La relevancia del modelo es limitada por su adopción: 23 descargas y 0 likes en el momento de la consulta, y ausencia total de benchmarks publicados. La propuesta técnica (cinco mecanismos propietarios que incluyen memoria episódica/semántica/procedimental y un bucle de razonamiento reflexivo) resulta interesante sobre el papel, pero no está respaldada por resultados medibles en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OSADIAForCausalLM (Axiom 5-Pillar Neural Core), transformer causal con mecanismos propietarios |
| Parametros totales | 2.058.981.376 (2,06B) segun la model card; el nombre comercial indica 3.5B |
| Parametros activos | 2,06B declarados como activos; la model card menciona Mixture-of-Experts (DEC) sin detallar el reparto total/activo |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (incluye dialecto regional mexicano declarado), en |
| Licencia | Sovereign Open Community License 1.0 (SOCL-1.0), licencia "other" |
| Formato de pesos | no disponible (repo de 13,8 GB; requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura declarada es un transformer causal con cinco mecanismos propietarios: Temporal Positional Weave (modulación dinámica de RoPE orientada a expansión de contexto), Orthogonal Memory Stream (separación de memoria en tres carriles: episódica, semántica y procedimental), Structural Retrieval Embeddings (recuperación latente integrada en las matrices de atención query-key), Dynamic Expert Coherence (mezcla de expertos con firmas de afinidad y regularización) y Reflective Reasoning Loop (pasada de verificación de confianza previa a la salida). Las dimensiones indicadas son 2048 de dimensión oculta, 24 capas, 16 cabezas de consulta y 4 de clave/valor, FFN de 4096 y vocabulario de 65.536 tokens.

El entrenamiento se presenta como pretraining desde cero, sin pesos base externos, sobre el corpus "The Data Factory Cleanroom Corpus" con 7,004 billones de tokens certificados según el autor. No se especifica la composición del dataset, la proporción de tokens por idioma, ni si hubo fases de ajuste supervisado, RLHF o DPO. Tampoco se detalla el hardware de entrenamiento ni la metodología de evaluación. La afirmación de "7.004T tokens" no es verificable con la información disponible y resulta atípica para un modelo de 2B parámetros.

## Capacidades

- Generación de texto en español e inglés, con foco declarado en español mexicano y variantes regionales latinoamericanas.
- Razonamiento autoregresivo con un mecanismo declarado de verificación de confianza previa a la salida (Reflective Reasoning Loop).
- Memoria segmentada en tres carriles (episódica, semántica, procedimental), según la arquitectura declarada.
- Recuperación latente integrada en la atención (Structural Retrieval Embeddings).
- Uso de contexto de hasta 16.384 tokens.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente.
- Visión, audio o modo thinking: no disponibles.

## Casos de uso

- Generación de texto en español mexicano para contenidos de marketing, atención al cliente o documentación localizada, aprovechando el vocabulario de 65.536 tokens con cobertura declarada de dialectos regionales.
- Procesamiento de documentos de longitud media (hasta 16.384 tokens) como contratos, informes o expedientes, con extracción y resumen en castellano.
- Asistentes conversacionales multi-turno en entornos con requisito de residencia de datos en México o Latinoamérica, dado el enfoque de "IA soberana" del proyecto.
- Prototipado e investigación sobre arquitecturas alternativas a los transformers estándar, útil para equipos que quieran estudiar mecanismos de memoria segmentada o atención con recuperación latente.
- Clasificación y etiquetado de texto en español para pipelines de datos, con la cautela de que no hay benchmarks que validen su calidad frente a modelos consolidados.
- Generación de borradores de código o texto técnico en inglés, solo si se valida empíricamente su rendimiento, ya que no hay evidencia publicada de capacidad de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 4,1 GB solo para pesos (2,06B parámetros), más overhead de activaciones y caché KV; en la práctica, entre 6 y 10 GB según longitud de contexto.
- En cuantización de 8 bits: alrededor de 2 GB para pesos; en 4 bits, alrededor de 1 GB, aunque no se documentan formatos de cuantización soportados.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090 en precisión completa, siempre que el código nativo (`trust_remote_code=True`) funcione correctamente.
- Despliegue: la model card solo documenta `transformers` con `trust_remote_code=True`. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el autor advierte que los kernels genéricos "estropean la inferencia" sin las capas Axiom nativas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Benchmarks publicados | Disponibilidad |
|---|---|---|---|---|---|
| OSADÍA 3.5B Core | 2,06B (nombre comercial 3.5B) | 16.384 | SOCL-1.0 (other) | No | Hugging Face, requiere código nativo |
| Qwen2.5-3B | 3,09B | 32.768 | Apache 2.0 | Sí | Hugging Face, ecosistema amplio (vLLM, llama.cpp, Ollama) |
| Llama 3.2 3B | 3,21B | 131.072 | Llama 3.2 Community License | Sí | Hugging Face, ecosistema amplio |
| Gemma 2 2B | 2,61B | 8.192 | Gemma Terms of Use | Sí | Hugging Face, ecosistema amplio |

La comparativa se basa en datos públicos de los modelos alternativos; para OSADÍA no hay métricas de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia verificable de calidad en MMLU, HumanEval, GSM8K ni tareas estándar.
- Discrepancia entre el nombre comercial (3.5B) y los parámetros declarados (2,06B), lo que genera dudas sobre la ficha técnica.
- La afirmación de 7,004 billones de tokens de entrenamiento no es verificable y es atípica para un modelo de este tamaño.
- Requiere `trust_remote_code=True` y ejecución de código del autor; esto implica un riesgo de seguridad en producción y limita el despliegue a `transformers` (sin soporte confirmado en vLLM, llama.cpp u Ollama).
- El autor advierte que los motores de inferencia genéricos producen resultados incorrectos, lo que reduce la portabilidad y complica el despliegue estándar.
- Riesgo de alucinación no cuantificado; el mecanismo Reflective Reasoning Loop se presenta como mitigación, pero sin evidencia empírica.
- Idiomas limitados a español e inglés; no se documenta cobertura de otras lenguas.
- Licencia SOCL-1.0 de tipo "other": es necesario revisar el archivo LICENSE.md antes de cualquier uso comercial, ya que las condiciones no son estándar.
- Adopción mínima (23 descargas, 0 likes) y creado en noviembre de 2026: sin comunidad ni soporte contrastado.
- Sin información sobre sesgos, composición del dataset de entrenamiento ni procesos de alineación.

## Enlaces

- Hugging Face: https://huggingface.co/nextgenaimx/osadia-3.5b-core
- Dataset declarado: https://huggingface.co/datasets/NextGenAiMX/The-Data-Factory-Cleanroom-Corpus
- Licencia (referenciada en la model card): LICENSE.md dentro del repositorio de Hugging Face
- Paper, blog, repositorio o demo adicionales: no disponible
