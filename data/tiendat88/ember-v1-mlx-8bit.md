# Tiendat88/ember-v1-mlx-8bit

## Resumen

`Tiendat88/ember-v1-mlx-8bit` es una conversión comunitaria a 8 bits en formato MLX del modelo de embeddings `llmrails/ember-v1`, orientada a búsqueda semántica en Mac con chips de Apple mediante la librería `mlx-embeddings`. El modelo base es un transformer tipo BERT de arquitectura encoder-only que produce representaciones vectoriales de frases y párrafos; esta versión cuantizada reduce el peso de los pesos de 1,34 GB a 356 MB manteniendo una similitud coseno de 0,9999 respecto al original.

La propuesta práctica es clara: permitir ejecutar un modelo de recuperación densa de buena calidad en hardware de consumo de Apple sin depender de GPUs dedicadas. El pipeline declarado es `sentence-similarity` y el modelo está pensado para generar embeddings que se comparan por producto escalar o similitud coseno, no para generación de texto.

Es relevante ahora porque el ecosistema MLX permite cuantizar modelos de embeddings a 8 y 6 bits con pérdidas mínimas de calidad (nDCG@10 de 97,0 frente a 97,1 en XQuAD en y 82,1 en ambos casos en SciFact), lo que abre la puerta a motores de búsqueda semántica local en portátiles y equipos de escritorio sin aceleradores dedicados. El autor no está afiliado a los autores originales del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only tipo BERT (arquitectura del modelo base `llmrails/ember-v1`) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado usado en los ejemplos y en la evaluación del autor) |
| Tipos de cuantizacion | 8-bit MLX (existe también una variante 6-bit de 273 MB del mismo autor) |
| Idiomas soportados | Inglés |
| Licencia | MIT (la misma que el modelo original) |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo BERT que genera un embedding por texto tomando el vector del primer token (CLS). La model card advierte explícitamente de que no debe usarse el campo `text_embeds` de la librería, porque esta arquitectura aplica mean-pooling y el modelo está entrenado para representar la frase en el token CLS. Los embeddings resultantes se normalizan L2 y se comparan por producto escalar o similitud coseno.

La cuantización a 8 bits se aplica sobre los pesos del modelo base `llmrails/ember-v1`, que ocupa 1,34 GB en precisión original y queda en 356 MB tras la conversión. El autor reporta una correlación de similitud coseno de 0,9999 entre los embeddings del modelo original y los de esta versión 8-bit. No se detallan en la información disponible los datos de entrenamiento del modelo base: número de tokens, composición del dataset ni si hubo RLHF o DPO. Para esos detalles la model card remite a la ficha de `llmrails/ember-v1`.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica y recuperación densa.
- Búsqueda semántica sobre corpus en inglés: codifica consultas y documentos y ordena por similitud coseno.
- Clasificación y agrupamiento no supervisado a partir de embeddings (k-means, clustering semántico).
- Deduplicación y detección de textos casi duplicados por distancia vectorial.
- Ejecución en Apple silicon mediante MLX, incluyendo MacBooks con chip Apple.
- No incluye generación de texto, razonamiento, código ni visión: es un modelo exclusivamente de representación.
- No hay soporte documentado de tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Búsqueda semántica local en aplicaciones de escritorio para Mac: el modelo codifica consultas y fragmentos de documentos con truncado a 512 tokens y permite un índice vectorial embebido en la propia aplicación, sin enviar datos a la nube gracias a los 356 MB de peso.
- Motor de preguntas y respuestas sobre documentación técnica en inglés: se combina el modelo con un LLM generador en una arquitectura RAG; el recuperador localiza los fragmentos relevantes y el generador redacta la respuesta.
- Sistemas de recomendación de contenido: se generan embeddings de artículos o productos y se recomienda por vecinos más cercanos en el espacio vectorial, con cálculo íntegramente en CPU/GPU integrada de Apple.
- Deduplicación de bases de datos de tickets o correos: se codifican los mensajes y se agrupan los que superan un umbral de similitud cosena, reduciendo el trabajo manual de clasificación.
- Filtrado de spam o detección de contenido repetido: el modelo compara cada mensaje entrante con una base de patrones conocidos mediante similitud vectorial y dispara alertas por encima de un umbral.
- Prototipado rápido de buscadores internos en equipos de desarrollo con Mac: al ser una conversión MLX de 356 MB, se puede cargar en memoria en segundos y probar pipelines de recuperación sin infraestructura de GPU.
- Evaluación de calidad de traducciones o parafrasis en inglés: se mide la similitud semántica entre la referencia y la hipótesis mediante el coseno de sus embeddings.

