# Tiendat88/mdbr-leaf-mt-mlx-8bit

## Resumen

`Tiendat88/mdbr-leaf-mt-mlx-8bit` es una cuantizacion en 8 bits del modelo de embeddings `MongoDB/mdbr-leaf-mt`, convertida al formato MLX para su ejecucion en Apple Silicon. El modelo base es un transformer tipo BERT orientado a generacion de embeddings de frases (pipeline `sentence-similarity`), y esta variante reduce el peso del repositorio a aproximadamente 25 MB frente a los 91 MB del original, con una similitud coseno de 0.9999 respecto a la version sin cuantizar.

El modelo resuelve tareas de busqueda semantica y recuperacion de pasajes mediante embeddings densos, con un pooling de media sobre los tokens y una capa de proyeccion propia del modelo original. Es relevante porque permite ejecutar recuperacion semantica de baja latencia completamente en local en equipos Mac con chip Apple, sin depender de GPU dedicada ni de servicios en la nube, y con un impacto en disco minimo.

Se trata de una conversion de la comunidad (autor `Tiendat88`), no afiliada a los autores originales de MongoDB. La model card documenta uso con la libreria `mlx-embeddings`, contexto de truncado a 512 tokens y evaluacion exclusiva en ingles. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (modelo de embeddings de frases, pooling de media) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado indicado en la model card) |
| Tipos de cuantizacion | 8 bits (MLX); existe tambien una variante de 6 bits del mismo autor |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con fichero `dense.safetensors` para la capa de proyeccion |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `MongoDB/mdbr-leaf-mt`, un transformer tipo BERT empleado para generar embeddings de frases. Esta variante aplica cuantizacion de 8 bits con el framework MLX de Apple y mantiene la capa de proyeccion del modelo original en un fichero `dense.safetensors` separado. El calculo de embeddings usa mean pooling sobre los tokens, ponderado por la mascara de atencion, seguido de la proyeccion y normalizacion L2.

Los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF/DPO u otras tecnicas) no estan disponibles en la informacion proporcionada. La model card remite a la ficha de `MongoDB/mdbr-leaf-mt` para la informacion de entrenamiento, limitaciones y citacion. La conversion a 8 bits no reentrena el modelo: segun la tabla de la model card, la similitud coseno con la version original es de 0.9999 y el rendimiento en los benchmarks medidos es practicamente identico.

## Capacidades

- Generacion de embeddings densos de frases y pasajes para similitud semantica y recuperacion.
- Busqueda semantica y ranking de documentos mediante producto escalar o similitud coseno entre embeddings.
- Recuperacion de pasajes relevantes ante una consulta, con prefijo de instruccion recomendado en la model card ("Represent this sentence for searching relevant passages:").
- Mean pooling sobre tokens con soporte de mascara de atencion y truncado a 512 tokens.
- Ejecucion en Apple Silicon mediante `mlx-embeddings` y `mlx.core`.
- No dispone de generacion de texto, razonamiento generativo, codigo, matematicas, vision, tool calling ni modo de pensamiento (etiquetas think): es un modelo exclusivamente de embeddings.
- Soporte multilingue limitado al ingles segun la model card.

## Casos de uso

- Busqueda semantica local en aplicaciones de escritorio para macOS: el modelo se ejecuta con MLX sobre el chip Apple sin GPU dedicada, con 25 MB de pesos y embeddings normalizados listos para indexar y consultar en local.
- Recuperacion de pasajes en un pipeline RAG de pequena escala: se codifican los fragmentos de documentos con el modelo, se almacenan los vectores y se recuperan los mas similares a la consulta usando el prefijo de instruccion documentado.
- Clasificacion de texto por similitud a prototipos: al generar embeddings de frases y compararlos con embeddings de etiquetas o ejemplos de referencia, se pueden construir clasificadores sin entrenamiento adicional.
- Deduplicacion de documentos o deteccion de contenido casi duplicado: la similitud coseno entre embeddings permite agrupar textos equivalentes o muy parecidos en corpus en ingles.
- Filtrado previo en motores de busqueda hibrida: el modelo actua como etapa de recuperacion densa que complementa la busqueda por palabras clave antes de un reordenamiento posterior.
- Prototipado rapido en portatiles Mac: al no requerir CUDA ni infraestructura de servidor, permite iterar sobre pipelines de recuperacion en desarrollo antes de desplegarlos en produccion.

