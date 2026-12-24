# OpenPhysLab/SmolRUA-Omni-2B-SFT

## Resumen

SmolRUA-Omni-2B-SFT es un ajuste supervisado (SFT) del modelo multimodal LiquidAI/LFM3-Omni-2B, publicado por OpenPhysLab y orientado a robótica y manipulación visomotora. El checkpoint corresponde al paso 10.674 del entrenamiento y está evaluado sobre el conjunto de referencia LIBERO, donde obtiene 1.695/2.000 (84,75 %) en la configuración estándar.

El modelo conserva la arquitectura LFM3 Omni (identificador de arquitectura `lfm3_omni` en el Hub) con 2.166.928.384 parámetros de pesos en el repositorio (unos 2,17 B), y se distribuye en formato safetensors con código personalizado (`custom_code`), además de los archivos de tokenizador y procesador necesarios para su carga. El tamaño total del repositorio es de 4,5 GB.

Su relevancia actual es doble: por un lado, aporta un punto de partida abierto para agentes robóticos que combinan entrada visual y textual en tareas de manipulación; por otro, documenta de forma transparente el detalle de su evaluación (incluidos los fallos de inferencia contabilizados como fallos), algo poco habitual en checkpoints publicados de robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 Omni (identificador `lfm3_omni`, familia Liquid AI; detalles internos no disponibles) |
| Parametros totales | 2.166.928.384 (aprox. 2,17 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0, etiqueta `other`) |
| Formato de pesos | safetensors, con `custom_code` y archivos de tokenizador y procesador |

Otros datos del Hub: pipeline declarado `robotics`, etiquetas `safetensors`, `lfm3_omni`, `robotics`, `libero`, `custom_code`, `region:us`; descargas 0 y 0 me gusta en el momento de la consulta; creado el 2026-12-24 y actualizado el mismo día.

## Arquitectura y entrenamiento

El checkpoint parte de LiquidAI/LFM3-Omni-2B, un modelo omni de unos 2,17 B de parámetros según los metadatos del repositorio. La model card del ajuste no detalla la arquitectura interna (tipo de bloques, mecanismo de atención, capas ni dimensionalidad), por lo que cualquier descripción más fina sería especulativa. Lo que sí consta es que el modelo consume visión y texto para la tarea de referencia: la propia model card indica que «the agent uses vision and text for this benchmark».

El entrenamiento consiste en un ajuste supervisado sobre el modelo base, exportado en el paso 10.674. La model card no publica volumen de tokens, composición del dataset, ni si hubo fases de RLHF o DPO; tampoco describe innovaciones técnicas añadidas por OpenPhysLab más allá de los pesos ajustados y la configuración de exportación, que difiere de la publicación original de Liquid AI. Un detalle relevante para reproducir la evaluación: el manifiesto de entrenamiento incluye 1.856 de los 2.000 estados iniciales de evaluación de LIBERO, es decir, existe solapamiento entre datos de entrenamiento y estados de evaluación.

## Capacidades

- Percepción visual: el checkpoint procesa imágenes junto con texto, requisito de LIBERO, y está etiquetado como pipeline de robótica.
- Control de agente visomotor: orientado a tareas de manipulación en entornos LIBERO (estándar y variantes Long, según la model card).
- Comprensión de instrucciones en lenguaje natural: la evaluación usa entrada textual además de visión.
- Generación de acciones para entornos de robótica simulada: es el uso declarado por la model card y el que respalda el resultado de 1.695/2.000.
- Razonamiento multi-paso y encadenamiento de acciones: no disponible de forma explícita en la información proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas del Hub figura como no disponible).
- Modo de razonamiento con etiquetas think, audio u otras modalidades: no disponible.

## Casos de uso

