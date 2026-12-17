# Vishva007/Qwen3.5-9B-Signature-Adapter

## Resumen

Qwen3.5-9B-Signature-Adapter es un adaptador LoRA (rango 16, alpha 16) entrenado sobre el modelo base Qwen/Qwen3.5-9B, orientado a la deteccion y localizacion visual de firmas en documentos. Lo publica el usuario Vishva007 (el autor de la model card lo agrupa bajo la coleccion OpenTensorLab) y forma parte de una familia de checkpoints que incluye versiones fusionadas en BF16, cuantizadas en W4A16 y adaptadores para los tamanos 4B y 9B.

El modelo resuelve un problema concreto de document AI: verificar si un rol concreto (Director, Secretario, Solicitante, Firmante Autorizado) ha firmado una pagina, rechazar roles plausibles pero ausentes (hard negatives), descubrir todas las firmas de la pagina y responder preguntas de recuento. La salida es JSON determinista validado con Pydantic, con cajas delimitadoras normalizadas en el rango [0, 1000].

Es relevante porque combina grounding visual con salida estructurada estricta, algo poco habitual en adaptadores pequenos: el repo ocupa 0,1 GB y se puede cargar como LoRA sobre el modelo base en despliegues con vLLM y multi-LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) sobre Qwen/Qwen3.5-9B; adaptador LoRA |
| Parametros totales | No disponible (adaptador LoRA r=16, alpha=16; el modelo base es de 9B) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la model card; el ejemplo de vLLM usa --max-model-len 16384 |
| Tipos de cuantizacion | El adaptador se distribuye sin cuantizar; la familia incluye una variante W4A16 del checkpoint fusionado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B, un modelo vision-language de la familia Qwen3.5 con pipeline image-text-to-text. El adaptador LoRA tiene rango 16 y alpha 16 (la variante 4B usa rango 16 y alpha 32), lo que permite cargarlo sobre el base sin duplicar pesos y servirlo junto a otros adaptadores mediante --enable-lora en vLLM.

El entrenamiento se realizo con Unsloth sobre el dataset OpenTensorLab/signature-detection-sft. La model card describe cuatro tareas de entrenamiento complementarias: positive_grounding (verificar presencia de un rol y devolver coordenadas), hard_negative_grounding (devolver is_present false y lista vacia ante roles ausentes), open_discovery (localizar todas las firmas de la pagina con su rol) y pure_vqa (preguntas de recuento e inventario de firmantes). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Las coordenadas se normalizan a [0, 1000] respecto a la imagen en orientacion vertical, por lo que las imagenes deben estar transpuestas por EXIF y rotadas a 0 grados antes de la inferencia.

## Capacidades

- Generacion de texto con salida JSON estricta conforme a un esquema Pydantic (answer, is_present, count, signatures con role y bbox_2d).
- Grounding visual: localizacion de firmas con cajas [xmin, ymin, xmax, ymax] normalizadas en [0, 1000].
- Verificacion de presencia por rol (positive_grounding) y rechazo de roles ausentes (hard_negative_grounding).
- Descubrimiento abierto de todas las firmas de una pagina con atribucion de rol.
- Document VQA: recuento de firmas e inventario de firmantes.
- Soporte de despliegue en vLLM con LoRA dinamico y en transformers.
- Capacidad conversacional segun el pipeline declarado (image-text-to-text, conversational).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, audio ni modo de razonamiento extendido; el ejemplo de vLLM desactiva el thinking con enable_thinking false.

## Casos de uso

