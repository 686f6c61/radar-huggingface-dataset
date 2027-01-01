# Tiendat88/bge-base-zh-v1.5-mlx-8bit

## Resumen

`Tiendat88/bge-base-zh-v1.5-mlx-8bit` es una cuantización de 8 bits en formato MLX del modelo de embeddings `BAAI/bge-base-zh-v1.5`, creada por un colaborador de la comunidad (Tiendat88) para ejecutar búsqueda semántica en chino sobre chips de Apple (Apple silicon). El modelo resuelve el problema de obtener representaciones vectoriales de frases y pasajes en chino con un coste de memoria reducido: ocupa 109 MB frente a los 409 MB de la versión original en precisión completa.

Se distribuye como repositorio de pesos `safetensors` para la librería `mlx`, con arquitectura BERT y pipeline `sentence-similarity`. Es relevante porque permite desplegar un modelo de recuperación densa en local, en un Mac, sin GPU dedicada, manteniendo una fidelidad de representación muy alta respecto al modelo original (coseno de 0,9998 y una caída de 0,1 puntos de nDCG@10 en el conjunto XQuAD zh).

Es una conversión comunitaria, no oficial de BAAI, y la licencia MIT se hereda del modelo base. El tokenizador y el procedimiento de embedding (token CLS, no *mean-pooling*) se documentan en la propia model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado y no se debe inferir del tamaño del repo) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en los experimentos de la model card) |
| Tipos de cuantización | 8-bit (MLX); existe también una variante 6-bit del mismo autor |
| Idiomas soportados | chino (`zh`) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantización de 8 bits del encoder BERT `BAAI/bge-base-zh-v1.5` de BAAI, preparada para la librería `mlx` y orientada a la generación de embeddings de frases en chino. La cuantización reduce el tamaño del repositorio a 109 MB (0,1 GB), frente a los 409 MB del original, y se acompaña de una variante de 6 bits (83 MB).

Se desconoce el proceso de entrenamiento del modelo base en la información disponible; la model card remite a la documentación de `BAAI/bge-base-zh-v1.5` para los detalles de entrenamiento, limitaciones y citación. No se indica si hubo RLHF, DPO ni ajuste con datos supervisados, ni la composición del dataset. Un detalle técnico destacable de la conversión es que la obtención del embedding debe hacerse con el token CLS (posición 0 del *last hidden state*, normalizado con norma L2), no con `text_embeds` de la librería, que aplica *mean-pooling* sobre esta arquitectura.

## Capacidades

- Generación de embeddings de texto en chino para similitud semántica y recuperación densa.
- Búsqueda semántica documento-consulta con puntuación por producto escalar de vectores normalizados.
- Soporte de *batch* y *padding* mediante el tokenizador de Hugging Face (`padding_side="right"`, truncado a 512 tokens).
- Ejecución en Apple silicon a través de `mlx-embeddings` y `mlx.core`.
- No está documentado como generador de texto, ni como soporte de *tool calling*, agentes, razonamiento multi-paso, visión o audio.
- Capacidad multilingüe limitada al chino (`zh`).

## Casos de uso

- Búsqueda semántica local en Mac: indexar corpus de documentos en chino y recuperar los más relevantes mediante similitud coseno, aprovechando los 109 MB de tamaño para mantener el modelo en memoria.
- Sistemas de pregunta-respuesta con recuperación aumentada (RAG) en chino: el modelo actúa como *encoder* de consultas y pasajes, con la ventaja de funcionar sin GPU dedicada.
- Deduplicación y agrupación de textos: generar embeddings por *batch* y detectar duplicados o clústeres por similitud de vectores.
- Clasificación de textos por similitud a prototipos: calcular embeddings de ejemplos etiquetados y asignar cada texto nuevo a la clase más cercana.
- Filtrado de contenido o moderación: comparar cada texto con una lista de enunciados de referencia mediante similitud coseno normalizada.
- Búsqueda sobre catálogos de productos o comercio electrónico en chino: la model card reporta nDCG@10 de 91,6 en su conjunto Ecom (400 consultas sobre 2.000 documentos muestreados de un índice de 100.902).
- Prototipos de recuperación de documentos en entornos de desarrollo: instalación ligera (`mlx-embeddings`) y ejecución local sin infraestructura de servidor.

