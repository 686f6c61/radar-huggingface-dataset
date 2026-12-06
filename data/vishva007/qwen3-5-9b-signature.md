# Vishva007/Qwen3.5-9B-Signature

## Resumen
Qwen3.5-9B-Signature es un ajuste fino (fine-tuning) del modelo vision-language Qwen3.5-9B de Alibaba Qwen, especializado en deteccion y verificacion de firmas en documentos. Lo desarrolla el usuario Vishva007 y la organizacion OpenTensorLab, y resuelve un problema concreto de automatizacion documental: localizar firmas manuscritas en formularios, atribuirlas a un rol (Director, Secretario, Solicitante, Apoderado) y devolver coordenadas normalizadas en un JSON validado con Pydantic.

El modelo parte de una arquitectura transformer multimodal con 9.653.104.368 parametros totales (unos 9,65 mil millones) y se distribuye en safetensors con un repositorio de 19,3 GB en BF16. Se entreno con Unsloth sobre el dataset OpenTensorLab/signature-detection-sft y esta pensado para integrarse en pipelines de document AI que necesitan salidas estructuradas y deterministas, no texto libre.

Su relevancia actual radica en que cubre cuatro tareas complementarias (grounding positivo, rechazo de falsos positivos, descubrimiento abierto de firmas y VQA documental) con un unico esquema de salida, lo que simplifica el despliegue en produccion con vLLM y permite servir el adaptador LoRA o los pesos fusionados indistintamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), base Qwen3.5 |
| Parametros totales | 9.653.104.368 (9,65 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio usa `--max-model-len 16384` |
| Tipos de cuantizacion | BF16 (fusionado), W4A16 (GPTQ/AutoRound), adaptador LoRA (r=16, alpha=16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; libreria transformers; compatible con vLLM |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Qwen3.5-9B, un transformer multimodal que procesa entradas de imagen y texto (pipeline `image-text-to-text`). Sobre esa base se aplico un ajuste fino con Unsloth, generando tres artefactos: pesos fusionados en BF16, una version cuantizada W4A16 para servicio de alto rendimiento y un adaptador LoRA de rango 16. El adaptador del 9B usa `alpha=16`, mientras que el del 4B usa `alpha=32`, segun la tabla de artefactos de la model card.

El entrenamiento se realizo sobre el dataset `OpenTensorLab/signature-detection-sft` y cubre cuatro tareas: grounding positivo (verificar si un rol ha firmado y devolver su bounding box), hard-negative grounding (devolver `is_present: false` cuando el rol no aparece), descubrimiento abierto (localizar todas las firmas de la pagina con su rol) y VQA documental (contar firmas e inventariar roles). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. La innovacion destacable es la salida estrictamente estructurada conforme a un esquema Pydantic fijo, con coordenadas `[x1, y1, x2, y2]` normalizadas a `[0, 1000]` sobre la imagen en orientacion vertical (upright).

## Capacidades
- Deteccion de firmas con localizacion espacial: devuelve bounding boxes normalizadas a `[0, 1000]` para cada firma encontrada.
- Atribucion de rol: asocia cada firma a etiquetas como Director, Secretary, Applicant o Authorized Signatory.
- Rechazo de falsos positivos: responde `"is_present": false` y `"signatures": []` ante roles plausibles pero ausentes en la pagina.
- Descubrimiento abierto: localiza todas las firmas de un documento sin consulta de rol previa.
- VQA documental: responde preguntas sobre numero de firmas e inventario de roles firmantes.
- Salida estructurada validada con Pydantic: campo `answer` (texto), `is_present` (bool), `count` (int) y lista `signatures` con `role` y `bbox_2d`.
- Soporte de modo thinking configurable mediante `enable_thinking` en el chat template (en los ejemplos se desactiva).
- Integracion con vLLM, incluido servicio multi-LoRA y prefix caching.
- Compatibilidad con el SDK de OpenAI para extraccion estructurada.
- Capacidades multilingues: limitadas al ingles segun el campo de idiomas.

## Casos de uso
- Verificacion de contratos y poderes notariales: el modelo comprueba si el rol "Authorized Signatory" ha firmado y devuelve la caja exacta de la firma, lo que permite a un sistema downstream validar que la firma esta en el bloque correspondiente y no en otro.
- Onboarding bancario y KYC documental: ante formularios con multiples firmantes (titular, avalista, apoderado), el descubrimiento abierto extrae todas las firmas con su rol en una sola pasada y alimenta un motor de reglas que decide si el expediente esta completo.
- Auditoria de nominas y comprobantes internos: la VQA documental responde preguntas como cuantas firmas hay o que roles han firmado, integrable en un flujo de revision masiva por lotes.
- Deteccion de documentos fraudulentos: el hard-negative grounding permite comprobar que un rol declarado como firmante realmente no aparece, senal de alerta en la revision manual.
- Digitalizacion de formularios administrativos: las coordenadas normalizadas permiten recortar la region de la firma para almacenarla como evidencia o para alimentar un verificador de firmas independiente.
- Servicio de extraccion de alto rendimiento: con el checkpoint W4A16 y vLLM en una sola GPU se puede servir la tarea de extraccion estructurada con throughput elevado, usando prefix caching para plantillas repetidas.
- Integracion en pipelines RPA: la salida JSON validada con Pydantic encaja directamente en automatizaciones que no pueden tolerar texto libre ni parseos fragiles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: en torno a 19-20 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda una GPU de 24 GB o superior.
- VRAM estimada con W4A16: aproximadamente 5-6 GB para pesos, lo que permite servir en GPUs consumer de 8-12 GB con margen para contexto.
- GPU recomendadas: A100 40/80 GB o H100 para servicio concurrente en BF16; RTX 4090 (24 GB) para BF16 en un solo usuario; RTX 3090/4080 o superiores para W4A16.
- Cabe en GPU consumer: si, con cuantizacion W4A16 en tarjetas de 8 GB o mas; en BF16 requiere 24 GB o mas.
- Opciones de despliegue: vLLM (recomendado por el autor, con `--enable-prefix-caching` y `--max-model-len 16384`), transformers con la libreria nativa, y servicio LoRA multi-adaptador con `--enable-lora`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Signature | 9,65 B | no disponible (ejemplo a 16k) | Deteccion y grounding de firmas | apache-2.0 | Hugging Face |
| Qwen3.5-4B-Signature | no disponible | no disponible | Misma tarea, menor latencia | apache-2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9 B aprox. | no disponible | Vision-language general | no disponible | Hugging Face |

La comparativa con modelos de la misma categoria fuera de la familia Qwen3.5 Signature no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion en coordenadas: aunque el entrenamiento incluye hard-negatives, no se publican metricas de precision espacial ni tasas de falsos positivos.
- Requiere que las imagenes esten transpuestas por EXIF y rotadas a 0 grados antes de la inferencia, ya que las coordenadas de entrenamiento estan normalizadas a orientacion vertical.
- No hay datos publicados sobre sesgos demograficos, de genero o de tipo de documento.
- No se especifican limitaciones de contexto documentadas; el ejemplo de servicio fija 16.384 tokens como maxima longitud de modelo.
- El checkpoint recomendado en la model card apunta a la organizacion OpenTensorLab, mientras que el repositorio consultado pertenece a Vishva007; conviene verificar cual es el artefacto mantenido.
- Uso comercial permitido por la licencia apache-2.0, pero sin garantias ni soporte del autor.
- El volumen de adopcion es bajo (81 descargas y 1 like en el momento de la consulta), lo que implica poca validacion externa.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Vishva007/Qwen3.5-9B-Signature
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenTensorLab/signature-detection-sft
- Checkpoint recomendado por el autor: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature
- Version cuantizada W4A16: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature-W4A16
- Adaptador LoRA del 9B: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature-Adapter
- Checkpoint del 4B: https://huggingface.co/OpenTensorLab/Qwen3.5-4B-Signature
- Adaptador LoRA del 4B: https://huggingface.co/OpenTensorLab/Qwen3.5-4B-Signature-Adapter
- Coleccion de la familia: https://huggingface.co/collections/OpenTensorLab/signature-detection
