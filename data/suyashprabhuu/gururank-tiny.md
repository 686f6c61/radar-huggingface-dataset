# Suyashprabhuu/gururank-tiny

## Resumen

GuruRank Tiny es un modelo de reranking (cross-encoder) desarrollado por Suyashprabhuu para la aplicación de estudio JEE Guru, orientada a estudiantes de los exámenes de acceso a ingeniería JEE Main y Advanced en India. Su función es reordenar los 30 candidatos mejor puntuados por una búsqueda previa (páginas de apuntes, preguntas de años anteriores, fichas de conceptos y figuras) para devolver los cinco resultados más relevantes a la consulta del estudiante. El modelo se ejecuta directamente en el navegador del teléfono, lo que exige un tamaño extremadamente reducido.

Se construye mediante fine-tuning de `cross-encoder/ms-marco-TinyBERT-L2-v2` (Apache-2.0) sobre pares pregunta-candidato específicos de JEE, y se distribuye como ONNX cuantizado a int8. El modelo publicado corresponde a la versión v6; las versiones v7 y v8 fueron entrenadas y evaluadas pero no superaron la puerta de calidad definida por el autor, por lo que no se desplegaron. El repositorio documenta con detalle ese proceso de iteración, incluidas las métricas de cada variante.

Se trata de un modelo muy pequeño (4,4 millones de parámetros, de los cuales el 89% corresponde a la tabla de embeddings de palabras), con una arquitectura de solo 2 capas y anchura 128. Su relevancia radica en demostrar un caso de despliegue real de reranking en el dispositivo, con un protocolo de evaluación riguroso y transparente sobre datos de retención, más que en su rendimiento absoluto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer (TinyBERT-L2), 2 capas, anchura 128 |
| Parametros totales | 4.386.049 (30.522 × 128 de embeddings = 89%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; entrenamiento con límite de 192 tokens |
| Tipos de cuantizacion | int8 (ONNX quantized) |
| Idiomas soportados | en, hi (la model card indica "English only") |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 4.493.487 bytes) + `tokenizer.json` (711.396 bytes); 5,20 MB en total |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en TinyBERT-L2: recibe la consulta y un candidato de forma conjunta y produce una puntuación de relevancia. La arquitectura es deliberadamente mínima (2 capas, dimensión 128), con una tabla de embeddings de 30.522 × 128 que concentra el 89% de los parámetros; solo aproximadamente el 11% restante corresponde al cuerpo del transformer. Los pesos se exportan a ONNX y se cuantizan a int8 para su ejecución en el navegador del teléfono.

El entrenamiento de la versión publicada (v6) parte de la receta de v5, que combina pares pregunta-página limpios, pares minados estrictos y pares generados por un LLM, y añade entrenamiento sobre todo el temario de Matemáticas: 41 capítulos, 2.286 páginas y 5.257 pares, hasta un total de 25.309 pares. Se emplea pérdida pairwise, learning rate 2e-5, 3 épocas y un límite de 192 tokens. El autor documenta también los intentos fallidos: v7 duplicó los datos a 50.630 pares e incorporó pares de fichas, figuras e imágenes, pero perdió frente a v6 (781–787 frente a 792); v8 intentó corregir la contaminación de datos con cinco variantes y replay, obteniendo como máximo 788, por debajo de v6 y de la puerta de 801. Las causas identificadas incluyen negativos duros que eran en realidad positivos (en el 55,9% de los casos de fichas el negativo cubría el enunciado al menos igual que el positivo) y el aprendizaje de una señal errónea a partir de pares de ensamblaje de exámenes.

## Capacidades

- Puntuación de relevancia pregunta-candidato mediante cross-encoder (pipeline `text-ranking`).
- Reordenación de los 30 candidatos principales devueltos por una búsqueda léxica y semántica previa.
- Manejo de cuatro tareas de recuperación educativa: apuntes, material de profesor, preguntas de años anteriores similares y fichas de conceptos por tema.
- Ejecución en el dispositivo (navegador del teléfono) gracias a su tamaño de 5,20 MB en ONNX int8.
- Soporte de inglés; la model card indica explícitamente "English only", aunque la metadata del repositorio declara también hindi.
- No dispone de generación de texto, tool calling, razonamiento multi-paso, visión ni audio: es exclusivamente un reranker.

## Casos de uso

- Búsqueda de apuntes en la app JEE Guru: tras una búsqueda inicial por palabras clave y significado, el modelo reordena las 30 páginas candidatas y devuelve las cinco más relevantes para la consulta del estudiante, con inferencia local en el teléfono.
- Recuperación de preguntas de años anteriores (PYQ): el modelo puntúa la similitud entre la pregunta actual y preguntas de exámenes previos, una de las cuatro tareas evaluadas con 300 preguntas en el conjunto de test.
- Fichas de conceptos por tema: reordena fichas de conceptos para consultas temáticas (300 preguntas en la evaluación), aunque el autor documenta que esta tarea entra en conflicto con la de PYQ similares.
- Material de profesor: selecciona las explicaciones y páginas de profesor más adecuadas para una duda concreta (200 preguntas en el test).
- Despliegue en navegador sin backend: al pesar 5,20 MB en int8 y ejecutarse vía ONNX, permite búsqueda semántica en dispositivos de gama baja sin enviar consultas a un servidor.
- Filtrado previo en pipelines de recuperación educativa: puede usarse como segunda etapa de reranking sobre un retriever léxico o denso en cualquier aplicación de estudio con catálogo pequeño de documentos.
- Prototipado de rerankers específicos de dominio: la documentación de versiones y del protocolo de evaluación sirve como plantilla para fine-tuning de cross-encoders pequeños con puertas de calidad explícitas.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la evaluación propia del autor sobre 1.000 preguntas de retención (200 de apuntes, 200 de profesor, 300 de PYQ similares, 300 de fichas de conceptos), con métrica Hit@5 y fusión de la puntuación del modelo (z-score) con un término de rango de la primera búsqueda (peso 0,5).

