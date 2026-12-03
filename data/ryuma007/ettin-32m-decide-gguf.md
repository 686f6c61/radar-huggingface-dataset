# ryuma007/ettin-32m-decide-GGUF

## Resumen

Ettin-32M Decision Bi-Encoder (GGUF) es una versión cuantizada en formato GGUF del modelo `jhu-clsp/ettin-encoder-32m`, un encoder de la familia ModernBERT con 31.883.136 parámetros. Lo publica el usuario ryuma007 como artefacto listo para inferencia en CPU dentro de la herramienta kiln, orientada a clasificación y generación de embeddings en dispositivos locales. El modelo base lo desarrolla el grupo JHU-CLSP (Johns Hopkins University, Center for Language and Speech Processing).

El modelo resuelve un problema muy concreto: tomar decisiones de clasificación y producir embeddings sobre textos en inglés con un coste computacional mínimo. Con un contexto de 8.000 tokens y un tiempo de embedding de aproximadamente 2,0 ms en CPU (Apple M4 Pro), está pensado para ejecutarse sin GPU y para integrarse en flujos on-device donde el espacio y la latencia son críticos.

Su relevancia actual radica en la relación entre tamaño y precisión: con 18,82 MB en cuantización Q4_0 y 24,80 MB en Q6_K con embeddings Q4_0, alcanza una precisión media del 75,31% y 77,41% respectivamente en el conjunto de evaluación de kiln_decide, frente al 75,28% de un baseline EmbeddingGemma 2 de 167,54 MB. Es decir, iguala o supera la precisión de un modelo casi nueve veces mayor con una fracción del coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bi-encoder) |
| Parametros totales | 31.883.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.000 tokens |
| Tipos de cuantizacion | Q4_0 (pesos y token_embd); Q6_K en capas con token_embd en Q4_0 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ggml) |

## Arquitectura y entrenamiento

El modelo es un bi-encoder basado en ModernBERT de 32 millones de parámetros, ajustado fino para la tarea `kiln_decide` de la herramienta kiln, que combina clasificación por decisión y generación de embeddings. La arquitectura ModernBERT incorpora mejoras sobre el transformer encoder clásico, como atención con rotación posicional y ventanas de contexto ampliadas, lo que permite manejar hasta 8.000 tokens de entrada.

El ajuste fino se realizó sobre las particiones de entrenamiento de cuatro tareas de clasificación: AG News (1.000 preguntas de evaluación), SST-2 (800), Banking77 (1.000) y Yelp (500), sumando 3.300 preguntas retenidas para evaluación. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos no están disponibles. La innovación destacable es la cuantización agresiva manteniendo precisión: el archivo Q6_K con embeddings en Q4_0 logra la mejor precisión media (77,41%) con solo 24,80 MB, y ambos archivos comparten el mismo tiempo de embedding en CPU (2,01 ms), lo que sugiere que el cuello de botella no está en la cuantización de pesos.

## Capacidades

- Generación de embeddings de texto en inglés para búsqueda semántica, clustering y similitud.
- Clasificación por decisión (`kiln_decide`) con número ilimitado de opciones de decisión.
- Clasificación de noticias (AG News), análisis de sentimiento (SST-2, Yelp) e intenciones bancarias (Banking77).
- Ejecución on-device en CPU sin GPU, con latencia de embedding de ~2,0 ms.
- Soporte de contexto largo de hasta 8.000 tokens.
- Compatible con endpoints (tag `endpoints_compatible`) para despliegue como servicio.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de tickets de soporte en tiempo real: el modelo asigna categorías de intención (estilo Banking77) con 2 ms de latencia en CPU, lo que permite clasificar cada mensaje entrante en un servidor sin GPU.
- Enrutamiento de correo y noticias: con AG News como dominio de entrenamiento, puede etiquetar artículos por temática (deportes, tecnología, negocios, mundo) en pipelines de ingestión de datos.
- Análisis de sentimiento en reseñas: para SST-2 y Yelp, el modelo produce etiquetas de polaridad en lotes grandes con coste mínimo, adecuado para monitorización de reputación.
- Búsqueda semántica local en aplicaciones de escritorio: los embeddings de 32M permiten indexar y consultar documentos en el propio dispositivo sin enviar datos a la nube.
- Deduplicación y clustering de textos: la similitud entre embeddings permite agrupar documentos o detectar duplicados en corpus de hasta 8.000 tokens por entrada.
- Filtrado previo en pipelines RAG: como primera etapa de recuperación de bajo coste, reduce el conjunto de candidatos antes de un re-ranking más caro.
- Moderación de contenido en el borde: clasificación de textos en dispositivos con recursos limitados (móviles, Raspberry Pi) gracias a los 18,82 MB del archivo Q4_0.

