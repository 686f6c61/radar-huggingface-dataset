# yrpark/pi05-robocasa365-searing-meat

## Resumen

`yrpark/pi05-robocasa365-searing-meat` es un checkpoint de politica robotica (vision-language-action, VLA) derivado de pi0.5 de openpi, inicializado sobre `pi05_base` y ajustado mediante LoRA para una unica tarea de manipulacion: `SearingMeat` dentro del benchmark RoboCasa365. El modelo recibe tres vistas de camara, un vector de estado de 16 dimensiones y una descripcion textual de la tarea, y produce acciones continuas de 12 dimensiones para un robot PandaOmron.

El repositorio pertenece al usuario `yrpark`, ocupa 6,3 GB y contiene los parametros del paso 19999 junto con las estadisticas de normalizacion. Se trata de un ajuste pequeno (20.000 pasos, batch 64) sobre demostraciones de una sola tarea, por lo que su utilidad es acotada: reproducir o evaluar politicas especificas en RoboCasa365, no servir como modelo generalista.

Su relevancia actual es de nicho pero clara para la comunidad de aprendizaje por imitacion en robotica: documenta un recetario reproducible (LoRA sobre Gemma 2B y un action expert de 300M) para adaptar un VLA base a tareas concretas del benchmark, con las estadisticas de normalizacion incluidas en el propio repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA pi0.5 de openpi: backbone de lenguaje Gemma 2B con LoRA + action expert de 300M parametros |
| Parametros totales | No disponible de forma explicita; el backbone base `pi05_base` ronda los 3.000M (Gemma 2B + 300M del action expert) segun el README |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican parametros en el formato nativo de openpi/JAX) |
| Idiomas soportados | No disponibles (el prompt es una descripcion textual de la tarea en ingles, segun RoboCasa) |
| Licencia | No disponible |
| Formato de pesos | Directorio `19999/params` y `19999/assets` (formato nativo de openpi, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es una politica vision-language-action de la familia pi0.5 implementada en openpi. Partiendo de `pi05_base`, se aplica LoRA sobre el backbone Gemma 2B y se mantiene un action expert de 300M parametros que genera las acciones. La entrada consta de tres camaras (`agentview-left` como vista base, `eye-in-hand` como camara de muneca y `agentview-right`), un estado de 16 dimensiones y un prompt con la descripcion de la tarea. La salida es una accion RoboCasa de 12 dimensiones rellenada a 32, con un horizonte de 50 pasos.

El entrenamiento se realizo sobre las demostraciones `SearingMeat` de RoboCasa365 (variante `target/composite`, 501 episodios en formato LeRobot v2.1) durante 20.000 pasos con batch 64, optimizador AdamW con recorte de gradiente 1.0 y una planificacion coseno de learning rate de 5e-5 a 5e-6 con 1.000 pasos de calentamiento. La configuracion se identifica como `pi05_robocasa_SearingMeat` dentro de `src/openpi/training/config.py` del autor. No se documentan datos de RLHF, DPO ni innovaciones tecnicas adicionales mas alla del ajuste LoRA.

## Capacidades

- Generacion de acciones roboticas continuas para una tarea especifica (`SearingMeat`) en simulacion RoboCasa con brazo PandaOmron.
- Fusion de tres flujos de vision (dos vistas de agente y una de muneca) con estado propioceptivo de 16 dimensiones.
- Condicionamiento por lenguaje: la tarea se especifica mediante una descripcion textual en el prompt.
- Prediccion de secuencias de accion con horizonte de 50 pasos.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, vision general fuera de las camaras RoboCasa, audio ni modo de razonamiento.

## Casos de uso

- Evaluacion de politicas en RoboCasa365: cargar los parametros del paso 19999 y ejecutar la configuracion `pi05_robocasa_SearingMeat` sobre los episodios de la tarea para medir tasa de exito frente a baselines.
- Reproducibilidad de experimentos: el repo incluye `params` y `assets` con las estadisticas de normalizacion, lo que permite replicar las condiciones de inferencia del autor sin reentrenar.
- Punto de partida para fine-tuning en tareas de cocina roboticas: sirve como inicializacion para nuevas tareas dentro de RoboCasa, aprovechando la adaptacion LoRA ya aprendida sobre el dominio de manipulacion de la carne.
- Generacion de datos sinteticos de politica: ejecutar el modelo como controlador en el simulador para recoger trayectorias de referencia o ampliar un dataset de imitacion.
- Ablaciones sobre vision: comparar el impacto de las vistas de muneca frente a las de agente desactivando entradas en la configuracion, util para estudiar la contribucion de cada camara.
- Prototipado en investigacion academica: un checkpoint pequeno (6,3 GB) que cabe en GPU de investigacion y permite iterar sobre configuraciones de openpi sin acceder a checkpoints de mayor escala.
- Pruebas de robustez de politicas single-task: evaluar con perturbaciones de camara o prompt para analizar la sensibilidad del ajuste LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por tamano de backbone (Gemma 2B + 300M) el rango tipico en precision bf16 seria de aproximadamente 8-10 GB de pesos, mas buffers de activacion y las tres imagenes de entrada (estimacion no procedente del repo).
- Repo de 6,3 GB, lo que sugiere pesos almacenados en precision de 16 bits o sin comprimir.
- GPU recomendadas: no especificadas por el autor. Por tamano, encaja en GPUs de consumo con 16-24 GB (RTX 4080/4090) y en GPUs de datacenter (A100, H100) para evaluacion a mayor escala.
- Opciones de despliegue: inferencia nativa via openpi; no se han publicado conversiones a GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yrpark/pi05-robocasa365-searing-meat` | Backbone `pi05_base` (~3.000M, Gemma 2B + 300M action expert) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, 0 descargas |
| `pi05_base` (openpi) | Misma familia (~3.000M) | No disponible | Es la base sobre la que se ajusta | no disponible en el repo | Repositorio oficial de openpi |
| Otros checkpoints openpi para RoboCasa | No disponible | No disponible | No disponible | No disponible | Repositorios de terceros |

## Limitaciones y advertencias

- Modelo ajustado a una sola tarea (`SearingMeat`): no generaliza a otras tareas ni a entornos distintos de RoboCasa sin reentrenamiento.
- Depende de la configuracion exacta `pi05_robocasa_SearingMeat` del codigo `tactile_base` del autor; sin ella, los pesos son dificiles de cargar.
- Requiere las tres camaras concretas (agentview-left, eye-in-hand, agentview-right) y el vector de estado de 16 dimensiones; la ausencia o desalineacion de alguna entrada invalida la inferencia.
- Solo 501 episodios de entrenamiento, lo que implica varianza alta y riesgo de sobreajuste a las condiciones del simulador.
- No hay datos sobre licencia, sesgos, idiomas ni evaluaciones cuantitativas; cualquier uso en produccion exigiria verificar primero los derechos de redistribucion con el autor.
- Riesgo de alucinacion: no aplica en el sentido generativo de texto, pero si puede generar acciones fisicamente invalidas fuera de la distribucion de entrenamiento.
- Modelo experimental con 0 descargas y creado el 24 de diciembre de 2026; no debe tratarse como referencia estable.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/pi05-robocasa365-searing-meat
- Repositorio openpi (referenciado en el README, no enlazado explicitamente): no disponible en la informacion proporcionada.
- Benchmark RoboCasa365: mencionado en el README como `robocasa365`, sin URL directa.
- No se encontraron papers, blogs, demos ni repositorios adicionales en la informacion disponible.
