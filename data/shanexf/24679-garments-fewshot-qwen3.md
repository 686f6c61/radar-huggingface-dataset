# shanexf/24679-garments-fewshot-qwen3

## Resumen

Este repositorio no contiene pesos entrenados, sino un pipeline de prompting few-shot para clasificar descripciones cortas de prendas de vestir en cinco categorias (top, bottom, outerwear, dress, footwear). El autor, shanexf, lo publica como parte de la asignatura 24-679 (otoño de 2026) y lo usa como punto de comparacion frente a un DistilBERT ajustado sobre el mismo conjunto de datos. El modelo subyacente es Qwen3-4B-Instruct-2507 de Alibaba Qwen, cargado en float16 y sin modificacion de pesos.

La relevancia practica es metodologica: demuestra que un LLM de 4.000 millones de parametros con decodificacion restringida y ejemplos seleccionados por similitud TF-IDF alcanza accuracy perfecta en un problema de clasificacion de cinco clases con muy pocos datos. Tambien cuantifica el coste de anadir ejemplos al prompt: pasar de zero-shot a 5-shot multiplica por 2,3 los tokens de entrada y por 1,7 la latencia, sin mejora de exactitud en este caso.

El alcance es deliberadamente limitado: 70 descripciones originales de entrenamiento, 15 de validacion y 15 de test, todas ficticias y en ingles. La licencia es de uso exclusivo en el aula (classroom-use-only), lo que impide su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3), sin entrenamiento adicional; el artefacto es un pipeline de prompting |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Instruct-2507) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (limite usado en el pipeline; limite nativo del modelo base no disponible en la informacion) |
| Tipos de cuantizacion | float16 en la configuracion descrita; no se documentan otras cuantizaciones |
| Idiomas soportados | ingles (unico idioma declarado) |
| Licencia | other / classroom-use-only (uso exclusivo en el aula) |
| Formato de pesos | no se publican pesos propios; se usa el checkpoint de Qwen3-4B-Instruct-2507 en safetensors via Transformers |

## Arquitectura y entrenamiento

No hay entrenamiento. El autor lo declara explicitamente: "no weights were trained". El sistema consiste en un prompt de sistema ("You are a precise product-catalogue assistant. Reply with the minimal text required."), una instruccion con las definiciones de las cinco categorias y una plantilla de usuario que inserta ejemplos y la consulta. La decodificacion esta restringida con Outlines 1.3.3 a las cinco etiquetas validas, con decodificacion greedy (do_sample=False) y max_new_tokens=8. El modelo se ejecuta en Transformers 5.17.0, float16, sobre una Tesla T4, con semilla 24679.

La innovacion tecnica esta en la seleccion de ejemplos: se ajusta un vectorizador TF-IDF sobre las 70 descripciones originales del pool (unigramas y bigramas de palabra, mas n-gramas de caracter de 3 a 5 con char_wb, tf sublineal) y se ordenan por similitud coseno con la consulta. Los K mas similares se insertan como ejemplos, con el mas parecido colocado en ultima posicion, lo mas cerca posible de la consulta. La ablacion aleatoria muestrea K filas del pool con una semilla por consulta (24679 + indice de consulta). El coste de seleccion es un producto de matriz dispersa sobre 70 filas, inferior al milisegundo. El pool, la validacion y el test son disjuntos por parent_id y message_id, y el solapamiento de texto exacto entre pool y test es cero.

## Capacidades

- Clasificacion de texto en cinco clases cerradas mediante decodificacion restringida a las etiquetas validas.
- Aprendizaje en contexto (zero-shot, one-shot y 5-shot) sin actualizacion de pesos.
- Seleccion adaptativa de ejemplos por similitud TF-IDF, con ablacion de seleccion aleatoria.
- Generacion de texto y razonamiento general heredados del modelo base Qwen3-4B-Instruct-2507 (no evaluados en esta ficha).
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponibles en este artefacto.

## Casos de uso

- Clasificacion de catalogo de moda a pequena escala: etiquetar descripciones breves de producto en una de cinco categorias con un LLM local, sin entrenar un clasificador dedicado, usando el pipeline zero-shot como linea base.
- Prototipado rapido de tareas de clasificacion: validar en horas si un LLM instruction-tuned resuelve un problema de etiquetado antes de invertir en anotacion y fine-tuning de un modelo menor como DistilBERT.
- Comparacion prompting versus fine-tuning: el artefacto sirve como brazo de control en experimentos academicos que miden la brecha entre aprendizaje en contexto y ajuste supervisado sobre el mismo dataset.
- Seleccion de ejemplos en produccion de bajo coste: el mecanismo TF-IDF sobre 70 filas es sub-milisegundo y puede replicarse para elegir demostraciones en pipelines de clasificacion con presupuesto de latencia ajustado.
- Analisis de coste por consulta: las tablas de tokens de prompt y latencia permiten estimar el precio por cada 1.000 consultas (0,028 USD zero-shot frente a 0,063 USD en 5-shot a 0,15 USD por millon de tokens de entrada) y decidir si compensa anadir ejemplos.
- Docencia y evaluacion de prompt engineering: el repositorio incluye prompts.json, fewshot_pipeline.py y las tablas de validacion y test, lo que facilita reproducir el experimento en un curso de NLP.
- Clasificacion con contexto limitado: con 4.096 tokens de ventana y prompts de 183 a 418 tokens, el sistema deja margen para descripciones mas largas o mas ejemplos sin agotar el contexto.

