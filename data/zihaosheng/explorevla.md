# zihaosheng/ExploreVLA

## Resumen

ExploreVLA es un marco de vision-lenguaje-accion (VLA) para conduccion autonoma de extremo a extremo, desarrollado por Bosch Research North America, el Bosch Center for Artificial Intelligence (BCAI) y la Universidad de Wisconsin-Madison. El modelo combina modelado denso del mundo (world modeling) con aprendizaje por refuerzo en una unica arquitectura de comprension y generacion: predice de forma conjunta trayectorias de conduccion e imagenes futuras RGB y de profundidad, lo que le permite aprender representaciones visuales y geometricas mas ricas que las que ofrece la prediccion de trayectorias por si sola.

La innovacion central es el uso de la incertidumbre en las predicciones del world model como recompensa intrinseca de exploracion, lo que permite a la politica de conduccion descubrir comportamientos nuevos pero seguros mas alla de las demostraciones de los expertos. El trabajo se ha aceptado en ECCV 2026 y se publica con licencia MIT.

El repositorio de Hugging Face aloja los checkpoints oficiales del modelo. En el momento de redactar esta ficha solo esta disponible el checkpoint de la etapa 1 (SFT) entrenado sobre el dataset NAVSIM, con un tamano de repositorio de 2,9 GB. La informacion publica sobre arquitectura interna, numero de parametros y resultados de benchmarks es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) con modelado denso del mundo; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (directorio `unwrapped_model`); no confirmado de forma explicita en la model card |

## Arquitectura y entrenamiento

ExploreVLA se presenta como una arquitectura unificada de comprension y generacion para conduccion autonoma de extremo a extremo. El modelo predice simultaneamente trayectorias de conduccion e imagenes futuras en RGB y profundidad, lo que constituye el componente de modelado denso del mundo. Esta doble prediccion obliga al modelo a aprender representaciones visuales y geometricas del entorno, no solo a imitar trayectorias.

El entrenamiento combina aprendizaje supervisado (SFT) con aprendizaje por refuerzo. La senal de recompensa de exploracion se deriva de la incertidumbre de las predicciones del world model, de modo que la politica puede explorar comportamientos novedosos pero seguros mas alla de las demostraciones de expertos. El checkpoint publicado corresponde a la etapa 1 (SFT) sobre NAVSIM. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni los detalles del backbone de lenguaje o vision.

## Capacidades

- Prediccion de trayectorias de conduccion de extremo a extremo.
- Modelado denso del mundo: generacion de imagenes futuras RGB y de profundidad.
- Aprendizaje por refuerzo con recompensa intrinseca basada en la incertidumbre del world model.
- Planificacion de trayectorias (trajectory planning) en entornos de conduccion.
- Evaluacion sobre los benchmarks NAVSIM y nuScenes (segun los tags del repositorio).
- No se documentan capacidades de tool calling, agentes genericos, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en conduccion autonoma de extremo a extremo: el modelo sirve como base reproducible para estudiar la integracion de world modeling y RL en planificacion de trayectorias sobre NAVSIM.
- Planificacion de trayectorias en simulacion: el checkpoint SFT de NAVSIM permite evaluar la calidad de las trayectorias predichas frente a las metricas del benchmark.
- Modelado predictivo del entorno: la generacion de imagenes futuras RGB y de profundidad puede emplearse para estudiar representaciones geometricas y deteccion de riesgo en escenarios simulados.
- Exploracion con aprendizaje por refuerzo: la recompensa basada en incertidumbre permite investigar politicas que superen la imitacion de expertos en entornos controlados.
- Reproduccion de resultados academicos: util para replicar los experimentos del paper de ECCV 2026 y comparar variantes.
- Desarrollo de sistemas de percepcion-prediccion-planificacion integrados: como referencia para arquitecturas que unifican comprension y generacion en un solo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,9 GB, lo que sugiere que el checkpoint en precision completa o mixta podria caber en GPUs de consumo con suficiente memoria, pero no se confirma el numero de parametros ni la precision de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el uso previsto es a traves del repositorio oficial de GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo se publica el checkpoint de la etapa 1 (SFT) sobre NAVSIM; las etapas posteriores de RL pueden no estar disponibles.
- El modelo esta disenado especificamente para conduccion autonoma en entornos simulados (NAVSIM, nuScenes); no es un modelo de proposito general.
- No hay informacion publica sobre sesgos, tasas de alucinacion o robustez fuera de distribucion.
- No se documentan idiomas soportados ni capacidades multilingues.
- Aunque la licencia es MIT, el uso en produccion de conduccion real requeriria validacion adicional no cubierta por la model card.
- La ausencia de datos de benchmarks y de especificaciones de arquitectura limita la evaluacion objetiva del rendimiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zihaosheng/ExploreVLA
- Checkpoint SFT NAVSIM: https://huggingface.co/zihaosheng/ExploreVLA/tree/main/unwrapped_model
- Pagina del proyecto: https://zihaosheng.github.io/ExploreVLA/
- Paper (arXiv): https://arxiv.org/abs/2604.02714
- Repositorio GitHub: https://github.com/zihaosheng/ExploreVLA
