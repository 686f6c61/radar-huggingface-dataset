# psp-dada/Qwen3-VL-4B-Instruct-Logic-RL-Teacher

## Resumen

`psp-dada/Qwen3-VL-4B-Instruct-Logic-RL-Teacher` es un modelo multimodal de 4.000 millones de parametros derivado de `Qwen/Qwen3-VL-4B-Instruct` mediante ajuste fino con GRPO sobre el subconjunto de logica multimodal del dataset OpenMMReasoner-RL-74K (300 pasos de entrenamiento). Lo publica el usuario `psp-dada` como parte del proyecto Uni-OPD, un framework de destilacion on-policy (OPD) que consolida el conocimiento de varios profesores especializados en un unico modelo estudiante, y que fue aceptado en ICLR 2027.

Su proposito concreto es actuar como profesor de razonamiento logico multimodal: recibe imagenes y texto y genera respuestas razonadas en ingles, con la particularidad de que mejora la precision en benchmarks de logica visual respecto a su modelo base (52,5 frente a 49,9 en LogicVista; 27,4 frente a 25,1 en VisuLogic). Es relevante ahora porque el codigo, los scripts de entrenamiento y los pesos del profesor estan disponibles en abierto bajo Apache 2.0, lo que permite reproducir experimentos de destilacion multimodal y de destilacion entre modalidades.

