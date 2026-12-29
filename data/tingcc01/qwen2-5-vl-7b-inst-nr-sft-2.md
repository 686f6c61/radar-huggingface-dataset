# tingcc01/Qwen2.5-VL-7B-Inst-NR-SFT-2

## Resumen

Qwen2.5-VL-7B-Inst-NR-SFT-2 es un ajuste fino completo (full fine-tuning) del modelo multimodal Qwen/Qwen2.5-VL-7B-Instruct, publicado por el usuario tingcc01 en Hugging Face. El modelo resultante conserva la arquitectura Qwen2.5-VL de 7B (8.292.166.656 parámetros en los pesos) y la tarea image-text-to-text, pero ha sido entrenado sobre un conjunto de datos denominado "neg_rationale", presumiblemente orientado a refinar el razonamiento del modelo en escenarios negativos o de rechazo. Se trata de un artefacto experimental de investigación, no de un modelo de producción.

La relevancia de esta ficha es acotada: se trata de un checkpoint recién creado (28 de diciembre de 2026), con 0 descargas y 0 likes, sin model card completada por el autor. Su interés principal para desarrolladores e investigadores es documentar un ejemplo de SFT completo con Llama-Factory sobre la familia Qwen2.5-VL, incluyendo los hiperparámetros exactos empleados, y servir como referencia para reproducir o auditar el proceso.

