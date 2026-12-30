# psp-dada/Qwen3-VL-4B-Instruct-Math-RL-Teacher

## Resumen

`psp-dada/Qwen3-VL-4B-Instruct-Math-RL-Teacher` es un ajuste fino multimodal especializado en razonamiento matematico, publicado por el usuario psp-dada como parte del proyecto Uni-OPD. Parte de `Qwen/Qwen3-VL-4B-Instruct` y se entrena mediante GRPO sobre el subconjunto de matematicas de OpenMMReasoner-RL-74K durante 300 pasos. Su proposito es actuar como "teacher" (profesor) en un pipeline de destilacion on-policy (OPD) que consolida conocimiento de varios expertos en un unico estudiante.

El modelo hereda la naturaleza multimodal de su base: recibe imagenes y texto y genera respuestas textuales, con enfasis en problemas matematicos expresados mediante figuras, diagramas o capturas. En los benchmarks reportados por el autor mejora de forma clara a la base en tareas de matematicas visuales: MathVision pasa de 33,8 a 47,2 y WeMath de 67,5 a 79,5, con una media de 64,0 frente a 54,5 de la base.

Es relevante ahora porque acompana a la publicacion del articulo Uni-OPD (aceptado en ICLR 2027), que introduce un recetario dual para mejorar la exploracion del estudiante y la fiabilidad de la supervision docente en destilacion on-policy. La licencia Apache 2.0 facilita su uso academico y comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal, image-text-to-text), segun el tag `qwen3_vl` |
| Parametros totales | No disponible de forma verificada (el recuento de parametros no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Pesos en bf16; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La base es `Qwen/Qwen3-VL-4B-Instruct`, un modelo multimodal de tipo image-text-to-text que procesa texto e imagenes. Sobre esa base se aplica un ajuste fino con GRPO (Group Relative Policy Optimization), un algoritmo de aprendizaje por refuerzo, durante 300 pasos. El dataset de entrenamiento es el subconjunto de matematicas de OpenMMReasoner-RL-74K, de donde proviene el caracter especializado en razonamiento matematico multimodal.

El modelo se presenta como componente "teacher" del framework Uni-OPD, que aborda dos problemas de la destilacion on-policy: la exploracion insuficiente de estados generados por el estudiante y la supervision poco fiable del profesor sobre los rollouts del estudiante. Para ello propone un balanceo offline por dificultad, un balanceo online por correccion de los rollouts y una calibracion de margenes guiada por el resultado final. Este teacher concreto es el experto de dominio de matematicas que aporta ese conocimiento dentro del esquema.

## Capacidades

- Generacion de texto y razonamiento multimodal con entrada de imagenes y texto (`image-text-to-text`).
- Razonamiento matematico multimodal: problemas con figuras, diagramas y capturas.
- Conversacion multi-turno (tag `conversational`).
- Uso como profesor en destilacion on-policy (OPD) y como modelo de referencia/reward en pipelines de RL.
- Soporte de despliegue con `transformers`; la model card muestra servicio con SGLang (`sglang.launch_server`, `--tp 1`).
- Compatible con endpoints (`endpoints_compatible`).
- Capacidades de tool calling, agentes, thinking mode, vision avanzada o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Entrenamiento por destilacion on-policy: servir como teacher matematico multimodal en Uni-OPD, calibrando los margenes sobre los rollouts de un estudiante de menor capacidad.
- Evaluacion de razonamiento matematico visual: generar respuestas de referencia en benchmarks como MathVision, DynaMath y WeMath para comparar modelos.
- Tutoria de problemas matematicos con imagenes: recibir un enunciado en imagen y devolver un desarrollo paso a paso en ingles.
- Generacion de datos sinteticos de matematicas visuales: producir soluciones etiquetadas que alimenten el entrenamiento de otros modelos.
- Investigacion en RL multimodal: usar el modelo como referencia en experimentos de GRPO y destilacion strong-to-weak.
- Pipeline de investigacion replicable: ejecutar los scripts de `exps/scripts/OPD/multimodal/` y `cross_modal/` del repositorio Uni-OPD para validar resultados.
- Asistencia en educacion STEM en ingles: resolver ejercicios con graficos y explicar el razonamiento.

## Benchmarks y rendimiento

| Modelo | MathVision | DynaMath | WeMath | Media |
|---|---:|---:|---:|---:|
| `Qwen3-VL-4B-Instruct` (base) | 33,8 | 62,2 | 67,5 | 54,5 |
| Este modelo (Math-RL-Teacher) | 47,2 | 65,3 | 79,5 | 64,0 |

Datos tomados de la model card; mejoras de +13,4 en MathVision, +3,1 en DynaMath y +12,0 en WeMath sobre la base. No se reportan otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el tamano del repo es de 8,9 GB, lo que orienta a un modelo multimodal con pesos bf16 de ese orden de magnitud.
- La model card indica servir con `--tp 1`, lo que especialmente sugiere despliegue en una sola GPU en el entorno del proyecto, pero no especifica modelo de GPU.
- Cabe en GPU de consumo: no hay datos concluyentes; con pesos de ~9 GB en bf16 probablemente requiere cuantizacion para GPUs de 8-12 GB, pero no se documenta.
- Opciones de despliegue: `transformers` y SGLang (script en la model card); vLLM, llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Dominio | MathVision | DynaMath | WeMath | Media | Licencia |
|---|---|---|---:|---:|---:|---:|---|
| `Qwen3-VL-4B-Instruct` | - | General multimodal | 33,8 | 62,2 | 67,5 | 54,5 | no disponible |
| `psp-dada/Qwen3-VL-4B-Instruct-Math-RL-Teacher` | Qwen3-VL-4B-Instruct | Matematicas multimodales | 47,2 | 65,3 | 79,5 | 64,0 | Apache 2.0 |

Otras alternativas de la misma categoria: no disponibles en la informacion proporcionada. El unico comparable con datos es su propio modelo base.

## Limitaciones y advertencias

- Sesgos: no se documentan; hereda los del modelo base Qwen3-VL-4B-Instruct.
- Riesgo de alucinacion: propio de modelos de razonamiento; el entrenamiento con GRPO puede reforzar desarrollos convincentes pero incorrectos si la recompensa es ruidosa.
- Idioma: el tag de idioma es solo `en`; no se garantiza rendimiento en castellano.
- Longitud de contexto: no se especifica en la informacion proporcionada; conviene verificarla en la model card del base.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el modelo base Qwen tiene sus propios terminos que conviene revisar.
- Es un modelo especializado en matematicas; su rendimiento general fuera del dominio no esta evaluado.
- Fue entrenado en 300 pasos sobre un dataset de RL; puede presentar sobreajuste al dominio y al formato de respuestas de OpenMMReasoner.
- El recuento de parametros del hub no esta verificado; no usar ese dato para inferir VRAM.
- Solo consta en el repositorio un idioma y caso de uso de teacher; no hay evidencia de uso independiente en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psp-dada/Qwen3-VL-4B-Instruct-Math-RL-Teacher
- Articulo (arXiv): https://arxiv.org/pdf/2605.03677
- Discusion HF del articulo: https://huggingface.co/papers/2605.03677
- Codigo (GitHub Uni-OPD): https://github.com/WenjinHou/Uni-OPD
- Licencia del codigo: https://github.com/WenjinHou/Uni-OPD/blob/main/LICENSE
- Coleccion de modelos en HF: https://huggingface.co/collections/psp-dada/uni-opd
- Coleccion en ModelScope: https://www.modelscope.cn/collections/pspdada/Uni-OPD
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset: OpenMMReasoner/OpenMMReasoner-RL-74K
