# Nisargnegi/Gemma3-27B-Humanizer-GGUF

## Resumen

Gemma3-27B-Humanizer es un ajuste fino del modelo base preentrenado Google Gemma 3 27B (`google/gemma-3-27b-pt`), desarrollado por el usuario independiente Nisargnegi y distribuido unicamente en formato GGUF cuantizado a Q4_K_M. Su proposito es de una sola tarea: reescribir prosa generada por IA, demasiado pulida y estereotipada, para devolverla a un registro humano natural, idiomatico y de nivel universitario, preservando los hechos, el significado y las citas en formato APA 7 dentro del texto.

El modelo no es un instruct ni un chat model: al derivar de un checkpoint preentrenado, requiere un formato de prompt especifico con envoltorios XML (`<ai_text>` y `<human_rewrite>`) y no aplica plantilla de chat. Esta pensado para completar la continuacion tras la etiqueta de apertura `<human_rewrite>`, lo que condiciona tanto su integracion como sus parametros de generacion recomendados (temperatura 0,72-0,82, top-p 0,92, repeat penalty 1,06).

Es relevante por su enfoque acotado y verificable: el autor documenta el pipeline de datos (pares paralelos generados por inversion a partir de parrafos humanos reales), los filtros aplicados (similitud coseno con `all-MiniLM-L6-v2` mayor o igual a 0,80, ratio de longitud 0,70-1,40, Jaccard anti-copia menor a 0,82) y metricas de validacion sobre un conjunto reservado. Con 28.418.976.512 parametros y un unico archivo de 16,14 GiB, cabe en GPUs de 24 GB o en Macs con 32 GB o mas de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), ajuste fino LoRA sobre modelo base preentrenado |
| Parametros totales | 28.418.976.512 (28,4 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits, 4,88 BPW); unico archivo publicado |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | GGUF (llama.cpp) + `Modelfile` para Ollama |

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/gemma-3-27b-pt-4bit`, es decir, el checkpoint preentrenado de Gemma 3 27B en cuantizacion 4 bits para MLX. Sobre esa base se aplico un ajuste fino supervisado con LoRA de rango 16 y escala 16,0, restringido a las 24 capas transformer superiores de las 62 totales, con 43,9 millones de parametros entrenables y perdida enmascarada solo sobre los tokens de completacion. El entrenamiento se ejecuto localmente en un Apple M1 Max con 64 GB de memoria unificada mediante MLX; posteriormente los pesos se fusionaron a BF16 y se cuantizaron a Q4_K_M GGUF con `llama.cpp`.

El dataset se construyo por generacion inversa: a partir de parrafos humanos genuinos de `qwedsacf/ivypanda-essays` y `cc_news` se generaron pares paralelos (texto estilo IA frente a texto humano original). Los pares se filtraron con similitud coseno de `all-MiniLM-L6-v2` mayor o igual a 0,80, limites de ratio de longitud entre 0,70 y 1,40, filtro Jaccard anti-copia inferior a 0,82 y comprobaciones de preservacion de citas, resultando en 1.153 ejemplos de entrenamiento y 60 de validacion reservada. No se documenta uso de RLHF ni DPO. La innovacion principal no es arquitectonica sino de especializacion: un adaptador pequeno sobre un modelo grande para una unica transformacion estilistica con preservacion estricta de citas.

## Capacidades

- Generacion de texto orientada a reescritura estilistica: transforma prosa de estilo IA en prosa humana idiomatica de nivel universitario.
- Parafraseo con preservacion semantica: mantiene hechos y significado segun la validacion del autor (similitud semantica media de 0,9482 en el conjunto reservado).
- Preservacion de citas APA 7 en el texto: 3 de 3 casos preservados en la validacion reportada.
- Modo iterativo: admite dos pasadas (realimentando la salida de la primera en `<ai_text>`) para maximizar el cambio de estilo.
- No soporta tool calling ni function calling (no documentado, y el modelo base es preentrenado, no instruct).
- No soporta agentes ni razonamiento multi-paso de forma nativa; es un modelo de una sola tarea.
- Capacidades multilingues limitadas al ingles; no se declara soporte de otros idiomas.
- No dispone de modo thinking, vision ni audio en esta distribucion (solo texto, aunque Gemma 3 base sea multimodal, la tarjeta no declara capacidades de vision).

## Casos de uso

- Humanizacion de borradores academicos: reescribir secciones redactadas con asistencia de IA para que suenen naturales antes de la revision final, manteniendo las citas APA 7 intactas, que es precisamente la restriccion que el autor valido.
- Edicion editorial de contenido web: pasar articulos y posts generados por IA por una o dos pasadas del modelo para reducir el tono estereotipado y acercarlo al registro de un redactor humano.
- Preparacion de textos para deteccion de IA: disponer de una variante reescrita para comparar estilos y estudiar como cambian los clasificadores de texto generado, dado el foco del modelo en alterar la huella estilistica.
- Reescritura de parrafos en periodismo y divulgacion: transformar notas de prensa o resumenes de `cc_news`-style en prosa mas natural, ya que el dataset de entrenamiento incluye ese dominio.
- Localizacion de estilo en flujos de publicacion: integrar el modelo como paso de post-procesado en un pipeline editorial en ingles antes de la revision humana, con llama.cpp u Ollama para despliegue sencillo.
- Investigacion sobre estilometria: usar el modelo como generador controlado de variantes estilisticas para experimentos que midan la similitud semantica y la superposicion lexica (Jaccard) entre original y reescritura.
- Prototipado en estaciones de trabajo con Apple Silicon: al entrenarse y distribuirse para MLX y GGUF, permite probar el flujo completo en un Mac con 32 GB o mas sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta metricas de validacion reservada sobre 15 muestras:

| Metrica | Valor |
|---|---|
| Similitud semantica media (IA a reescritura) | 0,9482 |
| Ratio de longitud medio | 0,917 |
| Solapamiento Jaccard | 0,590 |
| Preservacion de citas APA 7 | 3/3 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,14 GiB para el archivo Q4_K_M, mas overhead de contexto; en la practica requiere 24 GB o mas de VRAM en GPU o 32 GB o mas de memoria unificada en Apple Silicon, segun el autor.
- GPU recomendadas: el autor indica GPUs de 24 GB o mas (por ejemplo, RTX 4090, RTX 3090, A10G, L4 en configuraciones de 24 GB; A100 y H100 sin problema por capacidad).
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 4090, RTX 3090); no cabe en GPUs de 16 GB o menos con esta cuantizacion.
- Opciones de despliegue: `llama.cpp` (binario `llama-completion` con los parametros indicados) y Ollama mediante el `Modelfile` incluido; compatible con endpoints segun los tags del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma3-27B-Humanizer (este) | 28,4 B | No disponible | Reescritura humanizadora, unica tarea | Gemma | GGUF Q4_K_M |
| google/gemma-3-27b-pt | 27 B (aprox.) | No disponible | Modelo base preentrenado, proposito general | Gemma | safetensors |
| Modelos instruct de proposito general (p. ej. Gemma 3 instruct) | Variable | No disponible | Chat e instrucciones generales | Gemma | safetensors, GGUF |

La comparacion cuantitativa de rendimiento con alternativas no esta disponible: el autor no publica comparativas con otros modelos de reescritura ni con el modelo base en tareas estandar.

## Limitaciones y advertencias

- Modelo de una sola tarea: no es un chat model ni un instruct model; usarlo fuera del formato XML documentado producira resultados degradados.
- Solo ingles: no se declara ni valida soporte para castellano u otros idiomas.
- Riesgo de alucinacion y de deriva factual: aunque la validacion reporta alta similitud semantica, no hay garantia formal de preservacion de hechos en textos largos o con terminologia especializada.
- Preservacion de citas validada solo en 3 casos: la evidencia sobre APA 7 es muy limitada y no debe asumirse en produccion sin revision humana.
- Conjunto de validacion muy pequeno (15 muestras) y dataset de entrenamiento reducido (1.153 ejemplos): las metricas tienen alta varianza y baja representatividad.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google Gemma; es necesario revisarlos antes de desplegar en produccion.
- Cuantizacion unica Q4_K_M: no hay variantes de mayor o menor precision publicadas, lo que limita el ajuste calidad/memoria.
- Sin datos de contexto maximo ni de rendimiento en produccion: conviene validar el comportamiento con textos proximos al limite antes de integrarlo.
- Proyecto de autor individual con 401 descargas y 1 like en el momento de la consulta: madurez y soporte limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nisargnegi/Gemma3-27B-Humanizer-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-27b-pt
- Checkpoint base usado en el entrenamiento: https://huggingface.co/mlx-community/gemma-3-27b-pt-4bit
- Dataset de ensayos: https://huggingface.co/datasets/qwedsacf/ivypanda-essays
- Dataset de noticias: `cc_news` (no se proporciona URL directa en la informacion disponible)
- Modelo de similitud usado en el filtrado: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
