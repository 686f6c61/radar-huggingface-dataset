# ufca-llms/DeepSeek-R1-Distill-Qwen-1.5B-praact-pictogram-id-keyword-all

## Resumen

DeepSeek-R1-Distill-Qwen-1.5B-praact-pictogram-id-keyword-all es un ajuste fino (finetune) del modelo DeepSeek-R1-Distill-Qwen-1.5B, desarrollado por el grupo ufca-llms, que adapta un modelo de lenguaje generativo de propósito general a una tarea muy concreta: la predicción del siguiente pictograma ARASAAC a partir de una secuencia de identificadores de pictogramas. El modelo forma parte del pipeline Praact v2, orientado a la comunicacion aumentativa y alternativa (AAC, por sus siglas en ingles).

La adaptacion sustituye el tokenizer original de Qwen por un vocabulario de pictogramas y inicializa los embeddings de cada pictograma a partir de la media de sus palabras clave ARASAAC (estrategia `--keyword-strategy all`). Con ello, el modelo deja de generar texto libre y pasa a operar como un clasificador secuencial sobre un vocabulario cerrado de pictogramas, lo que permite integrarlo en interfaces de comunicacion asistida.

El checkpoint tiene 1.352.540.672 parametros (aproximadamente 1.350 millones) y se distribuye en formato safetensors con licencia MIT. Su relevancia es acotada pero especifica: demuestra como un modelo de razonamiento destilado puede reutilizarse para una tarea de dominio muy restringido mediante sustitucion de tokenizer y ajuste supervisado, un patron reproducible para otros dominios con vocabularios cerrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado para prediccion de pictogramas |
| Parametros totales | 1.352.540.672 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors BF16; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible (la tarea opera sobre IDs de pictogramas, no sobre texto) |
| Licencia | MIT (pesos derivados de Qwen, Apache 2.0 en origen) |
| Formato de pesos | safetensors |
| Tamano del repo | 2,7 GB |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Tarea | Prediccion del siguiente pictograma ARASAAC (vocabulario cerrado) |
| Estrategia de embeddings | Media de palabras clave ARASAAC (`--keyword-strategy all`) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only denso de la familia Qwen2 con aproximadamente 1.350 millones de parametros, destilado a partir de DeepSeek-R1. Sobre esa base, el pipeline Praact sustituye el tokenizer de texto por un vocabulario de identificadores de pictogramas ARASAAC y reinicializa los embeddings de entrada: cada pictograma se representa como la media de los embeddings de sus palabras clave ARASAAC, lo que proporciona una inicializacion semantica en lugar de aleatoria.

El ajuste fino se realizo durante cuatro epocas en precision BF16 sobre los splits originales del starting kit de Praact, incluyendo los casos `sister`/`nun`. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica principal es el reemplazo del espacio de tokens linguistico por un espacio de pictogramas y la restriccion de la decodificacion al vocabulario cerrado definido en `pictogram_vocabulary.json`, lo que convierte un modelo generativo en un ranker de pictogramas.

## Capacidades

- Prediccion del siguiente pictograma ARASAAC a partir de una secuencia de IDs separados por espacios.
- Puntuacion y ranking de candidatos sobre un vocabulario cerrado de pictogramas (salida top-k configurable).
- Integracion en el pipeline Praact v2 como componente de sugerencia en interfaces AAC.
- Manejo de casos lexicos especificos del dataset de entrenamiento, como la desambiguacion `sister`/`nun`.
- Ejecucion en CPU o GPU mediante la CLI `praact_pictogram_prediction.cli`.
- No soporta generacion de texto libre, tool calling, agentes, vision ni audio: su espacio de salida esta restringido a pictogramas.

## Casos de uso

