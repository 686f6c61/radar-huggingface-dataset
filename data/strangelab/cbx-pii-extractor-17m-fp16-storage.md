# strangelab/cbx-pii-extractor-17m-fp16-storage

## Resumen

El modelo `strangelab/cbx-pii-extractor-17m-fp16-storage` es una conversión de almacenamiento del modelo CobuildX 17M PII extractor, desarrollado por CobuildX-AI y republicado por el usuario strangelab. Se trata de un modelo de clasificación de tokens (token-classification) especializado en la detección y redacción de información personal identificable (PII) en textos en inglés. Su propósito es identificar entidades sensibles como correos electrónicos, nombres o números de teléfono para permitir su anonimización automática en pipelines de privacidad.

La arquitectura subyacente es ModernBERT, concretamente una inicialización sobre el encoder Ettin 17M. El modelo cuenta con 16.806.949 parámetros totales (aproximadamente 17M) y está diseñado para ejecutarse en CPU con requisitos de memoria muy reducidos. Esta versión concreta reduce el peso de descarga de 67,2 MB a 33,6 MB mediante conversión a FP16 para almacenamiento, aunque el cargador verificado copia los pesos a parámetros FP32 durante la inferencia.

La relevancia de este modelo radica en su tamaño extremadamente compacto, que lo hace adecuado para despliegues en entornos con recursos limitados, procesamiento local y aplicaciones de privacidad donde la latencia y el coste computacional son críticos. No obstante, la propia model card advierte que el modelo base solo cubrió 284 de las 422 anotaciones obligatorias en un panel de verificación de 30 documentos, por lo que requiere revisión humana para decisiones de redacción que exijan cobertura completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), inicializado desde Ettin 17M |
| Parametros totales | 16.806.949 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos almacenados en FP16; el cargador los copia a FP32 para inferencia |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, una arquitectura de encoder transformer optimizada para eficiencia computacional y procesamiento de secuencias. Parte del encoder Ettin 17M (jhu-clsp/ettin-encoder-17m) como inicialización, sobre el que se ha realizado un ajuste fino para la tarea de clasificación de tokens orientada a detección de PII. El modelo base es CobuildX 17M v0.2 (CobuildX-AI/cbx-pii-extractor-17M).

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card indica que los datos de entrada y los documentos de benchmark son independientes de esta release de pesos. La conversión realizada por strangelab es puramente de almacenamiento: transforma los pesos a FP16 para reducir el tamaño de descarga, preservando todos los spans de caracteres predichos en 30 documentos públicos de RedactionBench.

## Capacidades

- Detección y clasificación de información personal identificable (PII) en texto en inglés mediante etiquetado de tokens.
- Redacción automática de entidades sensibles: la clase `PIIExtractor` expone un método `redact()` que sustituye los spans detectados.
- Procesamiento en CPU con requisitos de memoria mínimos, adecuado para entornos sin GPU.
- Inferencia de baja latencia gracias a su tamaño de 17M parámetros.
- Soporte de despliegue local mediante la librería `transformers` y el script `pii.py` del publicador original.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Anonimización de registros de atención al cliente: el modelo puede procesar transcripciones o tickets en inglés para detectar y redactar correos, nombres y teléfonos antes de almacenarlos o compartirlos con terceros, gracias a su bajo coste computacional en CPU.
- Cumplimiento de RGPD en pipelines de datos: integrado como paso previo al almacenamiento de logs o datasets, permite filtrar PII de forma automática en entornos donde no se dispone de GPU.
- Preprocesamiento de datasets para entrenamiento: se puede aplicar sobre corpus en inglés para eliminar información personal antes de publicar datasets abiertos, reduciendo el riesgo legal.
- Redacción de documentos en aplicaciones de edición: integrado en herramientas de ofimática o editores de texto para sugerir o aplicar redacciones automáticas de entidades sensibles.
- Procesamiento en el borde (edge computing): su tamaño de 17M parámetros y su capacidad de ejecución en CPU lo hacen viable en dispositivos con recursos limitados o en contenedores ligeros.
- Filtrado previo en sistemas de moderación de contenido: puede actuar como primera capa para detectar PII en textos generados por usuarios antes de pasarlos a modelos mayores o a revisión humana.

## Benchmarks y rendimiento

La model card reporta una verificación sobre 30 documentos públicos de RedactionBench. El modelo base cubrió 284 de las 422 anotaciones obligatorias en ese panel. La conversión FP16 preservó todos los spans de caracteres predichos respecto al modelo original.

| Metrica | Resultado |
|---|---|
| Documentos de verificación (RedactionBench) | 30 |
| Anotaciones obligatorias cubiertas por el modelo base | 284 de 422 |
| Spans preservados tras conversión FP16 | Todos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no aplica; cualquier GPU con soporte CUDA podría ejecutarlo, pero no es necesario.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU dedicada.
- Opciones de despliegue: `transformers` con el script `pii.py` del publicador original, usando las versiones pinneadas `huggingface-hub==2.5.0`, `transformers==5.24.1`, `torch==2.8.0` y `safetensors==0.8.0`.
- Latencia y throughput estimados: no disponibles en la información proporcionada, aunque por su tamaño de 17M parámetros se espera una latencia muy baja en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/cbx-pii-extractor-17m-fp16-storage | 16,8M | no disponible | Token classification (PII) | Apache 2.0 | Hugging Face |
| CobuildX-AI/cbx-pii-extractor-17M (modelo base) | 16,8M | no disponible | Token classification (PII) | Apache 2.0 | Hugging Face |
| jhu-clsp/ettin-encoder-17m | no disponible | no disponible | Encoder base | no disponible | Hugging Face |

No se dispone de información sobre otros modelos comparables de detección de PII en la documentación proporcionada.

## Limitaciones y advertencias

- Cobertura incompleta: el modelo base solo cubrió 284 de las 422 anotaciones obligatorias en el panel de verificación, por lo que se requiere revisión humana para decisiones de redacción que exijan cobertura completa.
- Solo soporta inglés; no se ha documentado capacidad multilingüe.
- Riesgo de alucinación y falsos negativos en la detección de PII: al ser un modelo de 17M parámetros, su capacidad de generalización es limitada en comparación con modelos mayores.
- Sesgos potenciales derivados de los datos de entrenamiento no documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte que la release de pesos es independiente de los datos de entrada y de los documentos de benchmark.
- Dependencias pinneadas específicas (`transformers==5.24.1`, `torch==2.8.0`) que pueden no ser compatibles con otros entornos.
- No apto para producción sin revisión humana en casos de cumplimiento normativo estricto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/cbx-pii-extractor-17m-fp16-storage
- Modelo base: https://huggingface.co/CobuildX-AI/cbx-pii-extractor-17M
- Checkpoint de partida (v0.2): https://huggingface.co/CobuildX-AI/cbx-pii-extractor-17M/tree/a38729d3d85fa0619350b602052d506db5afe5aa
- Encoder Ettin 17M: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Dataset RedactionBench: https://huggingface.co/datasets/RedactionBench/RedactionBench
