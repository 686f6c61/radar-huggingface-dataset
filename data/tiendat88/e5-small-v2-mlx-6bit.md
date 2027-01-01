# Tiendat88/e5-small-v2-mlx-6bit

## Resumen

`e5-small-v2-mlx-6bit` es una conversion comunitaria a 6 bits en formato MLX del modelo de embeddings `intfloat/e5-small-v2`, orientada a busqueda semantica en Apple silicon mediante la libreria `mlx-embeddings`. Lo publica el usuario Tiendat88 y no tiene relacion con los autores originales. El modelo base es un transformer BERT de tipo encoder, disenado para generar representaciones vectoriales de frases y pasajes.

La propuesta principal es reducir el peso del checkpoint original de 133 MB a 27 MB, manteniendo practicamente intacta la calidad de recuperacion: segun la model card, el nDCG@10 en XQuAD en pasa de 97,5 a 97,4 y en SciFact de 76,7 a 76,4, con una similitud coseno media frente al original de 0,9989. Esto permite ejecutar un motor de busqueda semantica local en portatiles y equipos Mac sin GPU dedicada.

Su relevancia practica es acotada: no es un modelo generativo ni un LLM, sino un encoder de embeddings en un unico idioma (ingles) y con un contexto de 512 tokens. Resulta util para prototipos de RAG, deduplicacion de textos y recuperacion semantica de bajo coste en entornos Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder) con pooling por media de tokens |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado a 512 en la evaluacion de la model card) |
| Tipos de cuantizacion | 6-bit MLX (existe tambien una variante 8-bit del mismo autor) |
| Idiomas soportados | Ingles (`en`); solo se ha medido ingles |
| Licencia | MIT |
| Formato de pesos | Safetensors para el runtime MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion a 6 bits de `intfloat/e5-small-v2`, que a su vez es un encoder basado en BERT entrenado para tareas de similitud semantica y recuperacion. La conversion utiliza el formato y las utilidades de MLX, la libreria de Apple para ejecutar modelos en chips M-series, a traves de `mlx-embeddings`. La model card indica que el pooling utilizado es la media de tokens, aunque el ejemplo de codigo incluido en la propia card implementa un pooling de media ponderado por la mascara de atencion; conviene verificar cual se espera en produccion.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, tecnicas de ajuste como RLHF o DPO, ni innovaciones tecnicas adicionales de la cuantizacion. Tampoco se detalla el esquema exacto de cuantizacion (por ejemplo, parametros de grupo o si se cuantizan solo las matrices lineales). Para conocer el proceso de entrenamiento original hay que consultar la model card de `intfloat/e5-small-v2`.

## Capacidades

- Generacion de embeddings de frases y pasajes para similitud semantica y recuperacion de informacion.
- Busqueda semantica y vectorial: permite puntuar documentos frente a consultas mediante producto escalar de embeddings normalizados.
- Similitud oracional y deduplicacion de textos, gracias a la normalizacion de los vectores resultantes.
- Uso en pipelines de RAG como paso de recuperacion, siempre en ingles.
- Prefijos recomendados por la familia E5: "query: " para consultas y "passage: " para documentos, tal como se muestra en el ejemplo de la model card.
- Capacidad multilingue: no disponible; solo se ha evaluado ingles.
- Tool calling, agentes, razonamiento multi-paso, vision y audio: no soportados (es un encoder de embeddings, no un modelo generativo).

## Casos de uso

- Busqueda semantica local en macOS: el modelo se ejecuta con `mlx-embeddings` sobre Apple silicon y permite indexar corpus pequenos en el propio portatil, con un checkpoint de 27 MB y latencias bajas por ser un modelo pequeno.
- Recuperacion en pipelines RAG: como primera etapa de un sistema de preguntas y respuestas en ingles, se codifican los pasajes con prefijo "passage: " y las consultas con prefijo "query: ", y se seleccionan los mas similares por coseno antes de pasarlos a un LLM generador.
- Deduplicacion de registros: para detectar fichas, titulos o articulos duplicados en un catalogo, se generan embeddings del campo de texto y se agrupan por umbral de similitud coseno.
- Clasificacion y clustering de textos cortos: permite agrupar tickets, resenas o titulos por tema sin entrenar un modelo clasificador, usando los embeddings como entrada de un algoritmo de clustering.
- Prototipado rapido de funcionalidades de recomendacion por contenido: se calculan embeddings de articulos o documentos y se recomiendan los mas cercanos al elemento de referencia.
- Evalucion comparativa de cuantizaciones: sirve para medir y comparar variantes de 6 y 8 bits frente al original en tareas de recuperacion, como hace la propia model card con XQuAD en y SciFact.

