# Younicorn/gte-modernbert-base-ONNX

## Resumen

`gte-modernbert-base-ONNX` es una colección de grafos ONNX cuantizados del modelo de embeddings `Alibaba-NLP/gte-modernbert-base`, publicada por el usuario Younicorn. El modelo base es un encoder ModernBERT orientado a recuperación de información y búsqueda semántica, y esta conversión ofrece múltiples precisiones (fp16, fp8, int16, q8f16 y yd-q8mf16) en un único repositorio para su uso con ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM y TensorRT.

La relevancia de esta ficha radica en que permite desplegar un encoder de embeddings de calidad en entornos con recursos limitados, con tamaños de entre 150 MB y 299 MB por variante, y velocidades medidas de hasta 2035 queries por segundo en GPU. Todas las variantes mantienen una fidelidad alta respecto al grafo float32 de referencia, con valores de nDCG10 superiores al 88 % en los conjuntos de evaluación reportados.

El modelo no es un generador de texto ni un modelo conversacional: es un encoder de embeddings pensado para tareas de recuperación, ranking y similitud semántica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), exportado a ONNX |
| Parametros totales | no disponible (modelo base: gte-modernbert-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8f16, yd-q8mf16 (Youni Dynamic, 8.4 bits de media) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es una exportación a ONNX del encoder `Alibaba-NLP/gte-modernbert-base`, que emplea la arquitectura ModernBERT: un transformer encoder con mejoras de eficiencia sobre BERT clásico (atención con soporte de contexto extendido y capas optimizadas). Los grafos ONNX se organizan como `onnx/{component}_{precision}.onnx` con pesos externos adyacentes en ficheros `*.onnx_data`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO en el modelo base, ya que la model card de esta conversión no los detalla. Las precisiones publicadas son fp16 (pesos y cómputo float16), fp8 (FP8 E4M3 en pesos y activaciones, W8A8), int16 (activaciones int16 con pesos int8, A16W8), q8f16 (pesos de 8 bits con cómputo float16) y yd-q8mf16 (Youni Dynamic, 8.4 bits de media con cómputo float16). Los grafos float32 de referencia no se publican.

## Capacidades

- Generación de embeddings de texto para recuperación de información y búsqueda semántica.
- Ranking de pasajes y documentos mediante similitud vectorial.
- Evaluación de calidad medida con nDCG10 en los conjuntos bitext-fr-en y squad-en.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, NPU, WebNN y TensorRT.
- Soporte de cuantización en múltiples precisiones para equilibrar calidad, tamaño y velocidad.
- No es un modelo generativo: no soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada (aunque los benchmarks incluyen un conjunto bitext francés-inglés).

## Casos de uso

- Búsqueda semántica en producción: el modelo genera embeddings para indexar documentos y consultas, y la variante fp8 alcanza 2035 queries por segundo en GPU, adecuada para motores de búsqueda con alta concurrencia.
- Recuperación aumentada (RAG): los embeddings permiten recuperar pasajes relevantes de una base documental antes de pasarlos a un modelo generador, con la ventaja de un tamaño de 150-299 MB por variante.
- Ranking de resultados: reordenar candidatos devueltos por un buscador léxico usando la similitud coseno entre embeddings de consulta y documento, con fidelidad alta respecto al float32 de referencia.
- Despliegue en navegador o edge: las variantes fp16, q8f16 y yd-q8mf16 se ejecutan en WebGPU, WASM y WebNN, lo que permite búsqueda semántica local sin servidor.
- Clasificación y agrupamiento de textos: usar los embeddings como características para clustering, deduplicación o clasificación mediante modelos ligeros posteriores.
- Sistemas de recomendación basados en contenido: calcular similitud entre ítems descritos en texto para recomendar artículos, noticias o productos similares.
- Evaluación de calidad en pipelines de datos: filtrar duplicados o medir relevancia en conjuntos de datos multilingües, aprovechando el rendimiento medido en bitext-fr-en.

## Benchmarks y rendimiento

Los datos disponibles son métricas de calidad (nDCG10) y rendimiento de las variantes cuantizadas, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Calidad (bitext-fr-en nDCG10) | Calidad (squad-en nDCG10) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 299 MB | 94,67 % | 89,12 % | 1211,2 queries/s (GPU) | 541 MB |
| fp8 | 150 MB | 93,65 % | 88,99 % | 2035,9 queries/s | 403 MB |
| int16 | 267 MB | 94,37 % | 88,81 % | no medida | no medida |
| q8f16 | 195 MB | 94,67 % | 88,95 % | 1477,2 queries/s (GPU) | 407 MB |
| yd-q8mf16 | 166 MB | 94,68 % | 89,00 % | 1536,8 queries/s (GPU) | 385 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 385 MB y 541 MB de memoria de proceso en carga ligera según la variante (yd-q8mf16 la menor, fp16 la mayor); lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: los datos se midieron en una NVIDIA RTX 4070 Ti (12 GB); fp8 requiere TensorRT o CUDA, fp16 funciona en GPU, CPU, WebGPU y WASM.
- Cabe en cualquier GPU consumer moderna con al menos 1 GB de VRAM libre; las variantes int16 y q8f16 están pensadas también para CPU, NPU, WebNN y WASM.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, NPU y TensorRT.
- Latencia y throughput: 1211,2 queries/s (fp16 en GPU), 1477,2 queries/s (q8f16), 1536,8 queries/s (yd-q8mf16) y 2035,9 queries/s (fp8, ganancia sobre fp16 en TensorRT); no se reportan latencias individuales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gte-modernbert-base-ONNX (este) | no disponible | no disponible | nDCG10 88,8-94,7 % según variante | Apache 2.0 | ONNX, 5 precisiones |
| Alibaba-NLP/gte-modernbert-base | no disponible | no disponible | referencia float32 (no publicada en esta ficha) | Apache 2.0 | Hugging Face, pesos originales |
| Otros encoders de embeddings | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas concretas (por ejemplo, otros modelos de la familia GTE o encoders tipo BGE/E5) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un encoder de embeddings, no un modelo generativo: no puede responder preguntas ni generar texto.
- Los grafos float32 de referencia no se publican, por lo que la fidelidad solo puede verificarse frente a las métricas nDCG10 reportadas.
- La variante fp8 requiere TensorRT o CUDA y pierde algo de calidad frente a fp16 (nDCG10 93,65 % frente a 94,67 % en bitext-fr-en).
- La variante int16 no tiene mediciones de velocidad ni memoria publicadas.
- La longitud de contexto y los idiomas soportados no están documentados en esta conversión; conviene consultar la model card del modelo base.
- El repositorio tiene 33 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Alibaba-NLP/gte-modernbert-base.
- Riesgo de sesgos y alucinación: no documentado en la información proporcionada; al ser un encoder, el riesgo de alucinación se limita a errores de recuperación o ranking.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/gte-modernbert-base-ONNX
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-modernbert-base
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
