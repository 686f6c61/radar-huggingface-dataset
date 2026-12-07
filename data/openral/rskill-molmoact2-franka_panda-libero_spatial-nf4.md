# OpenRAL/rskill-molmoact2-franka_panda-libero_spatial-nf4

## Resumen

`rskill-molmoact2-franka_panda-libero_spatial-nf4` es un paquete de habilidad robótica (rSkill) publicado por OpenRAL que envuelve una versión cuantizada en NF4 (4 bits) del modelo `allenai/MolmoAct2-LIBERO` de Ai2. El modelo subyacente es un modelo visión-lenguaje-acción (VLA) que combina el backbone VLM de razonamiento encarnado Molmo2-ER con un experto de acción continua basado en flow-matching, unidos mediante condicionamiento por capa del KV-cache. El resultado es un sistema que recibe dos cámaras RGB y un estado propioceptivo de 8 dimensiones y emite trozos de acción continua de efector final.

El paquete está afinado sobre la mezcla completa de entrenamiento del benchmark LIBERO (Spatial, Object, Goal y Long) y está pensado para controlar un brazo Franka Panda en el simulador LIBERO respaldado por MuJoCo, realizando tareas de manipulación de sobremesa: coger, colocar, abrir y cerrar con cuencos, tazas, cajones y objetos variados. Su relevancia actual radica en que comprime un modelo de aproximadamente 3.255 millones de parámetros en un formato de 4 bits que cabe en GPUs de consumo de 8 GB, algo poco habitual en modelos VLA de esta familia.

La licencia Apache-2.0 permite uso comercial tanto del código como de los pesos. Conviene señalar que la variante NF4 requiere el paquete de cuantización OpenRAL Pro; la versión abierta de OpenRAL solo carga pesos en fp32, fp16 y bf16, por lo que el uso del cuantizado int4 está sujeto a esa dependencia adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: backbone VLM Molmo2-ER (razonamiento encarnado) + experto de acción continua DiT con flow-matching, acoplados por condicionamiento por capa del KV-cache |
| Parametros totales | 3.255.388.466 (según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 (4 bits) como variante principal; el paquete abierto admite fp32, fp16 y bf16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 4,2 GB); variante NF4 pre-cuantizada en el pack de cuantización |

## Arquitectura y entrenamiento

MolmoAct2 parte de `allenai/MolmoAct2`, el modelo fundacional de Ai2, al que se le injerta un experto de acción continua de estilo DiT entrenado con flow-matching sobre el VLM discreto Molmo2-ER. La conexión entre ambos módulos se realiza mediante condicionamiento por capa del KV-cache, de modo que el experto de acción consume las representaciones internas del VLM en cada capa. El modelo se distribuye originalmente como código personalizado de transformers (requiere `trust_remote_code`), no como política de lerobot.

El checkpoint `MolmoAct2-LIBERO` se obtiene afinando el modelo base sobre la mezcla completa de entrenamiento de LIBERO (Spatial, Object, Goal y Long). Este rSkill no reentrena ni copia los pesos de precisión completa: empaqueta un espejo cuantizado en NF4 y añade un manifiesto `rskill.yaml` con comprobación de capacidades, exposición de licencia, presupuestos de latencia e integración con registro local. El adaptador de OpenRAL construye el grafo a partir del `MolmoAct2ForConditionalGeneration` y el `MolmoAct2Processor` incluidos en lerobot 0.6.0, evitando la ejecución de código remoto. La salida es un trozo de acción de 7 dimensiones (6 DoF de delta de efector final más pinza) recortado de la acción acolchada de 32 dimensiones del checkpoint, con horizonte de acción de 10 pasos en LIBERO, reproducido paso a paso y reinferido al vaciarse la cola.

## Capacidades

- Manipulación robótica de sobremesa: acciones de coger, colocar, abrir y cerrar sobre cuencos, tazas, cajones y objetos.
- Razonamiento visual 3D de la escena a través del backbone Molmo2-ER.
- Generación de acciones continuas de efector final mediante experto flow-matching (chunks de 7 dimensiones, horizonte 10).
- Entrada multimodal: dos flujos RGB (agentview y wrist) más estado propioceptivo de 8 dimensiones.
- Control de un brazo Franka Panda en el simulador LIBERO (MuJoCo).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el modelo ejecuta razonamiento de escena y emite acciones, no planificación agéntica.
- Capacidades multilingües: limitadas al inglés.
- Modo thinking: existe una variante `-Think` de razonamiento de profundidad reportada por el autor, no incluida en este paquete.