## Benchmarks y rendimiento

La model card del autor proporciona resultados de evaluacion propios, medidos sobre corpus muestreados y no comparables con leaderboards oficiales:

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (`MongoDB/mdbr-leaf-mt`) | 91 MB | 95.5 | 80.8 | - |
| 8-bit (este modelo) | 25 MB | 95.6 | 80.8 | 0.9999 |
| 6-bit (variante del mismo autor) | 19 MB | 95.6 | 80.2 | 0.9990 |

Condiciones de la evaluacion segun la model card: XQuAD en con 600 consultas sobre 240 documentos; SciFact con 300 consultas sobre 2.000 documentos muestreados de un corpus de 5.183; textos truncados a 512 tokens; solo se midio ingles. El autor advierte de que los corpus muestreados producen puntuaciones mas altas que el corpus completo y no son comparables con las tablas de ranking publicas. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplicable en el sentido convencional; el modelo esta pensado para memoria unificada de Apple Silicon. Con 25 MB de pesos en 8 bits, el modelo cabe con holgura en cualquier Mac con chip Apple.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3 y posteriores) mediante MLX. No se proporcionan requisitos para GPU NVIDIA o AMD, ya que el formato MLX es especifico de Apple.
- Cabe en hardware de consumo: si, en cualquier Mac con chip Apple, dado que el repositorio ocupa aproximadamente 25 MB.
- Opciones de despliegue: `mlx-embeddings` con `mlx.core` para Apple Silicon; el ejemplo de la model card usa `huggingface_hub` para descargar el repositorio y `transformers` para el tokenizador. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | XQuAD en nDCG@10 | SciFact nDCG@10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Tiendat88/mdbr-leaf-mt-mlx-8bit` | 25 MB | 512 tokens | 95.6 | 80.8 | Apache 2.0 | MLX (Apple Silicon) |
| `MongoDB/mdbr-leaf-mt` (original) | 91 MB | 512 tokens | 95.5 | 80.8 | Apache 2.0 | safetensors estandar |
| `Tiendat88/mdbr-leaf-mt-mlx-6bit` | 19 MB | 512 tokens | 95.6 | 80.2 | Apache 2.0 | MLX (Apple Silicon) |

No se dispone de comparativas con otros modelos de embeddings de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion comunitaria, no oficial: la model card indica explicitamente que no esta afiliada a los autores originales.
- Solo se ha evaluado en ingles; no hay datos de rendimiento en castellano ni en otros idiomas.
- El contexto esta limitado a 512 tokens con truncado: los documentos mas largos pierden informacion.
- Las puntuaciones de los benchmarks proceden de corpus muestreados y no son comparables con las tablas de ranking publicas.
- El ejemplo de la model card incluye el prefijo "Represent this sentence for searching relevant passages:" para las consultas; omitirlo puede degradar la recuperacion, aunque la model card no cuantifica el efecto.
- Formato MLX exclusivo de Apple Silicon: no es directamente desplegable en entornos con GPU NVIDIA o servidores Linux sin rehacer la conversion.
- El modelo no genera texto ni responde preguntas: cualquier uso como chatbot o RAG requiere un modelo generativo adicional.
- Al ser un modelo de similitud semantica, puede recuperar pasajes superficialmente parecidos pero no relevantes; en produccion conviene combinarlo con un reordenador.
- La model card no documenta sesgos conocidos ni tasas de alucinacion; los detalles de limitaciones remiten a la ficha del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/mdbr-leaf-mt-mlx-8bit
- Modelo base original: https://huggingface.co/MongoDB/mdbr-leaf-mt
- Variante 6-bit: https://huggingface.co/Tiendat88/mdbr-leaf-mt-mlx-6bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
