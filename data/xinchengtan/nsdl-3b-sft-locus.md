# XinchengTan/nsdl-3b-sft-locus

## Resumen

NSDL 3B (SFT), LOCUS es un checkpoint de investigación publicado por Xincheng Tan, Ke Wang, Yining Di y Minfeng Zhu como parte del artículo "NSDL: Neuro-Symbolic Division of Labor for Multi-Robot Task Planning" (arXiv:2611.16671). Se trata de un ajuste fino supervisado (SFT) del modelo vision-lenguaje Qwen2.5-VL-3B-Instruct, orientado específicamente a la planificación de tareas en entornos multi-robot. El modelo combina percepción visual y razonamiento simbólico para descomponer objetivos de alto nivel en secuencias de acciones ejecutables por distintos robots.

El checkpoint se ha entrenado sobre el split de entrenamiento del conjunto de datos LOCUS, con la entrada visual limitada a 524288 píxeles y semilla 1234. Los pesos se almacenan en bfloat16, que es el tipo de dato que emplea el cargador de evaluación del repositorio oficial. Con 4.065.787.904 parámetros totales y un tamaño de repositorio de 8,1 GB, el modelo hereda la arquitectura Qwen2.5-VL (transformer multimodal con vision encoder) y se distribuye bajo la licencia Qwen Research, de uso exclusivamente no comercial.

Su relevancia radica en que ejemplifica la aplicación de modelos vision-lenguaje de tamaño pequeño (3B) a dominios de robótica y planificación simbólica, un área donde tradicionalmente se emplean pipelines especializados. El modelo está pensado para reproducir la fila "Table II: NSDL 3B (SFT)" del artículo, por lo que su uso previsto es la evaluación académica dentro del ecosistema NSDL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen2.5-VL (vision encoder + LLM decoder) |
| Parametros totales | 4.065.787.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License (qwen-research, uso no comercial) |
| Formato de pesos | safetensors (bfloat16, dos shards) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un transformer multimodal que combina un codificador visual con un decodificador de lenguaje. Sobre esta base se aplica un ajuste fino supervisado (SFT) sobre el split de entrenamiento del dataset LOCUS, con la entrada de imagen limitada a 524288 píxeles y semilla 1234. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO adicionales.

La innovación principal no reside en la arquitectura del modelo en sí, sino en el marco NSDL (Neuro-Symbolic Division of Labor) en el que se inserta: el modelo actúa como componente neuronal de un sistema híbrido que combina razonamiento neuronal con planificación simbólica para repartir tareas entre múltiples robots. El checkpoint está diseñado para ejecutarse con el código del repositorio oficial (`nsdl/` y `scripts/eval_lnsdl_agentic_viki_l2.py`), y los flags de evaluación se describen en el README de dicho repositorio.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de entradas imagen-texto.
- Planificación de tareas multi-robot: descomposición de objetivos en secuencias de acciones asignables a distintos agentes.
- Comprensión de imágenes (pipeline image-text-to-text) heredada de Qwen2.5-VL-3B-Instruct.
- Razonamiento agéntico multi-paso en el contexto del marco NSDL, tal como se evalúa en el script `eval_lnsdl_agentic_viki_l2.py`.
- Conversación multi-turno (tag `conversational` en el repositorio).
- Soporte de tool calling / function calling: no documentado explícitamente en la información disponible.
- Capacidades multilingües: no documentadas en la información disponible.
- Modo thinking, visión, audio u otras capacidades especiales: no documentadas más allá de la entrada visual.

## Casos de uso

- Planificación de tareas en flotas de robots: el modelo recibe una descripción visual del entorno y un objetivo de alto nivel, y genera un plan descompuesto que el componente simbólico de NSDL traduce en acciones por robot.
- Reproducción de resultados académicos: sirve para replicar la fila "Table II: NSDL 3B (SFT)" del artículo arXiv:2611.16671 usando el script de evaluación oficial.
- Investigación en neuro-simbólico: permite estudiar cómo un VLM de 3B se comporta como componente neuronal dentro de un pipeline híbrido de planificación.
- Evaluación de división del trabajo multi-agente: útil para experimentar con asignación de subtareas entre robots en entornos simulados descritos por imágenes.
- Prototipado en robótica de laboratorio: al caber en una GPU de consumo por su tamaño de 3B en bfloat16 (aproximadamente 8 GB de pesos), permite iterar en entornos de investigación con recursos limitados.
- Generación de instrucciones paso a paso a partir de observaciones visuales: el modelo puede describir secuencias de acciones condicionadas a la escena capturada, aprovechando su naturaleza image-text-to-text.
- Base para ajustes posteriores: al ser un SFT sobre Qwen2.5-VL-3B-Instruct, puede servir como punto de partida para otros dominios de planificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la Tabla II del artículo arXiv:2611.16671 para los resultados de evaluación del checkpoint, pero dichos valores no se incluyen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8 GB solo para pesos, más memoria para el vision encoder, activaciones y caché KV; en la práctica se recomienda al menos 12-16 GB.
- GPU recomendadas: A100, H100 o L40S para evaluación a escala; RTX 4090 (24 GB) para inferencia en bfloat16.
- GPU de consumo: cabe en RTX 4090 y potencialmente en GPUs de 16 GB con cuantización, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers (librería indicada en el repositorio), con soporte de text-generation-inference y endpoints_compatible según los tags. El código oficial de evaluación está en el repositorio NSDL.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NSDL 3B (SFT), LOCUS | 4.065.787.904 | no disponible | Qwen Research (no comercial) | Hugging Face, 37 descargas |
| Qwen2.5-VL-3B-Instruct (base) | ~3B | no disponible en esta ficha | Qwen Research | Hugging Face, ampliamente usado |
| Otros VLM de ~3B para robótica | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas específicas de planificación multi-robot no está disponible en la información proporcionada. El referente más inmediato es el modelo base Qwen2.5-VL-3B-Instruct, del que NSDL hereda arquitectura y licencia, diferenciándose por el ajuste fino SFT sobre LOCUS y su orientación a planificación neuro-simbólica.

## Limitaciones y advertencias

- Licencia Qwen Research: uso exclusivamente no comercial; cualquier despliegue en producción comercial requiere autorización adicional del titular de la licencia del modelo base.
- Modelo de investigación: publicado como checkpoint para reproducir resultados de un artículo, no como modelo listo para producción.
- Dependencia del código oficial: la model card indica que debe cargarse y ejecutarse con el repositorio NSDL; el uso fuera de ese pipeline no está validado.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe adecuado.
- Riesgo de alucinación: inherente a los modelos generativos; en planificación robótica, un plan incorrecto puede traducirse en acciones erróneas.
- Sesgos: no documentados en la información disponible; al derivar de Qwen2.5-VL, puede heredar sesgos del modelo base y del dataset LOCUS.
- Longitud de contexto no documentada: limita la planificación de tareas con historiales largos o muchas observaciones visuales.
- Entrada visual limitada a 524288 píxeles durante el entrenamiento: imágenes de mayor resolución pueden degradar el rendimiento.
- Baja adopción (37 descargas, 0 likes): escasa validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XinchengTan/nsdl-3b-sft-locus
- Artículo arXiv: https://arxiv.org/abs/2611.16671
- Repositorio de código NSDL: https://github.com/Xincheng-Tan/NSDL
- Modelo base Qwen2.5-VL-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE
