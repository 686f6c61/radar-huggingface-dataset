# ufca-llms/SmolLM3-3B-praact-pictogram-id-keyword-all

## Resumen

SmolLM3-3B-praact-pictogram-id-keyword-all es un ajuste fino (fine-tune) del modelo base HuggingFaceTB/SmolLM3-3B desarrollado por el grupo ufca-llms. Su proposito no es la generacion de texto general, sino la prediccion del siguiente pictograma ARASAAC a partir de una secuencia de identificadores de pictogramas, una tarea directamente orientada a sistemas de comunicacion aumentativa y alternativa (AAC, por sus siglas en ingles).

El modelo parte de la arquitectura de SmolLM3-3B, un transformer decoder-only de aproximadamente 2.840 millones de parametros. El ajuste sustituye el tokenizador original por uno adaptado al vocabulario de pictogramas y inicializa los embeddings de cada pictograma como la media de los embeddings de sus palabras clave ARASAAC, usando la estrategia `--keyword-strategy all`. El entrenamiento se realizo durante cuatro epocas en BF16 sobre los splits originales del kit de inicio del pipeline Praact.

Es relevante porque aplica un modelo de lenguaje de escala media a un dominio muy especializado (prediccion de pictogramas para comunicacion asistida) con una licencia permisiva Apache 2.0, lo que facilita su integracion en herramientas de AAC. El rendimiento, no obstante, es modesto: Hit@1 del 12,37% y MRR@25 de 0,1721 sobre 1.973 ejemplos evaluables, lo que lo situa como una base experimental mas que como un sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM3-3B), ajustado para prediccion de pictogramas |
| Parametros totales | 2.840.563.712 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, BF16 en entrenamiento) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 5,7 GB |
| Modelo base | HuggingFaceTB/SmolLM3-3B |
| Dominio | Prediccion de pictogramas ARASAAC (AAC) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de SmolLM3-3B, con 2.840 millones de parametros. La modificacion clave respecto al modelo base es la sustitucion del tokenizador: en lugar de tokens de texto, el tokenizador espera secuencias de identificadores de pictogramas separados por espacios. Los embeddings de cada pictograma se inicializaron como la media de los embeddings de sus palabras clave ARASAAC (estrategia `--keyword-strategy all`), lo que proporciona un punto de partida semanticamente informado antes del ajuste fino.

El entrenamiento se realizo durante cuatro epocas en precision BF16 sobre los splits originales del kit de inicio del pipeline Praact, incluyendo los casos `sister/nun`. No se proporciona informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La inferencia se realiza mediante el scorer del pipeline Praact, que restringe las predicciones al vocabulario definido en `pictogram_vocabulary.json`, garantizando que la salida sea siempre un identificador de pictograma valido.

## Capacidades

- Prediccion del siguiente pictograma ARASAAC a partir de una secuencia de identificadores de pictogramas.
- Generacion restringida al vocabulario de pictogramas definido en `pictogram_vocabulary.json`.
- Puntuacion (scoring) de candidatos con top-k configurable (por ejemplo, `--top-k 10`).
- Ejecucion en CPU o GPU (`--device cpu` o equivalente).
- Integracion con el pipeline Praact mediante el modulo `praact_pictogram_prediction.cli`.
- No se documentan capacidades de generacion de texto libre, tool calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Prediccion de siguiente pictograma en tableros de comunicacion AAC: dado un historial de pictogramas seleccionados por un usuario, el modelo propone los candidatos mas probables para acelerar la composicion de mensajes.
- Autocompletado en aplicaciones de comunicacion asistida: el scorer devuelve un top-k de pictogramas ordenados, que la interfaz puede presentar como sugerencias al usuario.
- Investigacion en modelado de secuencias de pictogramas: el checkpoint sirve como base para experimentar con estrategias de inicializacion de embeddings (en este caso, media de palabras clave ARASAAC).
- Evaluacion comparativa de pipelines AAC: al estar entrenado sobre los splits estandar del kit Praact, permite comparar variantes de preprocesado y entrenamiento bajo las mismas metricas (Hit@k, MRR@25).
- Prototipado de sistemas de accesibilidad: la licencia Apache 2.0 y el tamano moderado (2,8B) permiten desplegar el modelo en entornos de investigacion o productos experimentales sin restricciones comerciales.
- Analisis de errores en prediccion de pictogramas: el ejemplo documentado (objetivo `sister`, ID 2422, posicionado en el ranking 2) ilustra como usar el modelo para estudiar fallos concretos y mejorar el ranking.

