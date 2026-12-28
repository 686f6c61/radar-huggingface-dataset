# zbrek/wildai-qwen3-0.6b

## Resumen

WildAI-Qwen3-0.6B es un detector binario de texto generado por IA (clasificacion AI frente a humano) desarrollado por el usuario zbrek y publicado en Hugging Face el 22 de diciembre de 2026. Se trata de un fine-tuning del modelo base Qwen/Qwen3-0.6B, con 596 millones de parametros, entrenado sobre el subconjunto binario del dataset Pangram/WildAI (1,35 millones de documentos). Su pipeline declarado es `text-classification` y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo resuelve una tarea concreta: clasificar un fragmento de texto como escrito por un humano o generado por un modelo de lenguaje. Su relevancia radica en que, pese a su tamano reducido (0,6B de parametros), alcanza resultados muy altos en el conjunto de validacion WildAI (99,59 % de exactitud, AUROC 0,99991) y mantiene un rendimiento razonable en evaluacion fuera de distribucion sobre Clean RAID (AUROC 0,9238). El propio autor lo presenta como un experimento para investigar la generalizabilidad a partir de WildAI y advierte explicitamente de que no recomienda su uso como detector de IA en produccion.

El contexto y los idiomas no estan documentados en la informacion disponible. El modelo hereda la arquitectura de Qwen3-0.6B (transformer decoder-only), pero se emplea como clasificador, no como generador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only heredada de Qwen/Qwen3-0.6B, adaptada a clasificacion de texto |
| Parametros totales | 596.051.968 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (en el ejemplo de uso se trunca a 1024 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only de 596 millones de parametros. Mediante fine-tuning se adapta la salida para realizar clasificacion binaria de texto (AI frente a humano), tal como indica el tag `text-classification` y el pipeline de ejemplo con `transformers.pipeline`.

El entrenamiento se realizo sobre el subconjunto binario del dataset pangram/WildAI, compuesto por 1,35 millones de documentos etiquetados como AI o humanos. No se documentan en la informacion disponible el numero total de tokens, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica si se congelaron capas o se anadieron cabeceras de clasificacion adicionales. El autor indica que el objetivo del proyecto era investigar la generalizabilidad de la senal aprendida en WildAI frente a datos fuera de distribucion.

## Capacidades

- Clasificacion binaria de texto: distingue entre texto generado por IA y texto humano.
- Salida compatible con el pipeline `text-classification` de Hugging Face, devolviendo etiquetas y puntuaciones.
- Inferencia con truncado de entrada: el ejemplo oficial usa `truncation=True, max_length=1024`.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y con endpoints (tag `endpoints_compatible`).
- Evaluado en generalizacion fuera de distribucion sobre Clean RAID (8 dominios, 12 generadores).
- No se documentan capacidades de generacion, razonamiento, tool calling, agentes, vision ni audio; el modelo esta configurado como clasificador y no como asistente generativo.
- El soporte multilingue no esta documentado.

## Casos de uso

- Investigacion academica sobre deteccion de texto IA: el modelo sirve como punto de partida ligero para estudiar transferencia de dominio entre WildAI y otros conjuntos (por ejemplo RAID). Su AUROC de 0,9238 en Clean RAID permite analizar que tipos de texto y generadores son mas dificiles de detectar.
- Evaluacion de sesgos y robustez de detectores: con 596M de parametros y licencia Apache 2.0, puede ejecutarse en un portatil o una GPU consumer para experimentos comparativos sin gran infraestructura.
- Filtrado de corpus en proyectos de investigacion: aplicable como primer filtro heuristico en pipelines de cura de datos, siempre que se validen los umbrales y se revise manualmente la salida, dado que el autor desaconseja su uso en produccion.
- Analisis de generadores concretos: los datos de Clean RAID indican buen rendimiento frente a salidas de `chatgpt` (TPR@5%FPR del 100 %) y `gpt4` (99,75 %), por lo que puede usarse como sonda para comparar como se comportan distintos LLM cuando se evaluan con un detector pequeno.
- Prototipado de APIs de moderacion: gracias a la compatibilidad con `endpoints` y `text-embeddings-inference`, puede desplegarse como servicio de inferencia para pruebas internas de moderacion o verificacion de originalidad, con la cautela de que la tasa de falsos positivos en texto humano de dominios como Poetry y Reddit llega al 2 % con umbral 0,5.
- Benchmark de cuantizacion y velocidad en clasificadores pequenos: al ser un modelo de 0,6B en safetensors, permite estudiar trade-offs de latencia y precision frente a alternativas mas grandes en tareas de clasificacion.

## Benchmarks y rendimiento

| Benchmark | Accuracy | AUROC | TPR@5%FPR | TPR@1%FPR |
| --- | ---: | ---: | ---: | ---: |
| WildAI Val (10.000 documentos balanceados no vistos) | 99,59 % | 0,99991 | 100,00 % | 99,86 % |
| Clean RAID (4.800 zero-shot OOD, 8 dominios x 12 modelos) | 66,27 % | 0,9238 | 75,93 % | 68,50 % |

Clean RAID por dominio:

| Dominio | AUROC | TPR@5%FPR | TPR@1%FPR | FPR humano @0.5 |
| --- | ---: | ---: | ---: | ---: |
| Reviews | 0,9505 | 80,91 % | 77,64 % | 0,00 % |
| Abstracts | 0,9379 | 82,18 % | 68,73 % | 0,00 % |
| Books | 0,9337 | 80,91 % | 75,45 % | 0,00 % |
| Recipes | 0,9312 | 77,82 % | 67,45 % | 0,00 % |
| Poetry | 0,9191 | 70,91 % | 60,91 % | 2,00 % |
| News | 0,9151 | 66,91 % | 59,82 % | 0,00 % |
| Wiki | 0,9073 | 76,91 % | 69,09 % | 0,00 % |
| Reddit | 0,8959 | 76,91 % | 61,82 % | 2,00 % |

Clean RAID por generador:

| Generador | TPR@5%FPR | TPR@0.5 |
| --- | ---: | ---: |
| chatgpt | 100,00 % | 99,25 % |
| gpt4 | 99,75 % | 98,00 % |
| llama-chat | 99,50 % | 98,50 % |
| mistral-chat | 98,25 % | 95,25 % |
| mpt-chat | 93,50 % | 87,25 % |
| cohere-chat | 82,75 % | 62,00 % |
| gpt3 | 76,75 % | 48,50 % |
| cohere | 50,25 % | 24,50 % |
| gpt2 | 47,75 % | 36,25 % |
| mistral (base) | 44,00 % | 24,50 % |
| mpt (base) | 43,25 % | 21,75 % |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): en torno a 1,2 GB para pesos (el repositorio ocupa 1,2 GB) mas memoria de activaciones y contexto; el tamaño de pesos completos indicado es de 596M parametros.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM efectiva para fp16 con entradas cortas; tarjetas como RTX 3060, RTX 4090, A100 o H100 son mas que suficientes. Tambien puede ejecutarse en CPU para lotes pequenos.
- Cabe holgadamente en GPU consumer, incluidas GPUs integradas con suficiente memoria o portatiles con 4-8 GB de VRAM.
- Opciones de despliegue: `transformers` (pipeline oficial), Text Embeddings Inference (tag declarado) y endpoints compatibles. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, aunque al estar en safetensors podria adaptarse a otros servidores.
- Latencia y throughput: no disponibles en la informacion proporcionada. Con 596M de parametros y entradas truncadas a 1024 tokens, se espera una latencia baja en GPU consumer, pero no hay cifras oficiales.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros detectores de texto IA en la informacion disponible. Como referencia estructural, el modelo comparte base con Qwen/Qwen3-0.6B (generador, 596M de parametros, licencia Apache 2.0), pero la tarea y el formato de salida son distintos. No se dispone de datos de otros detectores como alternativas comparables con metricas equiparables en WildAI o Clean RAID dentro de la informacion proporcionada.

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
| --- | ---: | --- | --- | --- | --- |
| wildai-qwen3-0.6b | 596M | Clasificacion AI/humano | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B | 596M | Generacion de texto | No disponible | Apache 2.0 | Hugging Face |
| Otros detectores de IA | No disponible | Clasificacion AI/humano | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El autor advierte explicitamente de que no recomienda usar este modelo como detector de IA en la practica; es un experimento de investigacion sobre generalizabilidad.
- Riesgo de sobreajuste al dominio WildAI: la exactitud cae del 99,59 % en WildAI Val al 66,27 % en Clean RAID zero-shot, aunque el AUROC se mantiene en 0,9238.
- Peor rendimiento frente a generadores mas antiguos o modelos base: TPR@5%FPR del 43,25 % frente a MPT base, 44,00 % frente a Mistral base y 47,75 % frente a GPT-2.
- Tasa de falsos positivos en texto humano no nula en algunos dominios: 2,00 % en Poetry y Reddit con umbral 0,5.
- Riesgo de alucinacion no aplica directamente porque la tarea es de clasificacion, pero si existe riesgo de clasificaciones erroneas con alta confianza.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento frente a texto no ingles.
- La entrada se trunca a 1024 tokens en el ejemplo oficial; textos mas largos pueden perder informacion relevante.
- La licencia Apache 2.0 permite uso comercial, pero la recomendacion del autor desaconseja su despliegue en produccion sin validacion adicional.
- No hay informacion sobre cuantizaciones disponibles ni sobre el contexto maximo real del modelo base adaptado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zbrek/wildai-qwen3-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset: https://huggingface.co/datasets/pangram/WildAI
