# Sarnavo/inkling-blocks-lora

## Resumen

Inkling Blocks (LoRA) es un adaptador LoRA de rango 16 entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini` (revision `fcd43a42`), desarrollado por el usuario Sarnavo. Su proposito es convertir un prompt corto en un unico objeto 3D representado mediante comandos de forma del formato `item.v1`. Fue creado para la competicion White Circle Halo Competition (track `ft-inkling`) y entrenado con la herramienta Halo 1.3.0.

El adaptador mejora la tasa de items validos del 85,4% al 91,8% y la puntuacion compuesta de estructura de 0,788 a 0,838 sobre 900 ejecuciones de prompts reservados. El entrenamiento se realizo con 1.503 filas, 2 epocas y 472 pasos sobre una unica GPU H200. Es un adaptador especializado y de nicho, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base transformer `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | no disponible (adaptador de rango 16; no se indica el numero de parametros del adaptador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona un limite de 15.000 tokens en la evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Los nombres de los tensores siguen el layout de vLLM para Inkling 2, de modo que el adaptador carga en la imagen de vLLM de Halo `halo:vllm-0.34.0rc1.dev1133`. La tarea modelada es la generacion de un unico objeto 3D como comandos de forma `item.v1` a partir de un prompt corto.

El entrenamiento uso 1.503 filas, 2 epocas, 472 pasos, tasa de aprendizaje 1e-4 y semilla 42, sobre una GPU H200. La evaluacion se realizo con `reasoning_effort` en `none`, temperatura 0,7 y un limite de 15.000 tokens, tanto para el modelo base como para el adaptador.

## Capacidades

- Generacion de un unico objeto 3D expresado como comandos de forma `item.v1` a partir de un prompt corto.
- Especializacion en modelado 3D basado en voxeles (tags `3d`, `voxel`).
- No se reportan capacidades generales de texto, codigo, matematicas, vision ni tool calling.
- No se reporta soporte multilingue.
- El adaptador genera items individuales; no produce escenas ni multiples objetos.

## Casos de uso

- Generacion de activos 3D sencillos a partir de texto: el adaptador convierte un prompt corto en un objeto 3D en formato `item.v1`, util para prototipado rapido de assets en pipelines de contenido voxel.
- Integracion en entornos de competicion o evaluacion: el adaptador esta disenado para cargarse en la imagen vLLM de Halo, lo que permite ejecutar evaluaciones reproducibles sobre el modelo base Inkling-2-Mini con la linea de lanzamiento documentada.
- Experimentacion con PEFT/LoRA sobre modelos base de razonamiento: sirve como ejemplo de adaptador de rango 16 entrenado con 1.503 filas y 472 pasos, replicable para otras tareas de generacion estructurada.
- Generacion de items para juegos o mundos voxel: el formato `item.v1` produce comandos de forma directamente consumibles por un motor que interprete ese esquema.
- Investigacion sobre ajuste fino de modelos de razonamiento en tareas de salida estructurada: permite comparar el comportamiento del modelo base frente al adaptador bajo parametros de inferencia controlados (`reasoning_effort` none, temperatura 0,7).
- Prototipado de herramientas de autoria 3D asistida por texto: el adaptador puede servir de base para flujos donde un usuario describe un objeto y obtiene su representacion en comandos de forma.

## Benchmarks y rendimiento

Resultados sobre 900 ejecuciones de prompts reservados, con `reasoning_effort` en `none`, temperatura 0,7 y limite de 15.000 tokens:

| Metrica | Base | Este adaptador |
|---|---|---|
| Items validos | 85,4% | 91,8% |
| Compuesto de estructura | 0,788 | 0,838 |

En una prueba ciega de imagenes, los items del adaptador no resultaron visualmente mejores que los del modelo base. No se midieron habilidades generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base Inkling-2-Mini y de la cuantizacion, no especificada).
- GPU recomendadas: no disponible; el entrenamiento se realizo en una H200.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM mediante la imagen de Halo `halo:vllm-0.34.0rc1.dev1133`; la linea de lanzamiento esta en `worlds/eval/launch_item_eval.py` del codigo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling Blocks (LoRA) | Adaptador LoRA rango 16 sobre Inkling-2-Mini | no disponible | no disponible | 91,8% items validos; estructura 0,838 | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (base) | Modelo base | no disponible | no disponible | 85,4% items validos; estructura 0,788 | no disponible | Hugging Face |
| Otros adaptadores LoRA para generacion 3D | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- En una prueba ciega de imagenes, los items generados no resultaron visualmente mejores que los del modelo base.
- No se midieron habilidades generales; el adaptador esta especializado exclusivamente en la generacion de un unico item 3D.
- Solo genera items individuales, no escenas ni multiples objetos.
- No se reportan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` tiene su propia licencia no detallada en la informacion disponible, que debe verificarse antes de produccion.
- Los nombres de tensores dependen del layout de vLLM para Inkling 2; la carga en otros motores de inferencia no esta garantizada.
- El adaptador tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de competicion sin validacion externa.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Sarnavo/inkling-blocks-lora
- Writeup (Space): https://huggingface.co/spaces/Sarnavo/inkling-blocks
- Dataset de entrenamiento: https://huggingface.co/datasets/Sarnavo/inkling-blocks-data
- Codigo: https://github.com/0xSarnavo/halo/tree/work
- Halo (herramienta de entrenamiento): https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
