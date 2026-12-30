# psp-dada/Qwen3-VL-4B-Instruct-Doc-RL-Teacher

## Resumen

`psp-dada/Qwen3-VL-4B-Instruct-Doc-RL-Teacher` es un modelo multimodal de 4.000 millones de parametros especializado en comprension de documentos e infografias, publicado por el usuario psp-dada como parte del proyecto Uni-OPD (ICLR 2027). Se obtiene por ajuste fino del modelo base `Qwen/Qwen3-VL-4B-Instruct` mediante GRPO (Group Relative Policy Optimization) sobre los conjuntos OpenMMReasoner-RL-74K, ChartQA e InfographicVQA, en 160 pasos de entrenamiento.

Su proposito principal no es la inferencia directa, sino actuar como "profesor" (teacher) de refuerzo dentro de un marco de destilacion on-policy (OPD) que consolida el conocimiento de varios expertos en un unico modelo estudiante, tanto para LLM como para modelos multimodales. El modelo mejora las metricas del modelo base en cuatro benchmarks de documentos y graficos: AI2D (82,5 frente a 81,7), ChartQA (76,4 frente a 73,5), DocVQA (95,1 frente a 94,9) e InfoVQA (81,6 frente a 79,8), con una media de 83,9 frente a 82,5.

Es relevante porque Baviera, pero la gracia es que demuestra la viabilidad de la destilacion de multiples profesores guiada por: equilibrio de dificultad offline, equilibrio de correccion online y calibracion de margenes desde la perspectiva del profesor, en dominios que cubren cinco areas y dieciseis benchmarks, y se distribuye con licencia Apache 2.0, lo que facilita su reutilizacion en pipelines de investigacion abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (image-text-to-text) |
| Parametros totales | no disponible (el recuento de parametros de la ficha del hub no esta verificado; el nombre indica 4B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (no se han publicado otros tipos en la informacion disponible) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 8,9 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del familia Qwen3-VL, un transformer multimodal con codificador de imagen y decodificador de lenguaje, orientado a tareas de image-text-to-text. El ajuste fino se realizo por GRPO sobre los conjuntos OpenMMReasoner-RL-74K, ChartQA e InfographicVQA, durante 160 pasos de entrenamiento. El repositorio declara el uso de SGLang para desplegarlo como servidor de profesor en el marco de distilacion on-policy Uni-OPD.

Uni-OPD, el marco en el que se enmarca este modelo, aborda dos cuellos de botella de la distilacion on-policy: la exploracion insuficiente de estados informativos generados por el estudiante y la fiabilidad de la supervision del profesor sobre los rollouts del estudiante. Para ello propone tres componentes: (1) equilibrio de dificultad offline que re-muestrea prompts de dificultad media; (2) equilibrio de correccion online que filtra y remodela lotes de rollouts para mantener proporciones equilibradas entre trayectorias correctas e incorrectas; y (3) calibracion de margenes guiada por resultado (outcome-guided margin calibration), usando la recompensa final como ancla global para calibrar los margenes por token del profesor. El articulo reporta resultados en 5 dominios y 16 benchmarks, incluidos escenarios de un solo profesor, multi-profesor, strong-to-weak y destilacion cross-modal (texto y multimodal).

## Capacidades

- Comprension de documentos e infografias con razonamiento multimodal (image-text-to-text).
- Interpretacion de graficos y tablas (ChartQA e InfoVQA como dominios de entrenamiento).
- Generacion de texto y razonamiento sobre contenido visual.
- Capacidad de servir como profesor de recompensa/rollout en pipelines de distilacion on-policy (por ejemplo, con SGLang y el framework `miles`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales adicionales (modo thinking, audio, video): no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de informacion estructurada de documentos: el modelo permite obtener campos, tablas y relaciones a partir de documentos visuales. Es adecuado porque ha sido ajustado especificamente en tareas de DocVQA, donde mantiene 95,1 de precision.
- Interpretacion automatica de graficos y paneles de control: extraccion de valores de series y tendencias en graficos ChartQA/InfoVQA. Es adecuado por el ajuste especifico sobre esos dominios y la mejora de +2,9 puntos en ChartQA respecto al modelo base.
- Entrenamiento de estudiantes multimodales por distilacion on-policy: actua como profesor en Uni-OPD para guiar el ajuste de modelos mas pequenos o distintos, via SGLang como servidor OPD. Es adecuado por su rol explicitamente disenado dentro de este marco.
- Automatizacion de lectura de facturas, formularios y documentos administrativos: el modelo puede responder preguntas concretas sobre el contenido visual y textual de documentos.
- Evaluacion de pipelines de extraccion documental: puede usarse como referencia (teacher) para puntuar respuestas de otro sistema en entornos de destilacion con recompensa por resultado.
- Asistente de analisis de informes: dado un infografia o documento, el modelo puede responder preguntas de negocio o tecnicas con base en la imagen.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Modelo | AI2D | ChartQA | DocVQA | InfoVQA | Media |
|---|---|---|---|---|---|
| `Qwen3-VL-4B-Instruct` (Base Student) | 81,7 | 73,5 | 94,9 | 79,8 | 82,5 |
| `Qwen3-VL-4B-Instruct-Doc-RL-Teacher` (este modelo) | 82,5 | 76,4 | 95,1 | 81,6 | 83,9 |

Mejoras respecto al modelo base: +0,8 en AI2D, +2,9 en ChartQA, +0,2 en DocVQA y +1,8 en InfoVQA.

## Requisitos de hardware

- VRAM estimada: no disponible (el recuento de parametros no esta verificado en el hub; el nombre indica 4B y los pesos se distribuyen en bf16, con un repositorio de 8,9 GB).
- GPU recomendadas: no disponible. Por el uso indicado en la model card, el despliegue del profesor con SGLang usa `--tp 1` (tensor parallelism de 1), lo que sugiere que puede ejecutarse en una unica GPU de mayor capacidad.
- Cabe en GPU de consumo: no disponible de forma explicita; los pesos en bf16 (8,9 GB) requieren al menos ese espacio de memoria, pero no se ha publicado un requisito de VRAM verificado.
- Opciones de despliegue: SGLang (`python -m sglang.launch_server --model-path ... --host 0.0.0.0 --port 30005 --tp 1`) y transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media AI2D/ChartQA/DocVQA/InfoVQA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Qwen3-VL-4B-Instruct` | no disponible | no disponible | 82,5 | Apache 2.0 (por herencia del base) | Hugging Face |
| `Qwen3-VL-4B-Instruct-Doc-RL-Teacher` | no disponible (nombre indica 4B) | no disponible | 83,9 | Apache 2.0 | Hugging Face, ModelScope |
| Otros modelos de la coleccion Uni-OPD | no disponible | no disponible | no disponible | no disponible | Hugging Face / ModelScope |

No se dispone de informacion sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo entrenado y evaluado en ingles; el soporte multilingue no esta disponible.
- Es un modelo especializado en documentos y graficos, no en conversacion general ni en otras tareas de razonamiento visual fuera de su dominio.
- La longitud de contexto no esta documentada; no se puede asumir una ventana larga sin comprobarla.
- Solo se distribuye en bf16; no hay versiones cuantizadas oficiales, lo que condiciona el despliegue en GPUs con poca VRAM.
- Disenado principalmente como profesor (teacher) en pipelines de distilacion on-policy; su uso directo en produccion puede documentarse con cautela porque la model card no especifica alineacion adicional tipo RLHF o DPO fuera del GRPO de dominio.
- Riesgo de alucinacion en OCR y lectura de cifras: no se reportan tasas de error ni pruebas de robustez ante documentos degradados.
- No se documentan sesgos conocidos ni limitaciones sobre documentos en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base `Qwen/Qwen3-VL-4B-Instruct`.
- El recuento de parametros en el hub no esta verificado; cualquier estimacion de VRAM a partir del mismo debe tratarse como aproximada.
- El repositorio del modelo tiene solo 29 descargas y 0 likes en el momento de la consulta; es un modelo de investigacion reciente (creado el 2026-12-26) y sin validacion extendida de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psp-dada/Qwen3-VL-4B-Instruct-Doc-RL-Teacher
- Articulo: https://arxiv.org/pdf/2605.03677
- Discusion del articulo en Hugging Face: https://huggingface.co/papers/2605.03677
- Repositorio de codigo: https://github.com/WenjinHou/Uni-OPD
- Licencia del repositorio: https://github.com/WenjinHou/Uni-OPD/blob/main/LICENSE
- Coleccion Uni-OPD en Hugging Face: https://huggingface.co/collections/psp-dada/uni-opd
- Coleccion Uni-OPD en ModelScope: https://www.modelscope.cn/collections/pspdada/Uni-OPD
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset OpenMMReasoner-RL-74K: https://huggingface.co/datasets/OpenMMReasoner/OpenMMReasoner-RL-74K
- Dataset ChartQA: https://huggingface.co/datasets/HuggingFaceM4/ChartQA
