# rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F12s_v1_o1-lr5e-6-letter-full_SFT

## Resumen

Este repositorio contiene un ajuste fino (SFT) del modelo Qwen2.5-VL-3B-Instruct, desarrollado por el usuario rsoohyun213 a partir del modelo base de Qwen (Alibaba). El modelo resultante mantiene la arquitectura multimodal de visión-lenguaje del original y ha sido entrenado mediante Supervised Fine-Tuning con la librería TRL, orientado aparentemente a tareas de razonamiento espacial, segun se desprende del nombre del proyecto en Weights & Biases ("spatial_reasoning@SFT-full").

Se trata de un modelo de 3.000 millones de parametros aproximadamente (heredados del base, aunque el recuento no está verificado en la ficha) con capacidad de procesar imagen y texto para generar respuestas conversacionales. El interés de esta ficha radica en documentar un fine-tune experimental de bajo perfil, con cero descargas y sin licencia declarada, lo que lo hace poco recomendable para producción sin una evaluación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL, vision-language) |
| Parametros totales | No disponible (recuento sin verificar; el modelo base es de ~3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (solo pesos safetensors en el repo) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un transformer multimodal de la familia Qwen2.5-VL que combina un codificador visual con un decoder de lenguaje para tareas de image-text-to-text. El ajuste se ha realizado mediante Supervised Fine-Tuning (SFT) usando TRL 1.3.0, Transformers 4.57.6, PyTorch 2.8.0+cu128, Datasets 4.8.5 y Tokenizers 0.22.2.

El nombre del experimento ("v6+s2_exp+s4_exp2+s5_exp1_only_blocks_ver7_tx_F12s_v1_o1_cfalse_g1_lr5e-6_letter@full_SFT") sugiere una configuración experimental con learning rate 5e-6, entrenamiento sobre bloques seleccionados y un dataset de "letter" y razonamiento espacial. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El tamaño del repositorio (75,1 GB) es anómalo para un modelo de 3B y sugiere la presencia de checkpoints intermedios o artefactos de entrenamiento adicionales.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline image-text-to-text).
- Comprensión de imágenes y respuesta a preguntas visuales (heredada del base Qwen2.5-VL).
- Razonamiento espacial y tareas de tipo "letter" (segun el nombre del experimento).
- Soporte de conversación con formato de roles (user/assistant).
- Capacidades multilingües: no disponibles (no declaradas).
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking o razonamiento extendido: no disponible.

## Casos de uso

- Evaluación de fine-tunes experimentales: el modelo sirve como caso de estudio para investigar el efecto de SFT con learning rate 5e-6 sobre un base multimodal de 3B, comparando su comportamiento con el Qwen2.5-VL-3B-Instruct original.
- Investigación en razonamiento espacial: dado el nombre del proyecto ("spatial_reasoning"), puede emplearse en experimentos de interpretación de diagramas, mapas o disposiciones espaciales en imágenes.
- Prototipado de asistentes visuales en entornos de laboratorio: con 3B de parámetros es viable ejecutarlo en una GPU consumer para pruebas de concepto de descripción de imágenes y VQA.
- Generación de descripciones de imágenes en pipelines de anotación: el modelo puede etiquetar o describir imágenes en lotes dentro de un flujo de curación de datos.
- Benchmarking de técnicas de SFT: útil para comparar recetas de entrenamiento (bloques congelados, learning rates) frente al modelo base en tareas controladas.
- Docencia y formación: ejemplo práctico de cómo se documenta y publica un fine-tune con TRL, incluyendo el flujo de la model card generada automáticamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Para un modelo de ~3B en precisión bf16 se estiman del orden de 6-8 GB, pero el recuento de parámetros no está verificado y el repo de 75,1 GB contiene artefactos adicionales.
- GPU recomendadas: no especificadas por el autor. Por tamaño del base, cabría en RTX 3090/4090 (24 GB) en bf16 y en GPUs de 8-12 GB con cuantización, aunque no se ofrecen pesos cuantizados.
- Cabe en GPU consumer: previsiblemente sí, en tarjetas de 12 GB o superiores en bf16, sujeto a verificación.
- Opciones de despliegue: transformers (pipeline image-text-to-text), text-generation-inference (tag endpoints_compatible). No hay GGUF ni soporte declarado para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este fine-tune (rsoohyun213) | ~3B (sin verificar) | No disponible | No disponible | 0 descargas, 0 likes |
| Qwen2.5-VL-3B-Instruct (base) | ~3B | No disponible en esta ficha | Apache-2.0 (segun el base original) | Ampliamente usado |
| Qwen2.5-VL-7B-Instruct | ~7B | No disponible en esta ficha | Apache-2.0 (segun el base original) | Ampliamente usado |

La comparativa se limita al modelo base y su variante de 7B, ya que no se dispone de datos de rendimiento del fine-tune para contrastar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no declarada de forma explícita: la model card indica "licence: license" sin especificar términos, lo que impide confirmar el uso comercial.
- Cero descargas y cero likes: no hay evidencia de validación por la comunidad.
- Ausencia total de benchmarks: no se puede afirmar que el fine-tune mejore al base en ninguna tarea.
- El nombre del experimento sugiere una configuración muy específica y posiblemente sobreajustada a un dataset concreto ("letter", "spatial_reasoning").
- Tamaño del repositorio (75,1 GB) desproporcionado para 3B: probablemente incluye checkpoints intermedios; conviene revisar los archivos antes de descargar.
- Riesgo de alucinación inherente a modelos de 3B, especialmente en tareas visuales complejas.
- Idiomas y contexto no declarados: no se puede garantizar cobertura multilingüe ni ventanas largas.
- El pipeline de ejemplo de la model card usa `model="None"`, lo que indica que la plantilla no fue completada por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F12s_v1_o1-lr5e-6-letter-full_SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- TRL: https://github.com/huggingface/trl
- Run de entrenamiento en Weights & Biases: https://forge.coreweave.com/wandb/joyhyun/spatial_reasoning%40SFT-full/runs/ggtjdhe2
