# strangelab/cbx-pii-extractor-17m-fp16-storage

## Resumen

El modelo `strangelab/cbx-pii-extractor-17m-fp16-storage` es una conversión de almacenamiento en FP16 del extractor de información personal (PII) `CobuildX-AI/cbx-pii-extractor-17M`, un modelo de clasificación de tokens construido sobre el encoder Ettin de 17 millones de parámetros. Su propósito es detectar y redactar datos personales (correos electrónicos, nombres, teléfonos y similares) en texto en inglés, ejecutándose localmente en CPU. La conversión reduce el fichero de pesos de 67,2 MB a 33,6 MB sin alterar las predicciones del modelo original.

El modelo resuelve un problema concreto de despliegue: la redacción de PII en pipelines locales con restricciones de almacenamiento o ancho de banda. Al ser un encoder ModernBERT de 16,8 millones de parámetros, su inferencia en CPU es viable sin GPU dedicada, lo que lo hace adecuado para entornos de privacidad donde el texto no puede salir del perímetro de la organización.

La relevancia de esta ficha radica en que se trata de una conversión de cuantización verificada: el autor reporta que se preservaron todos los spans de caracteres predichos en 30 documentos del panel público de RedactionBench, con una cobertura de 284 de las 422 anotaciones obligatorias, idéntica a la del modelo original. Es, por tanto, un artefacto de almacenamiento, no un modelo nuevo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 16.806.949 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 (conversión de almacenamiento; el loader de CPU copia los pesos a parámetros FP32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Modelo base | CobuildX-AI/cbx-pii-extractor-17M (relación: quantized) |
| Tamaño del repo | 0,0 GB (pesos de 33,6 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 17M parámetros, derivado del encoder Ettin 17M de JHU CLSP y afinado por CobuildX-AI para la tarea de token classification orientada a detección de PII. La arquitectura ModernBERT incorpora atención con rotaciones posicionales y capas optimizadas para secuencias largas, aunque la model card no detalla la longitud de contexto efectiva ni la composición del dataset de entrenamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus, ni si se aplicaron técnicas de RLHF o DPO (poco probables en un modelo de clasificación de tokens de este tamaño). La innovación técnica destacable de esta release concreta es la conversión a FP16 para almacenamiento: el fichero de pesos pasa de 67,2 MB a 33,6 MB, y el loader verificado de CPU reconstruye los parámetros en FP32 antes de la inferencia, de modo que el resultado numérico es equivalente al del modelo original.

## Capacidades

- Detección de entidades de información personal (PII) en texto en inglés mediante clasificación de tokens a nivel de carácter.
- Redacción de los spans detectados: el extractor `pii.py` del publicador devuelve el texto con las entidades sustituidas.
- Ejecución local en CPU sin GPU, con un peso de descarga de 33,6 MB.
- Integración mediante la clase `PIIExtractor` del paquete Python del publicador.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de clasificación, no generativo.
- Capacidades multilingües limitadas al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Redacción de PII en registros de aplicaciones: el modelo puede procesar logs de texto en inglés antes de enviarlos a un sistema de observabilidad externo, sustituyendo correos y nombres por marcadores, con inferencia en CPU dentro del mismo host.
- Cumplimiento de privacidad en pipelines ETL: integrado como paso de token classification previo al almacenamiento de documentos, permite anonimizar campos sensibles sin depender de servicios cloud.
- Preprocesado de datasets para entrenamiento: filtrar o enmascarar información personal en corpus en inglés antes de usarlos en el ajuste de otros modelos, con la ventaja de un peso de 33,6 MB que cabe en cualquier contenedor.
- Despliegue en entornos con restricciones de almacenamiento: la reducción a la mitad del tamaño de pesos facilita incluir el modelo en imágenes Docker o dispositivos edge con poco espacio.
- Revisión asistida de documentos legales o de RR. HH.: marcar automáticamente posibles PII para que un revisor humano decida la redacción, dado que la cobertura no es completa (284/422 anotaciones en el panel de verificación).
- Prototipado rápido de herramientas de privacidad: el ejemplo de la model card (`extractor.redact(...)`) permite montar una demo funcional en CPU en minutos con dependencias fijadas.

## Benchmarks y rendimiento

| Panel RedactionBench (fuente pública) | Upstream | Compact (esta release) |
|---|---|---|
| Tamaño del fichero de pesos | 67,2 MB | 33,6 MB |
| Anotaciones obligatorias cubiertas | 284/422 | 284/422 |
| Spans de caracteres preservados en 30 documentos | referencia | idénticos al upstream |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a un modelo de clasificación de tokens de este tamaño.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia verificada se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier GPU puede alojar el modelo, pero no es necesario.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; el peso de descarga es de 33,6 MB.
- Opciones de despliegue: el loader verificado es el paquete Python del publicador (`pii.py` con `transformers==5.24.1`, `torch==2.8.0`, `safetensors==0.8.0`, `huggingface-hub==2.5.0`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| strangelab/cbx-pii-extractor-17m-fp16-storage | 16,8 M | no disponible | Apache 2.0 | safetensors (FP16) | Conversión de almacenamiento, 33,6 MB |
| CobuildX-AI/cbx-pii-extractor-17M | 16,8 M | no disponible | Apache 2.0 | safetensors | Modelo original, 67,2 MB, cobertura 284/422 |
| Ettin encoder 17M (jhu-clsp) | 17 M | no disponible | no disponible | safetensors | Encoder base, no especializado en PII |

No se dispone de datos de rendimiento comparativo con otros extractores de PII en la información proporcionada.

## Limitaciones y advertencias

- Cobertura incompleta: en el panel de verificación solo se cubrieron 284 de las 422 anotaciones obligatorias, por lo que se recomienda revisión humana en decisiones de redacción que exijan cobertura total.
- Solo inglés: el modelo está entrenado y etiquetado para inglés; su uso en castellano u otros idiomas no está soportado.
- Es una conversión de almacenamiento, no un modelo nuevo: cualquier limitación del modelo base se hereda íntegramente.
- El loader de CPU copia los pesos a FP32, por lo que el ahorro es de almacenamiento y descarga, no de memoria en tiempo de inferencia.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación de spans.
- Sesgos: no se documentan análisis de sesgo por idioma, dominio o tipo de entidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad para cumplimiento normativo.
- Dependencias fijadas a versiones concretas (`transformers==5.24.1`, `torch==2.8.0`), lo que puede dificultar la integración en stacks existentes.
- El modelo base y los documentos de verificación son artefactos separados de esta release de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/cbx-pii-extractor-17m-fp16-storage
- Modelo base: https://huggingface.co/CobuildX-AI/cbx-pii-extractor-17M
- Checkpoint de partida (v0.2): https://huggingface.co/CobuildX-AI/cbx-pii-extractor-17M/tree/a38729d3d85fa0619350b602052d506db5afe5aa
- Encoder Ettin 17M: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Dataset RedactionBench: https://huggingface.co/datasets/RedactionBench/RedactionBench
