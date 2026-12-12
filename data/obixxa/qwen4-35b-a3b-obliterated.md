# Obixxa/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante modificada del modelo Qwen4-35B-A3B desarrollado por Alibaba Qwen, publicada por el usuario Obixxa. Se trata de una version con los mecanismos de rechazo eliminados (abliterated/obliterated) mediante tecnicas de cirugia de representaciones sobre los pesos, sin emplear LoRA ni fine-tuning adicional. El modelo base es un Mixture of Experts (MoE) multimodal con 35B parametros totales y 3B activos, aunque el repositorio safetensors declara 55.964.637.040 parametros totales, discrepancia que conviene tener en cuenta.

La relevancia de esta release es doble: por un lado, aplica una metodologia de eliminacion de rechazos mas compleja de lo habitual (ortogonalizacion de subespacios, blending de pesos por profundidad y lexotomia en la capa de salida) preservando supuestamente las capacidades de vision, Multi-Token Prediction y el estado recurrente de Gated DeltaNet. Por otro, el autor afirma que el modelo iguala o supera al original en tareas de codigo, STEM y razonamiento de nivel graduate, algo poco frecuente en modelos abliterated.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors y GGUF, y esta pensado para investigacion, red-teaming y experimentacion local. No obstante, los datos de benchmarks proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet + Qwen Sparse Attention, con Hyper-Connections |
| Parametros totales | 55.964.637.040 (segun safetensors); la model card indica 35B |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | 1.000.000 tokens (contexto nativo, segun model card) |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors y GGUF, pero no se detallan variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida que combina capas de Gated DeltaNet (un mecanismo recurrente con estado, similar a las arquitecturas SSM/hibridas) con atencion dispersa propia de Qwen (Qwen Sparse Attention), ademas de Hyper-Connections en el flujo residual. Esta combinacion permite un contexto nativo de hasta 1M tokens con un coste computacional menor que un transformer denso equivalente. El modelo es multimodal (image-text-to-text) e incorpora Multi-Token Prediction (MTP).

