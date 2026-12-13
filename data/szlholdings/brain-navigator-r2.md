# SZLHOLDINGS/brain-navigator-r2

## Resumen

brain-navigator-r2 es un adaptador LoRA de tipo PEFT construido sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por SZLHOLDINGS dentro de su familia de modelos denominada Ñan (línea I5). El modelo está orientado a tareas de agente gobernado y recuperación de información (retrieval), con etiquetas declaradas como governed-agent, retrieval y brain-navigator. No se trata de un modelo de propósito general entrenado desde cero, sino de un ajuste fino de bajo rango sobre un transformer denso de aproximadamente 752 millones de parámetros.

El interés de esta ficha es doble. Por un lado, documenta un adaptador pequeño que cabe en hardware de consumo y que puede integrarse en pipelines de recuperación aumentada. Por otro lado, su model card es un ejemplo poco habitual de divulgación honesta de resultados: declara explícitamente que la puerta de evaluación held-out falló (2/5) y que los benchmarks estándar no se han ejecutado. Esa transparencia es relevante para quien evalúe el modelo, porque impide confundir los resultados internos del autor con validación independiente.

La información disponible es limitada: no se detallan idiomas soportados, composición del dataset de entrenamiento ni longitud de contexto específica del adaptador. Todos los datos que faltan se marcan como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.5-0.8B) con adaptador LoRA/PEFT |
| Parametros totales | 752.393.024 (según safetensors del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors del adaptador; no se listan GGUF ni otras variantes) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base se distribuye por separado |
| Libreria | peft (entrenado con Unsloth según tags) |
| Tamano del repo | 6,1 GB |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Relacion con el base | adapter |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) sobre Qwen/Qwen3.5-0.8B, un transformer denso de aproximadamente 0,8 mil millones de parámetros. El adaptador se distribuye en formato PEFT y requiere cargar el modelo base por separado. Los tags del repositorio indican que el entrenamiento se realizó con Unsloth, una biblioteca de optimización de fine-tuning que reduce el uso de memoria y acelera el entrenamiento de adaptadores LoRA. No se especifica el rango del adaptador, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La model card incluye una estructura de "evidence lattice" que documenta el estado de cada tipo de evidencia: licencia presente, modelo base presente, datos de entrenamiento presentes, evaluación presente, firma ausente (GAP), puerta held-out fallida (FAIL) y benchmarks estándar no ejecutados (NOT_RUN). También referencia un repositorio GitHub (szl-holdings/szl-forge) con un commit fijado. No se detalla ninguna innovación arquitectónica propia más allá del ajuste LoRA; las capacidades de atención y contexto dependen íntegramente del modelo base.

## Capacidades

- Generación de texto conversacional en formato text-generation, heredada del modelo base Qwen3.5-0.8B.
- Recuperación de información orientada a tareas de retrieval: el autor declara una tasa de acierto del 100% (5/5) en la prueba interna "retrieval hit (named-N)".
- Capacidad de abstención: el autor declara una tasa de acierto del 100% (6/6) en la prueba interna "abstain (named-N)", es decir, el modelo sería capaz de no responder cuando la información no está disponible.
- Orientación a agentes gobernados (governed-agent), según los tags del repositorio; no se detalla el mecanismo concreto de gobernanza.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y planificación de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible; no se declaran en la información proporcionada.

## Casos de uso

- Recuperación aumentada en bases de conocimiento internas: el adaptador está entrenado específicamente para tareas de retrieval y puede integrarse en un pipeline RAG para localizar documentos o entradas concretas a partir de consultas en lenguaje natural, aprovechando su orientación declarada a la recuperación.
- Sistemas de respuesta con abstención controlada: dado que el autor declara una prueba interna de abstención con resultado 6/6, el modelo es candidato para asistentes que deban responder "no lo sé" en lugar de inventar cuando la evidencia recuperada es insuficiente.
- Agentes gobernados con trazabilidad: los tags governed-agent y la estructura de recibos (receipts) del repositorio sugieren un uso en flujos donde cada acción del agente debe quedar registrada y verificable, por ejemplo en entornos corporativos con requisitos de auditoría.
- Clasificación y enrutamiento de consultas: un modelo de 0,8 mil millones de parámetros puede desplegarse como clasificador o enrutador ligero que decida qué herramienta o base de datos consultar antes de invocar un modelo mayor.
- Prototipado rápido en hardware de consumo: al ser un adaptador sobre un modelo de menos de mil millones de parámetros, permite experimentar con fine-tuning y despliegue local en una sola GPU de gama media o incluso en CPU con cuantización, sin depender de infraestructura cloud.
- Extracción de campos estructurados en documentos: en combinación con un recuperador, el modelo puede extraer entidades nombradas o valores concretos de fragmentos de texto, un escenario coherente con la prueba "named-N" declarada por el autor.
- Evaluación de pipelines de gobernanza: sirve como banco de pruebas para validar mecanismos de abstención y de registro de evidencia en sistemas de agentes, dado que su model card documenta explícitamente los fallos de la puerta held-out.

