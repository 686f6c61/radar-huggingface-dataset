# rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F12s_S1_o4-lr5e-6-letter-full_SFT

## Resumen
Este repositorio contiene un ajuste fino (SFT) del modelo Qwen2.5-VL-3B-Instruct, desarrollado originalmente por Alibaba Qwen y publicado en Hugging Face por el usuario rsoohyun213. El modelo base es un modelo multimodal de imagen-texto-a-texto de 3.000 millones de parámetros, y este checkpoint concreto ha sido entrenado con la librería TRL mediante supervisión completa (SFT), según indica la model card. El identificador del run sugiere una especialización en razonamiento espacial ("spatial_reasoning") y en un conjunto de datos con contenido a nivel de letras ("letter"), aunque el autor no documenta estos extremos en detalle.

El modelo resuelve tareas de comprensión de imágenes junto con generación de texto e instrucciones conversacionales. Su relevancia reside en que, al partir de un modelo de 3B con soporte nativo de visión, puede desplegarse en hardware modesto comparado con modelos multimodales de mayor tamaño, y este ajuste fino apunta a una mejora específica sobre el comportamiento del original en la tarea objetivo del autor.

La información disponible es escasa: la model card es la plantilla automática generada por TRL y no detalla licencia, composición del dataset, ni resultados de evaluación. Este ficha documenta lo disponible y marca explícitamente "no disponible" en el resto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto-a-texto), familia Qwen2.5-VL |
| Parametros totales | 3.000 millones (herencia del modelo base Qwen2.5-VL-3B-Instruct) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible en este repo (el modelo base Qwen2.5-VL soporta hasta 128K tokens de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en este repo (el modelo base es multilingue) |
| Licencia | no disponible (la model card indica literalmente "licence: license") |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Tipo de ajuste | SFT (supervised fine-tuning) con TRL |
| Tamano del repo | 37,6 GB |

## Arquitectura y entrenamiento
El modelo parte de la arquitectura Qwen2.5-VL-3B-Instruct, un transformer multimodal con codificador visual capaz de procesar imágenes y texto, con pipeline image-text-to-text. El ajuste se realizó con TRL 1.3.0 sobre Transformers 4.57.6, PyTorch 2.8.0+cu128, Datasets 4.8.5 y Tokenizers 0.22.2. El identificador del run ("v6+s2_exp+s4_exp2+s5_exp1_only_blocks_ver7_tx_F12s_S1_o4_cfalse_g1_lr5e-6_letter@full_SFT") sugiere una tasa de aprendizaje de 5e-6 y un entrenamiento sobre bloques seleccionados, con el nombre del proyecto W&B "spatial_reasoning@SFT-full".

No se documenta el número de tokens de entrenamiento, la composición del dataset, si hubo etapas de RLHF/DPO, ni innovaciones técnicas específicas más allá del propio ajuste SFT. El tamaño del repositorio (37,6 GB) es consistente con pesos en precisión completa o con múltiples componentes del pipeline multimodal.

## Capacidades
- Razonamiento visual y comprensión de imágenes (innato del modelo base Qwen2.5-VL).
- Generación de texto e instrucciones conversacionales en formato de chat.
- Procesamiento de conversaciones multi-turno.
- Capacidad multilingüe heredada del modelo base, aunque no está documentada en este repo.
- Tareas de razonamiento espacial, según el nombre del proyecto de entrenamiento.
- Capacidad de tool calling y de modo "thinking": no documentada en este repo, aunque el modelo base Qwen2.5-VL soporta instrucciones complejas.
- No se documentan capacidades de audio ni otras modalidades adicionales.

## Casos de uso
- Respuesta visual a preguntas (VQA) en aplicaciones de accesibilidad: el modelo puede describir escenas o leer texto en imágenes para asistir a usuarios con discapacidad visual, aprovechando su pipeline image-text-to-text.
- Análisis de documentos escaneados: extracción y comprensión de contenido en imágenes de documentos, útil en procesos de digitalización, dado el posible entrenamiento sobre datos con contenido a nivel de letras.
- Aplicaciones de razonamiento espacial: el nombre del proyecto ("spatial_reasoning") sugiere aplicaciones como soporte a robótica, navegación asistida o interpretación de diagramas y mapas.
- Asistente conversacional multimodal de bajo coste: su tamaño de 3B permite desplegarlo en GPUs consumer para chatbots con entrada de imagen en atención al cliente o soporte técnico.
- Automatización en pipelines de revisión de imágenes: clasificación y análisis de contenido visual en procesos de moderación o control de calidad.
- Prototipado de investigación en visión-lenguaje: por su tamaño reducido, es adecuado para experimentos académicos que requieren iteración rápida con recursos limitados.
- Entrenamiento continuado o fine-tuning adicional: al estar publicado en formato transformers con soporte TRL, sirve como punto de partida para investigaciones de ajuste específico.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada en precisión bf16: alrededor de 6-8 GB de pesos, más overhead de activaciones y codificador visual; aproximadamente 8-12 GB en total.
- En cuantización de 4 bits (si disponible mediante scripts estándar, no documentado en este repo): en torno a 2-4 GB de pesos.
- GPU recomendadas: A100, H100, L40S, RTX 4090 o RTX 3090 para bf16; GPUs de 8-12 GB (RTX 3060 12GB, RTX 4070) para cuantización.
- Cabe en GPU consumer: sí, en GPUs de 12 GB o superiores en bf16; en 8 GB con cuantización.
- Opciones de despliegue: transformers (documentado en el repo); vLLM, llama.cpp, Ollama o TGI son compatibles en teoría con el modelo base, aunque no se documenta su uso específico para este checkpoint.
- Latencia y throughput: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen2.5-VL-3B-Instruct SFT) | 3B | no disponible (128K en base) | si | no disponible | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen2.5-VL-3B-Instruct (base) | 3B | 128K | si | Apache 2.0 (según Qwen) | ampliamente disponible |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | 128K | si | Apache 2.0 (según Qwen) | ampliamente disponible |
| InternVL 2.5 2B | 2B | 32K | si | permisiva (InternML) | Hugging Face |