Al estar construido sobre Qwen2.5-VL-7B-Instruct, hereda las capacidades multimodales del modelo base (visión, OCR, grounding, vídeo, tool calling), aunque el ajuste específico sobre "neg_rationale" puede haber alterado su comportamiento respecto al original. No hay benchmarks publicados que cuantifiquen esa diferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2.5-VL (multimodal vision-language, `qwen2_5_vl`) |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo pesos safetensors de precision completa en el repo; 16.6 GB) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; sin terminos detallados en la model card) |
| Formato de pesos | safetensors (repo de 16.6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-VL-7B-Instruct, un transformer multimodal de la familia Qwen2.5-VL que procesa entradas de imagen y texto para generar texto. Los 8.292.166.656 parámetros de los pesos corresponden al tamaño nominal de 7B del modelo base. El ajuste se realizó con Llama-Factory en modalidad `full` (actualización de todos los pesos, no LoRA ni QLoRA), según las etiquetas del Hub y la model card.

Los hiperparámetros declarados en la model card son: learning rate 1e-05, train_batch_size 4, eval_batch_size 8, gradient_accumulation_steps 16 (tamaño de batch efectivo 64), optimizador AdamW fused con betas (0.9, 0.999) y epsilon 1e-08, scheduler cosine con 10 % de warmup, 3.0 épocas, semilla 123 y entrenamiento distribuido en multi-GPU. El dataset de entrenamiento se denomina "neg_rationale", aunque no se detallan su composición, tamaño ni procedencia. No se reporta uso de RLHF, DPO ni técnicas de decodificación especulativa en la información disponible. Las versiones de framework registradas son Transformers 5.24.1, PyTorch 2.14.1+cu126, Datasets 4.0.0 y Tokenizers 0.23.3.

## Capacidades

- Generación de texto a partir de imágenes y texto (pipeline `image-text-to-text`).
- Capacidades multimodales heredadas de Qwen2.5-VL-7B-Instruct: comprensión de imágenes, OCR, grounding y entrada de vídeo (según el modelo base; no verificado específicamente tras el ajuste).
- Soporte de conversación multi-turno (etiqueta `conversational`).
- Compatibilidad declarada con Text Generation Inference y `endpoints_compatible` del Hub.
- Tool calling y function calling: no documentado en la model card de este checkpoint (heredable del modelo base, pero no confirmado).
- Razonamiento multi-paso y modo "thinking": no documentado para este ajuste.
- Capacidades multilingües: no disponible (el campo de idiomas no está cumplimentado).

## Casos de uso

- Investigación sobre ajuste de razonamiento en escenarios negativos: el checkpoint permite estudiar cómo un SFT completo sobre un dataset "neg_rationale" modifica el comportamiento del modelo base en tareas de rechazo o razonamiento negativo.
- Reproducción de experimentos de SFT con Llama-Factory: los hiperparámetros publicados (lr 1e-05, batch efectivo 64, 3 épocas, semilla 123) permiten replicar el entrenamiento y comparar variantes.
- Evaluación comparativa frente al modelo base: útil para medir el impacto del ajuste sobre benchmarks multimodales de Qwen2.5-VL-7B-Instruct en tareas de imagen-texto.
- Punto de partida para nuevos ajustes: al conservar los pesos completos en safetensors, puede servir como checkpoint intermedio para experimentos posteriores de SFT o DPO.
- Despliegue experimental con TGI: la etiqueta `text-generation-inference` y `endpoints_compatible` permiten cargarlo en infraestructura estándar de inferencia para pruebas internas.
- Auditoría de licencias y trazabilidad: al estar derivado de Qwen2.5-VL-7B-Instruct con licencia "other", sirve como caso de estudio de gestión de licencias en modelos derivados.

## Benchmarks y rendimiento

El model-index del autor declara el nombre "Qwen2.5-VL-7B-Inst-NR-SFT-seed123" con una lista de resultados vacía (`results: []`). No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 16-17 GB solo para pesos, más KV cache y activaciones; en la práctica, 20-24 GB para secuencias cortas.
- Cuantización: el repo solo contiene safetensors de precisión completa; no se han publicado versiones GGUF ni AWQ/GPTQ. Sería necesario cuantizar localmente (por ejemplo, con llama.cpp o AutoAWQ) para reducir requisitos.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia cómoda en fp16; RTX 4090 (24 GB) puede funcionar en fp16 con contexto limitado.
- Consumer GPU: una RTX 4090 de 24 GB es el mínimo práctico en fp16; tarjetas de 16 GB requerirían cuantización a 8 bits o inferior, no disponible en el repo.
- Opciones de despliegue: Transformers, Text Generation Inference (etiqueta `text-generation-inference`), vLLM (compatible con arquitectura qwen2_5_vl, aunque no verificado para este checkpoint). Ollama y llama.cpp requieren conversión previa a GGUF.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tingcc01/Qwen2.5-VL-7B-Inst-NR-SFT-2 | 8.292.166.656 | no disponible | other | Hub (0 descargas) | SFT completo sobre "neg_rationale", sin benchmarks |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B (nominal) | no disponible en esta ficha | licencia Qwen (other) | Hub oficial | Modelo base, ampliamente evaluado |
| Otros fine-tunes de Qwen2.5-VL-7B | variable | no disponible | variable | Hub | no disponible (no se han identificado alternativas concretas en la información proporcionada) |

## Limitaciones y advertencias

- Model card incompleta: el autor indica "More information needed" en descripción, usos previstos, datos de entrenamiento y evaluación; no hay garantías documentadas sobre el comportamiento tras el ajuste.
- Sin benchmarks: no existen métricas que confirmen mejora o degradación respecto al modelo base; el ajuste sobre "neg_rationale" podría degradar capacidades generales (catastrophic forgetting).
- Licencia "other": los términos exactos no están detallados en la model card; al derivar de Qwen2.5-VL-7B-Instruct, deben verificarse las restricciones de la licencia del modelo base antes de cualquier uso comercial.
- Idiomas y contexto: no documentados; no asumir soporte multilingüe ni ventana de contexto específica sin verificar contra el modelo base.
- Riesgo de alucinación: heredado del modelo base y potencialmente modificado por el ajuste; sin evaluación específica.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset "neg_rationale", cuya composición se desconoce.
- Reproducibilidad: se indica semilla 123 y versiones de framework, pero no se publica el dataset ni el script de entrenamiento, lo que limita la replicación exacta.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; es un artefacto experimental sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/tingcc01/Qwen2.5-VL-7B-Inst-NR-SFT-2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Llama-Factory (framework de entrenamiento citado en las etiquetas): no se proporciona enlace en la información disponible
