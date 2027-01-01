# Tiendat88/ember-v1-mlx-6bit

## Resumen

`Tiendat88/ember-v1-mlx-6bit` es una conversion comunitaria a 6 bits en formato MLX del modelo de embeddings `llmrails/ember-v1`, un encoder BERT orientado a similitud semantica y recuperacion de texto. Lo publica el usuario Tiendat88 y esta pensado para ejecutar busqueda semantica en equipos con chip Apple Silicon mediante la libreria `mlx-embeddings`. No tiene relacion con los autores originales del modelo base.

La relevancia practica es el ahorro de memoria: el checkpoint ocupa 273 MB (0,3 GB en el repositorio) frente a 1,34 GB de la version original, con una degradacion minima segun las mediciones del autor (coseno de 0,9988 respecto al original). Resuelve el problema de desplegar un encoder de recuperacion de calidad en portatiles y estaciones Mac sin GPU dedicada, manteniendo la licencia MIT del modelo base.

Es importante senalar que el modelo es un encoder de embeddings, no un modelo generativo: produce representaciones vectoriales normalizadas, no texto. La arquitectura es BERT y el contexto de trabajo en los ejemplos de la model card esta limitado a 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder de embeddings, extraccion del token CLS) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (truncado usado en los ejemplos de la model card) |
| Tipos de cuantizacion | 6 bits (MLX); existe tambien una variante de 8 bits del mismo autor |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo es la cuantizacion a 6 bits de `llmrails/ember-v1`, que es un encoder de la familia BERT entrenado para similitud de frases y recuperacion. La conversion mantiene la arquitectura y solo reduce la precision de los pesos; la extraccion de embeddings se hace tomando el primer token (CLS) del `last_hidden_state` y normalizando el vector con la norma L2, segun el codigo de ejemplo de la model card. El autor advierte explicitamente de no usar la funcion `text_embeds` de `mlx-embeddings`, porque esta aplica mean-pooling y ese no es el mecanismo correcto para esta arquitectura.

No se dispone en la informacion proporcionada de los datos de entrenamiento del modelo original (numero de tokens, composicion del corpus, si hubo ajuste con objetivos contrastivos o similares). La model card remite a la ficha de `llmrails/ember-v1` para esos detalles. Tampoco se documenta ninguna innovacion tecnica adicional en la conversion, salvo la propia cuantizacion MLX de 6 bits.

## Capacidades

- Generacion de embeddings de texto en ingles para similitud semantica (pipeline `sentence-similarity`).
- Recuperacion semantica de documentos y busqueda por significado a partir de consultas en lenguaje natural.
- Similitud entre pares de frases mediante producto escalar de vectores normalizados.
- Ejecucion nativa en Apple Silicon mediante MLX (no requiere CUDA).
- Extraccion determinista del vector CLS; compatible con `mlx-embeddings` y tokenizadores de `transformers`.
- No soporta tool calling, agentes, generacion autoregresiva, vision ni audio: es un encoder.
- Solo ingles; no hay evaluacion ni soporte multilingue documentado.

## Casos de uso

- Busqueda semantica local en aplicaciones macOS: se embebe un corpus de documentos una vez y se consulta con vectores CLS normalizados; el modelo cabe en memoria con 273 MB y no necesita GPU dedicada, lo que lo hace apto para apps de escritorio con chip Apple.
- Motor de recomendacion de articulos o FAQs: se comparan embeddings de consultas y catalogo con producto escalar para ordenar resultados por relevancia sin servicios externos.
- Deduplicacion de contenido en ingles: se detectan textos casi identicos comparando la similitud coseno entre embeddings, util en pipelines de limpieza de datos.
- Clasificacion por prototipos: se construyen centroides de clase con embeddings y se asignan documentos nuevos al centroide mas cercano, evitando entrenar un clasificador supervisado.
- RAG sobre bases documentales pequenas: como componente de recuperacion en un sistema de preguntas y respuestas, con la precaucion del limite de 512 tokens por fragmento.
- Indexacion offline en portatiles de desarrolladores: integracion en herramientas CLI que necesiten buscar en historiales, notas o documentacion local sin conexion a red.

