# RuFlect/RoboTwin-IF-OpenWAM-LDS

## Resumen

RoboTwin-IF-OpenWAM-LDS es un checkpoint de inferencia para OpenWAM, un modelo de acción-mundo (world action model) orientado a robótica, desarrollado por RuFlect. Se trata del punto de control del paso 6678 del entrenamiento con Linear Decodability Supervision (LDS), una técnica de supervisión auxiliar propuesta por los autores para mejorar el seguimiento de instrucciones en modelos de acción-mundo. El modelo parte del checkpoint OpenWAM-Alpha-Sim-RoboTwin-Full y se emplea en la evaluación RoboTwin-IF Mixed 50.

El modelo no es un LLM conversacional ni un generador de texto: es un policy de robótica que produce poses absolutas del efector final (absolute end-effector pose) a partir de observaciones e instrucciones, construido sobre el backbone de difusión de vídeo Wan2.2-TI2V-5B. Su relevancia radica en que aborda un problema específico de los world action models: la dificultad de seguir instrucciones lingüísticas de forma fiable, que los autores analizan y mejoran mediante supervisión de decodificabilidad lineal.

El repositorio ocupa 24,8 GB e incluye únicamente los parámetros de inferencia; las cabezas auxiliares LDS solo se usaron durante el entrenamiento y no forman parte del checkpoint distribuido. La licencia es Apache 2.0 y el modelo está pensado para integrarse en el evaluador RoboTwin-IF mediante un adaptador de política personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de accion-mundo (world action model) sobre backbone de difusion de video Wan2.2-TI2V-5B |
| Parametros totales | no disponible (repo de 24,8 GB en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en safetensors sin cuantizaciones alternativas) |
| Idiomas soportados | no disponible (las instrucciones se procesan mediante el backbone Wan2.2; la model card no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`checkpoint_step_6678.safetensors`) |

## Arquitectura y entrenamiento

OpenWAM se construye sobre el backbone Wan2.2-TI2V-5B, un modelo de difusion texto-imagen-video de 5B parametros. Sobre esa base, el modelo aprende a predecir acciones roboticas representadas como pose absoluta del efector final, combinando la generacion visual con la produccion de trayectorias de accion. El checkpoint corresponde al paso 6678 de entrenamiento y se distribuye solo con los parametros de inferencia: las cabezas auxiliares LDS se emplearon durante el entrenamiento y no se incluyen en el fichero publicado.

