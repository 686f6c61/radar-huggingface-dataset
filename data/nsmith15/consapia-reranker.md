# Nsmith15/consapia-reranker

## Resumen

Consapia reranker es un modelo de reordenamiento (reranking) de pasajes obtenido mediante fine-tuning del cross-encoder `cross-encoder/ms-marco-MiniLM-L6-v2`, publicado por el usuario Nsmith15 bajo licencia Apache 2.0. Se distribuye específicamente en formato ONNX para su uso con transformers.js, lo que permite ejecutar el modelo directamente en el navegador mediante WebGPU o WASM. El modelo resuelve la segunda fase de un pipeline de recuperación de información: dada una consulta y un pasaje candidato, devuelve un logit de relevancia o soporte que permite reordenar los resultados de un retriever inicial.

La relevancia de esta ficha es acotada pero concreta: se trata de un artefacto de despliegue orientado a aplicaciones de búsqueda y RAG que corren íntegramente en el cliente, sin backend de inferencia. El autor reporta una mejora medible sobre el modelo base en un conjunto de validación de 98 preguntas no vistas durante el entrenamiento, con hit@1 pasando de 0,7449 a 0,8265 y MRR de 0,8454 a 0,8889.

El repositorio es de tamaño reducido (aproximadamente 0,1 GB) y no registra descargas ni interacciones en el momento de redactar esta ficha. No se han publicado detalles sobre el dataset de fine-tuning, la composición de los datos ni los hiperparámetros empleados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (cross-encoder MiniLM-L6) |
| Parametros totales | no disponible (el modelo base MiniLM-L6 tiene aproximadamente 22,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base admite 512 tokens) |
| Tipos de cuantizacion | ONNX float (WebGPU) y ONNX int8 (WASM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`, `onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en la arquitectura MiniLM-L6, es decir, un transformer encoder de seis capas que procesa conjuntamente la consulta y el pasaje como una única secuencia de entrada, produciendo una única salida escalar (logit) que representa la relevancia del pasaje respecto a la consulta. A diferencia de los bi-encoders, este esquema captura interacciones cruzadas entre consulta y documento, lo que suele traducirse en mayor precisión a costa de un coste de inferencia proporcional al número de pares a puntuar.

El fine-tuning se realizó sobre `cross-encoder/ms-marco-MiniLM-L6-v2`, un modelo entrenado originalmente para reordenamiento en MS MARCO. El autor no especifica el volumen de datos de entrenamiento, la composición del dataset, la procedencia de las consultas y pasajes, ni si se emplearon técnicas de negativos duros, destilación o ajuste adicional. Tampoco se documentan detalles sobre el proceso de exportación a ONNX ni sobre calibración de la cuantización int8.

## Capacidades

- Puntuación de relevancia consulta-pasaje: devuelve un logit único por par (consulta, pasaje) que puede usarse para ordenar candidatos.
- Reordenamiento en pipelines de recuperación: pensado para aplicarse sobre los resultados de un retriever previo (BM25, embeddings, etc.).
- Inferencia en navegador: los artefactos ONNX permiten ejecución cliente-side con transformers.js, sin servidor.
- Ejecución acelerada por WebGPU con el modelo float y por WASM con el modelo cuantizado a 8 bits.
- Soporte de búsqueda y RAG en aplicaciones web estáticas o con requisitos de privacidad estrictos, al no requerir envío de consultas a un backend.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento; el modelo es exclusivamente un clasificador de pares.

## Casos de uso

- Búsqueda semántica en aplicaciones web estáticas: el modelo puede reordenar los resultados de un índice de embeddings o de un motor léxico ejecutándose íntegramente en el navegador, eliminando la necesidad de un servicio de reranking en servidor.
- RAG con privacidad por diseño: en asistentes documentales donde las consultas no deben salir del dispositivo, el reranker ONNX permite puntuar pasajes localmente antes de alimentar a un LLM, también local o remoto.
- Reordenamiento de resultados en documentación técnica: dado un conjunto de fragmentos recuperados por un bi-encoder, el cross-encoder refina el orden para que los fragmentos más relevantes aparezcan primero, mejorando la precisión del top-1.
- Filtrado de candidatos en sistemas de preguntas y respuestas: el logit de soporte puede umbralizarse para descartar pasajes irrelevantes antes de la etapa de generación, reduciendo el contexto enviado al modelo generativo.
- Búsqueda en catálogos o bases de conocimiento pequeñas: para corpus de decenas de miles de fragmentos, el coste de puntuar los top-k candidatos con un modelo de 22 M de parámetros es asumible en cliente.
- Prototipado rápido de pipelines de recuperación: la disponibilidad de ONNX y transformers.js permite integrar el modelo en demos y cuadernos web sin infraestructura adicional.

## Benchmarks y rendimiento

El autor reporta resultados sobre un conjunto de validación de 98 preguntas no utilizadas durante el entrenamiento, comparando el modelo base con el modelo ajustado:

| Metrica | Antes (base) | Despues (fine-tuned) | Preguntas |
|---|---|---|---|
| hit@1 | 0,7449 | 0,8265 | 98 |
| MRR | 0,8454 | 0,8889 | 98 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, BEIR, MS MARCO dev) en la información disponible. El tamaño muestral de 98 preguntas es reducido, por lo que las diferencias deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para el modelo base de 22,7 M de parámetros; el artefacto ONNX int8 ocupa del orden de decenas de MB.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU para el modelo float; el modelo cuantizado funciona en CPU mediante WASM.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en hardware integrado, dado el reducido tamaño del modelo.
- Opciones de despliegue: transformers.js en navegador (WebGPU o WASM), ONNX Runtime en servidor, y cualquier runtime compatible con ONNX; no se documenta soporte para vLLM, TGI, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Dependen del hardware, del número de pares a puntuar y del backend (WebGPU frente a WASM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Consapia reranker | no disponible (base ~22,7 M) | no disponible (base 512) | Apache 2.0 | ONNX | Fine-tune de MiniLM-L6 para reranking en navegador |
| cross-encoder/ms-marco-MiniLM-L6-v2 | ~22,7 M | 512 | Apache 2.0 | safetensors, PyTorch | Modelo base; referencia estándar de reranking ligero |
| cross-encoder/ms-marco-MiniLM-L12-v2 | ~33,4 M | 512 | Apache 2.0 | safetensors, PyTorch | Variante de 12 capas, mayor coste y precisión |
| BAAI/bge-reranker-base | ~278 M | 512 | MIT | safetensors, PyTorch | Reranker multilingüe de mayor tamaño |

La comparativa se limita a alternativas de la misma categoría (cross-encoders de reranking); los datos de rendimiento de las alternativas no se han verificado en esta ficha y no se incluyen cifras comparativas.

## Limitaciones y advertencias

- El conjunto de evaluación tiene solo 98 preguntas, por lo que la mejora reportada (hit@1 de 0,7449 a 0,8265) tiene un intervalo de confianza amplio y no debe extrapolarse sin validación adicional.
- No se documenta el dataset de fine-tuning ni su dominio; el modelo puede estar especializado en el corpus de Consapia y degradarse en otros dominios.
- No se especifican los idiomas soportados; el modelo base está entrenado principalmente en inglés, por lo que el rendimiento en castellano u otros idiomas es incierto.
- Riesgo de alucinación no aplica en sentido generativo, pero el logit de relevancia puede producir falsos positivos en pasajes superficialmente similares a la consulta.
- La cuantización int8 del artefacto WASM puede introducir una pérdida de precisión no cuantificada en la model card.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales de MS MARCO.
- El repositorio no registra descargas ni validación por parte de la comunidad; para producción se recomienda evaluar el modelo en el corpus objetivo antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nsmith15/consapia-reranker
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
