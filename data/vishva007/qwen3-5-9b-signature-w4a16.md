# Vishva007/Qwen3.5-9B-Signature-W4A16

## Resumen

Qwen3.5-9B-Signature-W4A16 es una version cuantizada en formato W4A16 del modelo Qwen3.5-9B-Signature, un ajuste fino del modelo vision-lenguaje Qwen3.5-9B de Alibaba Qwen orientado especificamente a la deteccion y localizacion de firmas en documentos. Lo publica el usuario Vishva007 bajo la coleccion OpenTensorLab y esta entrenado sobre el dataset OpenTensorLab/signature-detection-sft mediante la libreria Unsloth. Resuelve un problema concreto de automatizacion documental: verificar si una firma de un rol determinado (Director, Secretario, Solicitante, Apoderado) aparece en una pagina, localizarla con coordenadas normalizadas y devolver una respuesta JSON validada con Pydantic.

El modelo parte de una arquitectura transformer multimodal (image-text-to-text) con 9.409.813.744 parametros totales, y esta cuantizado a 4 bits en pesos con activaciones en 16 bits (W4A16) usando compressed-tensors, lo que reduce el peso del repositorio a 11 GB y facilita el despliegue en produccion sobre una sola GPU mediante vLLM. La cuantizacion es especialmente relevante porque permite servir el modelo con throughput alto sin renunciar a la precision espacial del checkpoint BF16 original.

Su interes actual radica en que combina tres cosas poco habituales en modelos pequenos de document AI: salida estructurada determinista validada con esquema, rechazo explicito de falsos positivos (hard-negative rejection) y grounding visual con bounding boxes en el rango [0, 1000]. Esta pensado para pipelines de extraccion documental donde la alucinacion de firmas inexistentes es un riesgo critico, como verificacion KYC, contratos o comprobantes de pago.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (image-text-to-text), base Qwen3.5 |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (configurado en el ejemplo de vLLM con `--max-model-len 16384`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) via compressed-tensors; existe tambien checkpoint BF16 y adaptador LoRA |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (cuantizacion compressed-tensors); adaptador LoRA disponible por separado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3.5-9B, un transformer multimodal que procesa imagenes y texto y genera respuestas en lenguaje natural. El ajuste se realizo con Unsloth sobre el dataset OpenTensorLab/signature-detection-sft, que cubre cuatro tareas complementarias: grounding positivo (verificar y localizar la firma de un rol concreto), rechazo de negativos dificiles (devolver `is_present: false` cuando el rol no ha firmado), descubrimiento abierto (localizar todas las firmas de la pagina con su rol) y VQA documental (contar firmas e inventariar roles). El entrenamiento busca que la salida cumpla siempre un esquema Pydantic con campos `answer`, `is_present`, `count` y `signatures` (cada una con `role` y `bbox_2d`).

La innovacion tecnica principal no esta en la arquitectura sino en el diseno de la tarea: las coordenadas se normalizan al rango [0, 1000] respecto a la imagen en orientacion vertical (upright), lo que hace la salida independiente de la resolucion y obliga a preprocesar las imagenes con transposicion EXIF y rotacion a 0 grados. El modelo se sirve con `enable_thinking: false` en el chat template, de modo que no emite etiquetas think y responde directamente en JSON. La version W4A16 aplica cuantizacion de pesos a 4 bits manteniendo activaciones en 16 bits, lo que permite servir en una sola GPU con vLLM y prefix caching.

## Capacidades

- Deteccion de firmas por rol: verifica si un rol concreto (Director, Secretary, Applicant, Authorized Signatory, etc.) ha firmado y devuelve coordenadas `[x1, y1, x2, y2]` normalizadas a [0, 1000].
- Rechazo de negativos dificiles: devuelve `is_present: false` y `signatures: []` ante roles plausibles pero ausentes, suprimiendo falsos positivos.
- Descubrimiento abierto: localiza todas las firmas de una pagina junto con su etiqueta de rol y bounding box.
- VQA documental: responde preguntas de conteo de firmas e inventario de firmantes en el mismo esquema JSON.
- Salida estructurada determinista: toda respuesta cumple el esquema Pydantic con `answer`, `is_present`, `count` y `signatures`.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo se sirve con el modo de pensamiento desactivado.
- Capacidades multilingues: solo ingles (`en`); el resto de idiomas no esta garantizado.
- Capacidad especial: grounding visual con bounding boxes normalizadas y validacion estricta de esquema.

## Casos de uso

