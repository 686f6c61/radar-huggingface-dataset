# UNI-PIC/Retail-TW-Reranker-Nemotron-3.5-1B

## Resumen

Retail-TW-Reranker-Nemotron-3.5-1B es un modelo de reranking (cross-encoder) especializado en busqueda de productos del comercio minorista de Taiwan, desarrollado por President Information Corp. (PIC, 統一資訊) y Uni-President Information Philippines Corp. (UNI-PIPC). Se construye sobre el cross-encoder generalista nvidia/Nemotron-3.5-Rerank-1B-BF16 de NVIDIA y adapta su componente linguistico al dominio del retail taiwanes en chino tradicional (zh-TW) mediante un ajuste fino completo sobre un corpus propietario.

El modelo recibe una consulta de comprador y un producto candidato (titulo, y opcionalmente imagen o titulo mas imagen) y devuelve un unico score de relevancia en forma de logit. Su funcion es actuar como segunda etapa de un pipeline de busqueda: reordena el top ~50 de resultados de un recuperador de primera etapa (tipicamente un modelo de embeddings) para que el producto exacto quede en primera posicion. Con 1.554.712.576 parametros (1,55B) y arquitectura Mistral3 con cabeza de scoring lineal, es un modelo sustancialmente mayor que el reranker Qwen3 de 0,6B que el mismo equipo habia publicado antes.

La relevancia del modelo reside en que el ajuste fino es lo que lo hace util: el Nemotron original rinde peor que el modelo de embeddings en consultas de retail taiwanes (nDCG@10 de 0,532 frente a 0,577 en el conjunto de desarrollo), mientras que tras el fine-tuning alcanza 0,592 en solitario. Su mejor uso es combinado con el score de embeddings de primera etapa, con el que llega a 0,601 en dev y 0,863 en test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder Mistral3 con cabeza de scoring lineal (Sentence Transformers `CrossEncoder`) |
| Parametros totales | 1.554.712.576 (1,55B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16/safetensors) |
| Idiomas soportados | chino tradicional (zh-TW), dominio retail Taiwan |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors |
| Entrada | Consulta de texto y documento (titulo; admite imagen o titulo + imagen) |
| Salida | Un logit de relevancia por par consulta-documento |
| Modelo base | nvidia/Nemotron-3.5-Rerank-1B-BF16 |
| Tamano del repositorio | 3,1 GB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en la arquitectura Mistral3 con una cabeza de scoring lineal que produce un unico logit de relevancia por par (consulta, documento). Al ser cross-encoder, procesa conjuntamente consulta y candidato, lo que permite capturar interacciones finas entre ambos que un bi-encoder de primera etapa no modela. La torre de vision y el proyector del modelo base se mantienen sin cambios; solo se entrenan el modelo de lenguaje y la cabeza de scoring.

El ajuste fino se realizo sobre 29.991 grupos listwise de un dataset propietario de retail taiwanes en zh-TW, no publicado. Cada grupo contiene una busqueda de comprador con 1 producto relevante y 7 negativos duros (titulos parecidos, sustitutos y accesorios), etiquetados por un juez LLM; aproximadamente el 2% de los grupos se reservo para evaluacion. El entrenamiento fue un full fine-tune del lado linguistico del modelo, sin datos de RLHF ni DPO documentados.

## Capacidades

- Reranking de pares consulta-producto mediante un score de relevancia unico (logit).
- Procesamiento de documentos de texto (titulos de producto) y, segun la model card, tambien imagenes o combinaciones de titulo e imagen.
- Distincion entre productos exactos y sustitutos, punto fuerte del ajuste fino.
- Integracion con pipelines de busqueda de dos etapas como segunda fase sobre el top ~50 de un recuperador de embeddings.
- Fusion de scores con el modelo de embeddings de primera etapa (blending) para mejorar el resultado final.
- Especializacion en chino tradicional de Taiwan y vocabulario de retail y e-commerce.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, tool calling ni uso como agente.

## Casos de uso

