# zhoushengzs/Qwen3-VL-8b-sft-clean-grpo

## Resumen

Qwen3-VL-8b-sft-clean-grpo es un ajuste fino del modelo multimodal Qwen3-VL de 8B, publicado por el usuario zhoushengzs en Hugging Face. El modelo está orientado a tareas de búsqueda visual (visual search), un dominio en el que el sistema debe localizar un objeto concreto dentro de una imagen a partir de una descripción textual. La versión publicada corresponde al paso 124 de un entrenamiento con GRPO (Group Relative Policy Optimization) partiendo de un checkpoint SFT previo denominado Qwen3-VL-8B-VSA-SFT-v6-step287.

La relevancia de esta ficha radica en que documenta un experimento reproducible de post-entrenamiento con refuerzo sobre un VLM de 8B, con métricas declaradas por el autor (31,75 % de pass@1 sobre 882 preguntas de validación). Se trata de un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, y sin licencia, idiomas ni pipeline declarados en los metadatos del Hub. El repositorio ocupa 17,5 GB e incluye pesos en BF16, tokenizer, chat template y procesador de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal vision-language) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL, un transformer multimodal que combina un codificador de visión con un modelo de lenguaje, tal como indican los tags `qwen3_vl` y `qwen3-vl` y la presencia de un procesador de visión en el repositorio. El autor no detalla la configuración interna (número de capas, dimensión oculta, mecanismo de atención) ni la longitud de contexto efectiva.

El entrenamiento se estructura en dos fases: primero un ajuste supervisado (SFT) del checkpoint `Qwen3-VL-8B-VSA-SFT-v6-step287`, y después un refinamiento con Outcome-GRPO, un esquema de aprendizaje por refuerzo que optimiza la recompensa basada en el resultado final de la tarea en lugar de en el proceso. El checkpoint publicado es el actor final en BF16 tras 124 pasos de GRPO. No se especifican el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas adicionales de alineación.

## Capacidades

- Generación de texto multimodal a partir de imágenes y consignas textuales.
- Búsqueda visual (visual search): localización de objetos o regiones en imágenes según una descripción.
- Razonamiento guiado por recompensa de resultado, fruto del entrenamiento con GRPO.
- Integración con el ecosistema Transformers (tokenizer, chat template y vision processor incluidos).
- Capacidades de tool calling, agentes, matemáticas o audio: no disponibles en la información proporcionada.

## Casos de uso

- Búsqueda visual en catálogos de comercio electrónico: el modelo puede localizar un producto concreto en una imagen de estantería o escaparate a partir de una descripción textual, aprovechando su especialización en visual search.
- Análisis de inventario en almacenes: localización de referencias específicas en fotografías de estanterías o palés para tareas de auditoría visual.
- Moderación y revisión de contenido visual: identificación de objetos o elementos descritos en una imagen para flujos de control de calidad.
- Asistentes de accesibilidad: descripción y localización de objetos en escenas para usuarios que necesitan orientación visual.
- Automatización de etiquetado de datasets de visión: generación y verificación de anotaciones de regiones a partir de descripciones textuales.
- Investigación en alineación con RL: el modelo sirve como referencia reproducible para estudiar el efecto de Outcome-GRPO sobre tareas de grounding visual en un VLM de 8B.

## Benchmarks y rendimiento

El autor declara un único resultado de evaluación en la model card: 280 respuestas correctas sobre 882 preguntas de validación, lo que equivale a un 31,75 % de pass@1. No se proporcionan resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ni comparativas con otros modelos.

| Metrica | Valor |
|---|---|
| Validación (882 preguntas) | 280 correctas |
| Pass@1 | 31,75 % |

## Requisitos de hardware

- Pesos publicados en BF16 con 8.767.123.696 parámetros: el repositorio ocupa 17,5 GB, por lo que se requiere aproximadamente 17-19 GB de VRAM solo para cargar los pesos en BF16.
- En GPUs de consumo: cabe en tarjetas con 24 GB o más (por ejemplo RTX 3090, RTX 4090); en tarjetas de 16 GB sería necesario cuantizar, y no se ofrecen versiones cuantizadas en el repositorio.
- GPUs orientadas a centro de datos recomendadas por capacidad: A100 40 GB, H100 o L40S, con margen para el codificador de visión y el contexto.
- Opciones de despliegue: Transformers con PyTorch (indicado en la model card). La compatibilidad con vLLM, llama.cpp, TGI u Ollama no está documentada; al ser un modelo multimodal y no existir GGUF ni AWQ/GPTQ publicados, el despliegue directo esperado es vía Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento declarado |
|---|---|---|---|---|---|
| Qwen3-VL-8b-sft-clean-grpo | 8,77 B | no disponible | no disponible | Hugging Face (0 descargas) | 31,75 % pass@1 en validación propia (882 preguntas) |
| Qwen3-VL base de 8B | ~8 B | no disponible | no disponible en la fuente | modelo upstream de la misma familia | no disponible |
| Qwen3-VL-8B-VSA-SFT-v6-step287 | no disponible | no disponible | no disponible | Hugging Face (checkpoint previo del propio autor) | no disponible |

Alternativas externas de la misma categoría (por ejemplo Gemini o Llama 3.2 Vision) no se comparan aquí porque la información proporcionada no aporta datos de contexto, licencia ni benchmarks que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia no declarada: al no figurar licencia en los metadatos ni en la model card, no es posible verificar los términos de uso comercial ni de redistribución. Antes de cualquier uso en producción debe consultarse con el autor.
- Modelo experimental de nicho: 0 descargas y 0 likes, sin pipeline declarado en el Hub, lo que sugiere un artefacto de investigación más que un modelo listo para producción.
- Rendimiento limitado: el 31,75 % de pass@1 indica que aproximadamente dos tercios de las preguntas de validación se responden incorrectamente; no es adecuado para tareas críticas sin verificación humana.
- Riesgo de alucinación: como todo VLM entrenado con RL sobre recompensas de resultado, puede producir descripciones o localizaciones plausibles pero incorrectas; conviene validar las salidas.
- Idiomas y contexto no documentados: no se puede garantizar soporte multilingüe ni inferir la ventana de contexto más allá de lo que fije el modelo base.
- Ausencia de versiones cuantizadas: el despliegue en entornos con menos de 24 GB de VRAM requiere cuantizar manualmente y no hay datos sobre la degradación esperada.
- Dependencia del checkpoint previo y de la configuración de GRPO: la reproducibilidad depende de que el checkpoint SFT y la receta de entrenamiento sigan disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/zhoushengzs/Qwen3-VL-8b-sft-clean-grpo
- Checkpoint SFT previo: https://huggingface.co/zhoushengzs/Qwen3-VL-8B-VSA-SFT-v6-step287
- Repositorio de Transformers mencionado en la model card: https://github.com/huggingface/transformers
