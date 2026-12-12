# Younicorn/answerai-colbert-small-v1-ONNX

## Resumen

answerai-colbert-small-v1-ONNX es una redistribución en formato ONNX del modelo answerdotai/answerai-colbert-small-v1, publicado por el usuario Younicorn. Se trata de un modelo de reranking basado en la arquitectura ColBERT (BERT con interacción tardía o late interaction), empaquetado en múltiples precisiones numéricas dentro de un único repositorio. No es un modelo nuevo entrenado desde cero, sino una conversión y cuantización del modelo original de Answer.AI, pensada para su despliegue en entornos ONNX Runtime.

El valor del artefacto reside en la variedad de grafos ONNX ofrecidos: fp16, fp8, int16, mxfp4, q4f16, q8 y q8f16, cada uno con pesos externos adyacentes en ficheros `.onnx_data`. Esto permite cargar el modelo directamente desde Python, C++, C#, transformers.js o cualquier programa compatible con ONNX Runtime, cubriendo GPU, WebGPU, CPU, NPU y TensorRT según la precisión elegida.

El modelo base es un ColBERT "small" derivado de BERT, orientado a reranking de pasajes y documentos. Su relevancia actual es práctica: facilita el despliegue de un reranker ligero y de alta calidad (ndcg10 en torno al 96 % en el conjunto squad-en) en infraestructuras heterogéneas sin depender de PyTorch, con tamaños que van de 68 MB a 140 MB según la variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ColBERT (BERT con interacción tardía) |
| Parametros totales | no disponible (modelo "small" derivado de BERT; el repositorio ocupa 0,6 GB con todas las precisiones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), mxfp4 (bloques de 32), q4f16, q8 (int8 dinámico), q8f16 |
| Idiomas soportados | no disponible (el modelo base se evaluó en inglés, según el benchmark squad-en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos `.onnx_data` |

## Arquitectura y entrenamiento

El modelo subyacente es un ColBERT de tamaño reducido, es decir, un encoder tipo BERT que produce embeddings por token y aplica una puntuación de interacción tardía (late interaction) entre consulta y documento mediante MaxSim. Esta arquitectura es la habitual en rerankers de recuperación de información: en lugar de colapsar cada texto en un único vector, conserva representaciones por token y calcula la relevancia con una suma de similitudes máximas, lo que mejora la precisión frente a los cross-encoders clásicos en muchas tareas de ranking.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. El repositorio de Younicorn no entrena: convierte el modelo base a ONNX y genera variantes cuantizadas. Según la model card, las variantes que perdían calidad fueron descartadas y los grafos en float32 se usan como referencia interna pero no se publican. Las mediciones de calidad se expresan como fidelidad al float32 (similitud coseno de las salidas) o como la métrica propia de la tarea por dataset.

## Capacidades

- Reranking de pasajes y documentos: puntuación de relevancia consulta-documento mediante interacción tardía.
- Recuperación de información en pipelines de búsqueda (segunda fase de ranking sobre candidatos recuperados).
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, wasm.
- Despliegue en GPU, CPU, NPU y TensorRT según la precisión elegida.
- Cuantización agresiva con pérdida de calidad controlada (q4f16 mantiene ndcg10 del 95,70 % frente al 96,04 % de fp16).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio; el modelo es un encoder de ranking, no un generador.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Reranking en motores de búsqueda interna: se recuperan los N candidatos con un retriever vectorial y se reordenan con este ColBERT; su tamaño reducido (68-140 MB) permite ejecutarlo en CPU o GPU de gama baja con latencia baja.
- Búsqueda semántica en documentación técnica: el modelo puntúa fragmentos frente a una consulta en inglés con ndcg10 cercano al 96 % en squad-en, adecuado para asistencia a desarrolladores.
- Despliegue en el navegador: las variantes q4f16, q8f16 y fp16 corren sobre WebGPU y wasm, lo que permite reranking local en aplicaciones web sin backend.
- Sistemas embebidos y edge: la variante q8 (68 MB, CPU) o int16 (140 MB, NPU) encaja en dispositivos con recursos limitados para filtrado de resultados en tiempo real.
- Pipelines RAG: como etapa de reordenación entre la recuperación vectorial y el modelo generador, mejorando la precisión de los pasajes que se inyectan en el contexto.
- Servicios de moderación y deduplicación de contenido: la puntuación de similitud consulta-documento sirve para agrupar y ordenar textos relacionados.
- Evaluación de relevancia en herramientas de analítica: clasificación y ordenación de pares consulta-resultado en conjuntos de validación.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden al reranking sobre squad-en (ndcg10) y a las mediciones de velocidad y VRAM realizadas en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA.

| Precision | Tamano | Calidad (ndcg10 squad-en) | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 134 MB | 96,04 % | 21,6 items/s | 689 MB |
| fp8 | 68 MB | 96,02 % | no disponible | no disponible |
| int16 | 140 MB | 96,07 % | no disponible | no disponible |
| mxfp4 | 71 MB | 95,66 % | no disponible | no disponible |
| q4f16 | 73 MB | 95,70 % | 20,4 items/s | 683 MB |
| q8 | 68 MB | 96,11 % | no disponible | no disponible |
| q8f16 | 94 MB | 96,04 % | 20,6 items/s | 693 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 683 MB y 693 MB en las variantes medidas en GPU (q4f16, fp16, q8f16) sobre RTX 4070 Ti.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre para las variantes fp16/q8f16; las variantes fp8 y mxfp4 requieren hardware compatible con FP8 o FP4 (TensorRT).
- Cabe en GPU de consumo: sí, en RTX 4070 Ti y previsiblemente en cualquier GPU moderna con más de 1 GB de VRAM; también en iGPU mediante WebGPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, wasm, TensorRT, NPU para int16.
- Latencia y throughput: 21,6 items/s en fp16, 20,4 items/s en q4f16 y 20,6 items/s en q8f16 sobre RTX 4070 Ti; no hay cifras para fp8, int16 ni mxfp4.
- CPU: la variante q8 (68 MB) está pensada para ejecución en CPU, sin cifras de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Formato |
|---|---|---|---|---|---|
| answerai-colbert-small-v1-ONNX (este) | no disponible (small) | no disponible | ndcg10 96,04 % (squad-en, fp16) | Apache 2.0 | ONNX |
| answerdotai/answerai-colbert-small-v1 | no disponible (small) | no disponible | referencia float32 del anterior | Apache 2.0 | safetensors (PyTorch) |
| Otros rerankers ColBERT | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas concretas no está disponible en la información proporcionada; el único punto de referencia documentado es el modelo base en PyTorch, del que este repositorio es una conversión.

## Limitaciones y advertencias

- El modelo es un reranker, no un generador: no produce texto libre ni responde preguntas de forma autónoma.
- No se documentan sesgos conocidos ni evaluación de sesgo en la información disponible.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de puntuaciones de relevancia erróneas en dominios alejados de los datos de entrenamiento.
- Idiomas: el único benchmark publicado es en inglés (squad-en); el soporte multilingüe no está confirmado.
- La longitud de contexto no está especificada; no se debe asumir una ventana mayor que la del BERT base sin verificación.
- Las variantes fp8, int16 y mxfp4 no tienen mediciones de velocidad ni VRAM publicadas y dependen de hardware específico (TensorRT, NPU, FP4).
- Los grafos float32 de referencia no se publican, por lo que la reproducibilidad exacta de las métricas de fidelidad no es posible desde el repositorio.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los pesos derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de adopción comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/answerai-colbert-small-v1-ONNX
- Modelo base: https://huggingface.co/answerdotai/answerai-colbert-small-v1
- Documentación de ONNX Runtime: no disponible en la información proporcionada
- Paper de ColBERT: no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