- Evaluación comparativa en LIBERO: usar el checkpoint como línea base reproducible con el arnés descrito en el dataset de rollouts, ajustando siempre al sesgo de solapamiento (1.856 de 2.000 estados iniciales están en el manifiesto de entrenamiento) al comparar con modelos entrenados solo sobre la partición oficial.
- Investigación en manipulación visomotora: partir de un modelo que ya maneja visión y texto para experimentar con variantes de tareas, instrucciones o currículos de datos sin entrenar desde cero un modelo omni de 2,17 B.
- Prototipado de agentes robóticos en simulación: integrar el modelo como política de alto nivel que, a partir de una imagen del entorno y una instrucción textual, produce la siguiente acción, antes de portar la lógica a un robot real.
- Dataset synthesis y destilación: generar rollouts adicionales en LIBERO para ampliar datasets de entrenamiento, dada la limitación de tamaño del checkpoint y su licencia redistribuible bajo términos de LFM Open License v1.0.
- Diagnóstico y control de calidad de pipelines: usar los fallos de inferencia observados en tres rollouts Long como caso de prueba para instrumentar el servidor de inferencia (detección de errores, reintentos y contabilización de fallos).
- Docencia y demostración técnica: sirve como ejemplo reproducible de SFT sobre modelo omni con exportación completa (pesos, tokenizador y procesador) en un repositorio de 4,5 GB, asequible en infraestructura de investigación.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado | Notas |
|---|---|---|---|
| LIBERO (evaluacion estandar) | conjunto de 2.000 tareas/estados | 1.695/2.000 (84,75 %) | Evaluacion completa tras un incidente previo del planificador; 3 rollouts Long con error de inferencia contabilizados como fallos |
| LIBERO Long | no desglosado | no disponible | La model card solo indica que tres rollouts Long terminaron con error de inferencia |

No se han publicado resultados de benchmarks en la informacion disponible más allá de LIBERO; no hay MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos. No se han inventado cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,17 B de parámetros, en fp16/bf16 se requiere aproximadamente 4,3 GB solo para pesos, más activaciones y KV cache; la model card no publica cifras.
- Cuantización: no se han publicado versiones cuantizadas (GGUF, AWQ, GPTQ) en la información disponible; la necesidad de `custom_code` complica el uso en runtimes que no soporten código remoto.
- GPU recomendadas: no disponible en la documentación; por tamaño, una GPU consumer con 8-16 GB de VRAM debería ser suficiente en precisión media, pero no hay medición publicada que lo confirme.
- Cabe en GPU consumer: probablemente sí por tamaño de parámetros; no confirmado por el autor.
- Opciones de despliegue: la model card no especifica; el repositorio incluye `custom_code` y etiqueta `transformers`, sin referencias a vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolRUA-Omni-2B-SFT | 2,17 B | no disponible | 84,75 % en LIBERO (2.000 muestras) | LFM Open License v1.0 | Hub (repo de 4,5 GB, 0 descargas) |
| LiquidAI/LFM3-Omni-2B | no disponible en la info | no disponible | no disponible | lfm1.0 (licencia del base) | Hub |
| Alternativas de robotica de ~2 B | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de datos del modelo base y del presente ajuste; no hay comparaciones cuantitativas publicadas frente a otros modelos de robótica.

## Limitaciones y advertencias

- Solapamiento entre entrenamiento y evaluación: 1.856 de los 2.000 estados iniciales de LIBERO figuran en el manifiesto de entrenamiento, de modo que el 84,75 % debe interpretarse con cautela y no como generalización a estados no vistos.
- Fallos de inferencia: la model card reconoce tres rollouts Long terminados con error de inferencia contabilizados como fallos y menciona un incidente previo del planificador; no se describe la causa raíz.
- Arquitectura no documentada: no hay detalle de contexto, tokenizador, capas ni mecanismo de atención, lo que dificulta estimar comportamiento a secuencias largas o coste en producción.
- Idiomas no declarados: el campo de idiomas está vacío en el Hub; no hay garantía de cobertura multilingüe.
- Licencia: LFM Open License v1.0 con términos de redistribución y uso (el repositorio incluye `LICENSE`); es imprescindible revisar las cláusulas de uso comercial antes de desplegarlo en producto.
- Código remoto: requiere `custom_code`, lo que implica ejecutar código del repositorio al cargar el modelo y limita la compatibilidad con servidores de inferencia genéricos.
- Sin benchmarks generalistas: no hay MMLU, HumanEval ni datos de alucinación; el modelo no está evaluado en tareas de texto o código.
- Adopción nula en el momento de la consulta: 0 descargas y 0 me gusta, sin ecosistema maduro de reportes de terceros.
- Sesgos y alucinación: no hay documentación específica; al tratarse de un modelo multimodal aplicado a robótica, los errores de percepción se traducen directamente en acciones erróneas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenPhysLab/SmolRUA-Omni-2B-SFT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Dataset de rollouts LIBERO: https://huggingface.co/datasets/OpenPhysLab/SmolRUA-Omni-2B-SFT-LIBERO
- Licencia: archivo LICENSE incluido en el repositorio del modelo (LFM Open License v1.0)
