# yanjunfu/LogT-RL

## Resumen

LogT-RL es un checkpoint de aprendizaje por refuerzo (RL) del modelo LogT (Logically Think with Images), desarrollado por Yanjun Fu y colaboradores y presentado en NeurIPS 2026. Se trata de un ajuste fino del modelo base Qwen2.5-VL-7B-Instruct, orientado a tareas de vision-language y, en particular, a la resolucion de problemas de busqueda visual mediante razonamiento iterativo con imagenes.

El modelo resuelve el problema de razonar sobre imagenes de forma estructurada: en lugar de responder de una sola pasada, el modelo emplea un modo de razonamiento con etiquetas think y procesa la informacion visual de manera logica y secuencial. Con 8.292.166.656 parametros totales (aproximadamente 8,3 mil millones) y un repositorio de 16,6 GB en formato safetensors, es un modelo de tamano medio-grande para tareas multimodal.

Su relevancia radica en que demuestra que el RL aplicado sobre un VLM de codigo abierto puede mejorar el razonamiento visual multi-paso. No obstante, la informacion publicada sobre el modelo es escasa: no se especifican licencia, idiomas, cuantizaciones ni resultados de benchmarks en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (basada en Qwen2.5-VL) |
| Parametros totales | 8.292.166.656 (~8,3 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

LogT-RL se construye sobre Qwen2.5-VL-7B-Instruct, un modelo vision-language de tipo transformer que combina un codificador visual con un modelo de lenguaje. El checkpoint corresponde a la fase de aprendizaje por refuerzo del proyecto LogT, tras una fase previa de ajuste supervisado (SFT) cuyos datos se generan mediante el motor de sintesis de datos del repositorio oficial.

La innovacion principal es el "razonamiento logico con imagenes" (Logically Think with Images) para busqueda visual: el modelo emplea etiquetas think para estructurar su razonamiento iterativo sobre la informacion visual antes de emitir una respuesta. El entrenamiento RL busca reforzar este comportamiento de razonamiento multi-paso. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni los detalles del algoritmo de RL empleado (por ejemplo, RLHF, DPO o GRPO).

## Capacidades

- Generacion de texto multimodal: entrada de imagen y texto con salida de texto (pipeline image-text-to-text).
- Razonamiento visual iterativo mediante etiquetas think, orientado a busqueda visual y problemas que requieren encadenar observaciones sobre imagenes.
- Comprension de imagenes y respuesta a preguntas visuales, heredada del modelo base Qwen2.5-VL-7B-Instruct.
- Conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints y text-generation-inference, lo que facilita su despliegue como servicio.
- Capacidades de tool calling, agentes y multilingues: no confirmadas de forma especifica para este checkpoint en la informacion disponible (el modelo base Qwen2.5-VL las soporta, pero no se detallan aqui).

## Casos de uso

- Busqueda visual guiada por razonamiento: el modelo puede analizar una imagen y ejecutar un razonamiento iterativo para localizar objetos o responder preguntas que requieren varias observaciones encadenadas, gracias a su modo de razonamiento con etiquetas think.
- Evaluacion de sistemas de vision-language: sirve como checkpoint de referencia para reproducir los resultados del paper LogT mediante el script de evaluacion oficial con vLLM.
- Asistentes de analisis de imagenes en entornos tecnicos: interpretacion de capturas, diagramas o documentos escaneados con respuestas razonadas paso a paso.
- Investigacion en RL para modelos multimodales: punto de partida para estudiar el efecto del aprendizaje por refuerzo sobre el razonamiento visual en modelos de ~8B.
- Integracion en pipelines de inferencia compatibles con TGI: al ser endpoints_compatible, puede desplegarse como servicio HTTP para aplicaciones de image-text-to-text.
- Generacion de datos sinteticos y SFT: el ecosistema LogT incluye codigo de sintesis de datos y de generacion de ejemplos SFT que puede reutilizarse para entrenar variantes del modelo.
- Prototipado de agentes visuales: combinado con herramientas externas, el modelo puede actuar como componente de percepcion en flujos de razonamiento multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de ~8,3B parametros en safetensors, la inferencia en precision completa (bf16/fp16) requiere aproximadamente 16-17 GB de VRAM solo para pesos, mas memoria para el codificador visual y el contexto.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, encaja en GPU de datacenter como A100 40GB, H100 o L40S, y en GPU consumer de gama alta con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB en bf16 con contexto moderado).
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) en bf16; en tarjetas de 16 GB requeriria cuantizacion, aunque no se publican cuantizaciones oficiales.
- Opciones de despliegue: el repositorio oficial usa vLLM para evaluacion (script logt_vllm_inference.py); la model card indica compatibilidad con text-generation-inference y endpoints. No se mencionan GGUF, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LogT-RL (este) | ~8,3B | No disponible | No disponible | Checkpoint RL de Qwen2.5-VL-7B-Instruct para razonamiento visual |
| Qwen2.5-VL-7B-Instruct | ~8,3B | No disponible en esta ficha | No disponible en esta ficha | Modelo base sobre el que se ajusta LogT-RL |
| Otros VLM de ~7-8B | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del checkpoint, por lo que el uso comercial no puede asumirse sin consultar al autor y al modelo base.
- Idiomas no disponibles: no se documenta el soporte multilingue especifico de este checkpoint.
- Riesgo de alucinacion: como todo VLM de ~8B, puede generar respuestas plausibles pero incorrectas sobre el contenido de imagenes, especialmente en tareas de razonamiento multi-paso.
- Dependencia del modelo base: hereda las limitaciones y sesgos de Qwen2.5-VL-7B-Instruct, no documentadas en esta ficha.
- Contexto no documentado: se desconoce la longitud maxima de contexto efectiva para este checkpoint.
- Uso en produccion: el modelo esta orientado a investigacion (checkpoint RL de un paper); no hay garantias de estabilidad, soporte ni mantenimiento.
- Repositorio grande (16,6 GB): requiere espacio en disco y ancho de banda considerables para su descarga.

## Enlaces

- Hugging Face: https://huggingface.co/yanjunfu/LogT-RL
- Paper (arXiv): https://arxiv.org/abs/2611.19200
- Paper (HF Papers): https://huggingface.co/papers/2611.19200
- Repositorio GitHub: https://github.com/Dynamite321/LogT
- Script de evaluacion: https://github.com/Dynamite321/LogT/blob/main/eval/logt_vllm_inference.py
- Guia de evaluacion: https://github.com/Dynamite321/LogT#step-4-evaluation
- Codigo de sintesis de datos: https://github.com/Dynamite321/LogT/tree/main/data_engine
- Guia de generacion de datos SFT: https://github.com/Dynamite321/LogT#step-1-sft-data-generation
- Space de modelos y datos LogT: https://huggingface.co/spaces/yanjunfu/LogT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