## Benchmarks y rendimiento

La model card del autor incluye una comparación entre la versión original y las cuantizadas, pero no hay resultados de benchmarks generales (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original `llmrails/ember-v1` | 1,34 GB | 97,1 | 82,1 | – |
| `Tiendat88/ember-v1-mlx-8bit` | 356 MB | 97,0 | 82,1 | 0,9999 |
| `Tiendat88/ember-v1-mlx-6bit` | 273 MB | 97,2 | 82,4 | 0,9988 |

Notas del autor sobre la metodología: XQuAD en usa 600 consultas sobre 240 documentos; SciFact usa 300 consultas sobre 2.000 documentos muestreados de un corpus de 5.183. El autor advierte de que los corpus muestreados producen puntuaciones más altas que el corpus completo y no son comparables con tablas de ranking públicas. Los textos se truncan a 512 tokens y solo se ha medido inglés.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,36 GB solo para los pesos en 8 bits (el repositorio ocupa 0,4 GB), más el overhead de activaciones y del tokenizador; el consumo real depende del tamaño del lote.
- Hardware recomendado: equipos con chip Apple (series M1, M2, M3, M4 y posteriores), que ejecutan MLX de forma nativa con memoria unificada; puede ejecutarse en cualquier Mac con suficiente RAM para cargar el modelo y el índice vectorial.
- GPU NVIDIA/AMD: no es el objetivo de esta conversión; el formato de pesos es MLX y la librería `mlx-embeddings` está orientada a Apple silicon. Para esas GPUs habría que usar el modelo original `llmrails/ember-v1` en formato estándar.
- Cabe holgadamente en GPU de consumo: 356 MB de pesos permiten inferencia en MacBook Air o Mac mini con 8 GB de RAM unificada.
- Opciones de despliegue: `mlx-embeddings` (librería indicada en la model card), con pipeline de tokenización mediante `transformers` y ejecución con `mlx.core`. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tiendat88/ember-v1-mlx-8bit` | No disponible (pesos de 356 MB) | 512 tokens | MLX safetensors 8-bit | MIT | Hugging Face, 0 descargas, 0 likes |
| `llmrails/ember-v1` (original) | No disponible (pesos de 1,34 GB) | 512 tokens según la evaluación | safetensors estándar | MIT | Hugging Face |
| `Tiendat88/ember-v1-mlx-6bit` | No disponible (pesos de 273 MB) | 512 tokens | MLX safetensors 6-bit | MIT | Hugging Face |

Comparativa ampliada con otros modelos de embeddings de la misma categoría (BERT encoder-only orientados a similitud semántica en inglés): no disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo base y el pipeline están declarados únicamente para `en`; no hay datos de rendimiento en castellano ni en otros idiomas.
- Ventana de 512 tokens: los documentos más largos deben trocearse; la truncación afecta a la calidad de la búsqueda sobre pasajes extensos.
- No es un modelo generativo: no debe esperarse respuesta en texto, razonamiento ni seguimiento de instrucciones; solo produce vectores.
- Riesgo de alucinación: no aplica en el sentido habitual, pero los embeddings pueden devolver falsos positivos de similitud en consultas cortas o ambiguas; conviene fijar umbrales de coseno calibrados.
- Sesgos: al ser un modelo entrenado sobre corpus en inglés, puede reflejar sesgos léxicos y culturales del dataset original; no hay análisis de sesgo en la model card.
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de copyright y el texto de la licencia.
- Es una conversión comunitaria no oficial: el autor no está afiliado a los autores de `llmrails/ember-v1` y no hay garantía de validación independiente de la cuantización.
- Uso de CLS obligatorio: si se integra en frameworks que aplican mean-pooling por defecto (como el campo `text_embeds` de `mlx-embeddings`), la calidad de los embeddings se degrada.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; conviene verificar la integridad de los pesos antes de desplegar en producción.
- Metodología de evaluación discutida por el propio autor: los resultados de XQuAD y SciFact se obtuvieron sobre corpus muestreados y no son comparables con rankings públicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/ember-v1-mlx-8bit
- Modelo base: https://huggingface.co/llmrails/ember-v1
- Variante 6-bit del mismo autor: https://huggingface.co/Tiendat88/ember-v1-mlx-6bit
- Librería de ejecución: https://github.com/Blaizzy/mlx-embeddings
