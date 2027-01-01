# Shravan84/khoj-search

## Resumen

Khoj search es un modelo de embeddings de frases derivado de intfloat/multilingual-e5-small (117,65 millones de parámetros) y ajustado por Shravan84 sobre el conjunto de datos Amazon Shopping Queries (ESCI). Su objetivo es alinear consultas en inglés, hinglish (inglés e hindi mezclados, por ejemplo "ladkiyon ke liye running shoes") y escritura devanagari con fichas de producto, de modo que las tres variantes recuperen los mismos resultados.

El problema que aborda es la brecha de recuperación entre el inglés y el code-mixing hindi-inglés, habitual en el comercio electrónico indio: el modelo base obtiene un NDCG@10 de 0,050 en consultas en escritura hindi frente al 0,440 de este ajuste. El modelo es relevante porque mantiene el tamaño pequeño (118M parámetros, repositorio de 0,7 GB) y se distribuye en formatos safetensors y ONNX, con una versión int8 para navegador.

Se publica bajo licencia MIT, con idiomas declarados inglés e hindi y pipeline de similitud de frases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (encoder de frases, base intfloat/multilingual-e5-small) |
| Parametros totales | 117.653.760 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | int8 (fichero `model_int8_words.onnx`); no se detallan otras |
| Idiomas soportados | Ingles (en), hindi (hi) y hinglish (code-mixed) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Es un encoder BERT de 117,65 millones de parámetros, inicializado desde `intfloat/multilingual-e5-small` y entrenado con la librería sentence-transformers como modelo de similitud de frases con embeddings normalizados. Las consultas se codifican con el prefijo `query: ` y las fichas de producto con `passage: `, siguiendo la convención de la familia E5.

El ajuste se realizó sobre el conjunto de datos ESCI de Amazon Shopping Queries (datasets `tasksource/esci`), con el objetivo de alinear consultas en inglés, hinglish y escritura devanagari sobre los mismos productos. La model card no detalla el número de tokens, la composición exacta del conjunto de entrenamiento ni el uso de RLHF o DPO. Se proporciona además una versión ONNX con tabla de palabras en int8 pensada para ejecución en navegador, que según el autor mantiene puntuaciones equivalentes en la práctica.

## Capacidades

- Generación de embeddings de frases para búsqueda semántica y recuperación (retrieval) de productos.
- Manejo de consultas en inglés, hinglish (escritura latina) y hindi en escritura devanagari.
- Alineación entre variantes lingüísticas de una misma consulta: los tres formatos recuperan los mismos productos.
- Tolerancia a erratas en consultas en hinglish (según las métricas publicadas).
- Similitud por producto escalar tras normalización de embeddings (`normalize_embeddings=True`).
- Ejecución en navegador mediante el fichero ONNX cuantizado a int8.
- Servicio compatible con text-embeddings-inference y endpoints de Hugging Face.
- No se declaran capacidades de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Búsqueda de producto en marketplace indio: el modelo indexa fichas de producto con el prefijo `passage: ` y codifica las consultas de compradores con `query: `, recuperando resultados equivalentes para consultas en inglés, hinglish y devanagari con NDCG@10 de 0,440, 0,415 y 0,289 respectivamente.
- Motor de búsqueda de tienda en navegador: con `model_int8_words.onnx` se puede ejecutar la codificación de la consulta en cliente sin servidor, útil para catálogos pequeños donde la privacidad y la latencia local importan.
- Deduplicación y normalización de catálogo: codificar títulos y descripciones de productos para agrupar fichas duplicadas o variantes lingüísticas del mismo artículo mediante similitud coseno.
- Enrutamiento de consultas en atención al cliente: clasificar o redirigir consultas escritas en hinglish hacia la ficha de producto o categoría correcta antes de atenderlas.
- Recomendación por similitud entre productos: usar los embeddings de `passage:` para construir vecinos más cercanos y generar listas de "productos similares".
- Evaluación de catálogos y control de calidad: medir el impacto de renombrar títulos o descripciones en la recuperación interna antes de publicar cambios en el catálogo.
- Filtrado de erratas en búsquedas: aprovechar la mejora en consultas con erratas (NDCG@10 de 0,347 frente a 0,254 del modelo base) para sugerir correcciones sin un corrector ortográfico adicional.

## Benchmarks y rendimiento

Métricas de la model card: NDCG@10 sobre un conjunto de test bloqueado con 164.900 productos evaluados y 8.956 consultas.

| Modelo | Parametros | Ingles | Hinglish | Hindi (devanagari) | Hinglish + erratas |
|---|---|---|---|---|---|
| multilingual-e5-small (base) | 118M | 0,426 | 0,332 | 0,050 | 0,254 |
| BGE-M3 | 568M | 0,402 | 0,359 | 0,248 | 0,291 |
| Khoj search (este modelo) | 118M | 0,440 | 0,415 | 0,289 | 0,347 |

## Requisitos de hardware

- Con 118M de parámetros, los pesos en fp32 ocupan aproximadamente 470 MB; en fp16, unos 235 MB, y la versión int8 ONNX aproximadamente 118 MB más la tabla de palabras.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares; también es viable en CPU para volúmenes moderados y en navegador con la versión ONNX.
- GPU de centro de datos (A100, H100) no son necesarias; solo tienen sentido para indexar catálogos muy grandes en paralelo.
- Despliegue: sentence-transformers en Python, text-embeddings-inference (etiqueta `text-embeddings-inference` y `endpoints_compatible`), ONNX Runtime para la versión web u ONNX, y servidores de embeddings compatibles con HTTP.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NDCG@10 ingles / hinglish / hindi / erratas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Khoj search (este modelo) | 118M | No disponible | 0,440 / 0,415 / 0,289 / 0,347 | MIT | Hugging Face (Shravan84/khoj-search) |
| intfloat/multilingual-e5-small | 118M | No disponible | 0,426 / 0,332 / 0,050 / 0,254 | MIT (según modelo base) | Hugging Face |
| BGE-M3 | 568M | No disponible | 0,402 / 0,359 / 0,248 / 0,291 | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- La negación se ignora: una consulta como "bina" ("sin") no se interpreta correctamente y puede devolver resultados opuestos a lo pedido.
- Las consultas de entrenamiento y test en hinglish fueron generadas por modelos de lenguaje, no por compradores reales, por lo que el rendimiento en hinglish del mundo real podría diferir de los números publicados.
- El rendimiento en hindi en escritura devanagari (0,289) sigue siendo el más bajo de las cuatro categorías evaluadas, aunque muy superior al modelo base.
- La longitud máxima de contexto no se detalla en la información disponible, por lo que conviene verificar la truncación de fichas de producto muy largas antes de ponerlo en producción.
- No se han documentado sesgos específicos; al tratarse de un ajuste sobre datos de Amazon Shopping Queries, los sesgos del catálogo y de las consultas de origen pueden heredarse.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el conjunto de datos ESCI subyacente; conviene revisar sus términos si el uso comercial es intensivo.
- El modelo no genera texto ni ejecuta acciones: solo produce embeddings, por lo que requiere una capa de recuperación o generación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Shravan84/khoj-search
- Repositorio del proyecto Khoj: https://github.com/shravansinghchauhan2021/khoj
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Conjunto de datos ESCI: https://huggingface.co/datasets/tasksource/esci
