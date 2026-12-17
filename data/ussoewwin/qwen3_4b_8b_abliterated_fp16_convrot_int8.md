# ussoewwin/qwen3_4b_8b_abliterated_fp16_convrot_int8

## Resumen

Repositorio de lanzamiento unificado creado por el usuario `ussoewwin` que reúne en un solo lugar seis archivos `.safetensors` de un solo fichero con variantes "abliterated" (vectores de seguridad eliminados) de la familia Qwen3: modelos de texto puro Qwen3 4B y 8B, y modelos multimodales visión-lenguaje Qwen3-VL 4B en versiones Thinking e Instruct. Todos derivan de las versiones abliterated publicadas por `huihui-ai`, que a su vez parten de las arquitecturas base de Qwen Team bajo licencia Apache 2.0.

El interés técnico principal es que el repositorio distribuye los pesos en dos formatos: FP16 de un solo archivo y una cuantización INT8 propietaria denominada HSWQ ConvRot (Hybrid-Sensitivity-Weighted-Quantization), que reduce aproximadamente a la mitad el tamaño de los checkpoints (por ejemplo, de ~8,04 GB a ~4,37 GB en Qwen3 4B). El repositorio completo ocupa 99,5 GB y está pensado para su uso en transformers y en ComfyUI mediante un nodo cargador específico.

Se trata de un proyecto comunitario de terceros, no oficial de Qwen ni de huihui-ai, orientado a flujos de generación sin filtros de contenido y a la integración de encoders de texto cuantizados en pipelines de imagen y vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3 y Qwen3-VL, con torre de visión en las variantes VL) |
| Parametros totales | 4B (variantes Qwen3 4B y Qwen3-VL 4B) y 8B (variante Qwen3 8B) |
| Parametros activos | No aplica (modelos densos, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP16 (single-file safetensors) y HSWQ ConvRot INT8 (cuantizacion INT8 tensorwise) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos); las herramientas de cuantizacion HSWQ son AGPL-3.0 |
| Formato de pesos | Safetensors de un solo archivo (.safetensors) |

## Arquitectura y entrenamiento

Los modelos base son la familia Qwen3 de Qwen Team en configuraciones densas de 4B y 8B, junto con Qwen3-VL 4B (arquitectura de vision-lenguaje con torre visual) en variantes Thinking e Instruct. Sobre esas arquitecturas, `huihui-ai` aplicó la técnica de "abliteration", que elimina o proyecta fuera los vectores de dirección asociados al rechazo de contenido, produciendo modelos sin los filtros de seguridad habituales del modelo original.

El repositorio no entrena modelos nuevos: empaqueta los pesos en ficheros únicos y genera versiones cuantizadas con HSWQ ConvRot, un esquema de cuantización INT8 ponderado por sensibilidad híbrida que asigna precisión según la sensibilidad de cada tensor. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, ya que dependen íntegramente de los modelos upstream de Qwen3 y huihui-ai.

## Capacidades

- Generación de texto conversacional en castellano y otros idiomas (idiomas exactos no disponibles).
- Razonamiento y matemáticas en los modelos Qwen3 base.
- Generación de código y soporte de tool calling / function calling (heredado de Qwen3).
- Capacidades multimodales de visión-lenguaje en las variantes Qwen3-VL 4B (comprensión de imágenes).
- Modo de razonamiento extendido en la variante VL-4B-Thinking (con etiquetas think en la plantilla de chat).
- Comportamiento sin filtros de seguridad ("uncensored") al haberse aplicado abliteration.
- Ejecución cuantizada INT8 compatible con el nodo cargador de ComfyUI para encoders de texto y modelos VL.

## Casos de uso