| Modelo | Apuntes /200 | Profesor /200 | Similares /300 | Fichas /300 | Total /1000 | Limpio /592 |
|---|---:|---:|---:|---:|---:|---:|
| v6 (publicado) | 195 | 183 | 242 | 171 | 791 | 514 |
| v8-A seed7 | 194 | 185 | 238 | 169 | 786 | 516 |
| v8-A seed42 | 194 | 184 | 234 | 171 | 783 | 512 |
| v8-B sin fichas/figuras | 194 | 185 | 236 | 173 | 788 | 516 |
| v8-C replay1 | 194 | 183 | 233 | 174 | 784 | 512 |
| v8-A lr1e5 | 194 | 182 | 242 | 170 | 788 | 512 |

La puerta de calidad exigía 801 puntos; ninguna variante de v8 la alcanzó (mejor resultado: 788, 13 puntos por debajo y 3 por debajo de v6). El bootstrap emparejado frente a v6 incluye el 0 en todos los intervalos (mejor variante B: −3, IC 95% [−12, +6]). El autor señala que la variabilidad entre semillas es de ±4 puntos a este tamaño, por lo que una puerta de +10 queda dentro de ese ruido. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto; el modelo ocupa 5,20 MB en disco (ONNX int8) y puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; está diseñado para ejecución en navegador del teléfono. Cualquier GPU moderna (RTX 4090, A100, H100) lo ejecutaría con latencia despreciable, pero no es su objetivo.
- Cabe en cualquier dispositivo consumer, incluidos teléfonos de gama baja, al ser un modelo de 4,4 millones de parámetros.
- Opciones de despliegue: ONNX Runtime (incluido onnxruntime-web para navegador); también podría servirse con infraestructura compatible con ONNX, aunque no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; la model card solo indica que se ejecuta en el navegador del teléfono.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GuruRank Tiny (v6) | 4,4 M | no disponible (entrenamiento a 192 tokens) | Reranking educativo JEE | apache-2.0 | Hugging Face, ONNX |
| cross-encoder/ms-marco-TinyBERT-L2-v2 (base) | no disponible | no disponible | Reranking general MS MARCO | apache-2.0 | Hugging Face |
| cross-encoder/ms-marco-MiniBERT (referencia de la familia) | no disponible | no disponible | Reranking general | apache-2.0 | Hugging Face |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada; el autor solo compara sus propias versiones (v1, v3, v5, v6, v7, v8) sobre el mismo conjunto de evaluación.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: entrenado exclusivamente para el temario JEE (Física, Química y Matemáticas); su uso fuera de ese dominio no está validado.
- La model card indica "English only", aunque la metadata declara hindi; el soporte real de hindi no está verificado en la documentación.
- Capacidad limitada: el autor concluye que un modelo de 2 capas está en su "muro de capacidad" para las cuatro tareas simultáneas; las fichas de conceptos mejoran a costa de las PYQ similares.
- La primera búsqueda limita el techo del sistema: el reranker solo reordena los 30 candidatos que recibe, por lo que un fallo del retriever inicial no se corrige.
- Riesgo de falsos negativos en el entrenamiento: los negativos duros seleccionados por máxima superposición de palabras eran a menudo positivos encubiertos (55,9% en el caso de fichas).
- Protocolo de evaluación con contaminación parcial: solo 592 de las 1.000 preguntas eran limpias para v7; las cifras de versiones anteriores deben interpretarse con cautela.
- Variabilidad entre semillas de ±4 puntos: diferencias pequeñas en la métrica no son concluyentes.
- Licencia Apache-2.0: permite uso comercial, pero el modelo se distribuye sin garantías y con la documentación de sus fallos como principal advertencia.
- No apto para generación de texto, razonamiento, código ni tareas multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/Suyashprabhuu/gururank-tiny
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-TinyBERT-L2-v2
- Bibliografía citada en el repositorio: BIBLIOGRAPHY.md (referenciado en la model card, sin URL directa disponible)
- Resultados de evaluación v8: eval-results.json y paired.json (referenciados en la model card, sin URL directa disponible)
- Papers citados en los tags: arXiv:2010.08191, arXiv:2209.05072, arXiv:2001.06782, arXiv:1902.10486, arXiv:2010.02666, arXiv:2507.08336, arXiv:2002.06305, arXiv:2203.05482, arXiv:2106.09685
