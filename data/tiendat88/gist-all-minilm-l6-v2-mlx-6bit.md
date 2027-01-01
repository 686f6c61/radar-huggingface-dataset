# Tiendat88/GIST-all-MiniLM-L6-v2-mlx-6bit

## Resumen

GIST-all-MiniLM-L6-v2-mlx-6bit es una cuantizacion de 6 bits en formato MLX del modelo de embeddings avsolatorio/GIST-all-MiniLM-L6-v2, publicada por el usuario Tiendat88 como conversion comunitaria no afiliada a los autores originales. Se trata de un modelo BERT orientado a similitud semantica de frases (pipeline `sentence-similarity`) que genera embeddings densos de 384 dimensiones mediante mean pooling sobre la salida del encoder.

Su proposito es ejecutar busqueda semantica y recuperacion de texto en chips Apple (Apple Silicon) mediante la libreria mlx-embeddings, reduciendo el peso del checkpoint original de 91 MB a 19 MB. Es relevante para desarrolladores que despliegan motores de recuperacion en local en macOS sin acceso a GPU NVIDIA, ya que mantiene practicamente intacta la calidad del modelo original (coseno de 0.9986 frente al original en la evaluacion del autor).

La informacion disponible es limitada: no se publican detalles del dataset de entrenamiento del modelo base, ni el numero exacto de parametros, ni resultados de benchmarks mas alla de las dos metricas de recuperacion incluidas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), segun el tag `bert` del repositorio y el modelo base MiniLM |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado a 512 en las evaluaciones del autor) |
| Tipos de cuantizacion | 6 bits en formato MLX; el autor publica tambien una variante de 8 bits |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion a 6 bits del encoder BERT GIST-all-MiniLM-L6-v2 de avsolatorio, convertida al formato MLX para ejecucion en Apple Silicon. El uso de MLX implica un runtime optimizado para el framework de arrays de Apple, y el modelo se carga con la libreria `mlx-embeddings`. La generacion de embeddings se realiza con mean pooling ponderado por la mascara de atencion y normalizacion L2 del vector resultante, tal como muestra el ejemplo de codigo de la model card.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. La model card remite a la ficha del modelo original (avsolatorio/GIST-all-MiniLM-L6-v2) para los detalles de entrenamiento, limitaciones y citacion. Tampoco se documenta el procedimiento exacto de cuantizacion a 6 bits aplicado por el autor de la conversion.

## Capacidades

- Generacion de embeddings de frases para busqueda semantica y similitud textual.
- Recuperacion de documentos por significado (dense retrieval) en ingles.
- Mean pooling sobre la ultima capa oculta con normalizacion L2, adecuado para similitud coseno.
- Ejecucion en Apple Silicon mediante MLX y mlx-embeddings.
- Soporte de lotes (`padding=True`) y truncado configurable hasta 512 tokens.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica local en macOS: el modelo indexa documentos y consultas en ingles y permite recuperar pasajes relevantes por similitud coseno, todo en el dispositivo con un checkpoint de 19 MB.
- Asistente de preguntas y respuestas sobre documentacion tecnica: los embeddings alimentan un pipeline de recuperacion (RAG) en el que el modelo selecciona los fragmentos mas cercanos a la pregunta antes de pasarlos a un LLM generador.
- Duplicados y near-duplicates en bases de datos de texto: comparando embeddings de titulos o parrafos se detectan contenidos casi identicos en corpus de noticias o tickets de soporte.
- Clasificacion y agrupacion de textos: los vectores generados sirven como entrada a un clasificador ligero o a un algoritmo de clustering (k-means) para organizar correos, criticas o incidencias en ingles.
- Filtrado de contenido en pipelines de moderacion: la similitud frente a un conjunto de frases de referencia permite marcar mensajes proximos a patrones problematicos.
- Deduplicacion en la ingesta de datos de entrenamiento: integrado en un pipeline ETL, el modelo compara fragmentos de un corpus en ingles para eliminar repeticiones antes de entrenar otros modelos.
- Busqueda dentro de aplicaciones nativas de Apple: al ejecutarse con MLX sobre Neural Engine/GPU de Apple Silicon, puede incrustarse en una app de escritorio sin depender de servicios en la nube.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor de la conversion, que evalua recuperacion semantica en dos conjuntos en ingles y mide la fidelidad respecto al modelo original:

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| GIST-all-MiniLM-L6-v2 (original) | 91 MB | 94.6 | 72.9 | – |
| Version MLX 8-bit | 24 MB | 94.5 | 73.0 | 0.9999 |
| Version MLX 6-bit (este modelo) | 19 MB | 94.4 | 73.0 | 0.9986 |

