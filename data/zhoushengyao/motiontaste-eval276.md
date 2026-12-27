# zhoushengyao/MotionTaste-Eval276

## Resumen

MotionTaste-Eval276 es un paquete de evaluacion publicado por el usuario zhoushengyao que incluye un modelo derivado de Qwen/Qwen3.5-9B mediante ajuste fino, junto con 276 tareas de generacion de video a partir de texto especificamente orientadas a motion graphics con Remotion. El repositorio aloja un checkpoint (checkpoint-798, 18 GB) y un harness de agente (`mtfull-agent-v2`) que automatiza la generacion de videos mediante herramientas, renderizado con Node/Remotion/Chrome/ffmpeg y un protocolo de evaluacion con 1.204 puntos de verificacion.

El objetivo del paquete es medir y comparar la capacidad de distintos modelos para producir animaciones cortas (220 tareas) y largas (56 tareas) de motion graphics a partir de una descripcion textual, empleando un protocolo de puntuacion v2.0 y un juez externo (codex). El checkpoin fue entrenado sobre Qwen3.5-9B, que segun la documentacion soporta un contexto de 262.144 tokens. El repositorio ocupa 19,7 GB y se actualizo el 26 de diciembre de 2026 para corregir un problema de fuentes que afectaba a 29 de los 276 enunciados.

