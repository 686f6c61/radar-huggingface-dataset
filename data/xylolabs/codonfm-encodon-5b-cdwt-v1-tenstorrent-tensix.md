# Xylolabs/CodonFM-Encodon-5B-CDWT-v1-Tenstorrent-Tensix

## Resumen

CodonFM-Encodon-5B-CDWT-v1-Tenstorrent-Tensix es una versión cuantizada del modelo genómico nvidia/CodonFM-Encodon-5B-CDWT-v1, publicada por Xylolabs para su ejecución sobre aceleradores Tenstorrent con arquitectura Tensix (tt-metal/ttnn). El modelo original es un codificador transformer de tipo masked language model (fill-mask) especializado en secuencias de codones, con 24 capas, dimensión oculta de 4096, 32 cabezas de atención, FFN de 16384 y un vocabulario reducido de 69 codones. Esta variante no altera la arquitectura ni el entrenamiento: reempaqueta los pesos lineales en formatos de coma flotante por bloques (block-floating-point) nativos del hardware Tensix.

La relevancia de esta ficha es doble. Por un lado, documenta un caso concreto de portabilidad de un modelo biológico a hardware alternativo a GPU (Tenstorrent), un área de creciente interés para despliegues de inferencia con restricciones de coste energético. Por otro lado, cuantifica con precisión el impacto de la cuantización: el autor reporta que tanto la variante bfp8 como la bfp4 conservan el 100% de acuerdo top-1 frente a la referencia FP32 en la tarea de predicción de codones enmascarados, con divergencias KL del orden de 1e-8 y 3e-7 respectivamente.

