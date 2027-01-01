# Tiendat88/mdbr-leaf-mt-mlx-6bit

## Resumen

`Tiendat88/mdbr-leaf-mt-mlx-6bit` es una conversión comunitaria a cuantización de 6 bits en formato MLX del modelo de embeddings `MongoDB/mdbr-leaf-mt`, orientada a búsqueda semántica en Apple silicon (Mac con chip Apple). El autor de la conversión es el usuario Tiendat88 y no está afiliado a los autores originales. El modelo se carga con la librería `mlx-embeddings` y produce representaciones vectoriales normalizadas a partir de documentos y consultas en inglés.

El interés de esta versión radica en su tamaño reducido: 19 MB frente a los 91 MB de los pesos originales, lo que facilita la inferencia local en equipos con memoria unificada. Según la model card, la pérdida de calidad respecto al modelo original es mínima en las métricas evaluadas (nDCG@10 de 95,6 en XQuAD en frente a 95,5 del original), con una similitud coseno media de 0,9990 respecto a los vectores del modelo base.

Se trata de un modelo derivado, de pipeline `sentence-similarity`, con licencia Apache 2.0 heredada del original y soporte exclusivamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (modelo de embeddings, según la etiqueta `bert` del repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado máximo usado en la evaluación y en el ejemplo de uso) |
| Tipos de cuantizacion | 6 bits (MLX) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (incluye `dense.safetensors` para la capa de proyección) |

## Arquitectura y entrenamiento

La model card identifica el modelo base como `MongoDB/mdbr-leaf-mt`, un modelo de tipo BERT para generación de embeddings. Esta versión concreta no se ha entrenado desde cero: es una cuantización de 6 bits en formato MLX de los pesos del modelo original, realizada por un tercero. El proceso de extracción de embeddings utiliza *mean pooling* sobre las salidas del modelo y aplica después la capa de proyección (`dense.safetensors`) antes de normalizar los vectores con norma L2.

No se dispone de información sobre la composición del dataset de entrenamiento original, el número de tokens empleados, ni si hubo etapas de ajuste con datos etiquetados. La model card remite a la página de `MongoDB/mdbr-leaf-mt` para los detalles de entrenamiento, limitaciones y citación del modelo original.

## Capacidades

- Generación de embeddings de frases y pasajes para búsqueda semántica y *sentence similarity*.
- Recuperación densa (*dense retrieval*) en inglés: permite indexar documentos y consultar por similitud coseno.
- Soporte de prefijos de instrucción para consultas, tal como muestra el ejemplo: `"Represent this sentence for searching relevant passages: "`.
- *Mean pooling* sobre tokens con máscara de atención y proyección final mediante capa densa.
- Ejecución local en Apple silicon mediante `mlx-embeddings`.
- No soporta tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de representación vectorial.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Búsqueda semántica local en aplicaciones de escritorio para macOS: indexar un corpus pequeño (documentación, notas, correos) y recuperar pasajes relevantes por similitud coseno sin depender de servicios en la nube, aprovechando que los pesos ocupan 19 MB.
- Motor de recuperación en asistentes personales offline: integrar el modelo en una app con MLX para emparejar preguntas del usuario con fragmentos de una base documental en inglés, con latencia baja al ejecutarse en memoria unificada.
- Clasificación y agrupamiento de textos: calcular embeddings de un conjunto de documentos y aplicar clustering o clasificación por vecino más cercano, útil en tareas de triaje de tickets o etiquetado semántico.
- Deduplicación de contenidos: detectar documentos o frases casi idénticas comparando las representaciones normalizadas, con umbral de similitud coseno ajustable.
- RAG ligero en prototipos: usar el modelo como retriever para un pipeline de generación aumentada con contexto, restringido a textos en inglés de hasta 512 tokens por fragmento.
- Evaluación comparativa de cuantizaciones: servir como referencia para medir el impacto de la cuantización de 6 bits frente a las versiones de 8 bits y original en un mismo corpus.