- Verificacion de contratos y poderes notariales: enviar la pagina al modelo con la consulta "Is the Director signature present?" y consumir is_present y bbox_2d para marcar la zona firmada en el visor documental. El rechazo de hard negatives reduce falsos positivos cuando el rol no aparece.
- Onboarding KYC y apertura de cuentas: comprobar que el solicitante ha firmado el formulario y localizar la firma para recortarla y almacenarla como evidencia, usando las coordenadas normalizadas para recortar sobre la imagen original.
- Auditoria de nominas y comprobantes: consultas de recuento ("how many signatures are on this page") con salida JSON validada por Pydantic, integrable en un pipeline de extraccion sin postprocesado fragil.
- Gestion de facturas y vales multi-firmante: descubrimiento abierto de todas las firmas con su rol asociado para alimentar un sistema de aprobaciones que comprueba que estan todos los firmantes requeridos.
- Clasificacion de documentos escaneados en lote: servir el adaptador con vLLM y LoRA dinamico sobre una unica GPU, enrutando por el nombre del adaptador en las peticiones del SDK de OpenAI.
- Control de calidad de digitalizacion: detectar paginas donde falta una firma esperada o donde aparece una firma en un rol no previsto, generando alertas para revision humana.
- Extraccion estructurada en back-office legal: combinar la respuesta JSON con el esquema Pydantic para persistir directamente en base de datos los campos role y bbox_2d sin parsing adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, el adaptador pesa 0,1 GB y se carga sobre Qwen3.5-9B; el checkpoint fusionado en BF16 y la variante W4A16 estan pensados para servir en una sola GPU.
- GPU recomendadas: no se especifican en la model card. El ejemplo de vLLM con --max-model-len 16384 y la variante W4A16 apuntan a despliegue en GPU de datacenter o workstation con suficiente VRAM para un modelo de 9B.
- Cabe en GPU consumer: no disponible; depende de la cuantizacion del modelo base, no documentada en la informacion proporcionada.
- Opciones de despliegue: vLLM (checkpoint fusionado, cuantizado W4A16 o adaptador LoRA con --enable-lora y --max-lora-rank 16), transformers con safetensors. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Signature-Adapter (este) | Adaptador LoRA sobre 9B | No disponible (ejemplo vLLM a 16384) | Deteccion y grounding de firmas | Apache 2.0 | Hugging Face, 0 descargas, 1 like |
| Qwen3.5-9B-Signature (fusionado BF16) | 9B | No disponible | Igual, mejor precision espacial segun la model card | Apache 2.0 | Hugging Face (coleccion OpenTensorLab) |
| Qwen3.5-9B-Signature-W4A16 | 9B cuantizado W4A16 | No disponible | Igual, orientado a alto throughput en una GPU | Apache 2.0 | Hugging Face (coleccion OpenTensorLab) |
| Qwen3.5-4B-Signature-Adapter | Adaptador LoRA sobre 4B | No disponible | Igual, baja latencia y VRAM reducida | Apache 2.0 | Hugging Face (coleccion OpenTensorLab) |

No se dispone de comparativas frente a modelos de document AI de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo esta entrenado y declarado para ingles; no hay soporte multilingue documentado.
- La model card advierte de que las imagenes deben estar transpuestas por EXIF y rotadas a 0 grados: las coordenadas se normalizan respecto a la pagina en vertical, por lo que una orientacion incorrecta invalida las cajas.
- Riesgo de alucinacion en roles plausibles: se mitiga con el entrenamiento en hard negatives, pero no se publican metricas de tasa de falsos positivos.
- El modelo esta especializado en firmas y documentos; su uso fuera de ese dominio no esta evaluado.
- No se publican benchmarks, latencias ni requisitos de VRAM verificados.
- El repositorio tiene 0 descargas y 1 like, y fue creado en noviembre de 2026: no hay evidencia de uso en produccion ni de validacion externa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene sus propios terminos que deben revisarse antes de desplegar.
- El adaptador requiere cargar el modelo base; no es un checkpoint autonomo.
- El ejemplo de vLLM desactiva el modo thinking (enable_thinking false); no se documenta el comportamiento con razonamiento extendido activado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vishva007/Qwen3.5-9B-Signature-Adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenTensorLab/signature-detection-sft
- Checkpoint fusionado recomendado: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature
- Variante cuantizada W4A16: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature-W4A16
- Adaptador 9B en la coleccion OpenTensorLab: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature-Adapter
- Checkpoint 4B fusionado: https://huggingface.co/OpenTensorLab/Qwen3.5-4B-Signature
- Adaptador 4B: https://huggingface.co/OpenTensorLab/Qwen3.5-4B-Signature-Adapter
- Coleccion Qwen3.5 Signature Detection & Visual Grounding: https://huggingface.co/collections/OpenTensorLab/signature-detection
