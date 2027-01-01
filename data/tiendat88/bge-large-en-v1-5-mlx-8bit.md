# Tiendat88/bge-large-en-v1.5-mlx-8bit

## Resumen

`Tiendat88/bge-large-en-v1.5-mlx-8bit` es una cuantización a 8 bits en formato MLX del modelo de embeddings de frases `BAAI/bge-large-en-v1.5`, orientada a la búsqueda semántica en equipos con silicio de Apple. Lo publica el usuario `Tiendat88` como conversión comunitaria, sin vinculación con los autores originales de BAAI, y se apoya en la librería `mlx-embeddings` para su carga e inferencia.

El modelo resuelve la tarea de *sentence similarity*: transforma textos en vectores densos normalizados que permiten recuperar pasajes relevantes mediante similitud coseno. Su relevancia práctica está en el tamaño: pasa de 1,34 GB del modelo original a unos 356 MB (0,4 GB de repositorio), manteniendo una fidelidad casi total respecto al original (coseno de 0,9999 y nDCG@10 prácticamente idéntico en XQuAD en y SciFact según la model card).

La arquitectura de base es BERT (familia Transformer encoder) y el modelo trabaja únicamente en inglés, con textos truncados a 512 tokens. Es una pieza de infraestructura para pipelines de RAG, búsqueda documental y deduplicación semántica en local, no un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (Transformer encoder), base de `BAAI/bge-large-en-v1.5` |
| Parametros totales | no disponible (el recuento de parámetros no se ha verificado y no se infiere del tamaño de pesos) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (truncado en los ejemplos y evaluaciones de la model card) |
| Tipos de cuantizacion | 8-bit (MLX); el mismo autor publica una variante de 6-bit |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo es una cuantización de 8 bits del encoder BERT de `BAAI/bge-large-en-v1.5`. La model card no describe el procedimiento de cuantización (calibración, granularidad por grupo o por canal), ni los datos de entrenamiento originales; remite explícitamente a la model card de `BAAI/bge-large-en-v1.5` para los detalles de entrenamiento, límites y citación.

El único detalle técnico relevante que documenta el autor es el *pooling*: los embeddings se extraen del token CLS (posición 0 del `last_hidden_state`) y se normalizan con L2, en lugar de usar la salida `text_embeds` de la librería, que aplica *mean pooling* y no es adecuada para esta arquitectura. El código de referencia tokeniza con `padding_side="right"`, `max_length=512` y trunca; para consultas de recuperación añade el prefijo `"Represent this sentence for searching relevant passages: "`.

## Capacidades

- Generación de embeddings de frases y pasajes en inglés para similitud semántica y recuperación.
- Extracción de vectores normalizados L2 mediante el token CLS, listos para producto escalar o similitud coseno.
- Búsqueda semántica sobre corpus documentales (el ejemplo de la model card usa consultas con prefijo y comparación contra una lista de documentos).
- Ejecución en Apple silicon mediante MLX y `mlx-embeddings`.
- No es un modelo generativo: no produce texto, no razona de forma explícita ni soporta tool calling, agentes o modos de pensamiento.
- No dispone de capacidades de visión, audio ni multilingües: solo inglés.

## Casos de uso

- Recuperación para RAG en local: indexar fragmentos de documentación en inglés, embeber las consultas con el prefijo de recuperación y recuperar los top-k por coseno para alimentar a un LLM generativo, todo dentro de un Mac con Apple silicon.
- Búsqueda semántica en aplicaciones de escritorio: integrar el modelo en una app nativa de macOS para buscar en notas o correos por significado, aprovechando los ~356 MB de huella en disco y el bajo consumo de memoria.
- Deduplicación y agrupación de documentos: calcular embeddings de un conjunto de abstracts o tickets y agrupar por umbral de coseno para eliminar duplicados antes de ingestar en una base de datos.
- Enrutado de consultas y detección de intenciones: comparar la consulta del usuario con un conjunto pequeño de ejemplos por clase para clasificarla sin necesidad de un modelo generativo.
- Evaluación de similitud en pipelines de control de calidad de texto: comprobar si traducciones, resúmenes o variantes de una frase mantienen el significado original mediante umbral de coseno.
- Búsqueda en una base de conocimiento técnica en inglés dentro de un flujo de CI o herramienta de desarrollo: embedir fragmentos de guías y consultarlos desde un CLI sin salir a la red.

