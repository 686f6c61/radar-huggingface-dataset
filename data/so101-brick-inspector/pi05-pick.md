# so101-brick-inspector/pi05-pick

## Resumen

Pi0.5 pick model (SO-101) es un ajuste fino del modelo fundacional de robotica Pi0.5, especializado en una unica tarea: recoger un ladrillo con un brazo robotico SO-101. Lo publica el usuario so101-brick-inspector como artefacto derivado de un flujo de entrenamiento basado en Physical AI Studio, y el repositorio incluye los pesos exportados tanto a OpenVINO como a PyTorch.

El modelo parte de Pi0.5, un modelo vision-language-action (VLA) de tipo transformer que combina percepcion visual (camaras overhead y de muneca) con generacion de acciones motoras condicionada por una instruccion en lenguaje natural. En este caso la instruccion es fija ("pick up a brick") y el ajuste se ha realizado con 103 demostraciones durante 8 epocas con batch de 32.

Su relevancia es acotada: no es un modelo generalista sino una prueba de concepto de pipeline de robotica de bajo coste sobre el brazo SO-101, util para quien quiera reproducir el flujo de entrenamiento, exportacion e inferencia con OpenVINO en hardware modesto. El repositorio ocupa 15,9 GB y no cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en Pi0.5, no disponible el detalle interno |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportacion a OpenVINO y PyTorch sin detalle de precision) |
| Idiomas soportados | no disponible (instruccion de entrenamiento en ingles) |
| Licencia | no disponible |
| Formato de pesos | OpenVINO (`pi05.xml` + `pi05.bin`) y PyTorch (`pi05.pt`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Pi0.5, un modelo fundacional de robotica de tipo vision-language-action. La arquitectura concreta, el numero de parametros y la composicion del corpus original de Pi0.5 no se detallan en la informacion disponible. La entrada combina dos flujos de camara (overhead y muneca) con una instruccion textual, y la salida es una secuencia de acciones para el brazo SO-101.

El ajuste fino se realizo sobre 103 demostraciones de la tarea de recogida de un ladrillo, durante 8 epocas con batch de 32. No se especifica si hubo RLHF, DPO ni que estrategia de aumento de datos se aplico. La exportacion se hizo con Physical AI Studio, generando artefactos OpenVINO (para inferencia en CPU/GPU Intel) y PyTorch (para reentrenamiento o despliegue con el stack de PyTorch).

## Capacidades

- Generacion de acciones motoras para el brazo SO-101 condicionadas por la instruccion "pick up a brick".
- Percepcion visual multimodal a partir de dos camaras (overhead y muneca).
- Ejecucion de una unica tarea de manipulacion: recoger un ladrillo.
- Inferencia via OpenVINO con backend GPU o CPU mediante `physicalai.inference.InferenceModel`.
- Carga de pesos en PyTorch desde `exports/torch/pi05.pt`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matematicas, codigo ni multilingues.

## Casos de uso

- Reproduccion de pipelines de robotica de bajo coste: sirve como referencia completa (datos, entrenamiento, exportacion e inferencia) para montar un flujo similar con el brazo SO-101 y Physical AI Studio.
- Prueba de concepto de manipulacion pick-and-place: el modelo demuestra la viabilidad de ajustar un VLA fundacional con solo 103 demostraciones para una tarea concreta.
- Benchmark de inferencia con OpenVINO: permite medir latencia y throughput de un VLA en GPU Intel o CPU usando los artefactos `pi05.xml`/`pi05.bin`.
- Docencia y formacion en robotica: util como ejemplo minimo de extremo a extremo para explicar percepcion visual, condicionamiento por lenguaje y generacion de acciones.
- Base para ajustes posteriores: los pesos PyTorch (`pi05.pt`) pueden servir de punto de partida para tareas relacionadas (apilar, insertar, clasificar) con el mismo brazo.
- Validacion de integracion con el SDK `physicalai`: permite comprobar la API de inferencia en un caso real de una sola instruccion antes de escalar a tareas mas complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 15,9 GB, lo que da una cota superior del peso de los artefactos, pero no se detalla la precision ni el reparto entre OpenVINO y PyTorch.
- GPU recomendadas: no disponibles. El autor menciona inferencia con backend OpenVINO en `device="GPU"`, sin especificar modelo de GPU.
- Cabe en GPU consumer: no confirmado; el tamano del repo (15,9 GB) sugiere que podria requerir GPUs con 16 GB o mas de VRAM en funcion de la precision, pero es una estimacion no verificada.
- Opciones de despliegue: OpenVINO (via `physicalai.inference.InferenceModel`) y PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de robotica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pi0.5 pick model (SO-101) | VLA ajustado para SO-101 | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| Pi0.5 (modelo base) | VLA fundacional | no disponible en esta ficha | no disponible | no disponible | Referenciado como base, sin enlace en la informacion disponible |
| Alternativas VLA open source (p. ej. OpenVLA, RT-2) | VLA generalistas | no disponible en esta ficha | no disponible | no disponible | No comparado en la informacion disponible |

No se dispone de datos de rendimiento ni de parametros de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la categoria y disponibilidad.

## Limitaciones y advertencias

- Modelo de tarea unica: solo se ha entrenado para "pick up a brick"; no generaliza a otras instrucciones ni objetos sin reentrenamiento.
- Dataset muy reducido: 103 demostraciones y 8 epocas implican riesgo alto de sobreajuste al entorno, iluminacion y posicion exactos de las demostraciones.
- Sin licencia declarada: no se puede asumir uso comercial; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Sin datos de benchmarks ni evaluacion cuantitativa publicada: el rendimiento real en el robot no esta verificado en la informacion disponible.
- Dependencia de dos camaras (overhead y muneca): la inferencia fallara o degradara si falta alguna de las vistas.
- Sin informacion sobre sesgos, idiomas ni robustez ante cambios de dominio.
- Repositorio sin descargas ni likes: no hay evidencia de uso o validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-12-08) es futura respecto a la fecha habitual de consulta; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/so101-brick-inspector/pi05-pick
- Codigo del proyecto: https://github.com/dcarvalh/physicalAIhack
