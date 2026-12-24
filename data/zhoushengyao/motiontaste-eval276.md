# zhoushengyao/MotionTaste-Eval276

## Resumen

MotionTaste-Eval276 es, pese a su nombre, un paquete de evaluacion completo mas que un modelo aislado: reune un checkpoint afinado de Qwen/Qwen3.5-9B (`checkpoint-798`, 18 GB), un banco de 276 tareas de generacion de video a partir de texto (220 cortos y 56 largos, con 1.204 elementos de verificacion), un harness de agente (`mtfull-agent-v2`) y un entorno de renderizado con Remotion, Chrome y ffmpeg. Lo publica el usuario `zhoushengyao` y esta orientado a medir agentes que producen piezas de motion graphics programaticamente.

El problema que aborda es la falta de evaluacion reproducible en el nicho de agentes de motion graphics: el paquete fija protocolo de generacion,评分 mediante un juez externo (codex), huella de integridad del protocolo y condiciones de entorno (Linux x86_64, CUDA 13, GPU H200). Su relevancia actual es metodologica: propone un protocolo cerrado, con 276 tareas y 124 tareas reservadas, y prohíbe explicitamente usar el banco para entrenamiento o ajuste de hiperparametros.

Al estar construido sobre Qwen3.5-9B, hereda la arquitectura y el contexto de su modelo base, con una longitud de contexto declarada de 262.144 tokens en la configuracion de evaluacion. No se publican en la informacion disponible ni la licencia del checkpoint afinado ni evaluaciones propias de este.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | No disponible de forma explicita; el checkpoint pesa 18 GB (repo total 19,3 GB) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (segun requisitos del entorno de evaluacion) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en `safetensors` sin cuantizar (18 GB) |
| Idiomas soportados | No disponible |
| Licencia | No disponible para el checkpoint; la card remite a `LICENSE-Qwen3.5` del modelo base |
| Formato de pesos | `safetensors` (checkpoint-798, 18 GB); entorno de inferencia vLLM |

## Arquitectura y entrenamiento

El artefacto principal es un ajuste fino de Qwen/Qwen3.5-9B en el paso 798, empaquetado como checkpoint en `safetensors`. La model card no detalla la arquitectura interna ni el protocolo de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que si describe es el sistema que rodea al modelo: un harness de agente llamado `mtfull-agent-v2` que expone herramientas, ejecuta el flujo de aceptacion y dirige la generacion, junto con un entorno de renderizado autocontenido (`runtime.tar.gz`) con Node, Remotion, Chrome, fuentes y ffmpeg.

La innovacion tecnica no esta en el modelo en si, sino en la infraestructura de evaluacion: protocolo 2.0 con reglas en `eval/EVALUATION_V2.md`, verificación por huella del protocolo (el programa se detiene si `repo/` o `/tmp/mtfull-eval` cambian), evaluacion por un juez externo (codex 0.180.0) con acceso a las indicaciones y a fotogramas extraidos, y un modo `pair` para comparaciones directas entre checkpoints. El conjunto de tareas cubre solo texto a video: 220 tareas cortas y 56 largas, con 1.204 elementos de verificacion y 124 tareas adicionales apartadas del entrenamiento.

## Capacidades

- Generacion de codigo y artefactos de motion graphics ejecutables en Remotion a partir de indicaciones de texto.
- Uso de herramientas (tool calling) a traves del harness `mtfull-agent-v2`: herramientas de agente, ejecucion de comandos y validacion.
- Razonamiento multietapa orientado a un flujo de trabajo largo: instalacion, generacion de codigo, renderizado y verificación.
- Generacion de video programatico: no un modelo de difusion de video, sino un agente que escribe y ejecuta proyectos de Remotion para producir las piezas.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Modo "pensamiento" o vision: no disponible; el modelo es de tipo text-generation.

## Casos de uso

