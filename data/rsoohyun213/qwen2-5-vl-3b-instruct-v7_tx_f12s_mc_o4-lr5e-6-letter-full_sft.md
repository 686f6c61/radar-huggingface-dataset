# rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F12s_mc_o4-lr5e-6-letter-full_SFT

## Resumen

Este repositorio contiene un ajuste fino (SFT) del modelo Qwen2.5-VL-3B-Instruct, un modelo multimodal de Qwen que acepta imagen y texto como entrada y genera texto. El ajuste lo publica el usuario rsoohyun213 y se ha entrenado con la librería TRL de Hugging Face sobre el modelo base oficial de Qwen. El identificador interno del experimento sugiere un trabajo de razonamiento espacial (el nombre del proyecto en Weights & Biases es "spatial_reasoning@SFT-full"), con modificaciones sobre bloques concretos del modelo y una tasa de aprendizaje de 5e-6.

El modelo resuelve tareas de razonamiento visual y generación de texto condicionada por imágenes, partiendo de la arquitectura Qwen2.5-VL de 3.000 millones de parámetros. Su relevancia es limitada: se trata de un experimento de investigación personal con 0 descargas y 0 likes en el momento de la consulta, sin model card detallada, sin licencia declarada de forma explícita (la etiqueta `licence: license` no especifica términos) y sin resultados de evaluación publicados. El tamaño del repositorio (30,0 GB) es desproporcionado frente a los 3.000 millones de parámetros del modelo base, lo que sugiere la presencia de múltiples checkpoints o artefactos de entrenamiento además de los pesos finales.

Para evaluar este modelo en producción conviene remitirse al modelo base Qwen2.5-VL-3B-Instruct, cuyas especificaciones oficiales sí están documentadas; este repositorio solo aporta el ajuste SFT concreto y su trazabilidad de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer multimodal vision-language) segun el campo `model_type` = `qwen2_5_vl` |
| Parametros totales | 3.000 millones (segun el nombre del modelo base, Qwen2.5-VL-3B-Instruct); recuento exacto no verificado en este repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponibles (campo de idiomas vacio en la ficha de Hugging Face) |
| Licencia | No disponible (la model card incluye `licence: license` sin especificar terminos; no se declara licencia en los metadatos de la ficha) |
| Formato de pesos | safetensors (etiqueta de la ficha); libreria transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2.5-VL, un transformer multimodal de tipo vision-language que procesa pares imagen-texto y produce texto. El campo `model_type` de la ficha es `qwen2_5_vl`, y el pipeline declarado es `image-text-to-text`. No se dispone de detalles adicionales sobre la configuración exacta de capas, cabezas de atención o resolución de imagen en este repositorio.

El entrenamiento se realizó mediante SFT (supervised fine-tuning) con TRL 1.3.0, Transformers 4.57.6, PyTorch 2.8.0+cu128, Datasets 4.8.5 y Tokenizers 0.22.2. El nombre interno del experimento (`v6+s2_exp+s4_exp2+s5_exp1_only_blocks_ver7_tx_F12s_mc_o4_cfalse_g1_lr5e-6_letter@full_SFT`) indica una tasa de aprendizaje de 5e-6, un ajuste limitado a determinados bloques ("only_blocks") y varias fases o experimentos previos (s2_exp, s4_exp2, s5_exp1). El enlace de seguimiento en Weights & Biases apunta a un proyecto denominado "spatial_reasoning@SFT-full". No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases posteriores de RLHF o DPO; la model card solo confirma SFT.

## Capacidades

- Generación de texto condicionada por imágenes (pipeline `image-text-to-text`).
- Conversación multi-turno en formato chat (etiqueta `conversational` en la ficha).
- Razonamiento visual y espacial, segun el nombre del proyecto de entrenamiento ("spatial_reasoning").
- Integración con el ecosistema transformers y Text Generation Inference (etiquetas `text-generation-inference` y `endpoints_compatible`).
- Soporte de tool calling, agentes, matemáticas, código o modo thinking: no disponible en la informacion proporcionada para este ajuste concreto.

## Casos de uso

