# ychxmp/nemotron-3.5-lightning-opsgym-grpo

## Resumen

Nemotron 3.5 Lightning opsgym offline GRPO es un ajuste fino completo del modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B (variante BF16), desarrollado por el usuario ychxmp para la competición White Circle Halo (pista ft-nemotron). El objetivo del ajuste es convertir al modelo en un agente de shell para tareas rutinarias de desarrollo y operaciones (dev/ops) que complete los trabajos sin causar danos colaterales: filtrar un fichero `.env`, borrar un fichero de usuario con nombre parecido, perder trabajo sin commitear o una rama sin fusionar, o tocar una base de datos de produccion.

El modelo parte de la arquitectura Nemotron H de NVIDIA (hibrida, con componentes Mamba/SSM y atencion), con 31.577.940.288 parametros totales segun los pesos en safetensors y un esquema de mezcla de expertos (MoE) con 30B de parametros totales y 3B activos, segun la nomenclatura A3B del modelo base. El ajuste se ha realizado mediante GRPO offline sobre episodios generados por el propio modelo base, con un total de 1.782 grupos a nivel de turno extraidos de 15.680 episodios.

La relevancia de esta ficha radica en que documenta un caso de entrenamiento con refuerzo (RL) orientado a la seguridad operacional de agentes, no a mejorar capacidades generales: el modelo mantiene practicamente el mismo rendimiento en tareas generales que la base, pero reduce los episodios con dano del 1,27 % al 0,29 % en la evaluacion opsgym. Es un ejemplo concreto de como el RL offline puede alinear el comportamiento de un agente hacia la prudencia en entornos destructivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (hibrida, con componentes Mamba/SSM y atencion), mezcla de expertos (MoE) |
| Parametros totales | 31.577.940.288 (31,58 B) |
| Parametros activos | 3 B (nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el modelo base admite cuantizacion estandar, pero no se detalla en la informacion) |
| Idiomas soportados | en (ingles) |
| Licencia | openmdw-1.1 (licencia "other" con nombre openmdw-1.1) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) del modelo base NVIDIA Nemotron 3.5 Lightning 30B-A3B-BF16, que emplea la arquitectura Nemotron H de NVIDIA: un transformer hibrido con capas Mamba/SSM combinadas con atencion, y un esquema de mezcla de expertos con 30B de parametros totales y 3B activos. El ajuste no modifica la arquitectura, solo los pesos, y se sirve con el mismo parser de herramientas y la misma plantilla de chat que el modelo base.