## Benchmarks y rendimiento

Datos extraídos de la model card (evaluaciones del autor de la conversión: XQuAD en con 600 preguntas sobre 240 pasajes; SciFact con 300 consultas sobre una muestra de 2.000 abstracts de un corpus de 5.183, por lo que no es comparable con los ranking públicos; textos truncados a 512 tokens; solo inglés).

| Modelo | Tamaño | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (`BAAI/bge-large-en-v1.5`) | 1,34 GB | 96,9 | 82,1 | – |
| Este modelo (8-bit) | 356 MB | 97,0 | 82,0 | 0,9999 |
| Variante del autor (6-bit) | 273 MB | 97,0 | 82,2 | 0,9989 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa 0,4 GB y los pesos 8-bit, 356 MB, por lo que la memoria de trabajo será del orden de la huella de los pesos más los tensores de activación de la tanda (no cuantificada por el autor).
- GPU recomendadas: Apple silicon (instruido por el uso de MLX); no se documentan GPU de otros fabricantes.
- Cabe en hardware de consumo: sí, en equipos Mac con chip Apple; no hay datos sobre iGPU o GPU discreta de consumidor.
- Opciones de despliegue: MLX mediante `mlx-embeddings` (`pip install mlx-embeddings`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Licencia | Disponibilidad / formato | Rendimiento documentado |
|---|---|---|---|---|---|
| `Tiendat88/bge-large-en-v1.5-mlx-8bit` | 356 MB | 512 tokens | MIT | Hugging Face, safetensors + MLX | XQuAD en 97,0; SciFact 82,0 (muestra) |
| `BAAI/bge-large-en-v1.5` | 1,34 GB | 512 tokens | MIT | Hugging Face, safetensors | XQuAD en 96,9; SciFact 82,1 (según esta model card) |
| `Tiendat88/bge-large-en-v1.5-mlx-6bit` | 273 MB | 512 tokens | MIT | Hugging Face, MLX | XQuAD en 97,0; SciFact 82,2 (muestra) |

No se han documentado comparaciones frente a otros modelos de embeddings en la información disponible.

## Limitaciones y advertencias

- Solo inglés: la model card indica que únicamente se ha medido inglés y el tag de idioma es `en`.
- Límite de 512 tokens: los textos más largos se truncan, lo que degrada la recuperación de pasajes largos.
- Conversión comunitaria: el autor declara explícitamente que no está afiliado a los autores originales; el procedimiento de cuantización no está documentado y no se han publicado mediciones fuera de las muestras de XQuAD en y SciFact indicadas.
- Los resultados de SciFact se calcularon sobre una muestra de 2.000 abstracts de 5.183, por lo que no son comparables con los ranking públicos.
- El uso de `text_embeds` de la librería (mean pooling) con este modelo produce embeddings incorrectos; es obligatorio extraer el token CLS y normalizar.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede devolver vecinos semánticamente próximos que no sean relevantes si el umbral de coseno no está calibrado.
- Sesgos: no se documentan sesgos específicos en la información disponible, aunque hereda los de los datos de entrenamiento del modelo original.
- Licencia MIT, permisiva para uso comercial; conviene revisar la model card de `BAAI/bge-large-en-v1.5` para los términos y la citación del modelo base.
- Repositorio recién publicado (0 descargas, 0 likes en el momento de la consulta): sin evidencia de uso en producción ni verificación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/bge-large-en-v1.5-mlx-8bit
- Modelo base: https://huggingface.co/BAAI/bge-large-en-v1.5
- Variante 6-bit del mismo autor: https://huggingface.co/Tiendat88/bge-large-en-v1.5-mlx-6bit
- Librería `mlx-embeddings`: https://github.com/Blaizzy/mlx-embeddings
