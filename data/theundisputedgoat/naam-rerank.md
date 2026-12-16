# theundisputedgoat/naam-rerank

## Resumen

`naam-rerank` es un modelo de 2B parámetros derivado de Qwen3.5-2B, desarrollado por el usuario `theundisputedgoat` (repositorio `apexxx01/naam`) como parte de su participación en la Adaptive Intelligence Challenge. Su tarea no es la generación de texto general, sino el **reranking de candidatos para resolución de entidades indias romanizadas**: dado un nombre tal y como lo escribe un usuario (`sachan`, `vaaranasi`, `zomato`), el modelo elige entre una lista corta de entidades de Wikidata (típicamente seis opciones) la que corresponde, o devuelve un número de opción.

Técnicamente es un LoRA entrenado sobre Qwen3.5-2B y fusionado aritméticamente en los pesos fp16 del modelo base, de modo que se carga como un `Qwen3_5ForConditionalGeneration` estándar sin necesidad de infraestructura de adaptadores. La librería declarada es MLX (Apple Silicon), aunque los pesos son safetensors fp16 estándar y funcionan también con `transformers` en CUDA o CPU.

Su relevancia radica en atacar un problema concreto y poco cubierto: la vinculación de entidades para nombres indios escritos en alfabeto latino con variaciones ortográficas, transliteraciones y errores tipográficos. El modelo está pensado como una segunda etapa dentro de un pipeline de recuperación determinista, no como un linker autónomo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3.5-2B) con adaptador LoRA fusionado en fp16 |
| Parámetros totales | No disponible (el modelo base es Qwen3.5-2B; el recuento exacto del checkpoint no está verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los pesos publicados son fp16 safetensors) |
| Idiomas soportados | Hindi (hi), tamil (ta), bengalí (bn), maratí (mr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16), librería MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer causal de 2B parámetros, y se afina mediante LoRA sobre el dataset `theundisputedgoat/naam-indic-entity-resolution`. El adaptador resultante se fusiona aritméticamente en los pesos fp16 del modelo base, por lo que el checkpoint final se comporta como un modelo denso estándar sin necesidad de cargar adaptadores PEFT. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal no es arquitectónica sino de planteamiento del problema: el modelo se entrena específicamente para una tarea de reranking con formato de salida restringido (un entero entre 1 y N), lo que elimina la posibilidad de que invente un QID fuera de la lista de candidatos. El prompt requiere explícitamente `enable_thinking=False`; con el modo de razonamiento activado, el modelo genera un plan numerado que un presupuesto de 8 tokens interpreta erróneamente como respuesta, degradando la precisión de 0.7976 a 0.1935.

## Capacidades

- Reranking de entidades de Wikidata a partir de nombres indios romanizados con variaciones ortográficas y errores tipográficos.
- Selección de una opción entre una lista corta de candidatos (típicamente seis) devolviendo el número de opción.
- Manejo de transliteraciones y errores no vistos en entrenamiento (el ejemplo `swigy` → Swiggy funciona sin haber sido entrenado con ese error).
- Soporte multilingüe para hindi, tamil, bengalí y maratí en el contexto de nombres propios romanizados.
- Capacidad de abstención implícita: cualquier respuesta fuera del rango `1..N` debe tratarse como abstención y delegarse al retriever.
- No soporta tool calling, agentes multi-paso ni visión según la información disponible.
- No es un modelo de generación de texto general: su uso está restringido a la tarea de reranking.

## Casos de uso