## Benchmarks y rendimiento

Datos publicados en la model card del autor. XQuAD en: 600 consultas sobre 240 pasajes. SciFact: 300 consultas sobre una muestra de 2.000 resumenes de un corpus de 5.183, por lo que las puntuaciones no son comparables con los leaderboards publicos. Textos truncados a 512 tokens y evaluados solo en ingles.

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| intfloat/e5-small-v2 (original) | 133 MB | 97,5 | 76,7 | referencia |
| e5-small-v2-mlx-8bit | 36 MB | 97,4 | 76,5 | 0,9999 |
| e5-small-v2-mlx-6bit (este) | 27 MB | 97,4 | 76,4 | 0,9989 |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K), ya que no aplican a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint ocupa 27 MB en disco y un encoder pequeno de la familia E5-small ronda los cientos de MB en memoria activa con contexto de 512 tokens. Cifra a confirmar mediante medicion propia.
- GPU recomendadas: Apple silicon (serie M) por el runtime MLX; el modelo base, al ser una arquitectura BERT pequena, tambien puede ejecutarse en CPU y en cualquier GPU comun.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU de consumo y en CPU, dado el reducido tamano del checkpoint.
- Opciones de despliegue: `mlx-embeddings` (runtime previsto por el autor) y, para la variante original sin cuantizar, `transformers`, `sentence-transformers`, vLLM o TGI. La disponibilidad de formatos GGUF u Ollama para esta cuantizacion concreta no esta documentada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Cuantizacion | Contexto | Idiomas | Licencia | Rendimiento en comparativa del autor |
|---|---|---|---|---|---|---|
| intfloat/e5-small-v2 | 133 MB | Original (no cuantizado) | 512 tokens | Ingles | MIT | 97,5 XQuAD en / 76,7 SciFact |
| Tiendat88/e5-small-v2-mlx-8bit | 36 MB | 8-bit MLX | 512 tokens | Ingles | MIT | 97,4 XQuAD en / 76,5 SciFact |
| Tiendat88/e5-small-v2-mlx-6bit | 27 MB | 6-bit MLX | 512 tokens | Ingles | MIT | 97,4 XQuAD en / 76,4 SciFact |

Comparativa frente a otras familias de modelos de embeddings (por ejemplo modelos de la serie multimodal-e5, BGE o GTE): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo detecta ingles de forma declarada; no hay evidencia de calidad en castellano ni en otros idiomas.
- Contexto limitado a 512 tokens: textos mas largos se truncan, lo que perjudica la recuperacion sobre documentos largos.
- No es un modelo generativo: no puede responder preguntas, generar texto ni ejecutar tool calling.
- Riesgo de alucinacion no aplica directamente, pero si aplican los sesgos heredados del corpus de entrenamiento del modelo base y fallos de recuperacion por similitud semantica superficial.
- Cuantizacion comunitaria a 6 bits sin publicar el esquema detallado: puede haber pequenas perdidas de calidad en dominios no evaluados, aunque la similitud coseno con el original es 0,9989.
- El ejemplo de la model card describe pooling por media de tokens pero el codigo implementa media ponderada por mascara; conviene fijar y validar el mecanismo de pooling antes de usar en produccion.
- Licencia MIT, sin restricciones conocidas para uso comercial; los derechos y condiciones derivan del modelo base `intfloat/e5-small-v2`.
- El modelo tiene 0 descargas y 0 likes en el momento de la captura, sin historial de mantenimiento ni comunidad, por lo que debe validarse antes de integrarlo en produccion.
- No hay informacion sobre benchmarks fuera de las dos tareas de la model card ni sobre versiones posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/e5-small-v2-mlx-6bit
- Modelo base: https://huggingface.co/intfloat/e5-small-v2
- Variante 8-bit del mismo autor: https://huggingface.co/Tiendat88/e5-small-v2-mlx-8bit
- Libreria de inferencia: https://github.com/Blaizzy/mlx-embeddings
