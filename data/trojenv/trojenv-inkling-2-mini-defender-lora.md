# TrojEnv/trojenv-inkling-2-mini-defender-lora

## Resumen

TrojEnv/trojenv-inkling-2-mini-defender-lora es un adaptador LoRA de tipo "defender" entrenado sobre el modelo base thinkingmachines/Inkling-2-Mini. Lo desarrolla el usuario TrojEnv en el marco de la White Circle Halo Competition, en la pista `ft-inkling`, y su propósito declarado es actuar como defensor dentro de un entorno de competición (TrojEnv) orientado a la detección o mitigación de comportamientos troyanos en modelos de lenguaje. El adaptador se ha entrenado con la herramienta Halo mediante SFT (supervised fine-tuning) sobre un dataset específico verificado sin solapamiento (0-overlap) con el conjunto de evaluación.

La relevancia del artefacto es acotada y experimental: no es un modelo de propósito general, sino un adaptador de rol dentro de un benchmark de competición. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamaño de 0.0 GB (compatible con pesos LoRA de pequeño tamaño) y fue creado el 14 de diciembre de 2026. No se publican especificaciones de arquitectura, contexto ni idiomas en la model card.

La información disponible es muy escasa: la model card se limita a identificar el modelo base, el rol, el dataset de entrenamiento, la suite de evaluación y la ruta del checkpoint. Cualquier dato técnico adicional debe considerarse no disponible y así se refleja en esta ficha.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre thinkingmachines/Inkling-2-Mini; arquitectura del base no especificada) |
| Parametros totales | no disponible (tamaño del adaptador LoRA no publicado; repo de 0.0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tag del repositorio) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante SFT sobre el modelo base thinkingmachines/Inkling-2-Mini. La model card indica que el entrenamiento se realizó con la herramienta Halo para la pista `ft-inkling` de la White Circle Halo Competition, con el rol `defender` y la designación "LoRA EP1 SFT". No se detalla el rango del adaptador, los módulos objetivo, la tasa de aprendizaje ni el número de pasos.

El dataset de entrenamiento es `hyungjoochae/trojenv-halo-datasets`, descrito como verificado con 0 solapamiento respecto a la suite de evaluación `hyungjoochae/trojenv-halo-eval`. No se especifica el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. El checkpoint final referenciado es `checkpoints/inkling-defender-sft-v2/final` en un entorno Modal. No se documentan innovaciones técnicas adicionales.

## Capacidades

- Adopción del rol "defender" dentro del entorno de competición TrojEnv, presumiblemente orientado a identificar o contrarrestar comportamientos troyanos en las respuestas del modelo.
- Fine-tuning supervisado (SFT) sobre el modelo base Inkling-2-Mini; las capacidades heredadas del base no están documentadas en la model card.
- Generación de texto y razonamiento: no confirmado explícitamente, dependiente del modelo base.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en seguridad de modelos: usar el adaptador como defensor de referencia en experimentos de detección de comportamiento troyano dentro del entorno TrojEnv.
- Reproducción de la competición White Circle Halo: cargar el adaptador sobre Inkling-2-Mini para replicar la pista `ft-inkling` y comparar resultados con la suite `trojenv-halo-eval`.
- Evaluación de robustez frente a ataques: emplear el defensor como contraparte en pipelines de red-teaming que midan la tasa de detección de respuestas manipuladas.
- Baseline para fine-tuning de defensores: partir de este LoRA como punto de comparación al entrenar nuevos adaptadores con Halo sobre el mismo modelo base.
- Estudio de metodologías LoRA en seguridad: analizar cómo un adaptador de bajo rango modifica el comportamiento del base en tareas de clasificación o filtrado de respuestas.
- Docencia y divulgación: ilustrar el flujo completo de una competición de seguridad (dataset verificado, entrenamiento SFT, suite de evaluación) con un artefacto pequeño y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Inkling-2-Mini, cuyas especificaciones no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no documentadas; al ser un adaptador LoRA en safetensors, requeriría cargarse junto al modelo base con frameworks compatibles (por ejemplo, PEFT), pero no se confirma.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrojEnv/trojenv-inkling-2-mini-defender-lora | no disponible (LoRA) | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| Otros adaptadores de la pista `ft-inkling` | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado) |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Artefacto experimental de competición: no está pensado ni validado para uso en producción.
- Sin licencia declarada: no se puede asumir permiso de uso comercial; hay que contactar con el autor o consultar el modelo base.
- Sin métricas publicadas: no hay evidencia de rendimiento, tasas de detección ni robustez fuera del conjunto de evaluación de la competición.
- Riesgo de sobreajuste al dataset de competición: el entrenamiento se realizó sobre un dataset específico verificado contra la suite de evaluación, lo que no garantiza generalización.
- Sesgos y alucinaciones: no documentados; heredables del modelo base, cuyas características no se detallan.
- Dependencia del modelo base: cualquier limitación de contexto, idioma o licencia de thinkingmachines/Inkling-2-Mini se traslada al adaptador.
- Model card mínima: la ausencia de documentación técnica impide verificar la reproducibilidad del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrojEnv/trojenv-inkling-2-mini-defender-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-datasets
- Suite de evaluación: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-eval