- Generación de texto en local sin censura: los modelos Qwen3 4B/8B abliterated permiten ejecutar conversaciones y redacción creativa en hardware de consumo, evitando rechazos en contenidos sensibles o de ficción.
- Investigación sobre seguridad y alineamiento: servirían como referencia para estudiar el efecto de la abliteration y comparar el comportamiento del modelo con y sin vectores de rechazo.
- Encoders de texto cuantizados en ComfyUI: los checkpoints HSWQ ConvRot INT8 de Qwen3-VL 4B pueden cargarse con el nodo HSWQ Loader para prompt engineering y comprensión de imágenes en flujos de generación visual.
- Análisis de imágenes en pipelines de visión-lenguaje: la variante VL-4B-Instruct puede describir, etiquetar o responder preguntas sobre imágenes en aplicaciones de moderación o catalogación.
- Asistentes con razonamiento paso a paso: la variante VL-4B-Thinking permite resolver problemas multimodales o de razonamiento complejo con trazas de pensamiento.
- Despliegue en entornos con VRAM limitada: las versiones INT8 (~4,37 GB para 4B, ~5,15-5,31 GB para VL) caben en GPUs de 8-12 GB, facilitando la inferencia local en estaciones de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (FP16): ~8 GB para Qwen3 4B, ~16 GB para Qwen3 8B, ~9 GB para Qwen3-VL 4B.
- VRAM estimada para inferencia (HSWQ ConvRot INT8): ~4,4 GB para Qwen3 4B, ~5,2-5,3 GB para Qwen3-VL 4B.
- GPU recomendadas: A100, H100 o L40S para FP16 de 8B; RTX 4090 (24 GB) para cualquier variante en FP16; RTX 3060/4060 Ti (8-12 GB) para las versiones INT8.
- Cabe en GPU de consumo: sí, las variantes INT8 de 4B y VL-4B caben en GPUs de 8 GB; las FP16 de 4B requieren al menos 10-12 GB.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), ComfyUI mediante el nodo HSWQ Loader; vLLM, llama.cpp, Ollama y TGI no están mencionados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (Qwen3 abliterated FP16/INT8) | 4B / 8B | No disponible | Safetensors single-file | Apache 2.0 (pesos) | Hugging Face |
| huihui-ai/Qwen3-4B-abliterated (upstream) | 4B | No disponible | Safetensors estándar | Apache 2.0 | Hugging Face |
| huihui-ai/Qwen3-8B-abliterated (upstream) | 8B | No disponible | Safetensors estándar | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (base oficial) | 4B | No disponible | Safetensors | Apache 2.0 | Hugging Face |

La diferencia principal frente a los upstream es el empaquetado en un solo archivo y la cuantización INT8 propietaria; frente al Qwen3 oficial, la ausencia de filtros de seguridad.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, ilegal o sesgado sin advertencia; no es adecuado para producción orientada al público general sin moderación adicional.
- Riesgo de alucinación propio de modelos de 4B-8B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- No se dispone de información sobre idiomas soportados ni longitud de contexto; no se debe asumir el contexto completo de Qwen3 sin verificar.
- La cuantización HSWQ ConvRot INT8 es una técnica propietaria del autor; su calidad frente a FP16 no está documentada con benchmarks.
- Las herramientas de cuantización HSWQ están bajo AGPL-3.0, lo que puede afectar a la distribución de código derivado.
- El repositorio es de terceros (ussoewwin) y no oficial; la integridad de los pesos depende de la auditoría de backdoors referenciada por el autor, no verificada de forma independiente.
- El tamaño del repositorio (99,5 GB) y los ficheros de un solo archivo pueden complicar la descarga y el uso en entornos con poca memoria.
- No se han publicado benchmarks ni evaluaciones de rendimiento en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ussoewwin/qwen3_4b_8b_abliterated_fp16_convrot_int8
- Framework HSWQ: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization
- Loader ComfyUI: https://github.com/ussoewwin/ComfyUI-HSWQ-Loader-and-Tools
- Auditoría de backdoors: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization/blob/main/md/backdoor/Backdoor_Audit_Verdicts.md
- Upstream Qwen3 4B abliterated: https://huggingface.co/huihui-ai/Qwen3-4B-abliterated
- Upstream Qwen3 8B abliterated: https://huggingface.co/huihui-ai/Qwen3-8B-abliterated
- Upstream Qwen3-VL 4B Thinking abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3-VL-4B-Thinking-abliterated
- Upstream Qwen3-VL 4B Instruct abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3-VL-4B-Instruct-abliterated
