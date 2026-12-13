# yrpark/openvtla-grasp_chip-dagger_sense_nodrop_dense-ft5k

## Resumen

openvtla_grasp_chip_dagger_sense_nodrop_dense (ft5k) es un modelo de politica visomotora y tactil para manipulacion robotica, desarrollado por el usuario yrpark y publicado en Hugging Face. Se construye sobre la familia openpi / pi0.5 (OpenVLA / OpenVITAC) y anade una arquitectura de mezcla de expertos (MoE) por sentido: un experto para la camara superior, otro para la camara del gripper y otro para la senal tactil. El modelo esta especializado en una tarea concreta de agarre de chip ("grasp_chip") y ha sido afinado con datos de tipo DAgger.

La variante "dense" se refiere al enrutamiento: con top_k=3, la accion final combina los tres expertos ponderados por el softmax del router, en lugar de seleccionar solo los dos mejores. Ademas, se ha entrenado sin "sense dropout", es decir, sin desactivar aleatoriamente sentidos durante el entrenamiento. El checkpoint ft5k parte del modelo top-2 `yrpark/openvtla-grasp_chip-dagger_sense_nodrop-ftbest` (su checkpoint +5k) y se afina durante 5000 pasos adicionales con un LR coseno renovado de 2.5e-5 a 2.5e-6 y 200 pasos de warmup.

Es relevante como ejemplo de investigacion en politicas roboticas multimodales con fusion sensorial explicita mediante MoE, un enfoque que permite analizar la contribucion de cada modalidad (camara superior, camara de gripper, tacto) al comportamiento final. El repositorio ocupa 9.7 GB y la evaluacion en simulador esta pendiente segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de politica visomotora (openpi / pi0.5) con MoE por sentido (3 expertos: camara superior, camara de gripper, tacto) y enrutamiento denso top_k=3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 3 expertos, todos activos en la accion por top_k=3) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de accion robotica, no de lenguaje) |
| Licencia | other |
| Formato de pesos | no disponible (repo de 9.7 GB; incluye `4999/` con params, norm stats y train_state) |

## Arquitectura y entrenamiento

El modelo sigue la estela de openpi / pi0.5 y OpenVITAC, es decir, una politica visomotora que mapea observaciones (imagenes de camara superior, imagen del gripper y senal tactil) a acciones de robot. La innovacion principal es la estructura MoE "per-sense": cada modalidad sensorial tiene su propio experto, y el router combina sus salidas mediante softmax. En esta variante "dense" con top_k=3, los tres expertos contribuyen a la accion final, lo que evita el colapso hacia un subconjunto de sentidos y permite medir la contribucion de cada uno (el repo incluye `contribution/`, scripts de `sense_contribution.py` sobre frames de entrenamiento).

El entrenamiento parte del checkpoint top-2 `yrpark/openvtla-grasp_chip-dagger_sense_nodrop-ftbest` (carpeta `4999/`) y se continua durante 5000 pasos con top_k=3, usando un schedule coseno de LR de 2.5e-5 a 2.5e-6 y 200 pasos de warmup, manteniendo los mismos datos y pesos de perdida. Los datos son de tipo DAgger (aprendizaje por imitacion con agregacion de dataset) sobre la tarea de agarre de chip, y no se aplica sense dropout. El repositorio incluye `train_log.txt` con el registro de entrenamiento. No se especifican en la model card el numero de tokens, la composicion exacta del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de acciones de robot para tareas de manipulacion (agarre de chip) a partir de observaciones visuales y tactiles.
- Fusion multimodal explicita de tres sentidos: camara superior, camara de gripper y sensor tactil.
- Enrutamiento MoE denso (top_k=3) que combina los tres expertos ponderados por el router.
- Aprendizaje por imitacion con datos DAgger, orientado a corregir errores de politica en estados visitados.
- Analisis de contribucion por sentido mediante los scripts incluidos en `contribution/`.
- No se documentan capacidades de lenguaje, tool calling, agentes multi-paso ni generacion de codigo; es un modelo de accion, no un LLM de proposito general.

## Casos de uso

- Investigacion en fusion sensorial robotica: comparar el rendimiento de un MoE per-sense denso (top_k=3) frente a variantes top-2 para estudiar como afecta la combinacion de sentidos a la politica de agarre.
- Agarre de precision de componentes tipo chip: el modelo esta afinado especificamente para esta tarea y usa la camara del gripper y el tacto para ajustar el agarre en objetos pequenos.
- Analisis de atribucion de modalidades: usar `contribution/sense_contribution.py` sobre frames de entrenamiento para cuantificar cuanto aporta cada camara y el sensor tactil a la accion.
- Base para afinar politicas con DAgger en entornos de laboratorio: el checkpoint y el `train_state` (optimizador) permiten continuar el entrenamiento con nuevos datos de correccion.
- Prototipado en simulador de manipulacion: aunque la evaluacion en simulador esta pendiente, el modelo puede integrarse en pipelines de evaluacion de politicas visomotoras.
- Reproducibilidad de experimentos MoE: el repo incluye logs de entrenamiento y norm stats, lo que facilita replicar el ajuste fino y comparar variantes de enrutamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente ("Simulator evaluation: pending").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo pesa 9.7 GB e incluye pesos, norm stats y estado del optimizador, por lo que la inferencia en precision completa probablemente requiera una GPU con al menos 16-24 GB, pero no hay datos confirmados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del repo sugiere que podria caber en GPUs de gama alta (RTX 4090, 24 GB) en cuantizacion o precision reducida, pero no hay datos que lo confirmen.
- Opciones de despliegue: no disponible (no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al ser una politica robotica, el despliegue habitual seria via el codigo de `tactile_base` / openpi).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enrutamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla_grasp_chip_dagger_sense_nodrop_dense (ft5k) | no disponible | no disponible | MoE per-sense, top_k=3 denso | other | Hugging Face (yrpark) |
| yrpark/openvtla-grasp_chip-dagger_sense_nodrop-ftbest | no disponible | no disponible | MoE per-sense, top_k=2 | other | Hugging Face (yrpark) |
| OpenVLA / pi0.5 (familia base) | no disponible en esta ficha | no disponible | no aplica (politica densa) | no disponible | Repositorios openpi / OpenVLA |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la comparativa se limita a la configuracion de enrutamiento y la procedencia del checkpoint.

## Limitaciones y advertencias

- Modelo especializado en una unica tarea (agarre de chip); no es un modelo de proposito general ni un LLM.
- Evaluacion en simulador pendiente: no hay evidencia publicada de rendimiento real.
- Licencia "other": es necesario revisar los terminos exactos antes de cualquier uso comercial.
- Entrenado sin sense dropout, lo que puede hacerlo dependiente de la disponibilidad de los tres sentidos en inferencia; no se documenta comportamiento con sensores ausentes.
- Riesgo de sobreajuste a la distribucion de datos DAgger de la tarea concreta.
- Sin datos publicados sobre sesgos, alucinacion (no aplica en el sentido de lenguaje) ni limitaciones de contexto.
- El repositorio incluye estado del optimizador y logs, lo que aumenta el tamano (9.7 GB) y puede complicar el despliegue ligero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-grasp_chip-dagger_sense_nodrop_dense-ft5k
- Modelo base (top-2): https://huggingface.co/yrpark/openvtla-grasp_chip-dagger_sense_nodrop-ftbest
- Repositorio de codigo tactile_base: https://github.com/YuriPark0123/tactile_base (commit e7ef530, docs/moe.md)
