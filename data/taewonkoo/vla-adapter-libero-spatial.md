# taewonkoo/VLA-Adapter-LIBERO-Spatial

## Resumen

VLA-Adapter-LIBERO-Spatial es una coleccion de tres politicas de vision-language-action (VLA) entrenadas por el usuario taewonkoo mediante ajuste fino con LoRA sobre el modelo base Prismatic MiniVLA (Stanford-ILIAD), que combina Qwen2.5-0.5B con los codificadores visuales DINOv2 y SigLIP. El modelo resuelve tareas de manipulacion robotica simulada del conjunto LIBERO-Spatial: recibe una instruccion en lenguaje natural, imagenes externas y de muneca, y propiocepcion del robot, y predice secuencias de acciones continuas.

La relevancia practica reside en que publica tres checkpoints independientes (rango LoRA 32, 16 y 8) entrenados al mismo paso de optimizacion (6.000 pasos), lo que permite comparar el efecto del rango de adaptacion en el rendimiento de la tarea. El checkpoint de rango 32 alcanza un 94 % de exito en la evaluacion local (47 de 50 episodios), frente al 92 % del rango 16 y el 78 % del rango 8. Se trata de un resultado en simulacion, sin validacion en robot fisico.

El repositorio incluye pesos combinados para inferencia, cabeza de accion, proyector de propiocepcion, codigo parcheado y registros de experimentos, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA sobre Prismatic MiniVLA: VLM Qwen2.5-0.5B + DINOv2 + SigLIP, con adaptador LoRA y cabeza de accion continua |
| Parametros totales | No disponible (peso por checkpoint: aproximadamente 2,73 GiB; tamano del repo: 8,8 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (pesos LoRA combinados y fusionados para inferencia) |

## Arquitectura y entrenamiento

El modelo parte de Prismatic MiniVLA (Stanford-ILIAD), un VLM compuesto por Qwen2.5-0.5B como backbone de lenguaje junto con DINOv2 y SigLIP (224 px) como torres visuales, con entrada de dos imagenes (externa y de muneca) mas un vector de propiocepcion proyectado a las dimensiones ocultas de la cabeza de accion. El objetivo es prediccion de acciones continuas mediante regresion L1 y la salida son ocho acciones consecutivas de 7 dimensiones. El ajuste fino emplea LoRA con rango 32, 16 u 8, dropout cero y pesos combinados (merged) para inferencia.

El entrenamiento se realizo sobre el subconjunto libero_spatial_no_noops del dataset Modified LIBERO RLDS (432 trayectorias y 52.970 transiciones), con tasa de aprendizaje 0,0001, micro-lote de 1 ejemplo y 16 pasos de acumulacion de gradientes, con aumento de imagenes activado. Todos los checkpoints publicados corresponden al paso 6.000 del optimizador; en el caso del rango 32 el entrenamiento continuo mas alla de ese paso. No se documenta RLHF ni DPO.

## Capacidades

- Prediccion de acciones robotica continua a partir de instrucciones en lenguaje natural.
- Procesamiento multimodal: imagenes externas y de camara de muneca, mas propiocepcion.
- Generacion de ocho acciones consecutivas de 7 dimensiones por inferencia.
- Ejecucion de tareas de manipulacion espacial del benchmark LIBERO-Spatial.
- Ajuste con LoRA en tres rangos (32, 16, 8) para analisis de sensibilidad.
- Evaluacion reproducible mediante el evaluador LIBERO de OpenHelix.
- No soporta tool calling, agentes multi-paso ni modos de razonamiento extendido: la tarea es de control motor.

## Casos de uso

- Evaluacion de manipulacion simulada: sirve como politica de referencia en LIBERO-Spatial para comparar configuraciones de LoRA o variantes de entrenamiento en simulacion.
- Estudio del efecto del rango LoRA: los tres checkpoints al mismo paso permiten aislar la contribucion del rango (32, 16, 8) al exito en tareas espaciales.
- Base para experimentos de transferencia sim-to-real: al estar construido sobre MiniVLA, puede servir de punto de partida para ajustes posteriores con datos reales o sinteticos adicionales.
- Componente de investigacion en aprendizaje por imitacion: el codigo y el parche incluidos permiten reproducir el pipeline de entrenamiento con el dataset RLDS modificado.
- Integracion en entornos de simulacion diferentes: la arquitectura y la cabeza de accion son reutilizables fuera de LIBERO para investigacion en entornos propios.
- Benchmark interno comparativo: los CSV y JSON de evaluacion publicados permiten reproducir y ampliar la comparativa entre checkpoints dentro de un mismo proyecto.

## Benchmarks y rendimiento

Resultados de evaluacion local (5 episodios por tarea, 10 tareas LIBERO-Spatial, estados iniciales por defecto):

| Checkpoint | Episodios de exito | Tasa de exito | Fecha de evaluacion |
|---|---:|---:|---|
| Rank 32 | 47 / 50 | 94 % | 2026-07-14 |
| Rank 16 | 46 / 50 | 92 % | 2026-07-19 |
| Rank 8 | 39 / 50 | 78 % | 2026-07-19 |

El autor advierte que las diferencias entre rango 32 y 16 es solo de un episodio y que la eval muestral no permite establecer un ranking fiable entre semillas de entrenamiento. No hay benchmarks estandarizados adicionales (MMLU, HumanEval, GSM8K, etc.) publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: no documentada por el autor; el repo indica aproximadamente 2,73 GiB por checkpoint, lo que sugiere requisitos modestos de memoria, aunque la VRAM real depende de la carga del VLM base y del simulador LIBERO.
- GPU recomendadas: no especificadas. Cabe razonablemente en GPU consumer de vram moderada (RTX 3090/4090) segun el tamano de pesos; no obstante, no hay datos oficiales.
- Cabida en GPU consumer: probable, pero no verificada.
- Opciones de despliegue: evaluador LIBERO de OpenHelix (script `run_libero_eval.py`), con conversion a safetensors y procesadores asociados; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LIBERO-Spatial | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLA-Adapter-LIBERO-Spatial (este) | No disponible | No disponible | 94 % (rango 32) | MIT | Hugging Face |
| Prismatic MiniVLA (base) | No disponible (Qwen2.5-0.5B + DINOv2 + SigLIP) | No disponible | No disponible en esta info | No disponible | Stanford-ILIAD en Hugging Face |
| OpenVLA | No disponible | No disponible | No disponible en esta info | No disponible | Dataset referenciado (openvla/modified_libero_rlds) |
| Alternativas VLA de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de cifras de rendimiento de los modelos comparables, por lo que la comparativa numerica no puede completarse.

## Limitaciones y advertencias

- Resultados exclusivamente en simulacion LIBERO-Spatial; no hay evaluacion en robot fisico ni de seguridad.
- Evaluacion pequena (5 episodios/tarea, 10 tareas) que el propio autor califica de insuficiente para establecer rankings fiables entre semillas.
- Solo soporta ingles y el dominio espacial de manipulacion; no hay evidencia de generalizacion a otras tareas o entornos.
- El repositorio no incluye dataset, estado del optimizador ni adaptadores LoRA separados; solo pesos combinados para inferencia.
- El comando de evaluacion exacto no ha sido verificado en otras instalaciones; el loader upstream puede modificar archivos de configuracion en la copia de trabajo.
- El entrenamiento usaba W&B en modo online; requiere configurar cuenta y proyecto propios.
- Riesgo de alucinacion no aplica en sentido textual, pero la politica puede fallar en estados no vistos o fuera de distribucion.
- Licencia MIT permite uso comercial, pero la responsabilidad y validacion previa recaen en el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/taewonkoo/VLA-Adapter-LIBERO-Spatial
- Checkpoints: https://huggingface.co/taewonkoo/VLA-Adapter-LIBERO-Spatial/tree/main/models/rank_32_step_6000
- Resultados CSV: https://huggingface.co/taewonkoo/VLA-Adapter-LIBERO-Spatial/blob/main/evaluation/results.csv
- Resultados JSON: https://huggingface.co/taewonkoo/VLA-Adapter-LIBERO-Spatial/blob/main/evaluation/results.json
- Codigo parcheado: https://huggingface.co/taewonkoo/VLA-Adapter-LIBERO-Spatial/tree/main/code
- Parche unificado: https://huggingface.co/taewonkoo/VLA-Adapter-LIBERO-Spatial/resolve/main/code/changes.patch
- Registros de experimentos: https://huggingface.co/taewonkoo/VLA-Adapter-LIBERO-Spatial/tree/main/records
- Recopilacion de runs: https://huggingface.co/taewonkoo/VLA-Adapter-LIBERO-Spatial/blob/main/records/runs.csv
- Modelo base: https://huggingface.co/Stanford-ILIAD/prism-qwen25-extra-dinosiglip-224px-0_5b
- Dataset: https://huggingface.co/datasets/openvla/modified_libero_rlds
- Repositorio VLA-Adapter: https://github.com/OpenHelix-Team/VLA-Adapter/tree/23fa0c9c159e2aa04341cdd3e924f44061311060
- Articulo relacionado (arXiv): https://arxiv.org/abs/2509.09372
