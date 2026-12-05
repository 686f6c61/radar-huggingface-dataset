# OpenTensorLab/Qwen3.5-9B-Signature-W4A16

## Resumen

Qwen3.5-9B-Signature-W4A16 es un modelo vision-lenguaje especializado en la deteccion y localizacion de firmas en documentos, desarrollado por OpenTensorLab como fine-tuning del modelo base Qwen/Qwen3.5-9B. Resuelve un problema concreto del procesamiento documental: verificar si un rol especifico (Director, Secretario, Solicitante, Apoderado) ha firmado una pagina, contar firmas, atribuir cada firma a su rol y devolver coordenadas normalizadas de bounding box en un JSON validado con Pydantic. Esta version W4A16 es la cuantizacion del checkpoint merged BF16, pensada para servir en produccion sobre una sola GPU con vLLM.

El modelo parte de la arquitectura multimodal de Qwen3.5 (transformer vision-lenguaje, 9.409.813.744 parametros totales segun safetensors) y se entrena con Unsloth sobre el dataset OpenTensorLab/signature-detection-sft. Cubre cuatro tareas complementarias: grounding positivo por rol, rechazo de falsos positivos (hard negatives), descubrimiento abierto de todas las firmas de la pagina y VQA documental sobre conteo e inventario de firmantes.

Su relevancia practica esta en la salida determinista: cada respuesta sigue un esquema fijo con `answer`, `is_present`, `count` y `signatures` (rol mas `bbox_2d` normalizado a [0, 1000]), lo que permite integrarlo en pipelines automatizados de validacion documental sin post-procesado fragil. La licencia Apache 2.0 y el soporte nativo en vLLM facilitan su despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen3.5), ajuste fino supervisado con LoRA (r=16) y merge; cuantizacion W4A16 con compressed-tensors |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens configurados en el ejemplo de servicio vLLM (la longitud nativa del base no se especifica) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits); existe tambien checkpoint merged BF16 y adaptador LoRA |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 11,0 GB); compatible con transformers, vLLM y compressed-tensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del Qwen3.5-9B multimodal, un transformer vision-lenguaje que procesa imagen y texto conjuntamente. El ajuste se realiza con Unsloth usando LoRA de rango 16 y alpha 16 sobre el dataset OpenTensorLab/signature-detection-sft, tras lo cual los pesos se fusionan (merge) en BF16 y se cuantizan a W4A16 con el formato compressed-tensors para servir con vLLM. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de su nombre y las cuatro tareas cubiertas.

La innovacion tecnica principal no esta en la arquitectura sino en el diseno del objetivo: el entrenamiento fuerza una salida JSON estructurada y validable con Pydantic en todas las tareas, incluyendo casos de rechazo (hard negatives) donde el modelo debe devolver `is_present: false` y lista vacia. Las coordenadas se normalizan a [0, 1000] respecto a la imagen en orientacion vertical (upright), lo que exige preprocesar las imagenes con transposicion EXIF antes de la inferencia. El ejemplo de servicio desactiva el modo thinking del chat template (`enable_thinking: false`), lo que sugiere que el base soporta etiquetas think pero el fine-tuning esta pensado para respuestas directas.

## Capacidades

- Grounding positivo: verifica si un rol concreto ha firmado y devuelve las coordenadas `[x1, y1, x2, y2]` de cada firma encontrada.
- Rechazo de falsos positivos: ante roles plausibles pero ausentes, responde con `is_present: false` y `signatures: []`, reduciendo alucinaciones.
- Descubrimiento abierto: localiza todas las firmas de una pagina junto con su rol asociado y bounding box.
- VQA documental: responde preguntas de conteo de firmas e inventario de roles firmantes.
- Salida estructurada determinista: JSON validado con Pydantic con los campos `answer`, `is_present`, `count` y `signatures`.
- Soporte de serving en vLLM con prefix caching y chat template configurable.
- Compatibilidad con OpenAI SDK para extraccion estructurada.
- Capacidades multilingues: no disponible.
- Tool calling y razonamiento multi-paso: no documentados en la informacion disponible.

