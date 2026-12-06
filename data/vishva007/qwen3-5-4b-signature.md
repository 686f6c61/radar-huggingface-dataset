# Vishva007/Qwen3.5-4B-Signature

## Resumen

Qwen3.5-4B-Signature es un ajuste fino (fine-tuning) del modelo vision-language Qwen/Qwen3.5-4B, desarrollado por Vishva007 y publicado bajo el paraguas de OpenTensorLab. El modelo esta especializado en deteccion y verificacion de firmas en documentos, atribucion de roles de firmantes, conteo de firmas y localizacion de cajas delimitadoras normalizadas en el rango [0, 1000]. Resuelve el problema de la extraccion estructurada y verificable de firmas en flujos de document AI, donde la ambiguedad y las alucinaciones son criticas.

Con 4.659.865.088 parametros totales (aproximadamente 4,66 mil millones), el modelo se distribuye como checkpoint fusionado en BF16 con un tamano de repositorio de 9,3 GB. Emplea la arquitectura Qwen3.5 multimodal (image-text-to-text) y se entreno mediante Unsloth sobre el dataset OpenTensorLab/signature-detection-sft. Su relevancia radica en que produce salidas JSON deterministas validadas mediante Pydantic, lo que lo hace adecuado para pipelines de produccion que requieren structured outputs fiables.

El modelo forma parte de una familia que incluye variantes de 9B (recomendada por el autor por su mayor precision espacial) y adaptadores LoRA. Esta ficha se centra en la variante de 4B fusionada, orientada a escenarios de baja latencia y VRAM restringida. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 multimodal (image-text-to-text, transformer vision-language) |
| Parametros totales | 4.659.865.088 (aprox. 4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de vLLM usa max-model-len 16384) |
| Tipos de cuantizacion | BF16 (checkpoint fusionado); W4A16 disponible en la variante 9B; no se detalla cuantizacion para 4B |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-4B, un modelo vision-language de tipo image-text-to-text que procesa imagenes de documentos junto con instrucciones textuales y genera respuestas estructuradas. El ajuste fino se realizo con Unsloth sobre el dataset OpenTensorLab/signature-detection-sft, que cubre cuatro tareas complementarias: grounding positivo (verificar si un rol concreto ha firmado y devolver coordenadas), rechazo de negativos dificiles (devolver is_present false y lista vacia ante roles plausibles pero ausentes), descubrimiento abierto (localizar todas las firmas de la pagina con su rol) y VQA documental (conteo e inventario de roles firmantes).

La innovacion tecnica principal es la imposicion de un esquema JSON estricto validado con Pydantic, con cajas delimitadoras normalizadas a [0, 1000] relativas a la imagen en orientacion vertical (upright). El entrenamiento busca suprimir alucinaciones en la deteccion de firmas mediante ejemplos negativos dificiles. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El ejemplo de despliegue con vLLM desactiva el modo thinking mediante enable_thinking false en el chat template.

## Capacidades

- Deteccion y verificacion de firmas en documentos con salida booleana (is_present).
- Atribucion de rol del firmante (Director, Secretary, Applicant, Authorized Signatory, etc.).
- Localizacion de firmas mediante cajas delimitadoras normalizadas [x1, y1, x2, y2] en rango [0, 1000].
- Conteo de firmas presentes en una pagina.
- Descubrimiento abierto de todas las firmas de un documento con su rol asociado.
- Rechazo de negativos dificiles para suprimir falsos positivos y alucinaciones.
- VQA documental sobre inventario y numero de firmantes.
- Salidas JSON estructuradas y deterministas validadas con Pydantic.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidad especial: structured outputs con esquema fijo y modo thinking desactivable.

## Casos de uso