## Benchmarks y rendimiento

| Modelo | Tamaño | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (`MongoDB/mdbr-leaf-mt`) | 91 MB | 95,5 | 80,8 | — |
| MLX 8-bit (`Tiendat88/mdbr-leaf-mt-mlx-8bit`) | 25 MB | 95,6 | 80,8 | 0,9999 |
| MLX 6-bit (este modelo) | 19 MB | 95,6 | 80,2 | 0,9990 |

Notas sobre la metodología publicadas por el autor: XQuAD en comprende 600 consultas sobre 240 documentos; SciFact, 300 consultas sobre 2.000 documentos muestreados de un corpus de 5.183. Al emplear corpus muestreados, las puntuaciones resultan más altas que sobre el corpus completo y no son comparables con los rankings públicos. Los textos se truncan a 512 tokens y solo se evaluó inglés.

## Requisitos de hardware

- Tamaño de pesos: 19 MB, según la model card. La VRAM necesaria para inferencia es muy reducida y cabe en cualquier Mac con chip Apple (memoria unificada).
- GPU recomendadas: Apple silicon (M1, M2, M3 y posteriores) mediante el framework MLX; no hay soporte CUDA en esta versión.
- Consumo en GPU de consumo: apta para equipos de escritorio y portátiles con chip Apple; no aplica para GPU NVIDIA o AMD en este formato.
- Despliegue: librería `mlx-embeddings` con `mlx.core`; no se mencionan opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño | Formato | Contexto | XQuAD en nDCG@10 | SciFact nDCG@10 | Licencia |
|---|---|---|---|---|---|---|
| `Tiendat88/mdbr-leaf-mt-mlx-6bit` | 19 MB | MLX safetensors 6-bit | 512 tokens | 95,6 | 80,2 | Apache 2.0 |
| `Tiendat88/mdbr-leaf-mt-mlx-8bit` | 25 MB | MLX safetensors 8-bit | 512 tokens | 95,6 | 80,8 | Apache 2.0 |
| `MongoDB/mdbr-leaf-mt` | 91 MB | no disponible | no disponible | 95,5 | 80,8 | Apache 2.0 |

La versión de 6 bits reduce el tamaño a menos de una cuarta parte del original con una caída de 0,6 puntos en SciFact y una similitud coseno de 0,9990 con los vectores originales. Frente a la versión de 8 bits, ahorra 6 MB adicionales a costa de una ligera pérdida en SciFact. No se dispone de otros modelos comparables con datos en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión comunitaria: el autor de la model card indica que no está afiliado a los autores originales del modelo base. La reproducibilidad de la cuantización no está verificada por terceros.
- Solo inglés: los idiomas distintos del inglés no están evaluados ni soportados.
- Contexto limitado a 512 tokens: los textos más largos se truncan, lo que puede degradar la recuperación de pasajes extensos.
- Los benchmarks se obtuvieron sobre corpus muestreados (240 documentos en XQuAD, 2.000 en SciFact), por lo que las puntuaciones no son comparables con los rankings públicos.
- El modelo es de embeddings y no genera texto; no debe utilizarse para tareas de generación ni razonamiento.
- Licencia Apache 2.0 heredada del modelo original; para el detalle de restricciones y citación hay que consultar la model card de `MongoDB/mdbr-leaf-mt`.
- Riesgo de alucinación: no aplica de forma directa al ser un modelo de representación, aunque los embeddings de baja cuantización pueden introducir errores de recuperación en dominios muy específicos; la similitud coseno de 0,9990 con el original sugiere un impacto mínimo.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/mdbr-leaf-mt-mlx-6bit
- Modelo base: https://huggingface.co/MongoDB/mdbr-leaf-mt
- Versión MLX 8-bit: https://huggingface.co/Tiendat88/mdbr-leaf-mt-mlx-8bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