La innovacion central es Linear Decodability Supervision (LDS), descrita en el paper "Beyond Linear Decodability: Understanding and Improving Instruction Following in World Action Models". Esta supervision auxiliar busca que las representaciones internas del modelo sean linealmente decodificables respecto a la instruccion, lo que segun los autores mejora el seguimiento de instrucciones. El modelo se afino desde OpenWAM-Alpha-Sim-RoboTwin-Full, un checkpoint previo entrenado en simulacion con RoboTwin. No se dispone en la informacion proporcionada de detalles sobre volumen de datos, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas como pose absoluta del efector final a partir de observaciones e instrucciones.
- Seguimiento de instrucciones en tareas de manipulacion, objetivo principal de la supervision LDS.
- Modelado de mundo: el backbone Wan2.2 aporta capacidad de prediccion visual y comprension de escenas.
- Integracion con el evaluador RoboTwin-IF mediante un adaptador de politica personalizado.
- Evaluacion en el conjunto RoboTwin-IF Mixed 50.
- Inferencia con el codigo upstream de OpenWAM; requiere configurar las rutas del backbone Wan2.2 en `config.yaml`.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Evaluacion de investigacion en manipulacion robotica: el checkpoint esta disenado especificamente para el benchmark RoboTwin-IF Mixed 50, de modo que sirve como referencia reproducible para comparar metodos de seguimiento de instrucciones en world action models.
- Estudio de supervision auxiliar: util para reproducir y analizar el efecto de LDS sobre el seguimiento de instrucciones, comparando este checkpoint con el modelo base OpenWAM-Alpha-Sim-RoboTwin-Full.
- Politica de control en simulacion RoboTwin: puede conectarse al evaluador mediante el adaptador de politica para ejecutar tareas de manipulacion con instrucciones en lenguaje natural.
- Base para fine-tuning en dominios roboticos propios: al estar bajo Apache 2.0 y partir de un backbone publico, permite afinar sobre nuevos conjuntos de tareas con la representacion de pose absoluta del efector final.
- Investigacion en world models: el backbone Wan2.2-TI2V-5B permite estudiar la relacion entre prediccion visual y generacion de acciones en tareas de manipulacion.
- Desarrollo de adaptadores de politica: sirve como caso de prueba para implementar y validar adaptadores personalizados en el framework RoboTwin-IF.
- Reproducibilidad de resultados: al publicarse el paso exacto (6678) y el fichero de pesos, permite replicar los numeros del paper en el entorno de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la evaluacion RoboTwin-IF Mixed 50 como contexto de uso del checkpoint, pero no incluye cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo de pesos ocupa 24,8 GB, lo que sugiere que en precision de entrenamiento se necesita al menos una GPU con 40-80 GB de memoria. En cuantizaciones de 8 o 4 bits el requisito podria reducirse, aunque no se publican versiones cuantizadas.
- GPU recomendadas: no disponible en la model card; por tamano del backbone (5B) y del checkpoint, se requiere hardware de clase A100/H100 o similar para inferencia en precision completa.
- GPU de consumo: no confirmado; probablemente no cabe en GPUs de consumo de 24 GB en precision completa, y no hay cuantizaciones publicadas que lo faciliten.
- Opciones de despliegue: implementacion upstream de OpenWAM (repositorio OpenWAM-Official/OpenWAM), con el backbone Wan2.2-TI2V-5B descargado por separado desde Wan-AI/Wan2.2-TI2V-5B. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboTwin-IF-OpenWAM-LDS | no disponible (backbone 5B) | no disponible | World action model para manipulacion | Apache 2.0 | Hugging Face |
| OpenWAM-Alpha-Sim-RoboTwin-Full | no disponible (backbone 5B) | no disponible | World action model para manipulacion | no disponible en la informacion | Hugging Face (modelo base) |
| Wan2.2-TI2V-5B | 5B | no disponible | Difusion texto-imagen-video | no disponible en la informacion | Hugging Face (backbone) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en robotica de simulacion; no es un modelo de proposito general ni un LLM conversacional.
- Entrenado y evaluado en RoboTwin (simulacion); no hay evidencia publicada de transferencia a robots reales.
- Solo se distribuyen parametros de inferencia; las cabezas LDS no estan incluidas, por lo que no es posible reanudar el entrenamiento tal cual desde este checkpoint.
- Requiere descargar el backbone Wan2.2-TI2V-5B por separado y editar dos rutas en `config.yaml` antes de cargar el modelo.
- La representacion de accion es pose absoluta del efector final; no cubre otras modalidades de accion (por ejemplo, control articular o pinzas discretas) sin adaptacion.
- Riesgo de alucinacion y de fallo en el seguimiento de instrucciones fuera de la distribucion del benchmark; el propio paper aborda esta limitacion como motivacion de LDS.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no documentados; el rendimiento multilingue de las instrucciones no esta verificado.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo depende de Wan2.2-TI2V-5B, cuyos terminos deben verificarse por separado.
- Repositorio con muy poca traccion (24 descargas, 0 likes) y sin validacion externa publicada; tratar los resultados como preliminares.

## Enlaces

- Hugging Face: https://huggingface.co/RuFlect/RoboTwin-IF-OpenWAM-LDS
- Modelo base: https://huggingface.co/OpenWAM/OpenWAM-Alpha-Sim-RoboTwin-Full
- Backbone Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Paper: https://arxiv.org/abs/2611.27401
- Implementacion upstream: https://github.com/OpenWAM-Official/OpenWAM
- Evaluador RoboTwin-IF: https://github.com/RuFlect-Intelligence/RoboTwin-IF
