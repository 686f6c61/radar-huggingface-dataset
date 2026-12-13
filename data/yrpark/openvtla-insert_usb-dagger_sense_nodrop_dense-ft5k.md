# yrpark/openvtla-insert_USB-dagger_sense_nodrop_dense-ft5k

## Resumen

openvtla-insert_USB-dagger_sense_nodrop_dense (ft5k) es un modelo de politica visomotora-tactil para manipulacion robotica, desarrollado por el usuario yrpark y publicado en Hugging Face. Se enmarca en la familia openpi (derivada de pi0.5) y en el proyecto openvitac, y esta especializado en la tarea de insercion de un conector USB. El modelo combina vision (camara superior y camara de pinza) con senal tactil mediante una arquitectura de mezcla de expertos (MoE) por sentido, con enrutamiento denso top_k=3.

El modelo parte de un ajuste fino previo (openvtla-insert_USB-dagger_sense_nodrop-ftbest, checkpoint 4999) y se entrena durante 5000 pasos adicionales con top_k=3, una tasa de aprendizaje coseno de 2,5e-5 a 2,5e-6 y un calentamiento de 200 pasos. Emplea los mismos datos y pesos de perdida que el modelo base, y no aplica dropout de sentidos. El repositorio ocupa 9,7 GB e incluye parametros, estadisticas de normalizacion, estado de entrenamiento y un registro de entrenamiento.

Su relevancia radica en el uso de retroalimentacion tactil combinada con vision en un esquema MoE por modalidad, un enfoque poco comun en politicas roboticas de insercion de precision. No obstante, la evaluacion en simulador esta pendiente y no se han publicado resultados de benchmarks, por lo que su rendimiento real no esta validado publicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE por sentido con enrutamiento denso (top_k=3), basada en openpi / pi0.5 (openvitac) |
| Parametros totales | no disponible |
| Parametros activos | top_k=3 (los tres expertos: camara superior, camara de pinza y tactil) ponderados por softmax del router |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de politica robotica, no de lenguaje) |
| Licencia | other |
| Formato de pesos | no disponible (repositorio con parametros, norm stats y train_state; 9,7 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura openpi (pi0.5) con una capa de mezcla de expertos por sentido. Cada modalidad sensorial (camara superior, camara de pinza y tactil) actua como un experto, y el router combina sus salidas mediante softmax. En esta version el enrutamiento es denso con top_k=3, de modo que la accion final integra los tres expertos ponderados, en lugar de seleccionar solo los dos mejores como en el modelo de partida.

El entrenamiento parte del checkpoint 4999 del modelo openvtla-insert_USB-dagger_sense_nodrop-ftbest y continua durante 5000 pasos con top_k=3, con una tasa de aprendizaje coseno de 2,5e-5 a 2,5e-6 y calentamiento de 200 pasos. Se mantienen los mismos datos y pesos de perdida, y no se aplica dropout de sentidos. El repositorio incluye scripts de analisis de contribucion por sentido (sense_contribution.py) sobre los fotogramas de entrenamiento. No se especifican el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de acciones de manipulacion robotica para la tarea de insercion de conector USB.
- Fusion multimodal de vision (camara superior y camara de pinza) y senal tactil mediante MoE por sentido.
- Enrutamiento denso top_k=3 con ponderacion softmax de los tres expertos.
- Aprendizaje por imitacion con datos de tipo DAgger (tag dagger).
- Analisis de contribucion por sentido sobre los fotogramas de entrenamiento.
- No se documentan capacidades de lenguaje, codigo, matematicas, tool calling, agentes ni multilingues.

## Casos de uso

- Insercion automatizada de conectores USB en linea de montaje: el modelo genera acciones de pinza y brazo a partir de las dos camaras y la senal tactil, adecuado para tareas de precision donde el contacto fisico es critico.
- Ensamblaje de precision con retroalimentacion tactil: el experto tactil permite detectar el contacto y corregir la alineacion durante la insercion, algo que la vision sola no resuelve con fiabilidad.
- Investigacion en politicas visomotrices-tactiles: sirve como punto de partida para experimentar con enrutamiento MoE por modalidad y comparar top_k=2 frente a top_k=3.
- Evaluacion de estrategias DAgger en robotica: el modelo incorpora datos de tipo DAgger, util para estudiar la correccion humana en el bucle de entrenamiento.
- Analisis de contribucion sensorial: los scripts incluidos permiten medir cuanto aporta cada sentido a la accion final, util para diagnosticar que modalidad domina en la tarea.
- Prototipado en simulador antes de despliegue fisico: aunque la evaluacion en simulador esta pendiente, el modelo puede integrarse en entornos simulados de insercion para validar la politica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 9,7 GB e incluye parametros, estadisticas de normalizacion y estado de entrenamiento, por lo que el peso de inferencia es inferior a esa cifra pero no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; se trata de una politica robotica, no de un modelo de lenguaje).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla-insert_USB-dagger_sense_nodrop_dense (ft5k) | no disponible | no disponible | evaluacion en simulador pendiente | other | Hugging Face (yrpark) |
| openvtla-insert_USB-dagger_sense_nodrop-ftbest | no disponible | no disponible | no disponible | other | Hugging Face (yrpark) |
| pi0.5 (openpi) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Especifico de una unica tarea (insercion de conector USB); no es un modelo generalista.
- Evaluacion en simulador pendiente y sin benchmarks publicados; el rendimiento no esta validado.
- Licencia "other": es necesario revisar los terminos exactos antes de cualquier uso comercial.
- Sin informacion sobre sesgos, alucinacion o limitaciones de contexto e idioma; al ser una politica robotica, estos conceptos no aplican igual que en modelos de lenguaje.
- No se documentan requisitos de hardware ni opciones de despliegue, lo que dificulta la planificacion en produccion.
- El modelo depende de senal tactil y de dos camaras; su uso requiere el hardware sensorial correspondiente.
- Los datos de entrenamiento no estan detallados, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/openvtla-insert_USB-dagger_sense_nodrop_dense
- Modelo base: https://huggingface.co/yrpark/openvtla-insert_USB-dagger_sense_nodrop-ftbest
- Repositorio de codigo (tactile_base): https://github.com/YuriPark0123/tactile_base
- Documentacion MoE (docs/moe.md): https://github.com/YuriPark0123/tactile_base (commit e7ef530)