## Benchmarks y rendimiento

La model card del autor reporta metricas de calidad de recuperacion comparando la cuantizacion de 6 bits con la de 8 bits y con el modelo original. Las corpora de SciFact estan muestreadas, por lo que, segun el propio autor, los valores no son comparables con leaderboards.

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (`llmrails/ember-v1`) | 1,34 GB | 97,1 | 82,1 | – |
| 8-bit MLX (Tiendat88) | 356 MB | 97,0 | 82,1 | 0,9999 |
| 6-bit MLX (Tiendat88) | 273 MB | 97,2 | 82,4 | 0,9988 |

Detalles experimentales: XQuAD en usa 600 consultas sobre 240 documentos; SciFact usa 300 consultas sobre 2.000 documentos muestreados de un corpus de 5.183. Los textos se truncan a 512 tokens y solo se evaluo en ingles. Los valores de nDCG en SciFact corresponden a una corpus reducida, por lo que son mas altos que los de la corpus completa.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM/RAM estimada: 273 MB de pesos en disco; con overhead de ejecucion MLX, el consumo en memoria es de un orden similar, muy por debajo de 1 GB para lotes pequenos.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y derivados Pro/Max/Ultra) mediante MLX. No es compatible con CUDA de forma nativa.
- Cabe holgadamente en cualquier Mac con chip Apple y en memoria unificada del sistema (incluso 8 GB de RAM).
- Opciones de despliegue: `mlx-embeddings` (libreria oficial usada en el ejemplo) y el ecosistema MLX; no esta preparado para vLLM ni TGI. No se documenta un archivo GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. El tamano reducido (273 MB) sugiere tiempos de inferencia bajos en Apple Silicon, pero no existen mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tiendat88/ember-v1-mlx-6bit` | no disponible | 512 tokens | XQuAD en 97,2 nDCG@10; SciFact 82,4 (corpus muestreada) | MIT | MLX 6 bits, 273 MB |
| `Tiendat88/ember-v1-mlx-8bit` | no disponible | 512 tokens | XQuAD en 97,0; SciFact 82,1 | MIT | MLX 8 bits, 356 MB |
| `llmrails/ember-v1` (original) | no disponible | 512 tokens | XQuAD en 97,1; SciFact 82,1 | MIT | pesos completos, 1,34 GB |

El rendimiento de la cuantizacion a 6 bits es practicamente equivalente al original en las dos metricas medidas, con una diferencia de coseno de 0,0012. No se proporcionan modelos comparables de la misma categoria (por ejemplo, otros encoders de embeddings en MLX) en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo comunitario: no esta respaldado ni mantenido por los autores originales de `llmrails/ember-v1`.
- Solo ingles; no hay soporte ni evaluacion en otros idiomas.
- Contexto limitado a 512 tokens: documentos mas largos deben fragmentarse antes de la indexacion.
- No soporta generacion de texto ni otras tareas aparte de embeddings.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero pueden aparecer similitudes falsas por la perdida de precision de la cuantizacion a 6 bits, aunque la model card reporta coseno de 0,9988 con el original.
- Los benchmarks de SciFact se calcularon sobre una corpus muestreada, lo que infla las metricas y las hace incomparables con leaderboards publicos.
- Uso comercial permitido por la licencia MIT; conviene revisar tambien los terminos del modelo base `llmrails/ember-v1` para confirmar condiciones de atribucion.
- Requiere ecosistema Apple Silicon: en entornos Linux con CUDA no es desplegable de forma nativa.
- La model card especifica explicitamente no usar `text_embeds` de `mlx-embeddings` para este modelo; hacerlo con mean-pooling degrada la calidad de los embeddings.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Tiendat88/ember-v1-mlx-6bit
- Variante 8 bits del mismo autor: https://huggingface.co/Tiendat88/ember-v1-mlx-8bit
- Modelo base original: https://huggingface.co/llmrails/ember-v1
- Libreria `mlx-embeddings`: https://github.com/Blaizzy/mlx-embeddings