- Busqueda de producto en e-commerce taiwanes: el modelo reordena el top 50 devuelto por un bi-encoder y situa el producto exacto en primera posicion, mejorando el nDCG@10 de 0,577 a 0,601 en dev al combinar ambos scores.
- Distincion de productos exactos frente a sustitutos: en categorias donde los titulos son muy parecidos (variantes, tamanos, sabores), el cross-encoder compara consulta y candidato de forma conjunta y penaliza los sustitutos, tarea en la que el ajuste fino aporta su mayor ganancia.
- Busqueda multimodal en catalogo: al aceptar titulo mas imagen, puede reordenar resultados cuando el catalogo incluye fotografia de producto y el titulo por si solo es ambiguo.
- Refinamiento de resultados en aplicaciones de compra movil: como segunda etapa de bajo coste sobre un top pequeno, mejora la precision sin reemplazar el recuperador de primera etapa.
- Evaluacion y tuning de pipelines de busqueda: sirve como referencia para medir la ganancia de anadir una etapa de reranking sobre un modelo de embeddings concreto.
- Filtrado de accesorios y productos relacionados: util para separar el producto buscado de sus accesorios, aunque con menor fiabilidad en el ordenamiento de accesorios frente a articulos no relacionados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre su conjunto de desarrollo (dev) y test, medidos en nDCG@10:

| Configuracion | Dev nDCG@10 | Test nDCG@10 |
|---|---|---|
| Modelo de embeddings (primera etapa) | 0,577 | 0,832 |
| Nemotron original (sin ajuste) | 0,532 | no disponible |
| Este modelo en solitario | 0,592 | no disponible |
| Este modelo + blending con embeddings | 0,601 | 0,863 |

Ganancias declaradas: +0,060 sobre el Nemotron original en dev (IC 95% +0,053 a +0,068); +0,024 sobre embeddings solo en dev (IC +0,019 a +0,029) y +0,031 en test (IC +0,018 a +0,044) al combinar scores. Frente al reranker Qwen3 de 0,6B del mismo equipo (no publicado), la ganancia es de +0,015 en solitario y +0,008 combinado en dev, y +0,018 en solitario en test, pero queda empatado al combinar ambos en test (+0,007, IC -0,002 a +0,016).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 3,1 GB solo para pesos; con activaciones y overhead de runtime, se recomienda al menos 6-8 GB para lotes pequenos.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4070, RTX 4090 y superiores; tambien en GPUs de datacenter A100 y H100 para alto throughput.
- Despliegue mediante la libreria sentence-transformers (`CrossEncoder`), con soporte de `custom_code`; opciones adicionales como vLLM, TGI o llama.cpp no estan documentadas para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Retail-TW-Reranker-Nemotron-3.5-1B | 1,55B | no disponible | 0,592 (solo) / 0,601 (blend) | OpenMDW-1.1 | Publico en HF |
| retail-qwen3-reranker-0.6b-tw-fast (mismo equipo) | 0,6B | no disponible | inferior en solitario (+0,015 a favor del Nemotron) | no disponible | Publico en HF |
| nvidia/Nemotron-3.5-Rerank-1B-BF16 (base) | 1,55B | no disponible | 0,532 | no disponible | Publico en HF |

El reranker Qwen3 de 0,6B es 2,5 veces menor y mas rapido; el Nemotron original es generalista y rinde peor en el dominio taiwanes sin ajuste.

## Limitaciones y advertencias

- Especializado exclusivamente en chino tradicional de Taiwan y dominio retail; su rendimiento fuera de ese dominio o idioma no esta garantizado.
- El dataset de entrenamiento es propietario y no se publica, lo que limita la reproducibilidad y la auditoria del ajuste.
- La ganancia frente al reranker Qwen3 de 0,6B desaparece al combinar ambos en el conjunto de test, con un intervalo de confianza que cruza cero.
- Debilidad declarada en el ordenamiento de accesorios frente a articulos no relacionados ("Product-type ordering").
- Riesgo de alucinacion no aplica en el sentido generativo (no genera texto), pero el score puede ser poco fiable en consultas ambiguas o fuera de distribucion.
- Licencia OpenMDW-1.1: revisar `LICENSE` y `NOTICE` antes de uso comercial, ya que las condiciones no son las de una licencia permisiva estandar.
- Sin descargas ni valoraciones en el momento de la ficha; sin resultados de benchmarks publicos independientes.
- Longitud de contexto y opciones de cuantizacion no documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UNI-PIC/Retail-TW-Reranker-Nemotron-3.5-1B
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-1B-BF16
- Reranker Qwen3 del mismo equipo: https://huggingface.co/UNI-PIC/retail-qwen3-reranker-0.6b-tw-fast
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Web de PIC: https://www.pic.net.tw/
- Web de UNI-PIPC: https://www.pic.net.ph/
- Chat LumineOne AI: https://lumineai.pic.net.tw/
- GitHub del equipo: https://github.com/pic-ai-team
- Perfil en Hugging Face: https://huggingface.co/UNI-PIC