Condiciones de evaluacion declaradas por el autor: XQuAD en con 600 preguntas sobre 240 documentos; SciFact con 300 preguntas sobre 2.000 documentos muestreados de un corpus de 5.183; textos truncados a 512 tokens; solo se mide ingles. El propio autor advierte de que los corpus muestreados producen puntuaciones mas altas que el corpus completo y que estos resultados no son comparables con clasificaciones publicas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el checkpoint ocupa 19 MB (6 bits) y el tamano del repositorio se lista como 0.0 GB, por lo que la huella de memoria en inferencia es minima.
- GPU recomendadas: no aplica GPU NVIDIA; el modelo esta pensado para Apple Silicon (chips M1, M2, M3 y posteriores) con el runtime MLX.
- Cabe con holgura en cualquier Mac con chip Apple; no se documenta soporte para CPU x86 ni CUDA.
- Opciones de despliegue: MLX con la libreria `mlx-embeddings` (instalada via `pip install mlx-embeddings`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamano del checkpoint | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GIST-all-MiniLM-L6-v2-mlx-6bit (este modelo) | BERT (MLX, 6 bits) | 19 MB | 512 tokens | en | MIT | Hugging Face, requiere MLX |
| GIST-all-MiniLM-L6-v2 (original) | BERT | 91 MB | 512 tokens | en | MIT | Hugging Face |
| GIST-all-MiniLM-L6-v2-mlx-8bit | BERT (MLX, 8 bits) | 24 MB | 512 tokens | en | MIT | Hugging Face |
| all-MiniLM-L6-v2 (modelo de referencia de la familia) | BERT | no disponible en la informacion | no disponible | en | no disponible en la informacion | Hugging Face |

La comparativa se limita a las variantes documentadas en la informacion disponible; no se aportan datos de rendimiento de modelos de terceros.

## Limitaciones y advertencias

- Solo soporta ingles: la model card indica `en` como unico idioma y las evaluaciones solo cubren ingles.
- Ventana de contexto de 512 tokens: los textos mas largos se truncan, lo que puede degradar la representacion de documentos extensos.
- Conversion comunitaria no oficial: el autor declara explicitamente que no esta afiliado a los autores originales del modelo base.
- Las metricas de XQuAD y SciFact se obtuvieron sobre corpus muestreados y no son comparables con leaderboards publicos.
- Dependencia de Apple Silicon: el formato MLX no es portable a GPUs NVIDIA ni a entornos x86 sin conversion adicional.
- Riesgo de alucinacion no aplica en sentido generativo, pero los embeddings pueden producir similitudes espurias en textos ambiguos o muy cortos.
- Sesgos: no disponibles en la informacion proporcionada; la model card remite a la ficha del modelo original para limitaciones y consideraciones eticas.
- Licencia MIT: permite uso comercial, pero se recomienda revisar los terminos y la citacion del modelo base antes de distribuirlo en produccion.
- El recuento de parametros aparece sin verificar en la informacion del repositorio, por lo que no debe inferirse el tamano del modelo a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/GIST-all-MiniLM-L6-v2-mlx-6bit
- Modelo base: https://huggingface.co/avsolatorio/GIST-all-MiniLM-L6-v2
- Variante 8 bits: https://huggingface.co/Tiendat88/GIST-all-MiniLM-L6-v2-mlx-8bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