## Casos de uso

- Automatización de picking y placing en simulación: el modelo recibe las vistas de cámara y el estado propioceptivo y emite un chunk de acciones que el adaptador reproduce paso a paso, adecuado para prototipar políticas de manipulación antes de transferir a hardware real.
- Evaluación de políticas VLA en el benchmark LIBERO: sirve para reproducir tareas de la suite Spatial con un solo GPU de 8 GB, útil en laboratorios con recursos limitados.
- Investigación en flow-matching para robótica: al exponer el experto de acción continua y el condicionamiento por KV-cache, permite estudiar cómo influyen las representaciones del VLM en la generación de acciones.
- Docencia y demostraciones de VLA: el paquete incluye clips de episodios exitosos y un contrato de observación-acción claro, lo que facilita montar prácticas sobre manipulación robótica simulada.
- Prototipado de apertura y cierre de cajones: las acciones de open/close sobre cajones y la escena de cocina permiten ensayar tareas de interacción con mobiliario antes de diseñar controladores específicos.
- Integración en pipelines de simulación con MuJoCo: el adaptador se conecta a lerobot 0.6.0 y puede incorporarse a bucles de evaluación automatizados que midan tasa de éxito por tarea.
- Comparación de cuantizaciones: al disponer de variante bf16 y NF4, permite medir la degradación de éxito al bajar a 4 bits en un mismo entorno.

## Benchmarks y rendimiento

| Benchmark | Resultado reportado |
|---|---|
| LIBERO (éxito global) | 97,2 % |
| LIBERO con variante `-Think` (razonamiento de profundidad) | 98,1 % |
| LIBERO-Spatial tarea 0 (NF4, RTX 4070 8 GB) | éxito = True, recompensa 1,0 (verificación end-to-end del autor) |

Los datos proceden de la model card del autor y de `eval/libero.json`; no se han publicado resultados independientes en la información disponible.

## Requisitos de hardware

- VRAM mínima indicada por el autor: 11 GB en la ficha del manifiesto; la variante NF4 está pensada para GPUs de 8 GB.
- Verificado end-to-end en una RTX 4070 de 8 GB con la variante NF4 (LIBERO-Spatial, tarea 0).
- GPU recomendadas: RTX 4070 o superior para NF4; A100/H100 para bf16 si se busca mayor fidelidad.
- Cabe en GPU de consumo con la variante NF4; en bf16 requiere más memoria que los 8 GB.
- Despliegue: adaptador OpenRAL sobre lerobot 0.6.0 y transformers; la variante NF4 requiere el paquete OpenRAL Pro. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia indicada: 1000 ms por inferencia (según el manifiesto). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rskill-molmoact2-franka_panda-libero_spatial-nf4 | 3.255 M | no disponible | 97,2 % | apache-2.0 | Hugging Face, NF4 requiere OpenRAL Pro |
| allenai/MolmoAct2-LIBERO (bf16) | mismo modelo base | no disponible | 97,2 % | apache-2.0 | Hugging Face, pesos completos |
| allenai/MolmoAct2 | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face, modelo fundacional |

No se dispone de datos de otros modelos VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- El paquete está limitado al simulador LIBERO con brazo Franka Panda; no se ha validado en hardware real según la información disponible.
- La variante NF4 solo se carga con OpenRAL Pro; la versión abierta no admite formatos cuantizados.
- Idioma limitado al inglés.
- Longitud de contexto no especificada; el horizonte de acción es de 10 pasos y requiere reinferencia al vaciar la cola.
- Riesgo de alucinación y errores de percepción inherentes a los VLM; no hay datos sobre sesgos.
- El modelo base se distribuye como código personalizado de transformers; el adaptador evita ejecutarlo, pero conviene revisar dependencias de lerobot 0.6.0.
- Latencia de 1000 ms por inferencia puede ser limitante en bucles de control de alta frecuencia.
- Uso comercial permitido por Apache-2.0, pero verificar la licencia del pack de cuantización de OpenRAL Pro.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-molmoact2-franka_panda-libero_spatial-nf4
- Modelo base: https://huggingface.co/allenai/MolmoAct2-LIBERO
- Modelo fundacional: https://huggingface.co/allenai/MolmoAct2
- Paper: https://arxiv.org/abs/2605.02881
- LIBERO: https://libero-project.github.io/
- Clip de éxito: https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/benchmarks/libero-spatial_molmoact2-nf4_success/full.mp4
- Catálogo OpenRAL: https://openral.com/rskills
