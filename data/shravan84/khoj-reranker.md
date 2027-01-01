# Shravan84/khoj-reranker

## Resumen

Khoj reranker es un modelo cross-encoder de reordenación (reranking) para búsqueda de productos, desarrollado por Shravan84 como parte del proyecto Khoj. Se obtiene mediante fine-tuning del modelo base `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` sobre el conjunto de datos Amazon Shopping Queries (ESCI), orientado a consultas en inglés, hindi y texto code-mixed (hinglish). Su función es puntuar conjuntamente una consulta y el título de un producto para determinar la relevancia del emparejamiento.

El modelo resuelve un problema concreto: reordenar los 50 productos candidatos devueltos por el buscador `Shravan84/khoj-search`, mejorando la precisión en escenarios multilingües con mezcla de idiomas y errores tipográficos, algo frecuente en mercados como el indio. Con 117,6 millones de parámetros y una ventana de 160 tokens, está diseñado para aplicarse sobre un conjunto acotado de candidatos, no como recuperador de primera fase.

Su relevancia radica en el enfoque code-mixed (inglés-hindi) y en la publicación de resultados sobre un conjunto de test bloqueado con 8.956 consultas y 164.900 productos evaluados, además de una versión cuantizada a int8 en ONNX de 118 MB pensada para ejecutarse en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en XLM-RoBERTa (mMiniLMv2-L12-H384) |
| Parametros totales | 117.641.089 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 160 tokens (max_length configurado en el ejemplo de uso) |
| Tipos de cuantizacion | int8 completo en ONNX (model_int8_all.onnx, 118 MB) |
| Idiomas soportados | Inglés (en), hindi (hi) y hinglish (code-mixed) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un cross-encoder con arquitectura transformer de 12 capas y dimensión oculta 384, derivado de `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1`, a su vez basado en XLM-RoBERTa. A diferencia de los bi-encoders, procesa la consulta y el título del producto de forma conjunta, lo que permite capturar interacciones entre ambos textos a costa de un mayor coste de inferencia por par.

El entrenamiento se realizó mediante fine-tuning con la función de pérdida LambdaLoss sobre el dataset `tasksource/esci` (Amazon Shopping Queries), con consultas en inglés, hinglish y hindi. No se indica el número de tokens de entrenamiento ni si se emplearon fases adicionales de RLHF o DPO, datos que no están disponibles en la información proporcionada.

Incluye una versión cuantizada a int8 para navegador (`model_int8_all.onnx`, 118 MB) que mantiene un NDCG de ranking de 0,770 frente a 0,780 en precisión completa.

## Capacidades

- Reordenación de productos (text-ranking) mediante puntuación de pares consulta-título.
- Manejo de consultas en inglés, hindi y code-mixed hinglish.
- Tolerancia a errores tipográficos en consultas (evaluado como escenario "Hinglish + typos").
- Integración con la librería sentence-transformers mediante la clase `CrossEncoder`.
- Ejecución en navegador mediante el modelo ONNX cuantizado a int8.
- Compatible con Text Embeddings Inference (tag text-embeddings-inference) y endpoints compatibles.
- No dispone de las capacidades de generación de texto, tool calling, razonamiento multi-paso ni visión.

## Casos de uso

- Búsqueda de productos en comercio electrónico indio: reordenación de los 50 candidatos devueltos por el recuperador `khoj-search`, con especial eficacia en consultas hinglish donde los buscadores convencionales rinden peor (NDCG@10 de 0,439 frente a 0,417 del baseline no entrenado).
- Atención al cliente con consultas mixtas: un usuario que escriba "ladkiyon ke liye running shoes" obtiene resultados correctamente ordenados sin necesidad de traducción previa, gracias al entrenamiento sobre consultas code-mixed.
- Despliegue en navegador: la versión int8 de 118 MB permite ejecutar la reordenación en cliente sin backend, con una pérdida de 0,010 puntos de NDCG respecto a precisión completa.
- Sistemas de búsqueda interna en catálogos grandes con soporte hindi/inglés: el modelo actúa como segunda fase sobre un conjunto acotado de candidatos, manteniendo una latencia baja de inferencia por par.
- Investigación en búsqueda multilingüe: el modelo publica resultados sobre un test bloqueado con 8.956 consultas y 164.900 productos evaluados, útil como referencia reproducible.
- Pipelines de e-commerce que requieran tolerancia a typos en las consultas, escenario evaluado de forma específica (NDCG@10 de 0,379 frente a 0,356 del baseline).

## Benchmarks y rendimiento

Resultados de NDCG@10 sobre el conjunto de test bloqueado (8.956 consultas, 164.900 productos evaluados), según la model card:

| Sistema | English | Hinglish | Hindi script | Hinglish + typos |
|---|---|---|---|---|
| BGE-M3 + base del reranker sin entrenar | 0,470 | 0,417 | 0,339 | 0,356 |
| **khoj-search + este reranker** | **0,473** | **0,439** | **0,352** | **0,379** |

Además, la versión int8 en ONNX obtiene un NDCG de ranking de 0,770 frente a 0,780 en precisión completa. No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa, aproximadamente 0,5 GB para los pesos (117,6 millones de parámetros) más la memoria de activaciones para lotes de pares; la versión int8 ocupa 118 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo, incluida cualquier RTX de gama media, y puede ejecutarse además en CPU o navegador mediante ONNX.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (tag oficial), ONNX Runtime en navegador y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Khoj reranker | 117.641.089 | 160 tokens (configurado) | Cross-encoder multilingüe con hinglish | Apache 2.0 | Hugging Face y ONNX |
| cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 (base) | No disponible en la información | No disponible | Cross-encoder multilingual MARCO | No disponible | Hugging Face |
| BGE-M3 (usado como comparativa) | No disponible en la información | No disponible | Híbrido bi/cross-encoder multilingüe | No disponible | Hugging Face |

No se han facilitado cifras comparativas detalladas de parámetros, contexto y licencia para los modelos alternativos en la información disponible.

## Limitaciones y advertencias

- Riesgo de alucinación no aplicable como tal (no es generativo), pero sí puede producir puntuaciones erróneas en pares consulta-producto de dominios distintos al de Amazon Shopping Queries.
- Entrenado exclusivamente sobre consultas de Amazon Shopping Queries (ESCI); su rendimiento en otros dominios no está garantizado.
- Ventana de contexto reducida (160 tokens), lo que limita títulos de producto largos o consultas muy extensas.
- Sesgos potenciales heredados del dataset ESCI y del modelo base mmarco, no evaluados en la información disponible.
- Solo cubre inglés, hindi y hinglish; otros idiomas no están soportados ni evaluados.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución y advertencias asociadas.
- El modelo está pensado para reordenar un conjunto pequeño de candidatos (50 productos); su uso directo sobre catálogos completos es improcedente por coste.
- Descargas y likes en el momento de la consulta: 0 y 0, lo que indica un modelo recién publicado sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Shravan84/khoj-reranker
- Repositorio del proyecto Khoj: https://github.com/shravansinghchauhan2021/khoj
- Modelo de búsqueda relacionado: https://huggingface.co/Shravan84/khoj-search
- Modelo base: https://huggingface.co/cross-encoder/mmarco-mMiniLMv2-L12-H384-v1
- Dataset: https://huggingface.co/datasets/tasksource/esci