## Benchmarks y rendimiento

Evaluación sobre 3.300 preguntas retenidas de `experiments/decide/tasks.py`, en Apple M4 Pro:

| Modelo | Tamano | AG News | SST-2 | Banking77 | Yelp | Precision media | CPU (ms) | Metal b77 / yelp (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Baseline EG2 (24L/262k Q4_K_XL, zero-shot) | 167,54 MB | 73,3% | 83,0% | 84,8% | 60,0% | 75,28% | 15,16 | 12,6 / 20,8 |
| Ettin-32M Q4_0 | 18,82 MB | 89,6% | 79,1% | 77,7% | 54,8% | 75,31% | 2,01 | 1,6 / 3,2 |
| Ettin-32M Q6_K + Q4 emb | 24,80 MB | 89,1% | 80,3% | 81,9% | 58,4% | 77,41% | 2,01 | 1,6 / 3,3 |

El modelo supera al baseline en AG News (+16,3 puntos en Q4_0) y en precisión media en la variante Q6_K (+2,13 puntos), pero queda por debajo en SST-2, Banking77 y Yelp. La ventaja principal es de eficiencia: 7,5 veces más rápido y entre 6,8 y 8,9 veces más pequeño.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para CPU. En GPU, el uso de memoria es inferior a 100 MB en cualquier cuantización.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU moderna. En Metal (Apple) los tiempos bajan a 1,6 ms para Banking77 y 3,2-3,3 ms para Yelp.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en dispositivos de borde.
- Opciones de despliegue: binario `kiln-cli` (según la model card), y por formato GGUF es compatible con llama.cpp y Ollama; vLLM y TGI no están documentados para este artefacto.
- Latencia: ~2,01 ms por embedding en CPU (Apple M4 Pro); ~1,6 ms en Metal para clasificación Banking77.
- Throughput: no disponible de forma explícita, pero la latencia de 2 ms implica del orden de 500 embeddings por segundo por núcleo en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media (kiln_decide) | Tamano | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Ettin-32M Q6_K + Q4 emb | 31,88 M | 8.000 | 77,41% | 24,80 MB | Apache 2.0 | Hugging Face |
| Ettin-32M Q4_0 | 31,88 M | 8.000 | 75,31% | 18,82 MB | Apache 2.0 | Hugging Face |
| EmbeddingGemma 2 baseline (EG2) | no disponible | no disponible | 75,28% | 167,54 MB | no disponible | no disponible |

No se dispone de datos de otros encoders comparables (por ejemplo, variantes de MiniLM o E5) en la información proporcionada, por lo que la comparativa se limita al baseline documentado en la model card.

## Limitaciones y advertencias

- Solo soporta inglés; no se han documentado capacidades multilingües.
- El ajuste fino está orientado a cuatro dominios concretos (noticias, sentimiento, intenciones bancarias, reseñas); el rendimiento fuera de esos dominios puede degradarse.
- En SST-2, Banking77 y Yelp queda por debajo del baseline EG2, pese a superarlo en la media global; conviene validar por tarea antes de desplegar.
- Riesgo de alucinación y de clasificaciones erróneas en entradas ambiguas o fuera de distribución; no es un modelo generativo, por lo que el riesgo se manifiesta como etiquetas incorrectas.
- La model card no documenta sesgos conocidos ni evaluaciones de robustez; se recomienda auditar el modelo base `jhu-clsp/ettin-encoder-32m` antes de uso en producción.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio tiene 0,0 GB reportados y 220 descargas, con fecha de creación de diciembre de 2026; verificar la integridad de los archivos antes de usarlos.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; no debe emplearse para esas tareas.

## Enlaces

- Hugging Face: https://huggingface.co/ryuma007/ettin-32m-decide-GGUF
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Repositorio kiln: https://github.com/RaihanulHaque/kiln