- Sugerencia de pictogramas en tableros AAC: dado un historial de pictogramas seleccionados por un usuario, el modelo devuelve los 10 candidatos mas probables para acelerar la composicion de mensajes en una interfaz de comunicacion asistida.
- Autocompletado en aplicaciones de comunicacion para personas con dificultades del habla: la CLI permite puntuar secuencias y ofrecer predicciones con baja latencia en CPU, adecuada para dispositivos modestos.
- Investigacion en modelado de secuencias de pictogramas: el checkpoint sirve como linea base reproducible (MRR@25 = 0,1107) para comparar nuevas estrategias de embedding o de vocabulario.
- Prototipado de sistemas de prediccion en entornos educativos o clinicos: la licencia MIT y el tamano de 1,35 mil millones de parametros permiten desplegarlo en infraestructura propia sin coste de licencia.
- Evaluacion de estrategias de inicializacion de embeddings: la variante `keyword-all` puede compararse contra otras estrategias del pipeline Praact para estudiar el impacto en Hit@k.
- Integracion en pipelines de investigacion sobre AAC: el formato safetensors y la compatibilidad con `transformers` facilitan el ajuste posterior y la experimentacion con nuevos splits.

## Benchmarks y rendimiento

Evaluacion sobre el test etiquetado de prediccion del siguiente pictograma, con 1.973 ejemplos evaluables:

| Metrica | Resultado |
|---|---:|
| Hit@1 | 6,69% |
| Hit@3 | 12,21% |
| Hit@5 | 15,56% |
| Hit@10 | 20,73% |
| Hit@25 | 29,90% |
| MRR@25 | 0,1107 |

En el ejemplo 766, el objetivo (`sister`, ID ARASAAC 2422) quedo en la posicion 4 del ranking. No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 2,7-3 GB (pesos de 1,35 mil millones de parametros mas overhead de activaciones).
- En cuantizacion de 8 bits: aproximadamente 1,4-1,6 GB; en 4 bits, en torno a 0,8-1 GB (estimaciones teoricas, no documentadas por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090); tambien puede ejecutarse en CPU, como indica el ejemplo de la model card (`--device cpu`).
- Cabe holgadamente en GPU consumer y en equipos sin GPU dedicada para inferencia por lotes pequenos.
- Opciones de despliegue: la CLI oficial `praact_pictogram_prediction.cli`; al ser un modelo `transformers` con safetensors, es compatible con vLLM, TGI y llama.cpp previa conversion, aunque el autor solo documenta la CLI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Praact pictogram) | 1.352.540.672 | no disponible | Prediccion de pictogramas ARASAAC | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | ~1.500 millones | no disponible | Generacion de texto y razonamiento | MIT (base Qwen Apache 2.0) | Hugging Face |
| Qwen2.5-1.5B | ~1.500 millones | no disponible | Generacion de texto multilingue | Apache 2.0 | Hugging Face |

La comparacion directa con modelos de texto no es significativa porque este checkpoint opera sobre un vocabulario cerrado de pictogramas y no genera lenguaje natural. No se dispone de otros modelos publicos de prediccion de pictogramas ARASAAC en la informacion consultada.

## Limitaciones y advertencias

- Rendimiento bajo en terminos absolutos: Hit@1 del 6,69% y MRR@25 de 0,1107 indican que la prediccion exacta del siguiente pictograma es dificil con este enfoque y tamano.
- El modelo solo predice IDs de pictogramas; no genera texto, no razona en lenguaje natural y no admite tool calling ni agentes.
- Depende de `pictogram_vocabulary.json` para restringir la decodificacion; un vocabulario distinto o desactualizado invalida las predicciones.
- Riesgo de sesgo hacia los pictogramas y secuencias mas frecuentes en los splits de entrenamiento del starting kit de Praact.
- No se documentan los idiomas ni la composicion del dataset, por lo que no puede evaluarse la cobertura cultural o linguistica de las predicciones.
- Aunque la licencia es MIT, los pesos derivan de Qwen (Apache 2.0); conviene conservar los avisos de atribucion correspondientes en despliegues comerciales.
- No se han publicado datos de robustez, calibracion ni evaluacion fuera del conjunto de test descrito; para produccion en entornos clinicos seria necesaria una validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ufca-llms/DeepSeek-R1-Distill-Qwen-1.5B-praact-pictogram-id-keyword-all
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Pipeline Praact v2 (prediccion de pictogramas): https://github.com/ufca-llms/praact-v2/tree/codex-pictogram-prediction/src/praact_pictogram_prediction
- ARASAAC (vocabulario de pictogramas): https://arasaac.org