## Benchmarks y rendimiento

Evaluacion sobre 1.973 ejemplos del conjunto de test etiquetado de prediccion del siguiente pictograma:

| Metrica | Valor |
|---|---:|
| Hit@1 | 12,37% |
| Hit@3 | 19,31% |
| Hit@5 | 22,20% |
| Hit@10 | 26,61% |
| Hit@25 | 33,71% |
| MRR@25 | 0,1721 |

No se proporcionan resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 5,7 GB solo para pesos, mas memoria para activaciones y cache; en la practica, en torno a 7-8 GB.
- En cuantizacion de 8 bits, la huella de pesos se reduce a unos 2,9 GB; en 4 bits, a unos 1,5 GB (estimaciones a partir del numero de parametros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 (RTX 3070/4060 Ti, RTX 4080, RTX 4090, A100, H100). Cabe en GPUs de consumo con 8 GB o mas.
- Ejecucion en CPU documentada explicitamente por el autor (`--device cpu`), adecuada para prototipos y entornos sin GPU.
- Despliegue mediante el pipeline Praact (`python -m praact_pictogram_prediction.cli score`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de prediccion de pictogramas AAC en la informacion proporcionada. Como referencia, se compara con el modelo base del que deriva:

| Modelo | Parametros | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|
| SmolLM3-3B-praact-pictogram-id-keyword-all | 2,84B | Prediccion de pictogramas ARASAAC | Apache 2.0 | Hugging Face (ufca-llms) |
| HuggingFaceTB/SmolLM3-3B | 3B (aproximado) | Generacion de texto general | Apache 2.0 | Hugging Face (HuggingFaceTB) |

No se conocen otros checkpoints publicos de prediccion de pictogramas con los que comparar directamente.

## Limitaciones y advertencias

- Rendimiento bajo en la tarea objetivo: Hit@1 del 12,37% y MRR@25 de 0,1721 indican que el modelo acierta el pictograma exacto en pocas ocasiones; debe tratarse como base experimental.
- El modelo no esta disenado para generacion de texto libre; su tokenizador espera secuencias de IDs de pictogramas, por lo que usarlo fuera de ese dominio producira resultados invalidos.
- La salida esta restringida al vocabulario de `pictogram_vocabulary.json`; pictogramas fuera de ese vocabulario no pueden predecirse.
- No se documentan sesgos conocidos, pero al derivar de un modelo de lenguaje general y entrenarse sobre un dataset especifico de AAC, puede heredar sesgos del corpus base y del conjunto de entrenamiento.
- Riesgo de alucinacion: aunque las predicciones se restringen al vocabulario, el ranking puede favorecer pictogramas poco relevantes en contextos atipicos.
- No se especifican los idiomas soportados; el modelo opera sobre IDs de pictogramas ARASAAC, que son independientes del idioma, pero las palabras clave usadas para inicializar embeddings podrian estar en un idioma concreto no documentado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo en el dominio concreto antes de desplegarlo.
- Fecha de creacion del repositorio (2026-12-09) y cero descargas/likes: no hay evidencia de uso en produccion ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ufca-llms/SmolLM3-3B-praact-pictogram-id-keyword-all
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Pipeline Praact (repositorio): https://github.com/ufca-llms/praact-v2/tree/codex-pictogram-prediction/src/praact_pictogram_prediction
- ARASAAC (portal de pictogramas): no se proporciona enlace en la informacion disponible.