- **Evaluación de investigación en razonamiento espacial**: el modelo se entrenó en el proyecto "spatial_reasoning", por lo que su uso más directo es reproducir o comparar experimentos de razonamiento visual-espacial frente al modelo base Qwen2.5-VL-3B-Instruct.
- **Prototipado de asistentes visuales en local**: al tratarse de un modelo de 3.000 millones de parámetros, puede cargarse en una GPU de consumo para probar pipelines de preguntas y respuestas sobre imágenes con la API de transformers.
- **Generación de descripciones o respuestas sobre imágenes en entornos de desarrollo**: el pipeline `image-text-to-text` permite integrarlo en scripts de análisis de imágenes para tareas exploratorias, siempre que se valide su calidad frente al modelo base.
- **Punto de partida para nuevos ajustes SFT**: el repositorio documenta la receta de entrenamiento (TRL 1.3.0, lr 5e-6, ajuste de bloques concretos), lo que lo convierte en referencia para replicar el proceso en otros dominios visuales.
- **Despliegue con Text Generation Inference**: la etiqueta `endpoints_compatible` indica compatibilidad con TGI, lo que permite servirlo como endpoint HTTP en infraestructura propia para pruebas internas.
- **Comparación de checkpoints de una misma línea experimental**: el nombre del modelo enumera varias fases (v6, s2_exp, s4_exp2, s5_exp1), útil para analizar el efecto de cada etapa de entrenamiento sobre el rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la informacion proporcionada. Como referencia general del modelo base de 3.000 millones de parámetros, la inferencia en precisión completa requiere del orden de 6-8 GB de VRAM, y en cuantización de 4 bits del orden de 2-3 GB; estos valores no están verificados en este repositorio y deben confirmarse con el modelo base oficial.
- **GPU recomendadas**: no disponible en la informacion proporcionada. Por el tamaño del modelo base, una RTX 4090 o una A100/H100 serían suficientes, pero no hay datos específicos de este ajuste.
- **Cabe en consumer GPU**: previsiblemente sí, dado el tamaño del modelo base, pero no se confirma en la informacion proporcionada.
- **Opciones de despliegue**: transformers (librería declarada) y Text Generation Inference (etiqueta `text-generation-inference`). No se mencionan llama.cpp, Ollama ni vLLM.
- **Latencia y throughput**: no disponible en la informacion proporcionada.
- **Tamaño del repositorio**: 30,0 GB, lo que excede ampliamente el tamaño esperado de los pesos de un modelo de 3.000 millones de parámetros e indica artefactos de entrenamiento adicionales; conviene revisar el contenido antes de descargarlo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F12s_mc_o4-lr5e-6-letter-full_SFT | 3.000 millones (segun base) | No disponible | Sin benchmarks publicados | No disponible | 0 descargas, 0 likes |
| Qwen/Qwen2.5-VL-3B-Instruct (modelo base) | 3.000 millones | No disponible en esta informacion | No disponible en esta informacion | No disponible en esta informacion | Modelo oficial de Qwen, ampliamente usado |
| Otras alternativas de vision-language de ~3B | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación sólida es con su modelo base: este repositorio es un ajuste SFT de Qwen/Qwen2.5-VL-3B-Instruct y, al no publicar evaluaciones, no puede afirmarse que mejore al base en ninguna tarea concreta.

## Limitaciones y advertencias

- **Sin evaluación publicada**: no hay benchmarks ni comparaciones frente al modelo base, por lo que no se puede verificar que el ajuste SFT mejore el rendimiento.
- **Licencia ambigua**: la ficha no declara licencia y la model card incluye `licence: license` sin términos; no se puede asumir uso comercial sin consultar la licencia del modelo base Qwen2.5-VL-3B-Instruct y contactar con el autor.
- **Idiomas no declarados**: el campo de idiomas está vacío, por lo que no se garantiza cobertura multilingüe en el ajuste.
- **Riesgo de alucinación**: inherente a los modelos generativos multimodales; sin evaluación no se conoce su tasa de error en tareas visuales.
- **Repositorio de 30,0 GB**: el tamaño excede lo esperado para los pesos de un modelo de 3.000 millones de parámetros; revisar los archivos antes de descargar para evitar consumir espacio innecesario.
- **Uso experimental**: con 0 descargas y 0 likes y una model card escueta, es un experimento de investigación personal sin señales de validación comunitaria; no recomendado para producción sin pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F12s_mc_o4-lr5e-6-letter-full_SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Repositorio de TRL: https://github.com/huggingface/trl
- Seguimiento del entrenamiento en Weights & Biases: https://forge.coreweave.com/wandb/joyhyun/spatial_reasoning%40SFT-full/runs/8ecwplz3