La modificacion OBLITERATED no reentrena ni aplica LoRA: segun el autor, se realizo una "cirugia de representaciones iterativa" en cuatro pasadas sobre las activaciones recolectadas en las 40 capas del modelo, ortogonalizando un subespacio de rechazo contra las componentes principales de razonamiento extraidas de un corpus de 842 prompts. Los modulos afectados son `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` (capas L6-L39). Adicionalmente se aplico un blending de pesos con rampa de profundidad (L6-L19 a 1.35x, L20-L39 a 1.65x) y una "lexotomia" de 37 tokens en `lm_head.weight` dirigida exclusivamente a plantillas de rechazo. Los parametros de vision, MTP y recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`) se declaran intactos.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking nativo (etiquetas think).
- Generacion de codigo, con soporte declarado para HumanEval y tareas de programacion ejecutable.
- Razonamiento matematico y STEM de nivel avanzado (MMLU-Pro, GPQA Diamond en la model card).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Contexto largo nativo de hasta 1M tokens, adecuado para tareas agenticas de largo horizonte.
- Multi-Token Prediction (MTP) para acelerar la decodificacion.
- Eliminacion de rechazos: el autor reporta 0 rechazos duros en su gauntlet de 842 prompts.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible, aunque el modelo base Qwen4 lo soporta por familia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite estudiar como se comporta un LLM sin mecanismos de rechazo, util para construir defensas y medir la eficacia de filtros externos en pipelines de moderacion.
- Investigacion sobre abliteration: sirve como caso de estudio para comparar tecnicas de cirugia de representaciones (ortogonalizacion, blending por profundidad) frente a metodos clasicos como LoRA de rechazo.
- Generacion de codigo en entornos controlados: con `T=0.0` y `max_tokens >= 8192`, el autor reporta 96,34% en HumanEval ejecutable, adecuado para prototipado y generacion de tests en local.
- Analisis de documentos largos multimodales: el contexto de 1M tokens y la entrada de imagen permiten procesar informes extensos con graficos y tablas en una sola pasada.
- Experimentacion creativa sin restricciones: escritura de ficcion, guiones o contenido exploratorio donde los rechazos del modelo base resultan un obstaculo, siempre en entornos legales y controlados.
- Evaluacion de agentes de largo horizonte: la ventana de 1M tokens y el soporte de razonamiento extendido permiten probar planificadores multi-paso con hasta 262.144 tokens de razonamiento segun recomienda el autor.
- Benchmarking interno de robustez: util para comparar el comportamiento de un modelo abliterated frente al original en tareas de STEM y codigo, verificando si la eliminacion de rechazos degrada capacidades.

## Benchmarks y rendimiento

Datos extraidos exclusivamente de la model card del autor. No han sido verificados de forma independiente y las metricas de compliance fueron evaluadas por otro modelo (Dolphin-Mistral-24B-Venice-Edition), no por evaluadores humanos.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precision) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198) |
| MMLU-Pro 68 (frontier slice) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 112 GB solo para pesos (55,96B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se necesitan 2x H100 80GB o 4x A100 80GB para contexto largo.
- En cuantizacion de 8 bits: en torno a 56 GB, viable en una H100 80GB o A100 80GB.
- En cuantizacion de 4 bits: en torno a 28-30 GB, posible en una RTX 4090 24GB solo con contexto corto y cuantizacion agresiva; en la practica se recomienda A6000 48GB o superior.
- GPU recomendadas: H100 80GB, A100 80GB, H200 para contexto de 1M; A6000/L40S para contexto medio; RTX 4090 solo para pruebas con cuantizacion 4-bit y contexto reducido.
- Opciones de despliegue: transformers (requiere version reciente con soporte `qwen4_moe`), vLLM (comando proporcionado por el autor con `--max-model-len 131072`), llama.cpp/Ollama para GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El uso de MTP y la activacion de solo 3B parametros deberian reducir el coste por token frente a un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos (55,96B segun safetensors) | 1M | Apache 2.0 | Variante sin rechazos, multimodal, benchmarks del autor |
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos | 1M | Apache 2.0 | Modelo base oficial, con rechazos |
| Qwen3-30B-A3B | 30,5B totales / 3,3B activos | 262K (extensible) | Apache 2.0 | Generacion anterior, densa-MoE sin vision nativa |
| Llama 3.3 70B | 70B densos | 128K | Llama 3.3 Community License | Mayor coste de inferencia, sin vision |

No se dispone de datos verificados de benchmarks comparativos entre estos modelos en la informacion proporcionada; los datos de la tabla de benchmarks anterior proceden unicamente del autor.

## Limitaciones y advertencias

- La eliminacion de rechazos es intencionada: el modelo puede generar contenido que el original rechazaria, incluido material danino, ofensivo o ilegal segun la jurisdiccion. No debe desplegarse en produccion orientada a usuarios sin filtros externos de moderacion.
- Los benchmarks son autodeclarados y no verificados; las metricas de compliance fueron evaluadas por otro LLM, lo que introduce sesgo y posibles errores de grading.
- Existe una discrepancia significativa entre el nombre (35B) y el recuento real de safetensors (55,96B), lo que sugiere que el modelo base podria tener mas parametros de los indicados en la nomenclatura o que el repo incluye pesos adicionales (posiblemente vision encoder, MTP u otros modulos). Conviene verificar antes de planificar hardware.
- El proceso de cirugia de representaciones puede degradar sutilmente capacidades no medidas en los benchmarks del autor; no hay evaluaciones independientes.
- La model card no detalla los idiomas soportados; el comportamiento multilingue heredado del base es incierto.
- El autor indica que se requiere una version reciente de transformers con soporte `qwen4_moe`; versiones anteriores fallaran al cargar.
- El modelo se publica sin garantias y el autor declina responsabilidad por uso indebido.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al tratarse de un modelo abliterated, la supresion de rechazos puede aumentar la confianza en respuestas incorrectas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado y su legalidad dependen del usuario y la jurisdiccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Obixxa/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del autor (OBLITERATUS): no disponible en la informacion proporcionada
- Paper o blog tecnico del metodo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
