# xumanba/UniW-A-M

## Resumen

UniW(A)M es un framework de mezcla de expertos (MoE) para robótica que unifica la modelización del mundo condicionada por acciones (AC-WM) y cuatro interfaces de modelo mundo-acción (Joint-WAM, IDM-WAM, Action-Centric y Action-Only) en una única arquitectura. Lo desarrolla el laboratorio FIB del Departamento de Ciencias de la Computación de la Universidad de Tsinghua, y se distribuye bajo licencia Apache 2.0 con pesos en formato safetensors para PyTorch.

El modelo se construye sobre un Diffusion Transformer (DiT) en el que cada capa feed-forward se replica en cinco expertos con un router inicializado a cero. Los expertos compartidos capturan la dinámica común, mientras que los expertos de capacidad atómica (VGM, VLA, WM, IDM) se reutilizan entre interfaces. Un router adaptativo de interfaz enchufable (PAIR) selecciona la interfaz adecuada para cada trozo de acción manteniendo el backbone congelado.

Es relevante porque propone una alternativa unificada frente a la proliferación de arquitecturas separadas para modelización del mundo y políticas visión-lenguaje-acción, con checkpoints específicos para manipulación real (plegado de ropa con brazos AgileX) y para los benchmarks de simulación LIBERO y RoboTwin 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con mezcla de expertos (MoE) y router PAIR |
| Parametros totales | no disponible (checkpoint de inicializacion de ~31 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carga con el codigo de UniW(A)M, no con `diffusers.DiffusionPipeline`) |

## Arquitectura y entrenamiento

UniW(A)M parte de un Diffusion Transformer en el que cada bloque feed-forward se copia en cinco expertos y se anade un router con inicializacion a cero. Sobre ese backbone se definen cuatro interfaces de modelo mundo-accion (Joint-WAM, IDM-WAM, Action-Centric y Action-Only) mas la modelizacion del mundo condicionada por acciones (AC-WM). Los expertos compartidos aprenden la dinamica comun y los expertos atomicos (VGM, VLA, WM, IDM) se reutilizan entre interfaces, de modo que el coste de anadir una nueva interfaz no implica duplicar el backbone completo.

El router PAIR selecciona la interfaz por cada trozo de accion con el backbone congelado, lo que permite adaptar el comportamiento a la tarea sin reentrenar el modelo base. El checkpoint de plegado de ropa se entreno durante 150.000 pasos sobre datos reales de un sistema de doble brazo AgileX; los checkpoints de LIBERO y RoboTwin 2.0 se orientan a evaluacion en simulacion. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, y tampoco indica si hubo RLHF o DPO (en robótica no es el paradigma habitual).

## Capacidades

- Modelizacion del mundo condicionada por acciones: prediccion de la evolucion del entorno dada una secuencia de acciones.
- Politicas vision-lenguaje-accion (VLA): generacion de acciones a partir de observaciones visuales e instrucciones en lenguaje natural.
- Modelizacion de video generativa (VGM) y modelizacion del mundo (WM) como capacidades atomicas reutilizables.
- Modelo inverso de dinamica (IDM): inferencia de acciones a partir de transiciones observadas.
- Cuatro interfaces de modelo mundo-accion unificadas en un solo backbone.
- Enrutamiento adaptativo por trozo de accion mediante PAIR, con backbone congelado.
- Manipulacion robotica real (plegado de ropa con doble brazo AgileX) y en simulacion (LIBERO, RoboTwin 2.0).
- Soporte de tool calling, agentes multi-paso o capacidades multilingues: no disponible (no es un modelo de lenguaje general).

## Casos de uso

