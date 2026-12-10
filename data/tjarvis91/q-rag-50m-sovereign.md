# tjarvis91/Q-RAG-50M-Sovereign

## Resumen

Q-RAG-50M-Sovereign es un checkpoint de investigación de 50 millones de parámetros publicado por el desarrollador independiente tjarvis91 (J.E. Herizon LLC, que opera como JE Horizon). Se trata de un ajuste fino del modelo base tjarvis91/qovaryx-50m-scratch-base, un decoder transformer entrenado desde cero, y su tarea declarada es la clasificación binaria de relevancia sobre un par `(query, passage)` proporcionado por el usuario: el modelo emite un token de relevancia `1` o `0`.

El modelo no es un motor de recuperación ni de indexación. No indexa ficheros, no recorre sistemas de archivos, no recupera pasajes candidatos, no verifica rutas y no sintetiza respuestas citadas. Su utilidad práctica se limita a actuar como clasificador o reranker ligero dentro de un pipeline RAG ya existente, siempre que la entrada se formatee exactamente igual que en los prompts de entrenamiento.

El repositorio se presenta explícitamente como un archivo de investigación exploratoria (estado de diciembre de 2026) y no forma parte de ningún instalador de la Microsoft Store. El autor advierte además de una posible confusión de nombre: la aplicación Qovaryx 3.1.22.0 distribuida en la Microsoft Store es un rebalanceador determinista de carteras de ETF sin IA, sin relación con este checkpoint. La relevancia que clasifica este modelo no guarda ninguna relación con señales de mercado ni con rendimiento de trading.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer (clase `FinanceDecoder` del paquete `bleeding_edge.model.decoder`) |
| Parametros totales | 50 millones (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `pytorch_model.pt`; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (segun metadatos del repositorio; no certifica los terminos de redistribucion de los datasets de benchmark de terceros) |
| Formato de pesos | `pytorch_model.pt` (PyTorch), mas `config.json` y `tokenizer.json` |
| Tamano del repositorio | 0,4 GB |
| Tarea (pipeline) | text-generation (declarado), uso real: clasificacion binaria de relevancia / reranking |
| Modelo base | tjarvis91/qovaryx-50m-scratch-base (relacion: finetune) |

## Arquitectura y entrenamiento

La model card identifica el checkpoint como un decoder transformer de 50M de parámetros, derivado por ajuste fino del modelo base qovaryx-50m-scratch-base, que fue entrenado desde cero. La carga requiere el paquete Python privado `bleeding_edge.model.decoder`, que expone las clases `FinanceDecoder` y `DecoderConfig`; este paquete no se distribuye en el repositorio ni en el binario compilado Q-Office, por lo que el checkpoint no es un modelo `AutoModel` autónomo y no puede cargarse con la API estándar de Transformers sin ese código.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card describe el ajuste como una especialización para clasificación binaria de relevancia sobre pares `(query, passage)` con un formato de prompt concreto, pero no se documentan innovaciones técnicas como decodificación especulativa, atención lineal o arquitecturas híbridas. Los artefactos incluyen `pytorch_model.pt`, `config.json`, `tokenizer.json` y varios informes JSON de evaluación.

## Capacidades

- Clasificación binaria de relevancia: dado un par `(query, passage)` formateado como en entrenamiento, predice un token de relevancia `1` (relevante) o `0` (no relevante).
- Reranking ligero: puede reordenar un conjunto de pasajes candidatos ya recuperados por otro sistema, puntuando cada par de forma independiente.
- Generación de texto en sentido estricto: el pipeline declarado es text-generation, pero la salida útil documentada es el token binario de relevancia, no texto libre.
- Idioma: únicamente inglés.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (solo inglés).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial con un modelo de embeddings, usar Q-RAG-50M-Sovereign para puntuar y reordenar los pasajes candidatos antes de pasarlos al generador, aprovechando su tamaño reducido para filtrar ruido en la fase de recuperación.
- Filtrado de candidatos en búsqueda documental: clasificar pares `(consulta, fragmento)` como relevantes o no relevantes para descartar resultados espurios antes de un paso de síntesis más costoso.
- Evaluación de calidad de recuperación: usar el clasificador como juez binario en conjuntos de prueba internos para medir si los pasajes recuperados por distintos retrievers son efectivamente relevantes para la consulta.
- Prototipado de investigación sobre reranking: al ser un checkpoint de 50M con licencia Apache-2.0, sirve como base para experimentos académicos sobre clasificación de relevancia sin incurrir en costes de modelos grandes.
- Clasificación de pares en entornos con restricciones de cómputo: su tamaño permite ejecución en CPU (la model card reporta ~167,9 ms por fila en CPU para el slice de BEIR), lo que lo hace viable en despliegues sin GPU.
- Componente de un sistema de preguntas y respuestas sobre corpus fijos: integrado como etapa de verificación de que el pasaje candidato responde realmente a la consulta antes de generar la respuesta final.

## Benchmarks y rendimiento

Los resultados publicados por el autor, con intervalos de confianza exactos de Clopper-Pearson al 95 %:

| Informe | Tamano de muestra y alcance | Resultado registrado | IC 95 % exacto | Caveat |
|---|---|---|---|---|
| holdout_eval.json | n = 30 pares internos (exact_match) | 30/30 (1,000) | [0,884; 1,000] | Fixture interno de sanidad; ignorar `ci_lower: 1.0` del JSON bruto |
| benchmark_beir.json | n = 250 filas de nfcorpus + scifact (50 positivos, 200 negativos) | 224/250 = 0,896 (~167,9 ms/fila en CPU) | [0,851; 0,931] | Por debajo de bge-small-en-v1.5 (0,932 a 37,6 ms) y e5-small-v2 (0,920 a 36,8 ms) en la misma ejecución |
| benchmark_vs_embeddings.json | n = 30 holdout interno (13 entradas; 2 baselines no cargaron) | Comparación con umbral calibrado y oracle | Ver holdout_eval.json ([0,884; 1,000]) | Slice interno de sanidad; no es un leaderboard independiente |

El autor advierte explícitamente de que el slice de 250 filas no es un benchmark BEIR completo y de que las muestras de n = 30 y n = 250 no deben combinarse en una cifra de precisión única. La recall de recuperación de extremo a extremo, la tasa de rutas fabricadas y el manejo de índices obsoletos no quedan establecidos por estos ficheros.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 50M de parámetros y pesos en FP32 el checkpoint ocupa aproximadamente 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es suficiente; también es viable en CPU, como demuestra la medición de ~167,9 ms por fila en CPU reportada por el autor.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: no disponible para vLLM, llama.cpp, Ollama o TGI; la carga requiere el paquete privado `bleeding_edge.model.decoder` (`FinanceDecoder`, `DecoderConfig`), no distribuido en el repositorio.
- Latencia y throughput: ~167,9 ms por fila en CPU en el slice de BEIR; no se reportan cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (oracle) | Latencia | Licencia |
|---|---|---|---|---|---|
| Q-RAG-50M-Sovereign | ~50M | no disponible | 0,896 (n = 250, BEIR slice) | ~167,9 ms/fila CPU | Apache-2.0 |
| bge-small-en-v1.5 | no disponible en la informacion | no disponible | 0,932 (misma ejecucion) | 37,6 ms | no disponible en la informacion |
| e5-small-v2 | no disponible en la informacion | no disponible | 0,920 (misma ejecucion) | 36,8 ms | no disponible en la informacion |

Los dos modelos de embeddings superan a Q-RAG-50M-Sovereign en precisión y son entre cuatro y cinco veces más rápidos en la misma ejecución, según los datos del propio autor. No se dispone de datos de otros rerankers comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un motor de recuperación: no indexa ficheros, no recorre sistemas de archivos, no recupera pasajes, no verifica rutas y no sintetiza respuestas citadas.
- Requiere formatear la entrada exactamente igual que en los prompts de entrenamiento; desviaciones en el formato pueden degradar la clasificación.
- Solo inglés; no hay soporte multilingüe documentado.
- No es un checkpoint `AutoModel` estándar: la carga exige el paquete privado `bleeding_edge.model.decoder`, no incluido en el repositorio ni en el binario Q-Office.
- Las métricas publicadas proceden de muestras pequeñas (n = 30 y n = 250) y de un slice parcial de BEIR; no constituyen un benchmark independiente ni deben combinarse en una cifra única.
- El JSON `holdout_eval.json` contiene un `ci_lower: 1.0` degenerado procedente de un bootstrap de varianza cero; el autor lo sustituye por el intervalo de Clopper-Pearson, pero conviene tratarlo con cautela.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un clasificador binario, el riesgo principal es la clasificación errónea, no la generación de texto libre.
- Advertencia de confusión de nombre: la aplicación Qovaryx 3.1.22.0 de la Microsoft Store es un rebalanceador de ETF determinista sin IA; este checkpoint no tiene relación con ella ni con señales de trading.
- La licencia Apache-2.0 cubre los pesos y la configuración publicados, pero no certifica los términos de redistribución de los datasets de benchmark de terceros.
- Estado de archivo de investigación exploratoria: no se garantiza mantenimiento ni soporte; el Discord es de mejor esfuerzo y no soporte oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Q-RAG-50M-Sovereign
- Modelo base: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Registro de superficies y autoridad del proyecto: https://jehorizon.com/status/
- Aplicación Qovaryx (rebalanceador de ETF, sin relación con este checkpoint): https://jehorizon.com/qovaryx/
- Metodología del rebalanceador: https://jehorizon.com/qovaryx/methodology/
- Notas de investigación exploratoria: https://github.com/thron-j/qovaryx-ai-research
- Información de la empresa JE Horizon: https://jehorizon.com/llms.txt
- Discord de la comunidad (mejor esfuerzo, no soporte): https://discord.gg/PtuHZDv5ju
- Soporte oficial: support@jehorizon.com
