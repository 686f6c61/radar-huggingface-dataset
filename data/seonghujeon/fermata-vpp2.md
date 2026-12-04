# SeonghuJeon/fermata-vpp2

## Resumen

Fermata VPP2 es un conjunto de checkpoints de políticas de robotica basadas en video-prediccion (video-prediction policy, VPP2), derivadas de FastWAM, publicadas por SeonghuJeon junto al benchmark CollaParte. El modelo aborda un problema concreto en robotica colaborativa: la sincronizacion temporal con un companero no controlado. En el benchmark CollaParte, una política ego controla el brazo izquierdo mientras un companero reproduce una trayectoria grabada en el brazo derecho que, en fase de test, se detiene antes de su senal (1, 2, 8 o 16 segundos) o se mueve a 0,5x o 1,5x de velocidad.

La propuesta Fermata introduce tres variantes de entrenamiento para que las políticas de accion troceadas (chunked VLA y world-action policies) esperen correctamente al companero: Fermata-hold entrena sobre la pose mantenida durante las esperas, Fermata-mask elimina del calculo de la perdida la desviacion en esos periodos y Fermata-gate congela la política original mientras una compuerta binaria detecta la espera. El repositorio incluye los checkpoints base y las variantes entrenadas sobre el corpus A del dataset CollaParte durante 20.000 pasos.

El modelo no es un LLM de proposito general: es una política robotica bimanual, por lo que sus capacidades se limitan a la generacion de acciones motoras condicionadas por observacion visual y contexto del companero. La relevancia actual reside en que expone de forma reproducible como el desajuste temporal con agentes no controlados degrada las políticas de robotica y que recetas de entrenamiento mitigan ese fallo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de prediccion de video derivada de FastWAM (VPP2), con backbone de video Wan2.1 y encoder de texto/imagen OpenCLIP XLM-RoBERTa ViT-H/14 |
| Parametros totales | no disponible (checkpoint de solo pesos de unos 1,9 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no linguistico) |
| Licencia | Apache-2.0 (pesos ajustados); componentes upstream bajo sus propias licencias (Wan2.1 Apache-2.0, OpenCLIP/Wan) |
| Formato de pesos | `.pt` (PyTorch, weights-only) junto con `config.json`, `config.yaml`, `statistics.json` y `parameters.json` |

## Arquitectura y entrenamiento

VPP2 es una política de prediccion de video derivada de FastWAM (licencia MIT) que combina un backbone de video Wan2.1 (etapa 2) con su VAE y un encoder OpenCLIP XLM-RoBERTa ViT-H/14 para la parte de condicionamiento visual y textual. Sobre esa base se anade un experto de accion inicializado mediante interpolacion nativa del backbone de etapa 2 (`action-init.pt`), que sirve como punto de partida comun para todas las recetas de entrenamiento.

El entrenamiento se realizo sobre el corpus A de `SeonghuJeon/collaparte-corpora` durante 20.000 pasos, con batch global de 128 repartido en 8 nodos, planificador WSD (warmup-stable-decay) y semilla 42. Las tres variantes Fermata modifican la funcion de perdida o el comportamiento en inferencia para gestionar las esperas del companero: hold entrena con la pose mantenida, mask excluye la desviacion de la perdida y gate mantiene la política congelada mientras una compuerta binaria detecta la pausa. El checkpoint `weights/step_020000.pt` contiene solo los parametros entrenados (unos 1,9 GB).

## Capacidades

- Generacion de acciones motoras bimanuales para un brazo ego condicionadas por observacion visual y por el estado del companero.
- Prediccion de video como representacion intermedia para la planificacion de acciones (video-prediction policy).
- Sincronizacion temporal con un companero no controlado: espera correcta ante pausas de 1, 2, 8 y 16 segundos.
- Adaptacion a cambios de velocidad del companero (0,5x y 1,5x) segun el diseno del benchmark CollaParte.
- Tres modos de entrenamiento alternativos (hold, mask, gate) para distintos compromisos entre robustez y fidelidad a la política base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso linguistico: no disponible.
- Capacidades multilingues: no aplica (modelo de robotica).
- Capacidades especiales (vision, audio, thinking mode): vision como entrada; audio y modo de razonamiento no disponibles.

## Casos de uso