La relevancia ahora estriba en que propone un benchmark reproducible y con conjuntos reservados (276 + 124 tareas excluidas del entrenamiento) para evaluar la capacidad de modelos linguisticos de actuar como agentes generadores de codigo de animacion, un area con pocos estandares publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-9B (detalles de capas y configuracion no disponibles) |
| Parametros totales | No disponible (modelo base Qwen3.5-9B, 9.000 millones nominales) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens segun la model card |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, 19,7 GB de repositorio) |
| Idiomas soportados | No disponibles oficialmente; la documentacion menciona 29 de 276 tareas con texto chino |
| Licencia | No disponible en el repositorio; remite a `LICENSE-Qwen3.5` del modelo base |
| Formato de pesos | safetensors (checkpoint-798 en `models/checkpoint-798/`, 18 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (fine-tune) de Qwen/Qwen3.5-9B. La informacion publicada no detalla la arquitectura interna mas alla de heredarla del modelo base, ni documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF o DPO. El repositorio incluye un checkpoint concreto denominado checkpoint-798, lo que sugiere al menos 798 pasos de entrenamiento, aunque no se especifica ni la metrica ni el esquema de optimizacion.

Lo especifico del paquete es el harness de agente `mtfull-agent-v2`, que expone herramientas y un flujo de generacion y aceptacion implementado en `repo/mtfull*` con punto de entrada `generate.py`. El entorno de renderizado incluye Node, Remotion, Chrome, fuentes con soporte de chino y ffmpeg. La evaluacion se realiza bajo protocolo v2.0 en `repo/motiontaste/05_Code/workspace/{eval,dataset}` y la especificacion se detalla en `eval/EVALUATION_V2.md`. El repositorio tambien incluye `infer_requirements.txt` con 202 paquetes del entorno vLLM utilizado y un `selftest/` que contiene una generacion grabada para validar el pipeline.

## Capacidades

- Generacion de codigo de animacion para Remotion a partir de instrucciones en lenguaje natural, orientado a motion graphics.
- Ejecucion como agente con herramientas: el harness `mtfull-agent-v2` define herramientas, flujo de aceptacion y generacion.
- Razonamiento multi-paso en la produccion de piezas de video de corta (220 tareas) y larga duracion (56 tareas).
- Manejo de enunciados en chino e ingles (29 de 276 tareas contienen texto en chino), con una correccion especifica de fuentes en la actualizacion del 26 de diciembre de 2026.
- Compatibilidad con generacion de codigo estructurado en el ecosistema Node/Remotion, por lo que el modelo consume prompts que describen piezas y debe emitir codigo renderizable por ffmpeg y Chrome.
- Puntuacion automatizada: el paquete integra un evaluador `score.sh` que usa codex como juez (version 0.180.0 en el entorno original) y una modalidad `pair` para comparaciones apareadas.
- Capacidad de gestionar peticiones de contexto largo gracias a la ventana de 262.144 tokens del modelo base.
- No se documenta soporte de vision, audio ni funcion calling adicional fuera del harness de agente.

## Casos de uso

- Evaluacion comparativa de modelos de lenguaje como agentes generadores de motion graphics: los 276 enunciados permiten comparar checkpoints y modelos base en un protocolo cerrado, con 1.204 puntos de verificacion y una tarea ``pair`` para comparaciones apareadas.
- Investigacion sobre generacion de codigo de animacion: el modelo emite codigo Remotion que se renderiza con Node, Chrome y ffmpeg, permitiendo estudiar la calidad del codigo producido mas alla de la correccion sintactica.
- Reproduccion de experimentos: el repositorio fija el entorno (202 paquetes en `infer_requirements.txt`), los pesos (checkpoint-798) y el protocolo (`EVALUATION_V2.md`), lo que permite replicar resultados en otra maquina siempre que se cumplan los requisitos de CUDA 13 y Landlock.
- Formacion de modelos de agentes para motion graphics: las 276 tareas y las 124 reservadas en `benchmark_276_removed.txt` son explicitamente no entrenables, lo que permite construir particiones de desarrollo y evaluacion sin contaminacion.
- Evaluacion con juez externo: el script `score.sh` coordina el envio de enunciados y fotogramas extraidos a OpenAI, con un presupuesto aproximado de 1,12 millones de tokens por modelo y una modalidad `lite` de 79 tareas para controlar el gasto.
- Integracion en pipelines de investigacion de video generativo: el harness admite reanudar generaciones interrumpidas y separar resultados por checkpoint (`--out results/798`), lo que facilita barridos hiperparametricos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA con drivers compatibles con CUDA 13. El entorno original utilizo una H200 con 143 GB de VRAM; no se han probado tarjetas mas pequenas.
- Contexto de 262.144 tokens validado en H200; el requisito de VRAM para inferencia con esa ventana completa no esta documentado, solo consta que el checkpoint pesa 18 GB en safetensors.
- Sistema operativo x86_64 Linux con `/usr/bin/python3` 3.12 o superior (Ubuntu 24.04 recomendado), kernel 5.13 o superior con Landlock y user namespaces habilitados.
- Docker: con la configuracion por defecto puede bloquear Landlock o los namespaces; la model card sugiere `--security-opt seccomp=unconfined --security-opt apparmor=unconfined`.
- Disco: 19 GB para el paquete y aproximadamente 15 GB adicionales en `/tmp`; la primera instalacion descarga dependencias de Python como vLLM.
- Opciones de despliegue: inferencia con vLLM (entorno instalado en `/tmp/mtinfer`), orquestada por `generate.py` con `--gpus` para indicar las tarjetas. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que un modelo completo consume aproximadamente 1,12 millones de tokens de juicio con codex cuando las 276 piezas son validas.
- Para el evaluador se necesita Node, Remotion, Chrome, ffmpeg y fuentes con soporte de chino, ademas de un usuario de codex autenticado mediante `codex login --device-auth`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MotionTaste-Eval276 (checkpoint-798) | ~9.000 millones (heredados de Qwen3.5-9B) | 262.144 | Agente Remotion + benchmark de 276 tareas y 1.204 puntos | No disponible en el repo; remite a LICENSE-Qwen3.5 | Repositorio HF (19,7 GB) |
| Qwen/Qwen3.5-9B (base) | 9.000 millones | 262.144 | Modelo generalista | No indicada en la ficha | Hugging Face (descarga aparte) |
| Benchmarks genericos de motion graphics | no aplicable | no disponible | No disponible | no disponible | no disponible |

La diferencia principal frente al modelo base es el ajuste fino sobre tareas de motion graphics y la disponibilidad del harness de evaluacion. No se han identificado en la informacion disponible otros modelos comparables de la misma tarea con datos verificables.

## Limitaciones y advertencias

- La licencia del propio repositorio no esta publicada; solo se remite a `LICENSE-Qwen3.5`, por lo que los terminos de uso comercial dependen del modelo base y no pueden asumirse sin verificarlos.
- El repositorio publica las 276 tareas y sus puntos de verificacion, y tambien las 124 tareas de `benchmark_276_removed.txt`, que la model card prohibe usar para entrenar o ajustar parametros. Un uso indebido contamina el benchmark.
- La actualizacion del 26 de diciembre de 2026 advierte de que los videos generados con el paquete anterior no son comparables con los nuevos por un cambio de fuentes; los resultados antiguos no deben mezclarse con los nuevos.
- Los requisitos de hardware excluyen tarjetas consumer: la unica configuracion probada es H200 con 143 GB, y no se documenta el comportamiento con GPUs de menor memoria.
- El juez es externo (codex/OpenAI) y consume aproximadamente 1,12 millones de tokens por modelo; los enunciados y los fotogramas extraidos salen de la maquina local hacia OpenAI.
- Las pruebas con chino requieren el entorno de fuentes corregido; las tareas sin esa correccion situaban glifos en cuadros vacios, lo que afecta a 29 de los 276 enunciados.
- No se documentan sesgos especificos ni tasa de alucinacion; dada la generacion de codigo, el modelo puede producir scripts Remotion que compilen pero no representen la intencion del enunciado.
- Las metricas y los resultados de benchmarks del checkpoint-798 no se publican en la informacion disponible.
- El conteo de "0 descargas" y "0 likes" indica que el repositorio es reciente y no tiene validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zhoushengyao/MotionTaste-Eval276
- Modelo base: Qwen/Qwen3.5-9B (referenciado como `base_model`)
- Documentacion del protocolo de evaluacion dentro del repositorio: `EVALUATION.md` y `repo/motiontaste/05_Code/workspace/eval/EVALUATION_V2.md`
- Lista de dependencias de inferencia: `infer_requirements.txt` (202 paquetes)
- Archivos del paquete: `models/checkpoint-798/`, `data/tasks_276.json`, `repo/mtfull*`, `runtime.tar.gz`, `selftest/`
- Tareas excluidas del entrenamiento: `benchmark_276_removed.txt`