El modelo está pensado para tareas de enmascaramiento y predicción de codones en pipelines de genómica computacional, no para generación de texto libre ni para conversación. Se distribuye bajo la NVIDIA Open Model License, la misma del modelo base, y requiere herramientas específicas (tt-metal) para aprovechar los formatos bfloat8_b y bfloat4_b en los que están almacenados los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (masked language model) con RoPE, 24 capas |
| Parametros totales | 5B (aproximado, segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (bfp8) y bfloat4_b (bfp4) en capas lineales; FP32 en embeddings, layer norms, biases, frecuencias rotatorias y proyeccion de salida de 69 codones; cls.0 en bfloat8_b |
| Idiomas soportados | no disponible (modelo de secuencias biologicas, no de lenguaje natural) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | safetensors (BF16 almacenando valores en la rejilla bfloat8_b / bfloat4_b) |

## Arquitectura y entrenamiento

La arquitectura es un codificador transformer de 24 capas con atención RoPE, dimensión oculta d=4096, 32 cabezas de atención, FFN de 16384 y vocabulario de 69 codones. Se trata de un modelo de tipo masked language modeling: recibe una secuencia de codones con posiciones enmascaradas y predice el codón correcto en cada máscara. La proyección de salida MLM (69 clases) permanece en FP32, mientras que la proyección densa intermedia (model.cls.0.weight) se cuantiza a bfloat8_b en ambas carpetas.

El entrenamiento original corresponde a nvidia/CodonFM-Encodon-5B-CDWT-v1; esta ficha no dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La innovación técnica de esta variante es exclusivamente de cuantización: los pesos lineales se han convertido mediante técnicas de cuantización post-entrenamiento basadas en Hessian (Hessian OBS con descenso por coordenadas para bfp8, y OBS con exponente expandido más descenso por coordenadas sobre la Hessiana completa para bfp4). Los tensores resultantes son idempotentes bajo el empaquetado de tt-metal, lo que garantiza que el hardware no introduce error adicional al cargarlos.

## Capacidades

- Predicción de codones enmascarados (fill-mask) sobre secuencias genómicas.
- Representaciones contextuales de secuencias de codones para tareas downstream (clasificación, anotación, búsqueda de similitud).
- Extracción de embeddings ocultos con alta fidelidad respecto al modelo FP32 (coseno de 1.000000 en bfp8 y 0.999998 en bfp4).
- Inferencia sobre aceleradores Tenstorrent Tensix mediante tt-metal/ttnn.
- No soporta generación de texto libre, tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de capacidades multilingües ni de visión, audio o thinking mode.

## Casos de uso

- Anotación de genomas: el modelo predice codones enmascarados en regiones de interés, útil para pipelines de anotación funcional donde se requiere alta fidelidad respecto al modelo original.
- Detección de variantes: comparar las distribuciones predichas por el modelo en secuencias de referencia y variantes permite priorizar mutaciones con efecto sobre el contexto de codones.
- Búsqueda de similitud de secuencias: extraer embeddings ocultos (coseno 0.999998 frente a FP32 en bfp4) para indexar y recuperar secuencias genómicas relacionadas.
- Despliegue en hardware Tenstorrent: organizaciones con aceleradores Tensix pueden ejecutar un modelo biológico de 5B sin depender de GPU NVIDIA, aprovechando los formatos bfloat8_b y bfloat4_b nativos.
- Investigación en genómica computacional: servir como base para fine-tuning sobre tareas específicas (clasificación de codones, predicción de estructura) manteniendo la fidelidad del encoder original.
- Evaluación comparativa de cuantización: el par bfp8/bfp4 con métricas KL y acuerdo top-1 publicadas sirve como caso de estudio reproducible para metodologías de cuantización post-entrenamiento en dominios científicos.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización frente a la referencia FP32, no benchmarks de tareas genómicas estándar:

| Metrica | bfp8 | bfp4 |
|---|---:|---:|
| KL de codones enmascarados vs FP32 | 1.03e-08 | 3.39e-07 |
| Acuerdo top-1 | 100.00% | 100.00% |
| Coseno de estados ocultos | 1.000000 | 0.999998 |
| Tamano almacenado | 9.71 GB | 9.71 GB |

No se han publicado resultados de benchmarks de tareas genómicas (por ejemplo, precisión en predicción de codones sobre conjuntos de test) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el modelo está empaquetado para aceleradores Tenstorrent Tensix, no para GPU convencional.
- Tamano del repositorio: 19.4 GB (incluye ambas carpetas bfp8 y bfp4, cada una de 9.71 GB).
- GPU recomendadas: no disponible; el formato de pesos (bfloat8_b/bfloat4_b idempotente bajo tt-metal) está pensado para hardware Tensix.
- Compatibilidad con GPU de consumo: no disponible; se requeriría conversión previa a formatos estándar (BF16/FP16/GGUF) para su uso en GPU.
- Opciones de despliegue: tt-metal/ttnn sobre Tenstorrent; la librería declarada es transformers, pero los pesos requieren el empaquetado Tensix para su uso nativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/CodonFM-Encodon-5B-CDWT-v1-Tenstorrent-Tensix | 5B | no disponible | bfloat8_b / bfloat4_b | NVIDIA Open Model License | Tenstorrent Tensix |
| nvidia/CodonFM-Encodon-5B-CDWT-v1 | 5B | no disponible | FP32/BF16 (original) | NVIDIA Open Model License | GPU NVIDIA |
| Otros modelos genomicos de 5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa se limita al modelo base, ya que no se dispone de información sobre alternativas genómicas de tamaño comparable en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo especializado en secuencias de codones; no es un modelo de lenguaje natural y no debe usarse para generación de texto, chat ni tareas de código.
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento en especies o regiones genómicas poco representadas.
- Riesgo de alucinación: en un modelo fill-mask, el riesgo se traduce en predicciones de codones incorrectas con alta confianza; debe validarse con métricas biológicas antes de uso clínico o productivo.
- La cuantización bfp4 introduce una divergencia KL de 3.39e-07 frente a FP32; aunque el acuerdo top-1 es del 100%, tareas sensibles pueden requerir la variante bfp8 o el modelo original.
- Los pesos están empaquetados para tt-metal; su uso fuera de hardware Tenstorrent requiere conversión y puede no ser directo.
- Licencia NVIDIA Open Model License: revisar las condiciones de uso comercial y las restricciones específicas antes de desplegar en producción.
- No se dispone de información sobre longitud de contexto máxima soportada, lo que limita la planificación de pipelines con secuencias largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/CodonFM-Encodon-5B-CDWT-v1-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/CodonFM-Encodon-5B-CDWT-v1
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Repositorio de la herramienta de cuantización (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