- Manipulacion bimanual colaborativa con companero humano: la política ego espera de forma estable cuando el operario se detiene antes de su senal, evitando movimientos prematuros gracias a las recetas Fermata-hold y Fermata-gate.
- Ensamblaje en linea con estaciones de ritmo variable: el modelo tolera cambios de velocidad del companero (0,5x y 1,5x), lo que permite desplegarlo en cadenas donde el ritmo no es constante.
- Investigacion en sincronizacion temporal de políticas: sirve como linea base reproducible (base-A20k frente a Fermata-hold y Fermata-mask) para medir el impacto del desajuste temporal en benchmarks bimanuales.
- Evaluacion de robustez de políticas VLA: el conjunto de checkpoints permite comparar recetas de perdida y de compuerta bajo las mismas condiciones de entrenamiento (20k pasos, semilla 42).
- Generacion de video predictivo para planificacion: el backbone Wan2.1 permite usar la prediccion de video como senal auxiliar en tareas de anticipacion motora.
- Reentrenamiento y ajuste fino: al liberarse el checkpoint de inicializacion del experto de accion (`action-init.pt`), otros equipos pueden reproducir las recetas sobre sus propios corpus de robotica.
- Docencia y divulgacion en robotica colaborativa: el benchmark CollaParte y sus checkpoints ofrecen un caso de estudio cerrado sobre como el timing afecta a las políticas de imitacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card remite al paper *Benchmarking and Improving Robot Policies under Timing Shifts of Uncontrolled Partners* y a la pagina del proyecto CollaParte para las metricas, pero no incluye cifras concretas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el checkpoint de solo pesos ocupa unos 1,9 GB, por lo que la política ajustada puede caber en GPUs de consumo, pero el backbone Wan2.1 y el VAE de video anaden requisitos no cuantificados en la informacion disponible.
- GPU recomendadas: no disponible. El entrenamiento se realizo en 8 nodos con batch global de 128, lo que sugiere GPUs de centro de datos (A100/H100), pero no se especifica el modelo exacto.
- Compatibilidad con GPU de consumo: probable para la política ajustada por su tamano, no confirmada para el pipeline completo de video.
- Opciones de despliegue: no disponible; el formato `.pt` requiere PyTorch y el codigo de CollaParte en GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política de robotica).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fermata VPP2 | Política de prediccion de video (robotica bimanual) | no disponible (~1,9 GB de pesos) | no disponible | Apache-2.0 | Hugging Face |
| FastWAM / VPP2 original | Política de prediccion de video | no disponible | no disponible | MIT | Codigo upstream |
| Políticas VLA tipo OpenVLA / RT-2 | Vision-language-action | no disponible en esta ficha | no disponible | variable | publicas |

No se dispone de datos comparativos de rendimiento entre Fermata VPP2 y estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de robotica: no es un LLM ni un modelo de proposito general; no genera texto libre ni responde a prompts linguisticos.
- Dependencia de pesos upstream: el backbone Wan2.1, su VAE y el encoder OpenCLIP no se redistribuyen en el repositorio; hay que obtenerlos por separado y respetar sus licencias (Apache-2.0 y terminos de OpenCLIP/Wan).
- Evaluacion limitada al benchmark CollaParte y al corpus A: no hay evidencia publicada de generalizacion a otros entornos, robots o tareas.
- Riesgo de fallo ante companeros con patrones de pausa fuera de los rangos entrenados (1, 2, 8, 16 s; 0,5x y 1,5x): no se documenta comportamiento fuera de ese rango.
- Sin resultados de benchmarks publicados en la informacion disponible, por lo que no se puede verificar la mejora frente a la base mas alla de lo descrito cualitativamente.
- Sesgos conocidos: no documentados; al entrenarse sobre un corpus de robotica concreto, puede heredar sesgos de las demostraciones y del entorno de grabacion.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero la prediccion de video puede generar trayectorias plausibles no validas fisicamente.
- Uso comercial: los pesos ajustados son Apache-2.0, pero el uso comercial queda condicionado por las licencias de los componentes upstream.
- Repositorio recien creado (diciembre de 2026) con 0 descargas y 0 likes: sin validacion de la comunidad ni mantenimiento demostrado.

## Enlaces

- Hugging Face: https://huggingface.co/SeonghuJeon/fermata-vpp2
- Codigo (GitHub): https://github.com/worv-ai/collaparte
- Pagina del proyecto: https://worv-ai.github.io/collaparte/
- Dataset de corpus: https://huggingface.co/SeonghuJeon/collaparte-corpora
- Paper: *Benchmarking and Improving Robot Policies under Timing Shifts of Uncontrolled Partners* (referenciado en la model card; sin URL directa en la informacion disponible)
