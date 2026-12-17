# novetic/rank-r1

## Resumen

Novetic Rank R1 es un modelo de reranking de pasajes en ingles basado en un cross-encoder MiniLM, publicado por novetic como snapshot experimental de investigacion en diciembre de 2026. Deriva de `cross-encoder/ms-marco-MiniLM-L6-v2` mediante ajuste fino y recibe como entrada un par consulta-pasaje, devolviendo un logit de relevancia estimada; los logits no estan calibrados.

El modelo cuenta con 22.713.601 parametros y un repositorio de 0,1 GB en formato safetensors, con licencia Apache 2.0. Su relevancia practica es acotada: se trata de una prueba de concepto con evaluacion muy limitada (48 busquedas de cinco candidatos sobre SQuAD v1.1), sin amplia validacion independiente ni datos publicados de benchmarks estandar de recuperacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder tipo BERT (MiniLM) para puntuacion de pares consulta-pasaje |
| Parametros totales | 22.713.601 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base MiniLM; sin dato explicito) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card; no se listan otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un cross-encoder basado en MiniLM, inicializado desde `cross-encoder/ms-marco-MiniLM-L6-v2` (pesos y tokenizador modificados, con avisos upstream que deben conservarse). El modelo procesa conjuntamente consulta y pasaje y produce un unico logit por par; valores mas altos indican mayor relevancia estimada.

El ajuste fino se realizo sobre un conjunto sintetico de entrenamiento. La model card reporta nDCG@10 de 0,9685 sobre 40 consultas tras la adaptacion, frente a 0,8412 antes de ella. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El paquete incluye parametros de inferencia en SafeTensors y un archivo SHA256SUMS para verificacion de integridad, y omite el estado del optimizador.

## Capacidades

- Reranking de pasajes en ingles: puntua pares consulta-pasaje mediante un logit de relevancia.
- Ordenacion de candidatos: permite reordenar un conjunto pequeno de pasajes recuperados por un sistema de busqueda previo.
- Inferencia en CPU: el ejemplo incluido se ejecuta localmente en CPU.
- Integracion con Hugging Face Hub: descarga mediante la CLI `hf` y ejecucion con un script de ejemplo en Python 3.12.
- No soporta generacion de texto, razonamiento generativo, codigo, matematicas, vision, tool calling ni modo thinking: es un modelo discriminativo de puntuacion.

## Casos de uso

- Reranking en pipelines de busqueda documental: tras una primera fase de recuperacion (BM25 o embeddings), el modelo reordena los candidatos puntuando cada par consulta-pasaje; es adecuado porque su coste por par es bajo al tener solo 22,7 M de parametros.
- Busqueda en bases de conocimiento internas: reordenar resultados de un buscador corporativo en ingles antes de mostrarlos al usuario, aprovechando que la inferencia cabe en CPU.
- Evaluacion de sistemas de recuperacion: usar los logits como senal comparativa entre configuraciones de recuperacion en experimentos de investigacion, teniendo en cuenta que no estan calibrados.
- Filtrado de FAQ y soporte: puntuar preguntas frecuentes frente a la consulta de un usuario para seleccionar la respuesta candidata mas relevante.
- Prototipado academico de cross-encoders: servir de punto de partida reproducible (con SHA256SUMS y script de ejemplo) para experimentos sobre reranking.
- Clasificacion de relevancia en conjuntos pequenos: ordenar un numero reducido de fragmentos (como en la evaluacion de cinco candidatos de la model card) en tareas de investigacion controladas.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Contexto |
|---|---|---|
| SQuAD v1.1 dev, 48 busquedas de cinco parrafos | Parrafo respuesta en primera posicion en 48/48 | Comparado con coincidencia de palabras clave, que acerto 38/48 |
| nDCG@10 en 40 consultas (informe de entrenamiento sintetico) | 0,9685 | 0,8412 antes de la adaptacion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BEIR, MS MARCO) en la informacion disponible. La propia model card advierte que los conjuntos de candidatos pequenos y las pistas topicas pueden facilitar la tarea.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en precision completa (22,7 M de parametros, repositorio de 0,1 GB); en la practica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superiores) es mas que suficiente.
- Cabe en consumer GPU: si, en cualquier modelo actual e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: inferencia local con Python y safetensors segun el ejemplo incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (al ser un cross-encoder discriminativo, no es un caso de uso tipico de esos servidores).
- Latencia y throughput: no disponibles; la model card solo indica que el ejemplo se ejecuta en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Novetic Rank R1 | 22,7 M | No disponible | nDCG@10 0,9685 en 40 consultas sinteticas; 48/48 en SQuAD v1.1 | Apache 2.0 | Hugging Face (novetic/rank-r1) |
| cross-encoder/ms-marco-MiniLM-L6-v2 (base) | ~22,7 M | No disponible | nDCG@10 0,8412 en la misma evaluacion de 40 consultas | Apache 2.0 | Hugging Face |
| Otros cross-encoders MiniLM de MS MARCO | ~22,7 M | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Evaluacion muy limitada: 48 busquedas de cinco candidatos y 40 consultas sinteticas; la propia model card indica que no debe extraerse una afirmacion amplia de calidad de busqueda.
- Los logits no estan calibrados, por lo que no deben interpretarse como probabilidades.
- Solo ingles: no se declaran otros idiomas soportados.
- La descarga historica del modelo base no estaba fijada (unpinned), lo que introduce un riesgo de reproducibilidad.
- Lanzamiento experimental de investigacion: requiere pruebas independientes antes de cualquier despliegue en produccion.
- No es un modelo generativo: no sirve para tareas de generacion, agentes ni tool calling.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben conservarse los avisos upstream de los pesos MS MARCO MiniLM incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/novetic/rank-r1
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Referencia citada en la model card: 233902d25c440f23af6f7d6e94d2946bac0bee0a (sin URL asociada en la informacion disponible)
- No se encontraron otros enlaces relevantes en la busqueda web (los resultados devueltos no guardan relacion con el modelo).