## Casos de uso

- Validacion de contratos y poderes notariales: comprobar si el rol "Apoderado" ha firmado una pagina concreta y obtener la caja delimitadora para auditoria visual, usando el grounding positivo por rol.
- Onboarding bancario automatizado: verificar en formularios de alta que el "Titular" y el "Autorizado" han firmado, rechazando paginas donde falte alguna firma gracias al modo hard negative.
- Procesamiento de nominas y justificantes: extraer el inventario completo de firmas de un documento escaneado con descubrimiento abierto y mapear cada una a su rol.
- Digitalizacion de actas societarias: contar cuantas firmas contiene cada pagina y que roles aparecen, alimentando un indice estructurado para el archivo corporativo.
- KYC y verificacion de identidad documental: responder preguntas tipo "cuantas firmas hay en este documento" en formato JSON para integrarse en un motor de reglas.
- Pipelines de cumplimiento normativo: servir el modelo con vLLM en una sola GPU y consumirlo desde el OpenAI SDK con esquema Pydantic, registrando cada extraccion como evidencia auditable.
- Automatizacion de vouchers y recibos multi-firmante: localizar firmas en documentos complejos con varios firmantes y desambiguar roles similares gracias al entrenamiento especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 11,0 GB en W4A16; se necesita margen adicional para el encoder visual, cache KV y overhead del runtime, por lo que se recomienda al menos 16-24 GB de VRAM para servir con contexto moderado.
- GPU recomendadas: A100 o H100 para produccion con alta concurrencia; L40S y RTX 4090 como opciones de una sola GPU.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y previsiblemente en GPUs de 16 GB con contexto reducido; el checkpoint BF16 merged requiere bastante mas memoria.
- Despliegue: vLLM es la via documentada (`vllm serve` con `--trust-remote-code`, `--max-model-len 16384`, `--enable-prefix-caching` y `enable_thinking: false`); tambien es cargable con transformers. No se documentan llama.cpp ni Ollama.
- Serving del adaptador: opcion con `--enable-lora`, `--max-lora-rank 16` y `--max-loras 1` sobre el base cuantizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Signature-W4A16 | 9,41 B | 16.384 (config. vLLM) | Deteccion de firmas y grounding documental | Apache 2.0 | Hugging Face |
| Qwen3.5-9B-Signature (BF16) | 9,41 B | no disponible | Igual, mayor precision y base para cuantizar | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-Signature | no disponible | no disponible | Version ligera para VRAM limitada | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,41 B | no disponible | Vision-lenguaje general, sin especializacion en firmas | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Entrenado exclusivamente para deteccion de firmas y VQA documental; su rendimiento en tareas generales puede degradarse respecto al base.
- Requiere preprocesar las imagenes con transposicion EXIF y rotacion a 0 grados; imagenes giradas producen coordenadas incorrectas.
- Las coordenadas estan normalizadas a [0, 1000] respecto al ancho y alto de la imagen, no a pixeles absolutos.
- Riesgo de alucinacion en documentos con firmas manuscritas muy degradadas, sellos solapados o baja resolucion; el modo hard negative mitiga pero no elimina los falsos positivos.
- No se documentan sesgos especificos ni cobertura idiomatica; el soporte multilingue es no disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y del dataset de entrenamiento.
- El ejemplo de servicio desactiva el modo thinking; activarlo puede alterar el formato de salida esperado.
- Solo 85 descargas y 1 like en el momento de la consulta: ecosistema pequeno y poca validacion externa.
- No hay benchmarks publicados que permitan comparar su precision frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature-W4A16
- Checkpoint BF16 recomendado: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature
- Adaptador LoRA 9B: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature-Adapter
- Version 4B: https://huggingface.co/OpenTensorLab/Qwen3.5-4B-Signature
- Adaptador LoRA 4B: https://huggingface.co/OpenTensorLab/Qwen3.5-4B-Signature-Adapter
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenTensorLab/signature-detection-sft
- Coleccion: https://huggingface.co/collections/OpenTensorLab/signature-detection
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