- **Desambiguación de entidades en motores de búsqueda india**: integrar el modelo como segunda etapa tras un retriever determinista que devuelva los 10 candidatos principales; el modelo elige entre los 6 mejores y reduce falsos positivos en consultas con nombres romanizados ambiguos.
- **Normalización de nombres en bases de datos de clientes**: dado un nombre introducido por un usuario en un formulario (`vaaranasi`, `sachan`), resolverlo contra un catálogo interno de entidades geográficas o comerciales usando una lista corta de candidatos pre-recuperados.
- **Vinculación de entidades en pipelines de datos abiertos**: procesar corpus de noticias o registros públicos en hindi, tamil, bengalí o maratí y resolver menciones de personas, lugares y organizaciones contra Wikidata antes de indexar.
- **Enriquecimiento de datasets de entrenamiento**: usar el reranker para etiquetar automáticamente pares (nombre romanizado, QID) en corpus no anotados, filtrando después las respuestas fuera de rango como abstenciones.
- **Sistemas de atención al cliente con catálogo de productos**: resolver nombres de producto mal escritos (`swigy`, `zomato`) contra un catálogo corto de marcas o servicios antes de enrutar la consulta.
- **Búsqueda federada sobre grafos de conocimiento**: combinar un retriever léxico (BM25 o embeddings) con este reranker para mejorar la precisión en la recuperación de entidades con nombres no canónicos.
- **Validación de calidad en pipelines de integración de datos**: detectar registros donde el retriever y el reranker discrepan, marcándolos para revisión humana.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| Precisión en holdout sellado (thinking off) | 0.7976 | Evaluación sobre holdout sellado, con `enable_thinking=False` |
| Precisión con thinking activado | 0.1935 | Coincide con la tasa base de la opción 1 como respuesta correcta |
| Recall@10 del retriever determinista | 0.902 | Etapa previa; el reranker no sustituye al retriever |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos son los de la tarea específica de reranking descritos en la model card.

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente 4-5 GB en fp16 para un modelo de 2B parámetros (el repo ocupa 4.6 GB). En cuantización de 8 bits o 4 bits podría reducirse a 2-3 GB y 1-2 GB respectivamente, aunque no se han publicado cuantizaciones oficiales.
- **GPU recomendadas**: cualquier GPU con al menos 6 GB de VRAM (RTX 3060, RTX 4060, T4, A10). En Apple Silicon funciona con MLX en portátiles de la serie M.
- **Cabe en GPU consumer**: sí, en RTX 3060/4060 y superiores; también en portátiles Apple Silicon con MLX.
- **Opciones de despliegue**: `mlx_lm` (Apple Silicon, ruta oficial), `transformers` con PyTorch en CUDA o CPU (ruta documentada), y presumiblemente `vLLM` o `llama.cpp` al ser safetensors fp16 estándar, aunque no están documentados en la model card.
- **Latencia y throughput**: aproximadamente 5 segundos por inferencia en un portátil Apple Silicon con pesos en caché, con `max_tokens=8` y decodificación determinista. No se han publicado cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| naam-rerank | ~2B (base Qwen3.5-2B) | No disponible | Reranking de entidades indias romanizadas | Apache 2.0 | Hugging Face, Kaggle |
| Qwen3.5-2B (base) | 2B | No disponible | Generación de texto general | Apache 2.0 | Hugging Face |
| Modelos de entity linking genéricos (p. ej. BLINK, GENRE) | Variable | Variable | Entity linking sobre Wikidata completo | Variable | Repositorios académicos |

No se dispone de datos comparativos de rendimiento entre naam-rerank y alternativas en la misma tarea específica, ya que la model card no incluye comparaciones con otros sistemas. La comparación con el modelo base Qwen3.5-2B no es directa porque este último no está afinado para la tarea de reranking.

## Limitaciones y advertencias

- **No es un linker autónomo**: el modelo solo elige entre los candidatos que se le presentan. No puede recuperar entidades fuera de la lista corta, y el recall depende por completo del retriever previo (recall@10 = 0.902).
- **No se abstiene**: el modelo siempre devuelve un número de opción, incluso cuando la entidad correcta no está en la lista. En el ejemplo documentado, ante `sarnath` con una lista sin Sarnath, el modelo devuelve una opción incorrecta en lugar de abstenerse. Cualquier respuesta fuera de `1..N` debe tratarse como abstención y delegarse al retriever.
- **Modo thinking obligatoriamente desactivado**: con `enable_thinking=True`, el modelo genera un plan numerado que degrada la precisión de 0.7976 a 0.1935. Todos los scripts de evaluación fijan `enable_thinking=False`.
- **Nondeterminismo entre backends**: la misma consulta puede producir respuestas distintas en MLX y en `transformers` (ejemplo documentado: `sarnath` devuelve 1 en MLX y 4 en transformers). Las filas con respuesta correcta coinciden entre backends.
- **Idiomas limitados**: solo se declaran hindi, tamil, bengalí y maratí. No hay soporte documentado para otros idiomas indios ni para nombres no indios.
- **Licencia Apache 2.0**: permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- **Formato de salida frágil**: cualquier respuesta que no sea un entero en `1..N` se puntúa como fallo. En producción conviene validar la salida y aplicar un fallback al top-1 del retriever.
- **Sesgos**: no se documentan sesgos específicos, pero al estar entrenado sobre Wikidata hereda los sesgos de cobertura y notoriedad de esa base de conocimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theundisputedgoat/naam-rerank
- Repositorio de código: https://github.com/apexxx01/naam
- Dataset: https://huggingface.co/datasets/theundisputedgoat/naam-indic-entity-resolution
- Modelo en Kaggle: https://www.kaggle.com/models/apex001/naam-rerank
- Notebook de demostración en Kaggle: https://www.kaggle.com/code/apex001/naam-rerank-demo
- Script de ejemplo: https://github.com/apexxx01/naam/blob/main/examples/rerank_one.py