- Plegado de ropa con robot de doble brazo: el checkpoint `folding_clothes/` esta entrenado especificamente para esta tarea sobre hardware AgileX y permite desplegar la politica directamente en un robot real.
- Evaluacion de politicas en simulacion con LIBERO: los checkpoints `libero/` cubren las suites Spatial, Object, Goal y Long, utiles para comparar el modelo frente a otros VLA en tareas de manipulacion de horizonte largo.
- Evaluacion en RoboTwin 2.0: el checkpoint `robotwin2.0/` permite reproducir experimentos en un benchmark de manipulacion bimanual con objetos articulados.
- Modelizacion del mundo para planificacion: usar la interfaz AC-WM para predecir consecuencias de acciones y seleccionar planes antes de ejecutarlos en el robot.
- Aprendizaje por imitacion con modelo inverso de dinamica: la interfaz IDM-WAM permite extraer acciones de demostraciones de video sin etiquetas de accion explicitas.
- Adaptacion a nuevas tareas mediante PAIR: entrenar solo el router sobre datos del dominio objetivo manteniendo el backbone congelado, lo que reduce el coste de adaptacion frente a un fine-tuning completo.
- Investigacion en arquitecturas unificadas: el checkpoint `pretrained/` sirve como inicializacion para entrenar nuevas interfaces o capacidades atomicas sobre el mismo backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia el paper arXiv 2610.18697 y la pagina del proyecto, pero no incluye tablas de resultados en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint de inicializacion ocupa ~31 GB y el de plegado de ropa ~44 GB, por lo que la inferencia en precision nativa requiere GPUs de 40-80 GB.
- GPU recomendadas: A100 80 GB o H100 para los checkpoints completos; no se documenta soporte para GPUs de consumo.
- Cabe en GPU de consumo: no disponible; con los tamanos indicados, no es viable en tarjetas de 24 GB sin cuantizacion, y la model card no documenta cuantizaciones.
- Opciones de despliegue: carga mediante el codigo oficial de UniW(A)M (no `diffusers.DiffusionPipeline`); requiere el tokenizador umT5 pasado por separado (por ejemplo `google/umt5-xxl` de Wan2.2-TI2V-5B).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniW(A)M | no disponible (~31 GB inicializacion) | no disponible | MoE DiT mundo-accion unificado | Apache 2.0 | Pesos en Hugging Face |
| Alternativas VLA tipo OpenVLA / pi0 | no disponible en esta ficha | no disponible | Politica VLA unica | no disponible | no disponible |
| Modelos mundo-accion especificos (p. ej. UniPi, GR-1) | no disponible en esta ficha | no disponible | Modelizacion del mundo o accion por separado | no disponible | no disponible |

No se dispone de datos de rendimiento comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Los pesos requieren el codigo oficial del repositorio de GitHub; no son cargables con `diffusers.DiffusionPipeline`.
- El checkpoint `folding_clothes/` no incluye el tokenizador umT5; hay que pasarlo externamente.
- Los pesos del router PAIR son especificos de cada tarea y no se incluyen en los checkpoints publicados; es necesario entrenar un router propio para cada dominio.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluacion de robustez fuera de los benchmarks de simulacion.
- No se documentan idiomas soportados ni capacidades de lenguaje general; el modelo esta orientado a robotica.
- No se documentan cuantizaciones ni optimizaciones para despliegue en hardware de consumo.
- El uso comercial esta permitido por la licencia Apache 2.0, pero conviene revisar las dependencias (tokenizador umT5, encoders) por si tienen licencias distintas.
- El checkpoint real se entreno con un unico montaje de hardware (AgileX de doble brazo); la transferencia a otras plataformas no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/xumanba/UniW-A-M
- Paper (arXiv 2610.18697): https://arxiv.org/abs/2610.18697
- Pagina del proyecto: https://tsinghua-fib-lab.github.io/UniW-A-M/
- Codigo: https://github.com/tsinghua-fib-lab/UniW-A-M
- Guia de inferencia: https://github.com/tsinghua-fib-lab/UniW-A-M/blob/main/docs/inference.md
- Guia de PAIR: https://github.com/tsinghua-fib-lab/UniW-A-M/blob/main/docs/pair.md
- Tokenizador umT5 de referencia: https://huggingface.co/google/umt5-xxl
