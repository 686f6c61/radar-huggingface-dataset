# ZYT-AI/WorldWalker-1.5-122B-A10B

## Resumen

WorldWalker-1.5-122B-A10B es un modelo de lenguaje de tipo Mixture of Experts (MoE) publicado por ZYT-AI en Hugging Face. El identificador del modelo indica una arquitectura con aproximadamente 122.000 millones de parametros totales y unos 10.000 millones de parametros activos por token, lo que lo situa en la categoria de modelos MoE de gran escala pero con coste de inferencia contenido. El tag `qwen3_5_moe` sugiere que deriva de la familia Qwen 3.5 MoE, aunque no se dispone de documentacion que confirme la relacion exacta.

El repositorio ocupa 125,9 GB en formato safetensors, un tamano coherente con pesos en precision bf16/fp16 para un modelo de 122B parametros. El modelo fue creado el 18 de diciembre de 2026 y actualizado el 20 de diciembre de 2026. Por el momento no cuenta con model card publica, licencia declarada, idiomas especificados ni resultados de benchmarks, y las metricas de adopcion son minimas (6 descargas, 0 likes). Su relevancia actual es limitada: se trata de un lanzamiento muy reciente y sin documentacion tecnica verificable, por lo que cualquier evaluacion debe considerarse preliminar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (tag `qwen3_5_moe`) |
| Parametros totales | 122B (segun nombre del modelo) |
| Parametros activos | 10B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, probablemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tag `qwen3_5_moe` indica que el modelo emplea una arquitectura de tipo Mixture of Experts basada en la familia Qwen 3.5. En un MoE de este tipo, cada token activa unicamente un subconjunto de expertos, de modo que el modelo tiene 122B parametros totales pero solo ~10B activos por token, lo que reduce el coste computacional de la inferencia respecto a un modelo denso del mismo tamano. El repositorio pesa 125,9 GB, consistente con pesos en bf16/fp16 sin cuantizar.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF/DPO, la longitud de contexto nativa ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Tampoco hay model card que describa el proceso de entrenamiento o las tecnicas de alineacion aplicadas.

## Capacidades

- Generacion de texto y razonamiento: capacidades esperables en un modelo MoE de 122B, aunque no verificadas por benchmarks publicos.
- Generacion de codigo y matematicas: presumible por la familia Qwen 3.5, sin datos confirmatorios.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion comparativa de MoE de gran escala: el modelo puede servir como referencia para estudiar el comportamiento de arquitecturas MoE de 122B/10B activos frente a modelos densos equivalentes en tareas de generacion y razonamiento.
- Experimentacion academica con tecnicas de cuantizacion: al publicarse en safetensors, permite aplicar cuantizacion (GPTQ, AWQ, GGUF) y medir el impacto en calidad y latencia sobre un MoE de gran tamano.
- Prototipado de asistentes conversacionales de contexto largo: si el contexto nativo resulta amplio (dato no disponible), podria emplearse en dialogos multi-turno, pero requiere validacion previa.
- Investigacion sobre eficiencia de inferencia: la relacion 122B totales / 10B activos lo hace adecuado para medir throughput y latencia en GPUs de gama alta con frameworks como vLLM.
- Fine-tuning experimental: el formato safetensors facilita el ajuste fino con LoRA/QLoRA sobre dominios especificos, aunque el tamano exige infraestructura multi-GPU.
- Base para destilacion: un MoE de este tamano puede utilizarse como profesor para destilar capacidades en modelos mas pequenos, siempre que se verifique su calidad mediante evaluaciones propias.
- Benchmarking interno de pipelines de despliegue: util para probar configuraciones de vLLM, TGI o SGLang con modelos MoE de gran escala antes de adoptar modelos comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: ~245 GB (122B parametros x 2 bytes), lo que exige al menos 4 GPUs de 80 GB (A100/H100) o 3 H100 de 80 GB con margen para KV cache.
- VRAM estimada en cuantizacion 8 bits: ~122 GB, viable en 2x H100 80GB o 2x A100 80GB.
- VRAM estimada en cuantizacion 4 bits: ~61 GB, viable en 1x H100 80GB o 1x A100 80GB; en consumer GPU solo cabria en configuraciones multi-GPU (por ejemplo, 2x RTX 4090 24GB con reparto de capas).
- GPU recomendadas: H100 80GB, A100 80GB, H200; para cuantizacion agresiva, 2x RTX 4090 24GB o 1x RTX 6000 Ada 48GB.
- Opciones de despliegue: vLLM y SGLang son las opciones mas adecuadas para MoE de gran escala; llama.cpp/Ollama solo serian viables con cuantizacion GGUF de 4 bits o inferior y reparto multi-GPU.
- Latencia y throughput estimados: no disponible (no hay mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WorldWalker-1.5-122B-A10B | 122B / 10B | no disponible | no disponible | Hugging Face (ZYT-AI) |
| Qwen3 MoE (referencia de familia) | ~235B / ~22B (Qwen3-235B-A22B) | hasta 128K en variantes publicadas | Apache 2.0 en variantes abiertas | Hugging Face (Qwen) |
| Mixtral 8x22B | 141B / 39B | 64K | Apache 2.0 | Hugging Face (Mistral AI) |
| DeepSeek-V3 | 671B / 37B | 128K | MIT (variantes abiertas) | Hugging Face (DeepSeek) |

La comparativa es orientativa: no hay datos publicados de WorldWalker-1.5-122B-A10B que permitan contrastar calidad, contexto real ni licencia frente a estos modelos. La relacion 122B/10B lo situa en un regimen de activacion mas baja que Mixtral 8x22B o Qwen3-235B-A22B, lo que podria reducir el coste de inferencia a cambio de menor capacidad por token.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre datos de entrenamiento, alineacion, sesgos ni evaluaciones, lo que impide valorar su fiabilidad en produccion.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; debe contactarse con el autor antes de cualquier despliegue.
- Riesgo de alucinacion desconocido: sin benchmarks ni evaluaciones de seguridad publicadas.
- Idiomas no especificados: no se puede garantizar cobertura multilingue ni calidad en castellano.
- Longitud de contexto no disponible: imposible planificar casos de uso que dependan de ventanas largas.
- Adopcion minima (6 descargas, 0 likes): no hay evidencia de comunidad que haya validado el modelo.
- Posible derivacion de Qwen 3.5 MoE: si el modelo es un fine-tuning de una base Qwen, podria heredar restricciones de la licencia original, no reflejadas en el repositorio.
- Tamano de 125,9 GB: requiere infraestructura multi-GPU significativa, lo que limita su uso a entornos con recursos elevados.

## Enlaces

- Hugging Face: https://huggingface.co/ZYT-AI/WorldWalker-1.5-122B-A10B
