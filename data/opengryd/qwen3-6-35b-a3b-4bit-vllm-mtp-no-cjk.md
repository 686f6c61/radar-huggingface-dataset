# OpenGryd/Qwen3.6-35B-A3B-4BIT-VLLM-MTP-NO-CJK

## Resumen

OpenGryd/Qwen3.6-35B-A3B-4BIT-VLLM-MTP-NO-CJK es un checkpoint derivado de unsloth/Qwen3.6-35B-A3B-NVFP4-Fast, republicado por OpenGryd el 2 de diciembre de 2026 bajo licencia Apache 2.0. Se trata de una cuantizacion de 4 bits (con capas selectivas en 8 bits) del modelo Qwen3.6-35B-A3B, un transformer de tipo MoE (mixture of experts) con capacidades multimodales de imagen a texto. El checkpoint no re-cuantiza los pesos: los pesos, tokenizer y chat template son copias byte a byte del modelo fuente.

La modificacion real que introduce OpenGryd es una garantia de idioma de respuesta: se suprimen en el muestreo los 66.553 ids del vocabulario (26,8 % del total) que pueden emitir caracteres chinos, japoneses o coreanos (CJK). El modelo no puede escribir CJK en ninguna circunstancia, aunque si puede leer entradas en chino y responder parafraseando o traduciendo. Esta restriccion se implementa mediante un logits processor que debe cargarse explicitamente en vLLM, ya que vLLM no lee `suppress_tokens` de `generation_config.json`.

El modelo es relevante para despliegues en produccion que necesiten un modelo multimodal de ~19,8 mil millones de parametros reales (segun safetensors) con cuantizacion agresiva para reducir requisitos de VRAM, y que requieran control estricto sobre el idioma de salida. El repositorio ocupa 23,7 GB y esta pensado para servirse con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) con vision tower y atencion lineal |
| Parametros totales | 19.782.780.804 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero el recuento real de safetensors es ~19,8B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit float (tensor_group, group 16) en la mayor parte de la red; 8-bit float (channel) en el resto; activaciones cuantizadas dinamicamente por token; KV cache en 8-bit float |
| Idiomas soportados | no disponible (garantia de no-emision de CJK; el resto de scripts sin restriccion) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, mixed-precision) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mixture of experts (MoE) con un tower de vision, orientado a tareas de imagen a texto. La cuantizacion es de tipo `compressed-tensors` en modo mixed-precision (version 0.17.2.a20260707): la mayor parte de la red usa pesos de 4 bits en formato float con granularidad tensor_group y tamano de grupo 16, mientras que el resto usa 8 bits float con granularidad por canal. Las activaciones se cuantizan dinamicamente por token y la KV cache se almacena en 8 bits float.