- Verificacion KYC y onboarding: dado un formulario o contrato escaneado, el modelo comprueba si el rol "Applicant" ha firmado y devuelve la caja exacta para que el sistema de back office la recorte y la revise. El rechazo de negativos dificiles evita marcar como firmado un documento incompleto.
- Automatizacion de contratos societarios: en actas y escrituras con multiples firmantes (Director, Secretary, Authorized Signatory), el descubrimiento abierto extrae todas las firmas con su rol en una sola pasada, lo que reduce el trabajo manual de revision.
- Procesamiento de comprobantes de pago y nominas: el modelo localiza la firma del apoderado y la asocia a su rol, permitiendo validar la autorizacion de un pago antes de contabilizarlo.
- Auditoria documental masiva: con `--enable-prefix-caching` y vLLM, se pueden procesar lotes de PDFs pagina a pagina y almacenar el JSON resultante en una base de datos para trazabilidad y cumplimiento normativo.
- Revision de formularios de seguros: comprobar si el perito o el asegurado han firmado una declaracion, con coordenadas para resaltar la firma en la interfaz de revision del gestor.
- Extraccion de inventario de firmantes: responder preguntas del tipo "cuantas firmas hay y de que roles" sobre un documento, util para clasificar expedientes antes de derivarlos al departamento correspondiente.
- Integracion en pipelines de CI/CD documental: el esquema Pydantic permite validar la salida en tests automatizados y detectar regresiones cuando se actualiza el modelo o el preprocesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 11 GB en W4A16; en la practica se recomienda reservar entre 12 y 16 GB de VRAM para pesos, cache KV y overhead de vLLM con contexto de 16.384 tokens.
- GPU recomendadas: L40S, A100 40 GB, H100 para produccion con concurrencia alta; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para servir el modelo W4A16 en una sola GPU.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 y GPUs con al menos 16 GB de VRAM; en 12 GB puede requerir reducir `--max-model-len`.
- Opciones de despliegue: vLLM (recomendado por el autor, con `--trust-remote-code`, `--enable-prefix-caching` y `--default-chat-template-kwargs '{"enable_thinking": false}'`), servidor compatible con la API de OpenAI, y carga del adaptador LoRA con `--enable-lora`. No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles; el autor solo indica que la version W4A16 esta pensada para "high-throughput production serving on single-GPU setups".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.5-9B-Signature-W4A16 | 9,4 B | 16.384 tokens | W4A16 (compressed-tensors) | Apache 2.0 | Deteccion y grounding de firmas |
| Qwen3.5-9B-Signature (BF16) | 9,4 B | 16.384 tokens | BF16 safetensors | Apache 2.0 | Misma tarea, mayor precision espacial segun el autor |
| Qwen3.5-4B-Signature | 4 B (aprox.) | no disponible | BF16 safetensors | Apache 2.0 | Misma tarea, baja latencia y VRAM reducida |
| Qwen3.5-9B-Signature-Adapter | 9,4 B base | 16.384 tokens | LoRA r=16, alpha=16 | Apache 2.0 | Misma tarea, carga ligera y multi-LoRA |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico frente a alternativas genericas de document AI.

## Limitaciones y advertencias

- Solo soporta ingles; las consultas en otros idiomas pueden degradar la precision del grounding y del rechazo de negativos.
- Requiere preprocesar las imagenes con transposicion EXIF y rotacion a 0 grados; si la pagina no esta en orientacion vertical, las coordenadas normalizadas seran incorrectas.
- Riesgo de alucinacion de firmas: aunque el modelo esta entrenado para rechazar negativos dificiles, no hay garantia absoluta y conviene validar la salida con umbrales o revision humana en flujos criticos.
- La cuantizacion W4A16 puede reducir ligeramente la precision espacial respecto al checkpoint BF16; el autor recomienda el BF16 para maxima precision.
- El modelo esta especializado exclusivamente en firmas y roles documentales; no es un modelo generalista y su rendimiento fuera de ese dominio no esta documentado.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribuir el modelo base Qwen3.5-9B.
- El repositorio tiene solo 85 descargas y 1 like, por lo que la validacion comunitaria es muy limitada; conviene evaluar con datos propios antes de llevarlo a produccion.
- El ejemplo de vLLM usa `--trust-remote-code`, lo que implica ejecutar codigo del repositorio; revisar el codigo antes de desplegarlo en entornos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vishva007/Qwen3.5-9B-Signature-W4A16
- Checkpoint recomendado BF16: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature
- Version W4A16 de referencia: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature-W4A16
- Adaptador LoRA 9B: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature-Adapter
- Version 4B: https://huggingface.co/OpenTensorLab/Qwen3.5-4B-Signature
- Adaptador LoRA 4B: https://huggingface.co/OpenTensorLab/Qwen3.5-4B-Signature-Adapter
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenTensorLab/signature-detection-sft
- Coleccion completa: https://huggingface.co/collections/OpenTensorLab/signature-detection
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
