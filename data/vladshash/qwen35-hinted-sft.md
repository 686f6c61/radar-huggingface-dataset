# VladShash/qwen35-hinted-sft

## Resumen

qwen35-hinted-sft es un ajuste fino completo (full fine-tuning) del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario VladShash y publicado en Hugging Face. El modelo parte de la arquitectura multimodal de Qwen3.5, capaz de procesar entradas de imagen y texto (pipeline image-text-to-text), y ha sido entrenado mediante supervisión fina (SFT) con el framework LLaMA-Factory.

Con 5.174.964.736 parámetros (aproximadamente 5,17 mil millones) y un tamaño de repositorio de 10,4 GB en formato safetensors, el modelo está orientado a tareas conversacionales multimodales. La model card es mínima —generada automáticamente por el Trainer— y no detalla el conjunto de datos de entrenamiento ni los resultados de evaluación.

Su relevancia radica en ser un ejemplo de ajuste fino completo de un modelo multimodal de ~5B parámetros con licencia "other", lo que lo hace interesante para investigadores que quieran reproducir o adaptar el pipeline de SFT sobre Qwen3.5. Sin embargo, la ausencia de documentación y de benchmarks publicados limita su evaluación directa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5 |
| Parámetros totales | 5.174.964.736 (~5,17B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; compatible con cuantización posterior vía herramientas estándar) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-4B, un transformer multimodal diseñado para tareas de imagen-texto-a-texto. Al tratarse de un full fine-tuning, todos los parámetros del modelo base fueron actualizados durante el entrenamiento, no solo adaptadores.

El entrenamiento se realizó con LLaMA-Factory sobre un dataset de SFT no especificado en la model card. Los hiperparámetros registrados son: learning rate de 1e-5, batch size total de 8 (batch size 1 en 8 dispositivos), optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, scheduler coseno con warmup del 5 %, 3 épocas, semilla 42. El entorno utilizó Transformers 5.24.1, PyTorch 2.9.0+cu130, Datasets 4.0.0 y Tokenizers 0.23.3. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno en formato chat.
- Procesamiento de entradas de imagen y texto combinadas (pipeline image-text-to-text).
- Razonamiento y respuesta a instrucciones derivados del modelo base Qwen3.5-4B.
- Capacidades multilingües heredadas del modelo base (no documentadas explícitamente para este ajuste).
- Soporte de tool calling / function calling: no documentado en la model card; depende de lo preservado del modelo base.
- Modo de razonamiento con etiquetas think: no documentado para este ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas.

## Casos de uso

- Asistentes conversacionales multimodales: el modelo puede gestionar diálogos que combinan imágenes y texto, aprovechando su naturaleza image-text-to-text para responder preguntas sobre contenido visual en aplicaciones de atención al cliente o soporte técnico.
- Descripción y análisis de imágenes en flujos de accesibilidad: generación de descripciones textuales de imágenes para usuarios con discapacidad visual, integrado en aplicaciones web o móviles.
- Prototipado de investigación en SFT multimodal: sirve como punto de partida reproducible para investigadores que quieran experimentar con ajuste fino completo sobre Qwen3.5-4B usando LLaMA-Factory.
- Clasificación y extracción de información de documentos con imágenes: procesamiento de capturas, formularios o documentos escaneados para extraer texto estructurado en pipelines de automatización.
- Generación de respuestas en entornos educativos: tutoría interactiva donde el modelo interpreta diagramas o figuras aportadas por el estudiante y responde con explicaciones.
- Evaluación comparativa de técnicas de ajuste: al ser un full fine-tuning con hiperparámetros documentados, puede usarse como baseline frente a variantes con LoRA o QLoRA en experimentos internos.
- Integración en demos de Hugging Face Endpoints: el tag endpoints_compatible indica que puede desplegarse directamente en la infraestructura de Inference Endpoints para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El campo `results` del model-index está vacío y la model card no incluye métricas de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 10-11 GB para los pesos, más overhead de activaciones y KV cache; se recomienda al menos 16 GB.
- VRAM estimada con cuantización a 8 bits: ~6-7 GB; con 4 bits: ~4 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas para fp16: NVIDIA A100 40GB, H100, L40S, o GPUs consumer de gama alta como RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Cabe en GPU consumer: sí, en RTX 4090/3090 con fp16; en GPUs de 8-12 GB mediante cuantización.
- Opciones de despliegue: transformers (librería nativa), vLLM, TGI y llama.cpp/Ollama mediante conversión a GGUF; el tag endpoints_compatible permite despliegue en Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| qwen35-hinted-sft | ~5,17B | No disponible | other | Fine-tuning completo de Qwen3.5-4B, sin benchmarks publicados |
| Qwen/Qwen3.5-4B (base) | ~4B (según nomenclatura) | No disponible | No disponible en esta ficha | Modelo base oficial; referencia directa del ajuste |
| Alternativas multimodales de ~4-5B | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- La model card está generada automáticamente y carece de documentación sobre el dataset de entrenamiento, la composición de datos y los objetivos del ajuste.
- No hay benchmarks publicados, por lo que no es posible verificar la calidad del ajuste frente al modelo base.
- Licencia "other": las condiciones de uso comercial no están claramente especificadas y deben consultarse en el repositorio antes de cualquier despliegue en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje de ~5B parámetros, sin evaluación específica para este ajuste.
- Al ser un full fine-tuning sobre datos no documentados, existe riesgo de degradación de capacidades del modelo base (olvido catastrófico) en tareas no cubiertas por el dataset de SFT.
- La longitud de contexto y los idiomas soportados no están confirmados para este ajuste concreto.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso o validación.
- El tamaño del repositorio (10,4 GB) sugiere pesos en precisión completa; la descarga y el despliegue requieren recursos considerables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VladShash/qwen35-hinted-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Framework de entrenamiento LLaMA-Factory: no se proporciona enlace en la información disponible.