El modelo no esta pensado como asistente general, sino como componente de una pipeline de destilacion: se sirve como servidor de profesor (por ejemplo con SGLang) y alimenta la senal de supervision de un estudiante durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 4B (segun el identificador del modelo y su modelo base); recuento exacto no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16 (dtype declarado); no se listan cuantizaciones GGUF o GPTQ publicadas |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos: tamano del repositorio 8,9 GB; pipeline `image-text-to-text`; dataset de entrenamiento `OpenMMReasoner/OpenMMReasoner-RL-74K`; 34 descargas y 0 likes en el momento de la consulta; creado el 26 de diciembre de 2026 y actualizado el 27 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-VL-4B-Instruct`, un transformer multimodal de la familia Qwen3-VL orientado a tareas de imagen-texto-a-texto. Sobre esa base se aplica un ajuste fino con GRPO (Group Relative Policy Optimization) durante 300 pasos sobre el subconjunto de logica multimodal de OpenMMReasoner-RL-74K, un dataset de refuerzo con recompensas verificables. No se proporcionan en la informacion disponible el numero exacto de tokens de preentrenamiento, la composicion detallada del dataset ni si hubo fases adicionales de RLHF o DPO sobre el modelo base.

La innovacion metodologica asociada no esta en la arquitectura, sino en el marco Uni-OPD en el que se inserta este profesor. Uni-OPD identifica dos cuellos de botella de la destilacion on-policy (exploracion insuficiente de estados generados por el estudiante y supervision poco fiable del profesor) y los aborda con un recetario de doble perspectiva: equilibrado de datos offline consciente de la dificultad, equilibrio de datos online consciente de la correccion y calibracion de margenes guiada por el resultado. El modelo se evalua en 5 dominios y 16 benchmarks, en escenarios de profesor unico, multi-profesor, fuerte-a-debil y destilacion entre modalidades.

## Capacidades

- Razonamiento logico multimodal: interpretacion de imagenes (diagramas, figuras y problemas visuales) y generacion de respuestas razonadas en texto.
- Generacion de texto en ingles con foco en tareas de razonamiento visual y logico.
- Rol especifico de profesor (teacher): produce trayectorias y senales de supervision para destilacion on-policy de modelos estudiante.
- Compatible con el pipeline `image-text-to-text` de transformers y con endpoints.
- Servible mediante SGLang como servidor de profesor para entrenamiento OPD.
- Capacidades generales heredadas de Qwen3-VL (codigo, matematicas, tool calling, modo thinking) no estan documentadas en la informacion disponible para este ajuste concreto, por lo que no pueden confirmarse.
- Soporte multilingue: solo ingles declarado.

## Casos de uso

- Entrenamiento de estudiantes mas pequenos en logica visual: el modelo se despliega como servidor SGLang y proporciona recompensas o logits de profesor durante la destilacion on-policy de un estudiante multimodal (por ejemplo, un modelo de 2B), siguiendo los scripts `exps/scripts/OPD/multimodal/` del repositorio.
- Destilacion entre modalidades (cross-modal): usar este profesor visual para mejorar un estudiante de solo texto en tareas de razonamiento estructurado, aprovechando los scripts `exps/scripts/OPD/cross_modal/`.
- Evaluacion de problemas de logica visual en investigacion: medir la precision de otros modelos en LogicVista y VisuLogic y comparar con la linea base reportada (49,9 y 25,1 para el modelo base).
- Generacion de datos sinteticos de razonamiento verificado: producir trayectorias correctas sobre imagenes de problemas logicos para construir datasets de entrenamiento supervisado.
- Prototipado de asistentes visuales de nicho: responder preguntas sobre diagramas, figuras o patrones logicos en ingles, con un modelo de 4B que cabe en una sola GPU.
- Reproduccion de experimentos de la publicacion Uni-OPD: validar los resultados del paper en entornos propios con los pesos del profesor liberados y el codigo disponible en GitHub.
- Integracion en pipelines de investigacion con `lmms-eval`: ejecutar las ordenes de evaluacion documentadas por el repositorio para obtener metricas comparables entre profesores.

## Benchmarks y rendimiento

Resultados reportados por el autor frente a su modelo base:

| Modelo | LogicVista Accuracy | LogicVista Format | VisuLogic | Media |
|---|---|---|---|---|
| Qwen3-VL-4B-Instruct (base) | 49,9 | 66,4 | 25,1 | 47,1 |
| Qwen3-VL-4B-Instruct-Logic-RL-Teacher (este modelo) | 52,5 | 73,8 | 27,4 | 51,2 |

Mejoras absolutas respecto a la base: +2,6 puntos en LogicVista Accuracy, +7,4 en LogicVista Format, +2,3 en VisuLogic y +4,1 en la media. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks fuera de estos tres.

## Requisitos de hardware

- VRAM estimada: en bf16, los 8,9 GB del repositorio sugieren algo mas de 8 GB en pesos; no se proporciona una estimacion oficial de VRAM de inferencia.
- GPU recomendadas: no se especifican en la informacion disponible. El ejemplo de despliegue usa SGLang con una sola GPU (`--tp 1`).
- Cabe en GPU de consumo: no confirmado en la informacion disponible; con pesos en bf16 de unos 8-9 GB, teoricamente encajaria en GPUs de 16 GB o superiores, pero el dato no esta verificado.
- Opciones de despliegue: SGLang (comando documentado por el autor, puerto 30004, `--tp 1`) y transformers por la libreria declarada. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LogicVista Acc / Format / VisuLogic | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-Logic-RL-Teacher | 4B | no disponible | 52,5 / 73,8 / 27,4 | Apache 2.0 | Hugging Face (este repo), ModelScope (coleccion Uni-OPD) |
| Qwen3-VL-4B-Instruct | 4B | no disponible | 49,9 / 66,4 / 25,1 | Apache 2.0 (heredada) | Hugging Face |
| Otros profesores de la coleccion Uni-OPD | no disponible | no disponible | no disponible | Apache 2.0 | Coleccion en Hugging Face y ModelScope |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un ajuste sobre Qwen3-VL hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinacion: no se cuantifica; el ajuste se centra en logica visual de recompensas verificables y no se reportan tasas de distractores o alucinaciones.
- Idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Contexto: no se proporciona la longitud de contexto soportada en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3-VL-4B-Instruct, ya que el repo no adjunta un aviso de licencia adicional.
- Uso previsto: es un profesor de destilacion para un dominio concreto (logica multimodal); no esta instructado ni validado como asistente generalista.
- Datos de evaluacion limitados: los resultados proceden del propio autor, sobre tres benchmarks, y no hay verificacion independiente descrita.
- Recuento de parametros no verificado: el tamano "4B" procede del identificador y del modelo base; no se ha confirmado mediante inspeccion de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/psp-dada/Qwen3-VL-4B-Instruct-Logic-RL-Teacher
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Paper en ArXiv: https://arxiv.org/pdf/2605.03677
- Discusion del paper en HF: https://huggingface.co/papers/2605.03677
- Codigo en GitHub: https://github.com/WenjinHou/Uni-OPD
- Licencia del codigo: https://github.com/WenjinHou/Uni-OPD/blob/main/LICENSE
- Coleccion Uni-OPD en Hugging Face: https://huggingface.co/collections/psp-dada/uni-opd
- Coleccion Uni-OPD en ModelScope: https://www.modelscope.cn/collections/pspdada/Uni-OPD
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenMMReasoner/OpenMMReasoner-RL-74K