La principal diferencia de este checkpoint frente al base es el ajuste específico con SFT, pero al no haber benchmarks publicados no se puede cuantificar la mejora ni comparar el rendimiento.

## Limitaciones y advertencias
- Ausencia total de datos de evaluación: no hay benchmarks, por lo que no es posible verificar si el SFT mejora o degrada el rendimiento del modelo base.
- Licencia no especificada: la model card indica "licence: license" sin concretar; para uso comercial es necesario verificar la licencia del modelo base (Qwen2.5-VL-3B-Instruct) y aclarar la del checkpoint.
- Dataset de entrenamiento no documentado: no se conoce la composición ni si introduce sesgos específicos.
- Riesgo de alucinación inherente a los modelos de lenguaje de 3B, especialmente en tareas visuales con detalles finos o texto pequeño en imágenes.
- Idiomas no documentados en este repo: aunque el base es multilingüe, no hay constancia de si el SFT conserva esa cobertura.
- 0 descargas y 0 likes: no hay evidencia de uso o validación por la comunidad.
- La model card contiene un identificador interno de experimento y un enlace a W&B que puede no ser público, lo que limita la reproducibilidad.
- Posible sobreajuste a la tarea "letter" del run, que podría reducir el rendimiento generalista del base.
- El tamaño del repositorio (37,6 GB) es inusualmente grande para un modelo de 3B; conviene revisar qué contiene exactamente antes de descargarlo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F12s_S1_o4-lr5e-6-letter-full_SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- TRL (librería de entrenamiento): https://github.com/huggingface/trl
- Run de Weights & Biases citado en la model card: https://forge.coreweave.com/wandb/joyhyun/spatial_reasoning%40SFT-full/runs/cdu7j42n (acceso posiblemente restringido)
