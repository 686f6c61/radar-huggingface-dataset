# NeoMihRam/RHAM-CORE-9B

## Resumen

RHAM-CORE-9B es un ajuste fino (fine-tune) del modelo google/gemma-2-9b-it, publicado por el usuario NeoMihRam en Hugging Face. Se distribuye como un adaptador LoRA/QLoRA entrenado con Unsloth sobre la base Gemma 2 de 9.000 millones de parametros, y esta orientado a generacion de texto conversacional. El repositorio tiene un tamano de 40,8 GB y un total de 9.241.705.984 parametros segun los pesos en safetensors, lo que sugiere que se publican pesos fusionados o completos ademas del adaptador.

El modelo hereda la arquitectura transformer decoder-only de Gemma 2, con atencion alternada entre local y global y ventana de contexto de 8.192 tokens en la version 9B. La relevancia de esta ficha es limitada: se trata de un experimento de ajuste fino con 5 descargas y 0 likes en el momento de la consulta, sin model card publica con detalles de entrenamiento, datos o evaluacion. Cualquier uso en produccion deberia partir de la base original google/gemma-2-9b-it, que cuenta con documentacion tecnica completa.

La licencia declarada en los metadatos es apache-2.0, aunque el modelo base Gemma 2 se rige por los terminos de uso de Gemma, mas restrictivos. Esta discrepancia es un caveat legal importante que se detalla mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), ajuste fino con LoRA/QLoRA via Unsloth |
| Parametros totales | 9.241.705.984 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (heredado de Gemma 2 9B; no confirmado en la model card del fine-tune) |
| Tipos de cuantizacion | bf16 en el entrenamiento; no se documentan GGUF, AWQ ni GPTQ en el repositorio |
| Idiomas soportados | Italiano (it) e ingles (en) segun los tags; cobertura multilingue real de Gemma 2 mas amplia pero no documentada para este fine-tune |
| Licencia | apache-2.0 declarada en metadatos (ver advertencias sobre la licencia del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La base es Gemma 2 9B, un transformer decoder-only con normalizacion RMSNorm, activacion GeGLU, atencion multi-cabeza con query-key normalization y un esquema de atencion alternada: capas con atencion local (ventana deslizante) intercaladas con capas de atencion global, lo que reduce el coste computacional en contextos largos manteniendo el alcance global. La version instruct original fue entrenada con datos multilingues, ajuste supervisado y optimizacion por preferencias humanas (RLHF).

Sobre el fine-tune RHAM-CORE-9B no hay informacion publicada sobre el dataset, el numero de tokens de entrenamiento, la composicion de los datos ni si se aplico DPO o RLHF adicional. Los tags indican el uso de Unsloth con LoRA/QLoRA en bf16, lo que implica un entrenamiento de adaptadores de bajo rango sobre los pesos congelados de la base. No se documenta ninguna innovacion tecnica propia ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de la base instruct.
- Razonamiento basico y respuesta a instrucciones en italiano e ingles, segun los tags del repositorio.
- Generacion de codigo y matematicas a nivel de la base Gemma 2 9B, aunque no se ha verificado en este fine-tune.
- Soporte de tool calling y function calling: no documentado para este modelo; la base Gemma 2 no lo incluye de forma nativa y requiere plantillas externas.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: limitadas a italiano e ingles segun los metadatos; el resto de idiomas de Gemma 2 no esta validado.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales en italiano: el modelo puede mantener dialogos multi-turno gracias a la ventana de 8.192 tokens heredada, adecuado para demos y pruebas de concepto en ese idioma.
- Experimentacion academica con fine-tuning: sirve como ejemplo de pipeline LoRA/QLoRA con Unsloth sobre Gemma 2, util para replicar metodologias de ajuste eficiente.
- Generacion de respuestas en centros de soporte de bajo volumen: con 9B parametros cabe en una GPU de 24 GB en bf16 con cuantizacion, lo que permite desplegar un chatbot interno sin infraestructura dedicada.
- Traduccion y parafraseo italiano-ingles: el par de idiomas declarado permite tareas de reescritura y adaptacion de contenido entre ambos.
- Generacion de texto asistida en entornos de desarrollo: integrable via transformers o text-generation-inference para autocompletar documentacion o resumir conversaciones tecnicas.
- Base para investigacion sobre sesgos en modelos italianos: al ser un fine-tune pequeno y poco documentado, es util para estudiar como el ajuste fino altera el comportamiento linguistico de la base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 24 GB o mas para contextos largos.
- VRAM estimada en cuantizacion de 8 bits: en torno a 10-11 GB; en 4 bits: en torno a 6-7 GB (estimaciones teoricas, no verificadas para este fine-tune).
- GPU recomendadas: A100 40/80 GB o H100 para bf16 sin cuantizar y throughput alto; L40S o RTX 6000 Ada para despliegue en produccion moderada.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con contextos moderados, y en RTX 3090/4080 con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama previa conversion a GGUF, que no se distribuye en el repositorio.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RHAM-CORE-9B | 9,24B | 8.192 (heredado) | apache-2.0 declarada | Gated en HF, 5 descargas | Fine-tune sin documentacion ni benchmarks |
| google/gemma-2-9b-it | 9,24B | 8.192 | Terminos de uso de Gemma | Publico en HF | Base original, documentada y evaluada |
| Mistral-7B-Instruct-v0.3 | 7,25B | 32.768 | Apache-2.0 | Publico en HF | Alternativa abierta con contexto mayor y licencia permisiva real |
| Llama-3.1-8B-Instruct | 8,03B | 131.072 | Llama 3.1 Community License | Gated en HF | Contexto muy superior y ecosistema de herramientas amplio |

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni limitaciones declaradas por el autor.
- Riesgo elevado de alucinacion y de degradacion del comportamiento de la base por un ajuste fino no evaluado; no hay evidencia de que mejore a google/gemma-2-9b-it en ninguna tarea.
- Discrepancia de licencia: los metadatos declaran apache-2.0, pero el modelo base Gemma 2 esta sujeto a los terminos de uso de Gemma, que imponen restricciones de uso comercial y obligaciones de atribucion. La licencia declarada no puede prevalecer sobre la del modelo base.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a cualquier despliegue automatizado.
- Cobertura linguistica limitada a italiano e ingles segun los tags; el resto de idiomas no esta validado y puede degradarse respecto a la base.
- Sin soporte documentado de tool calling ni de modo agente, lo que limita su uso en pipelines automatizados complejos.
- Repositorio de 40,8 GB con 5 descargas y 0 likes: sin comunidad, sin issues resueltos y sin garantia de mantenimiento.
- No se distribuyen pesos cuantizados en GGUF ni AWQ/GPTQ, por lo que el despliegue en CPU o en GPUs pequenas requiere conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeoMihRam/RHAM-CORE-9B
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- Documentacion de Gemma 2: https://ai.google.dev/gemma/docs/gemma-2