## Benchmarks y rendimiento

Los únicos datos disponibles son los declarados por el autor en el model-index de la model card. No son resultados verificados de forma independiente y las muestras son muy pequeñas (n entre 5 y 6).

| Prueba | Conjunto | Metrica | Resultado | Verificado |
|---|---|---|---|---|
| retrieval hit (named-N) | SZL retrieval hit (named-N) (n=5) | pass_rate | 1,0 (5/5) | No |
| abstain (named-N) | SZL abstain (named-N) (n=6) | pass_rate | 1,0 (6/6) | No |
| canonical held-out gate | SZL canonical held-out gate (n=5) | pass_rate | 0,4 (2/5) | No |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; la propia model card indica "standard_benchmarks: NOT_RUN".

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 752 millones de parámetros, en precisión FP16 requiere alrededor de 1,5 GB solo para los pesos, más el overhead de activaciones y caché KV; en cuantización de 8 bits bajaría a unos 0,8 GB y en 4 bits a unos 0,4 GB. Estas cifras son estimaciones a partir del número de parámetros, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente para FP16 con contexto moderado; una RTX 3060, RTX 4060 o superior resulta holgada. Para entrenamiento o fine-tuning del adaptador, se recomienda una RTX 4090 o una A100/H100 si se trabaja con lotes grandes.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4070 y superiores; también en GPUs integradas con suficiente memoria compartida, aunque con latencia mayor.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base Qwen/Qwen3.5-0.8B y aplicar el adaptador. Es compatible con librerías que soportan PEFT, como Transformers con peft, vLLM (con soporte de adaptadores LoRA) y TGI. Para llama.cpp u Ollama sería necesario fusionar el adaptador con el base y convertir a GGUF, un proceso no documentado por el autor.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables publicados para este adaptador. La comparación se limita a características estructurales.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| brain-navigator-r2 | ~752 M (adaptador sobre Qwen3.5-0.8B) | No disponible | Apache 2.0 | Retrieval y agente gobernado |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | No disponible en esta ficha | Apache 2.0 | Modelo generalista |
| Adaptadores LoRA similares de la comunidad | Variable (depende del base) | Heredado del base | Variable | Fine-tuning específico de tarea |

No se conocen alternativas directamente comparables en la misma categoría (adaptadores de retrieval sobre Qwen3.5-0.8B) con datos públicos de rendimiento; por tanto, la comparativa de rendimiento se marca como no disponible.

## Limitaciones y advertencias

- La puerta de evaluación held-out falló con un resultado de 2/5 (40%), según declara el propio autor; esto indica que la generalización a datos no vistos no está demostrada.
- Los benchmarks estándar no se han ejecutado (NOT_RUN), por lo que no existe evidencia de rendimiento en tareas generales como MMLU, HumanEval o GSM8K.
- Las pruebas declaradas tienen muestras muy pequeñas (n=5 y n=6) y no están verificadas de forma independiente; un 5/5 o 6/6 en cinco o seis casos no es estadísticamente significativo.
- La evidencia de firma criptográfica está ausente (SIGNED: GAP), lo que impide verificar la integridad de los artefactos publicados.
- No se declaran idiomas soportados; el comportamiento multilingüe es incierto y depende del modelo base.
- No se detalla el dataset de entrenamiento ni el número de tokens, lo que dificulta evaluar sesgos y cobertura.
- Riesgo de alucinación: inherente a los modelos de 0,8 mil millones de parámetros; la prueba de abstención declarada no garantiza un comportamiento fiable en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-0.8B tiene su propia licencia que debe respetarse al redistribuir o desplegar.
- El estado del repositorio se describe como "HUB_PR_UNMERGED" y la visibilidad como privada en la lectura en vivo de la model card, lo que puede afectar a la disponibilidad y estabilidad del artefacto.
- Al ser un adaptador, cualquier uso en producción requiere gestionar conjuntamente el modelo base y el adaptador, con el coste de almacenamiento y carga asociado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2
- Revisión concreta referenciada: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2/tree/e92af1cdf7c9faf7f375dccf68e366a2da906e8b
- Informe de evaluación: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2/blob/e92af1cdf7c9faf7f375dccf68e366a2da906e8b/eval_report.json
- Recibo de fusión: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2/blob/e92af1cdf7c9faf7f375dccf68e366a2da906e8b/merge_receipt.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio GitHub de origen: szl-holdings/szl-forge (commit fijado a6b58f623185, según la model card)
- Banner del repositorio: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2/resolve/main/assets/banner.svg