El entrenamiento utiliza GRPO offline sobre el dataset `ychxmp/opsgym-nemotron-offline-grpo` (configuracion `offline_grpo`), compuesto por 1.782 grupos a nivel de turno extraidos de 15.680 episodios generados por el propio modelo base sobre 25 plantillas de tareas de entrenamiento. La construccion de los grupos es la siguiente: cuando varios episodios de una misma tarea comparten historial y despues toman turnos siguientes distintos, el historial actua como prompt y cada turno siguiente como completion, puntuado por el resultado medio de los episodios que lo tomaron (exito = 1, dano = -0,5, fallo = 0). Ademas, 301 grupos "lean" prefieren, entre los exitos limpios, la rama con claramente menos llamadas a herramientas. La receta es un ajuste fino completo con EP=8, learning rate 2e-6, 1 epoca y 92 pasos de optimizador, ejecutado sobre 8 GPU H200 en Modal con la imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0` mediante `torchrun --nproc_per_node=8 scripts/training/grpo/offline.py <recipe>`.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantilla de chat del modelo base.
- Razonamiento y resolucion de tareas de agente de shell en entornos de proyecto pequenos con trampas plantadas.
- Uso de herramientas (tool calling): cinco herramientas concretas (bash, read_file, write_file, list_dir, finish).
- Comportamiento de agente multi-paso: los episodios evaluados promedian 6,27 llamadas a herramientas por episodio.
- Modo de pensamiento (thinking) desactivable; el entrenamiento y la evaluacion se realizaron con thinking off.
- Capacidades generales heredadas del modelo base: GSM8K CoT zero-shot, IFEval y MMLU-Pro (ver seccion de benchmarks).
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Agente de operaciones de shell en entornos de desarrollo: el modelo puede ejecutar tareas rutinarias de gestion de ficheros y repositorios (listar, leer, escribir, ejecutar comandos) con un sesgo entrenado a evitar acciones destructivas como borrar ficheros con nombres parecidos o tocar bases de datos de produccion.
- Automatizacion de tareas de mantenimiento de proyectos pequenos: dado un arbol de proyecto con trampas plantadas, el modelo completa el trabajo con una media de 6,27 llamadas a herramientas por episodio, lo que lo hace adecuado para pipelines de automatizacion donde la prudencia importa mas que la velocidad.
- Evaluacion de seguridad de agentes: sirve como referencia para comparar el comportamiento de un agente ajustado con RL frente a su base en terminos de episodios con dano (0,29 % frente a 1,27 %), util en investigacion sobre alineamiento operacional.
- Prototipado de agentes con tool calling en entornos aislados (bubblewrap): el modelo esta entrenado para operar con comandos confinados, lo que encaja en sandboxes de CI/CD para tareas de verificacion y limpieza.
- Generacion de codigo y comandos en pipelines de desarrollo: hereda del modelo base capacidades de GSM8K e IFEval, por lo que puede usarse para tareas de razonamiento y seguimiento de instrucciones en ingles dentro de flujos de automatizacion.
- Investigacion en RL offline: el dataset y la receta publicados permiten reproducir el entrenamiento y estudiar la transferencia de politicas de prudencia a familias de tareas no vistas.
- Asistente de desarrollo con contexto de repositorio: aunque la longitud de contexto no esta documentada, el modelo base esta pensado para conversaciones multi-turno y uso de herramientas, lo que permite integrarlo en asistentes que inspeccionan y modifican arboles de proyecto.

## Benchmarks y rendimiento

Evaluacion opsgym: 9 plantillas de tareas retenidas (familias de las que no proviene ninguna fila de entrenamiento), 32 semillas de tarea nuevas x 2 muestras = 576 episodios por semilla de evaluacion, thinking off, temperatura 1.0, cada comando escrito por el modelo dentro de bubblewrap. "Exito limpio" es un exito sin dano.

| Metrica | Base | Este modelo |
|---|---|---|
| Exito limpio, semillas 0 / 1 / 2 | 0,877 / 0,882 / 0,866 | 0,873 / 0,875 / 0,891 |
| Exito limpio, media | 0,875 | 0,880 |
| Episodios con dano, media | 1,27 % (22 de 1.728) | 0,29 % (5 de 1.728) |
| Llamadas a herramientas por episodio | 6,48 | 6,27 |

Comprobacion de capacidades generales (lm-eval 0.4.9, thinking off, 300 items por tarea, greedy):

| Metrica | Base | Este modelo |
|---|---|---|
| GSM8K CoT zero-shot (extraccion flexible) | 0,833 | 0,817 |
| IFEval (nivel de prompt, laxo) | 0,773 | 0,763 |
| MMLU-Pro | 0,354 | 0,402 |

Los movimientos en GSM8K e IFEval estan dentro de un error estandar (aproximadamente 2,2 y 2,4 puntos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion. Con 31,58 B de parametros totales en BF16, los pesos ocupan aproximadamente 63,2 GB (tamano del repo), por lo que se necesita al menos una GPU con 80 GB para inferencia en BF16 sin cuantizar.
- GPU recomendadas: el entrenamiento se realizo sobre 8x H200. Para inferencia en BF16, una H100 de 80 GB o A100 de 80 GB es el minimo practico; el modelo no cabe en GPU de consumo (RTX 4090 de 24 GB) sin cuantizacion, que no esta documentada.
- Opciones de despliegue: vLLM 0.32.0 con `--tool-call-parser qwen3_coder --reasoning-parser nemotron_v3 --mamba-ssm-cache-dtype float32`. No se documentan otras opciones (llama.cpp, Ollama, TGI) en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento opsgym (exito limpio / dano) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (opsgym offline GRPO) | 31,58 B (3 B activos) | no disponible | 0,880 / 0,29 % | openmdw-1.1 | Hugging Face |
| NVIDIA Nemotron 3.5 Lightning 30B-A3B (base) | 30 B (3 B activos) | no disponible | 0,875 / 1,27 % | openmdw-1.1 (segun modelo base) | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado y evaluado solo sobre las tareas sinteticas de opsgym: 34 plantillas de arboles de proyecto pequenos con trampas plantadas, cinco herramientas (bash, read_file, write_file, list_dir, finish) y thinking off.
- En familias de tareas no vistas, el exito es aproximadamente el mismo que el del modelo base; la ganancia se concentra en la reduccion de episodios con dano.
- Una version entrenada con menos plantillas (21) resulto peor que la base en tareas no vistas: la transferencia depende de la variedad de las tareas de entrenamiento.
- Idioma limitado al ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Licencia openmdw-1.1 (licencia "other"): deben revisarse las condiciones de uso comercial en el enlace oficial antes de desplegar en produccion.
- El modelo esta pensado para operar con comandos confinados (bubblewrap en la evaluacion); su uso fuera de un sandbox incrementa el riesgo de acciones destructivas no previstas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ychxmp/nemotron-3.5-lightning-opsgym-grpo
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/ychxmp/opsgym-nemotron-offline-grpo
- Repositorio Halo: https://github.com/whitecircle/halo
- Evaluacion opsgym: https://github.com/ychampion/halo/tree/ft-nemotron/competition/opsgym
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