Quedan sin cuantizar 120 tensores de normas y puertas de atencion lineal, 110 del tower de vision, 80 de las puertas del router MoE y un tensor adicional. El checkpoint no re-cuantiza: los pesos son copia byte a byte de unsloth/Qwen3.6-35B-A3B-NVFP4-Fast en la revision `1c3f884bc99aac2524f6d49bcbac8c88401afd66`. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable es la supresion de tokens CJK en el paso de muestreo mediante un logits processor externo.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen a texto (pipeline `image-text-to-text`), con tower de vision preservado sin cuantizar.
- Generacion de codigo y matematicas (capacidades inferidas del modelo base Qwen3.6, no verificadas en la informacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible el listado concreto; se garantiza que no emite caracteres CJK en la salida, aunque si procesa entradas en chino (traduce o parafrasea, nunca cita en chino).
- Capacidad especial: garantia de no-emision de CJK a cualquier temperatura mediante supresion de 66.553 ids del vocabulario en el paso de muestreo; los tokens especiales (end of stream, pad y added tokens) nunca se suprimen.
- Decodificacion especulativa: el modelo incluye el tag `mtp` (multi-token prediction), aunque el uso de `logit_bias` por peticion queda rechazado bajo decodificacion especulativa, por lo que la garantia CJK debe aplicarse via logits processor.

## Casos de uso

- Atencion al cliente automatizada en castellano: el modelo puede gestionar conversaciones multi-turno y, gracias a la garantia de no-emision de CJK, evita respuestas accidentales en chino, japones o coreano en un chatbot de cara al publico hispanohablante.
- Traduccion y resumen de documentacion china: aunque no puede escribir CJK, si lee entradas en chino y puede traducir o parafrasear el contenido al castellano, util para equipos que procesan documentacion tecnica de proveedores asiaticos.
- Despliegue multimodal en produccion con VRAM limitada: la cuantizacion 4/8 bits y la KV cache en 8 bits reducen el peso a 23,7 GB, lo que permite servir el modelo con vLLM en GPUs de gama alta consumer o profesional.
- Generacion de codigo en pipelines de CI/CD: el modelo base Qwen3.6 tiene capacidades de codigo; el checkpoint puede integrarse en vLLM para autocompletado y revision, aunque el soporte de tool calling no esta confirmado en la informacion disponible.
- Asistentes de documentacion con imagenes: al conservar el tower de vision sin cuantizar, puede procesar capturas de pantalla, diagramas o figuras y generar descripciones o explicaciones en castellano.
- Entornos regulados con control de idioma de salida: la supresion determinista de CJK en el muestreo ofrece una garantia verificable (no probabilistica) de que la salida nunca contendra caracteres CJK, adecuada para auditoria de cumplimiento linguistico.
- Servicio de inferencia con decodificacion especulativa: el tag `mtp` sugiere soporte de multi-token prediction, util para reducir latencia en despliegues vLLM de alto throughput, siempre que se cargue el logits processor en lugar de usar `logit_bias`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 23,7 GB en pesos; con overhead de KV cache en 8 bits y activaciones, se estima un minimo de ~28-32 GB de VRAM para contexto corto, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria esperar A100 40GB/80GB, H100, L40S o RTX 6000 Ada; no confirmado.
- GPU consumer: probablemente no cabe en RTX 4090 (24 GB) por el tamano del repositorio (23,7 GB) mas KV cache y overhead; no confirmado. Podria requerir RTX 5090 o GPUs con 32 GB o mas.
- Opciones de despliegue: vLLM es el unico soportado oficialmente segun la model card, con el logits processor `opengryd_ai.server._cjk_suppress_vllm:CjkSuppressLogitsProcessor` del paquete `opengryd-ai`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenGryd/Qwen3.6-35B-A3B-4BIT-VLLM-MTP-NO-CJK | 19,78B (safetensors) | no disponible | 4/8-bit compressed-tensors | apache-2.0 | Hugging Face, vLLM |
| unsloth/Qwen3.6-35B-A3B-NVFP4-Fast (modelo base) | no disponible | no disponible | NVFP4 | no disponible | Hugging Face |
| Qwen3.6-35B-A3B (modelo original) | no disponible | no disponible | original | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La diferencia principal del checkpoint OpenGryd frente a su base es la supresion determinista de CJK y los defaults de muestreo curados (temperature 0.6, top_p 0.95, top_k 20).

## Limitaciones y advertencias

- La garantia de no-emision de CJK solo se aplica si se carga el logits processor en vLLM; sin el, el modelo puede emitir CJK con normalidad. vLLM no lee `suppress_tokens` de `generation_config.json`.
- El uso de `logit_bias` por peticion esta limitado a 1024 entradas y se rechaza bajo decodificacion especulativa, por lo que no es una alternativa valida al logits processor.
- Si el logits processor no encuentra `suppress_tokens` en el fichero, registra un aviso y no enmascara nada; si un id queda fuera del vocabulario, el motor se niega a arrancar.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplicable como en cualquier modelo generativo.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el listado de idiomas soportados no esta disponible. La restriccion CJK afecta solo a la salida, no a la entrada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.6 y del checkpoint unsloth intermedio, no detalladas aqui.
- El modelo depende del paquete externo `opengryd-ai` para la garantia CJK; es una dependencia adicional en produccion.
- La ley de republicacion del autor establece que una nueva revision upstream bajo la misma base genera un nuevo repositorio (`-R2`), nunca un re-push bajo el mismo nombre; los despliegues que resuelven `main` pueden quedar desincronizados si se ignora esta convencion.
- El recuento real de parametros en safetensors (19,78B) no coincide con el "35B" del nombre, lo que puede indicar que el nombre sigue la convencion del modelo base y no el recuento efectivo del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/OpenGryd/Qwen3.6-35B-A3B-4BIT-VLLM-NO-CJK (URL indicada en la informacion: https://huggingface.co/OpenGryd/Qwen3.6-35B-A3B-4BIT-VLLM-MTP-NO-CJK)
- Modelo base: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-NVFP4-Fast
- Revision del modelo base: `1c3f884bc99aac2524f6d49bcbac8c88401afd66`
- Paquete `opengryd-ai`: no disponible URL publica en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