## Benchmarks y rendimiento

Datos proporcionados por la model card del autor. Las métricas se midieron solo en chino, con textos truncados a 512 tokens. Los conjuntos marcados como muestreados puntúan más alto que en el corpus completo y no son comparables con tablas de ranking públicas.

| Modelo | Tamaño | XQuAD zh nDCG@10 | Ecom nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (`BAAI/bge-base-zh-v1.5`) | 409 MB | 93,2 | 91,6 | – |
| 8-bit (`Tiendat88/bge-base-zh-v1.5-mlx-8bit`) | 109 MB | 93,1 | 91,6 | 0,9998 |
| 6-bit (`Tiendat88/bge-base-zh-v1.5-mlx-6bit`) | 83 MB | 92,9 | 91,3 | 0,9972 |

Detalle de los conjuntos: XQuAD zh comprende 600 consultas sobre 240 documentos; Ecom, 400 consultas sobre 2.000 documentos muestreados de un índice de 100.902.

## Requisitos de hardware

- Tamaño de pesos: 109 MB (8-bit) en el repositorio verificado (0,1 GB).
- VRAM/unified memory estimada: no disponible de forma explícita; por el tamaño de pesos y la arquitectura BERT de tipo base, el requisito de memoria es reducido, pero no se ha publicado una cifra concreta.
- GPU recomendadas: chips de Apple (Apple silicon) con soporte MLX; el autor no indica modelos concretos de GPU NVIDIA ni de otro fabricante.
- No se documenta compatibilidad con GPU de consumo basada en CUDA; el formato MLX está pensado para Apple silicon.
- Opciones de despliegue: `mlx-embeddings` sobre MLX; el tokenizador se carga con `transformers` (`AutoTokenizer`). No hay indicación de soporte de vLLM, TGI, Ollama o llama.cpp.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `Tiendat88/bge-base-zh-v1.5-mlx-8bit` | no disponible (base BERT) | 512 tokens | MIT | safetensors MLX | HF, 0 descargas, 0 likes |
| `BAAI/bge-base-zh-v1.5` (original) | no disponible | 512 tokens | MIT | safetensors | HF (modelo base oficial) |
| `Tiendat88/bge-base-zh-v1.5-mlx-6bit` | no disponible (base BERT) | 512 tokens | MIT | safetensors MLX | HF |

La diferencia medible entre las tres variantes es el tamaño (409, 109 y 83 MB) y la fidelidad frente al original (coseno 0,9998 y 0,9972 respectivamente). No se han encontrado otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Solo se ha evaluado en chino; no hay datos de rendimiento en otros idiomas.
- El contexto de entrada está limitado a 512 tokens en los experimentos; los textos más largos deben truncarse o dividirse.
- Riesgo de alucinación y sesgos: no se documentan en la model card; la ficha remite a las limitaciones del modelo base `BAAI/bge-base-zh-v1.5`.
- Es una conversión comunitaria, no afiliada a los autores originales; la calidad de la cuantización depende de la conversión, aunque las métricas indican una pérdida mínima.
- Es obligatorio usar el token CLS (posición 0) y no `text_embeds` de la librería, que aplica *mean-pooling* y daría representaciones distintas de las evaluadas.
- Los benchmarks de la model card usan corpus muestreados y no son comparables con clasificaciones públicas.
- Licencia MIT, heredada del modelo original; no se indican restricciones adicionales de uso comercial.
- El modelo no genera texto ni ofrece razonamiento, *tool calling* o soporte de agentes.
- Repositorio con 0 descargas y 0 likes; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/bge-base-zh-v1.5-mlx-8bit
- Modelo base: https://huggingface.co/BAAI/bge-base-zh-v1.5
- Variante 6-bit: https://huggingface.co/Tiendat88/bge-base-zh-v1.5-mlx-6bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
