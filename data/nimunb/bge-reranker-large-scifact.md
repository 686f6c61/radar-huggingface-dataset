# nimunb/bge-reranker-large-scifact

## Resumen

bge-reranker-large-scifact es un modelo de reranking de tipo cross-encoder obtenido mediante ajuste fino de BAAI/bge-reranker-large sobre el conjunto de datos BeIR/scifact. Lo publica el usuario nimunb en Hugging Face y su proposito concreto es reordenar resumenes de articulos cientificos (abstracts) en funcion de su relevancia respecto a una afirmacion cientifica (claim). Se trata, por tanto, de una pieza especializada dentro de un pipeline de recuperacion de informacion en dos fases: un retriever inicial selecciona candidatos y este cross-encoder los reordena.

El modelo parte de la arquitectura XLM-RoBERTa en configuracion large, con 559.891.457 parametros totales y pesos en formato safetensors (repo de 2,3 GB). El ajuste fino fue muy ligero: una sola epoca, learning rate de 1e-5, batch size de 2 con acumulacion de gradiente de 4 pasos, longitud maxima de 512 tokens y una mezcla de 2 negativos duros y 2 negativos aleatorios por consulta, sobre 3.676 tripletas de entrenamiento.

Su relevancia es acotada pero clara: cubre un nicho especifico (verificacion de afirmaciones cientificas sobre SciFact) donde un reranker generico puede no capturar bien el vocabulario tecnico. No obstante, el autor no reporta metricas de evaluacion (nDCG@3 antes y despues figura como "not measured"), el modelo tiene cero descargas y cero likes, y la licencia no esta declarada, lo que limita seriamente su uso en produccion sin una verificacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa large (cross-encoder) |
| Parametros totales | 559.891.457 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en XLM-RoBERTa large: recibe como entrada el par (claim, abstract) de forma conjunta y produce una puntuacion de relevancia, a diferencia de los bi-encoders que codifican cada texto por separado. Esta formulacion permite modelar interacciones token a token entre la afirmacion y el documento, lo que suele traducirse en mayor precision en la fase de reranking a costa de un coste computacional mayor por par evaluado.

El ajuste fino se realizo exclusivamente sobre las claims de entrenamiento de SciFact, con los hiperparametros ya citados (1 epoca, lr 1e-5, batch 2, acumulacion 4, max_length 512, 2 negativos duros y 2 aleatorios por consulta, semilla 42). El autor indica que las claims de test nunca se usaron para entrenamiento ni seleccion de modelo, pero al entrenar sobre todas las claims de entrenamiento no se midio ninguna metrica held-out, por lo que no existe evidencia cuantitativa publicada del rendimiento alcanzado. No se menciona RLHF, DPO ni ninguna innovacion arquitectonica adicional.

## Capacidades

- Reranking de pares (claim cientifica, abstract) mediante puntuacion de relevancia cross-encoder.
- Verificacion de afirmaciones cientificas en el dominio de SciFact (literatura biomedica y de ciencias de la vida).
- Procesamiento de entradas de hasta 512 tokens, suficiente para claims cortas y abstracts estandar.
- Trabajo exclusivamente en ingles.
- No soporta tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- No genera texto: su salida es una puntuacion de relevancia, no una respuesta.

## Casos de uso

- Reranking en pipelines RAG cientificos: tras una busqueda vectorial sobre un corpus de abstracts, el modelo reordena los candidatos por relevancia respecto a la pregunta del investigador, mejorando la precision de los documentos que llegan al generador.
- Verificacion de afirmaciones en revision bibliografica: dado un claim extraido de un manuscrito, el modelo puntua abstracts recuperados para priorizar la evidencia potencialmente relevante antes de la lectura humana.
- Busqueda semantica en repositorios biomedicos: integrado como segunda etapa sobre PubMed o CORD-19, filtra y ordena resultados que un bi-encoder pudo colocar en posiciones suboptimas.
- Construccion de sistemas de soporte a la evidencia cientifica: para herramientas que asocian afirmaciones de articulos con citas de respaldo, el reranker ayuda a seleccionar los abstracts mas pertinentes.
- Filtrado de candidatos en tareas de fact-checking cientifico: reduce el ruido de un conjunto amplio de documentos recuperados antes de un paso de clasificacion o verificacion.
- Evaluacion comparativa de retrievers: sirve como componente de referencia para medir como cambia el nDCG de un pipeline al sustituir el reranker generico por uno ajustado al dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que el nDCG@3 held-out antes y despues del ajuste figura como "not measured", al haberse entrenado sobre todas las claims de entrenamiento. No hay datos de MMLU, HumanEval, GSM8K ni metricas de recuperacion (nDCG, MRR, recall) que permitan cuantificar la mejora frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo de pesos, mas activaciones y memoria del runtime; en la practica, unos 3-4 GB.
- En fp16: alrededor de 1,1 GB de pesos; en int8, aproximadamente 0,6 GB.
- Cabe holgadamente en GPU de consumo: RTX 3060 (12 GB), RTX 4070, RTX 4090, e incluso en GPUs con 6-8 GB.
- GPU de datacenter recomendadas para alto throughput: A100, H100 o L4, aunque el modelo es pequeno y no las requiere.
- Despliegue posible con sentence-transformers (CrossEncoder), Hugging Face Transformers, Text Embeddings Inference (TEI) o vLLM con soporte de reranking; llama.cpp y Ollama no son la via natural para un cross-encoder de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran del numero de pares a puntuar y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| nimunb/bge-reranker-large-scifact | 559,9 M | 512 | en | no disponible | Ajuste fino sobre SciFact, sin metricas publicadas |
| BAAI/bge-reranker-large | 559,9 M | 512 | multilingue | MIT (segun el modelo base original) | Modelo base generico, con evaluacion publicada |
| BAAI/bge-reranker-base | ~278 M | 512 | multilingue | MIT (segun el modelo original) | Version mas ligera del reranker BGE |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | ~22,7 M | 512 | en | Apache 2.0 | Reranker ligero para MS MARCO, muy extendido |

La comparativa se limita a modelos de la misma familia y categoria porque no se dispone de datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa honesta. La licencia del modelo ajustado no esta declarada, por lo que la licencia del modelo base no se hereda automaticamente de forma verificable.

## Limitaciones y advertencias

- Ausencia total de metricas: no hay nDCG, MRR ni recall publicados; no es posible afirmar que mejore al modelo base en SciFact.
- Entrenamiento con una sola epoca y batch muy pequeno (2 con acumulacion 4): riesgo de ajuste debil o inestable, sin validacion cruzada reportada.
- Dominio muy restringido: solo claims cientificas de SciFact; el rendimiento fuera de ese dominio es desconocido.
- Solo ingles: no apto para consultas o documentos en castellano u otros idiomas.
- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o verificar la licencia antes de cualquier despliegue en produccion.
- Cero descargas y cero likes: sin validacion por parte de la comunidad, sin issues ni discusiones que aporten senal de calidad.
- Riesgo de sesgo heredado del corpus SciFact y del modelo base, no evaluado.
- No es un modelo generativo: no debe usarse para responder preguntas ni producir texto, solo para puntuar pares.
- Para produccion se recomienda validar contra el modelo base BAAI/bge-reranker-large con un conjunto held-out propio antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nimunb/bge-reranker-large-scifact
- Modelo base: https://huggingface.co/BAAI/bge-reranker-large
- Dataset BeIR/scifact: https://huggingface.co/datasets/BeIR/scifact
- Paper de BGE reranker (BAAI): no disponible en la informacion proporcionada
- Repositorio BeIR: no disponible en la informacion proporcionada