## Benchmarks y rendimiento

Resultados de validacion (15 ejemplos, comprobacion de ajustes):

| Pipeline | k | Metodo | Accuracy | Macro F1 | Tokens medios de prompt | Latencia media (s/consulta) | Ejemplos con etiqueta correcta |
|---|---|---|---|---|---|---|---|
| zero-shot | 0 | none | 1,000 | 1,000 | 184,0 | 1,046 | no aplica |
| one-shot | 1 | similitud | 1,000 | 1,000 | 232,5 | 0,215 | 0,800 |
| one-shot | 1 | aleatorio | 1,000 | 1,000 | 231,5 | 0,214 | 0,267 |
| 5-shot | 5 | similitud | 1,000 | 1,000 | 420,8 | 0,342 | 0,787 |
| 5-shot | 5 | aleatorio | 1,000 | 1,000 | 418,6 | 0,336 | 0,133 |

Resultados de test (15 ejemplos, comparacion final, precio de referencia de 0,15 USD por millon de tokens de entrada):

| Pipeline | k | Metodo | Accuracy | Macro F1 | Tokens medios de prompt | Latencia media (s/consulta) | Ejemplos con etiqueta correcta | USD por 1000 consultas | Latencia relativa vs zero-shot |
|---|---|---|---|---|---|---|---|---|---|
| zero-shot | 0 | none | 1,000 | 1,000 | 183,5 | 0,196 | no aplica | 0,028 | 1,000 |
| one-shot | 1 | similitud | 1,000 | 1,000 | 230,3 | 0,222 | 0,933 | 0,035 | 1,130 |
| one-shot | 1 | aleatorio | 1,000 | 1,000 | 230,9 | 0,231 | 0,067 | 0,035 | 1,178 |
| 5-shot | 5 | similitud | 1,000 | 1,000 | 417,9 | 0,336 | 0,880 | 0,063 | 1,711 |
| 5-shot | 5 | aleatorio | 1,000 | 1,000 | 418,1 | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB en float16 para los 4.000 millones de parametros, mas overhead de activaciones y cache KV; no cuantificado en la model card.
- GPU utilizada por el autor: una Tesla T4 (16 GB), suficiente para el modelo en float16 con contexto de 4.096 tokens.
- GPU recomendadas: T4 o superiores para reproducir el experimento; A100, H100 o RTX 4090 ofrecerian mayor throughput y menor latencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en float16 (por ejemplo RTX 3060 Ti, RTX 3070, RTX 4060 Ti), y en menos VRAM con cuantizacion a 8 o 4 bits, aunque esa configuracion no se documento.
- Opciones de despliegue: Transformers 5.17.0 con Outlines 1.3.3 para decodificacion restringida, tal como se describe. vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: 0,196 s por consulta en zero-shot y 0,336 s en 5-shot sobre T4, con prompts de 183 a 418 tokens. El throughput agregado no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Accuracy en la tarea | Licencia |
|---|---|---|---|---|---|
| shanexf/24679-garments-fewshot-qwen3 (este) | 4.000 M | 4.096 tokens | Prompting few-shot con Qwen3-4B-Instruct-2507 | 1,000 en test (15 ejemplos) | classroom-use-only |
| DistilBERT ajustado (referencia del mismo trabajo) | no disponible | no disponible | Fine-tuning supervisado sobre el mismo dataset | no disponible en la informacion | no disponible |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | 4.000 M | no disponible en la informacion | LLM instruction-tuned generico | no evaluado de forma aislada en la model card | no disponible en la informacion |

La comparacion con alternativas de la misma categoria (clasificadores dedicados de talla pequena) no esta cuantificada en la informacion disponible: el autor menciona el DistilBERT ajustado como punto de comparacion, pero no incluye sus metricas en la model card.

## Limitaciones y advertencias

- El conjunto de test tiene solo 15 ejemplos y el de validacion otros 15; un accuracy de 1,000 no es estadisticamente concluyente y no debe extrapolarse a catalogos reales.
- Las descripciones son ficticias, escritas por un companero de clase, sin marcas ni datos personales; el dominio no cubre vocabulario real de e-commerce.
- Solo se soporta ingles; no hay evaluacion multilingue.
- La licencia classroom-use-only restringe el uso comercial del artefacto y de sus prompts.
- El dataset asociado no tiene licencia asignada por su tarjeta, lo que anade incertidumbre sobre la redistribucion.
- El modelo base puede alucinar fuera de la tarea; la decodificacion restringida con Outlines mitiga el riesgo solo dentro de las cinco etiquetas.
- El limite de contexto usado es de 4.096 tokens; prompts mas largos o mas ejemplos pueden truncarse.
- No se documentan sesgos especificos, pero el modelo base Qwen3 puede heredar sesgos de su corpus de entrenamiento.
- La latencia medida en T4 no representa el rendimiento en GPUs modernas ni en despliegues con batching.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shanexf/24679-garments-fewshot-qwen3
- Dataset: https://huggingface.co/datasets/leixiang25/24679-hw1-text-garments
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Outlines (decodificacion restringida): no se proporciona enlace en la informacion disponible
- Paper o blog del autor: no disponible en la informacion proporcionada