- Evaluacion comparativa de agentes de motion graphics: usando la configuracion de `generate.py` y `score.sh pair`, se pueden comparar dos checkpoints sobre las mismas 276 tareas con un unico juez, lo que permite medir mejoras de ajuste fino sin variaciones de entorno.
- Generacion automatizada de videos promocionales cortos: el agente escribe una composicion de Remotion a partir de una indicacion, la renderiza con Chrome y ffmpeg en el runtime incluido y entrega un MP4, apropiado porque toda la cadena de renderizado esta empaquetada y es reproducible.
- Integracion en pipelines de CI/QA para agentes de agentes: el protocolo verifica huellas y hace fallar la ejecucion si el banco o el codigo de evaluacion se modifican, de modo que puede actuar como prueba de regresion de calidad.
- Investigacion academica reproducible: el paquete publica las tareas, los criterios de verificacion, el manifiesto de las 202 dependencias de inferencia y la configuracion de vLLM, lo que permite replicar resultados en otra maquina con GPU NVIDIA.
- Generacion de piezas de larga duracion: las 56 tareas largas, combinadas con 262.144 tokens de contexto, permiten mantener planes de proyecto extensos con muchas instrucciones y restricciones simultaneas.
- Formacion de evaluadores humanos o LLM como juez: el protocolo 2.0, las 1.204 verificaciones y las reglas de `eval/EVALUATION_V2.md` sirven para calibrar jueses automaticos sobre un dominio acotado.
- Auditoria de leakage: las 124 tareas retiradas (`benchmark_276_removed.txt`) y la prohibicion explicita de entrenar con ellas permiten validar que un agente no ha visto El banco precedente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Entorno de referencia documentado: servidor x86_64 Linux con Ubuntu 24.04, GPU NVIDIA H200 (143 GB) y drivers compatibles con CUDA 13.
- VRAM: el checkpoint pesa 18 GB en `safetensors`; en el servidor de referencia se usan 4 GPU (`--gpus 0,1,2,3`). No se han probado GPUs con menos memoria, por lo que la VRAM minima efectiva no esta documentada.
- Contexto de 262.144 tokens: el consumo de memoria KV cache crece con el contexto; el uso de H200 sugiere que la ventana completa no cabe en GPU de consumo.
- Almacenamiento: 19 GB para el paquete mas unos 15 GB libres en `/tmp`; la instalacion inicial requiere red para descargar vLLM y el resto de paquetes declarados en `infer_requirements.txt` (202 paquetes).
- Sistema operativo: kernel 5.13 o superior con Landlock y soporte de nombres de usuario; con Docker pueden ser necesarios `--security-opt seccomp=unconfined --security-opt apparmor=unconfined`.
- Despliegue e inferencia: vLLM dentro de `/tmp/mtinfer/bin/python`; el renderizado usa Remotion, Chrome y ffmpeg provistos en `runtime.tar.gz`.
- Placa de consumo: no disponible; no hay pruebas documentadas con RTX 4090 u otras GPU de gama consumidor.
- Latencia y throughput: no disponibles.
- Coste adicional de evaluacion: la puntuacion con codex se envia a OpenAI; con todos los videos validos se estiman unos 11,2 millones de tokens por modelo, y la card recomienda comenzar con el modo `lite` (79 tareas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhoushengyao/MotionTaste-Eval276 (checkpoint-798) | 9B (base Qwen3.5-9B), checkpoint de 18 GB | 262.144 tokens | Agente de motion graphics en Remotion | No disponible (remite a Qwen3.5) | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible en la informacion | Modelo generico de texto y codigo | `LICENSE-Qwen3.5` | Hugging Face; se menciona como linea base oficial de la evaluacion |
| Modelos genericos de video texto-a-video (p. ej. difusion de video) | No disponible | No disponible | Generacion directa de video | No disponible | No disponible |
| Otros harness de agentes de frontend/motion (no identificados en la informacion) | No disponible | No disponible | Agente de codigo sobre librerias de render | No disponible | No disponible |

La comparativa natural es con su base Qwen/Qwen3.5-9B, ya que el propio protocolo incluye la linea base para `score.sh pair`. No hay datos publicados que permitan situar el checkpoint frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos: no disponibles; no se documentan evaluaciones de sesgo en la informacion proporcionada.
- Riesgo de alucinacion: al ser un agente que genera codigo y composiciones, puede inventar APIs o rutas de Remotion no validas; el harness realiza una fase de verificacion, pero no se documenta la tasa de fallos.
- Dominio acotado: el banco cubre exclusivamente texto a video (220 tareas cortas y 56 largas); su capacidad fuera de motion graphics en Remotion no esta evaluada.
- Contexto e idioma: el contexto de 262.144 tokens se declara en la configuracion de evaluacion, pero no se han probado GPUs con menos memoria; los idiomas soportados no se documentan.
- Licencia: la licencia del checkpoint afinado no figura como campo; la card solo remite a `LICENSE-Qwen3.5`. Antes de cualquier uso comercial o de redistribucion del checkpoint ajustado hay que revisar la licencia del modelo base y la de los componentes de terceros incluidos en `runtime.tar.gz` (Remotion, Chrome, fuentes, ffmpeg), que tienen licencias propias.
- Uso del banco como datos de entrenamiento: el autor prohibe expresamente entrenar o ajustar hiperparametros con las 276 tareas publidas y con las 124 de `benchmark_276_removed.txt`; hacerlo invalida las comparaciones.
- Integridad del protocolo: modificar `repo/` o `/tmp/mtfull-eval` hace que la evaluacion se detenga por la verificacion de huella; hay que ejecutar la version intacta.
- Envios a terceros: el juez es codex de OpenAI, de modo que las indicaciones y los fotogramas extraidos salen a los servidores de OpenAI; el coste estimado es de unos 11,2 millones de tokens por modelo.
- `/tmp` puede borrarse al reiniciar; los resultados deben guardarse fuera de `/tmp`, aunque los scripts de generacion viven ahi.
- Requisitos de sistema poco habituales: CUDA 13, kernel 5.13+, Landlock y soporte de nombres de usuario; las configuraciones por defecto de Docker pueden bloquear las ejecuciones.
- Repositorio recien creado (0 descargas, 0 likes) y actualizacion posterior a la creacion en 15 minutos; no hay evidencia publica de uso ni de validacion externa del paquete.

## Enlaces

- [Repositorio en Hugging Face: zhoushengyao/MotionTaste-Eval276](https://huggingface.co/zhoushengyao/MotionTaste-Eval276)
- [Modelo base: Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
- No se han encontrado en la busqueda web otros enlaces (paper, blog, demo, repositorio de GitHub) en la informacion proporcionada.