- Verificacion de contratos: el modelo comprueba si el rol "Director" ha firmado un contrato y devuelve las coordenadas de la firma, permitiendo validar automaticamente la completitud de documentos legales antes de su archivado.
- Onboarding bancario y KYC: en formularios de alta de clientes se consulta por roles como "Applicant" o "Authorized Signatory" y se verifica la presencia y localizacion de cada firma, integrándose en el flujo de validacion documental.
- Procesamiento de nominas y justificantes: el descubrimiento abierto permite extraer todas las firmas de una pagina junto con su rol, facilitando la auditoria de documentos internos de recursos humanos.
- Automatizacion de cuentas de gastos: en facturas y vales se verifica la firma del aprobador y se rechaza automaticamente cuando el rol consultado no aparece, reduciendo falsos positivos en la aprobacion.
- Digitalizacion de archivos historicos: el modelo localiza firmas en documentos escaneados y devuelve cajas normalizadas, lo que permite recortar y catalogar regiones de firma para su indexacion.
- Control de calidad en pipelines de OCR: las salidas JSON validadas con Pydantic se integran como paso de verificacion posterior al OCR, marcando documentos incompletos o con firmas ausentes.
- Extraccion estructurada en produccion: al desplegarse con vLLM y el SDK de OpenAI, el modelo responde con un esquema fijo que se consume directamente en servicios backend sin post-procesado heuristico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 16 GB de VRAM para comodidad.
- GPU recomendadas: A100, H100 o L40S para serving de alta concurrencia; RTX 4090 (24 GB) para desarrollo y despliegue de una sola instancia.
- Cabe en GPU de consumo: si, en GPUs con 16 GB o mas (RTX 4080, 4090, A5000); en GPUs de 12 GB requeriria cuantizacion adicional no documentada para esta variante.
- Opciones de despliegue: vLLM (recomendado por el autor, con enable-prefix-caching y max-model-len 16384), transformers; llama.cpp, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Signature (este) | 4,66 B | no disponible | BF16 safetensors | apache-2.0 | Variante de baja latencia y VRAM restringida |
| OpenTensorLab/Qwen3.5-9B-Signature | no disponible | no disponible | BF16 safetensors | apache-2.0 | Recomendado por el autor; mayor precision espacial y rechazo de negativos |
| OpenTensorLab/Qwen3.5-9B-Signature-W4A16 | no disponible | no disponible | W4A16 cuantizado | apache-2.0 | Serving de alto throughput en una sola GPU con vLLM |
| Qwen/Qwen3.5-4B (base) | 4,66 B aprox. | no disponible | safetensors | apache-2.0 | Modelo base sin especializacion en firmas |

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; no se garantiza rendimiento en castellano u otros idiomas.
- Las coordenadas estan normalizadas a orientacion vertical; imagenes rotadas o sin transposicion EXIF produciran cajas incorrectas.
- Riesgo de alucinacion en roles no vistos durante el entrenamiento, aunque el modelo incluye entrenamiento especifico de rechazo de negativos dificiles.
- El autor recomienda la variante 9B para mayor precision espacial; la variante 4B puede ser menos fiable en formularios complejos con multiples firmantes.
- No se documentan datos de sesgo, numero de tokens de entrenamiento ni composicion del dataset.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias de exactitud legal para verificacion de firmas en entornos regulados.
- El modo thinking debe desactivarse en produccion segun los ejemplos del autor; su activacion puede alterar el formato de salida.
- No se dispone de informacion sobre soporte de tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Vishva007/Qwen3.5-4B-Signature
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenTensorLab/signature-detection-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Checkpoint recomendado 9B: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature
- Variante cuantizada W4A16: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature-W4A16
- Adaptador LoRA 9B: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature-Adapter
- Variante 4B: https://huggingface.co/OpenTensorLab/Qwen3.5-4B-Signature
- Adaptador LoRA 4B: https://huggingface.co/OpenTensorLab/Qwen3.5-4B-Signature-Adapter
- Coleccion de la familia: https://huggingface.co/collections/OpenTensorLab/signature-detection
