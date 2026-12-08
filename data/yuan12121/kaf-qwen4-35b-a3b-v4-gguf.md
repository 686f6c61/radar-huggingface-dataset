# yuan12121/KAF-Qwen4-35B-A3B-v4-GGUF

## Resumen

KAF-Qwen4-35B-A3B-v4-GGUF es un ajuste fino (fine-tuning) del modelo Qwen4-35B-A3B de Alibaba Cloud, orientado a mantener conversaciones cotidianas breves en japones con el estilo de un personaje ficticio inspirado en la artista KAF. Lo desarrolla el usuario independiente yuan12121 como proyecto de fan no oficial, sin vinculacion con KAMITSUBAKI STUDIO ni con la artista. El modelo se distribuye unicamente en formato GGUF cuantizado a Q4_K_M, listo para ejecutarse con llama.cpp.

El modelo base es un transformer con arquitectura Mixture-of-Experts (MoE) de 56.376.690.560 parametros totales, del que se activa un subconjunto por token (la nomenclatura "A3B" sugiere aproximadamente 3.000 millones de parametros activos, aunque el dato exacto no esta confirmado en la informacion disponible). Sobre el se aplico un LoRA de rango 16 con 1.942 ejemplos de dialogo y se fusiono en los pesos finales antes de cuantizar.

La relevancia de esta ficha es acotada: no es un modelo de proposito general ni un lanzamiento de investigacion, sino un artefacto de nicho linguistico (solo japones) y de personaje. Resulta util como ejemplo practico de pipeline de ajuste fino con Unsloth sobre un MoE grande, de la tecnica de mantener las tablas PLE (per-layer embeddings) en CPU para reducir VRAM, y de la publicacion de un unico GGUF cuantizado con verificacion SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) heredada de Qwen4-35B-A3B; 40 capas, 256 expertos por capa segun la model card |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible (la nomenclatura A3B apunta a ~3B activos, sin confirmacion) |
| Longitud de contexto | no disponible como spec oficial; el ejemplo de despliegue usa `-c 2048` |
| Tipos de cuantizacion | Q4_K_M (pesos principales) y Q5_0 para las tablas PLE |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (unico archivo publicado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE de 40 capas con 256 expertos por capa. El ajuste se realizo con Unsloth LoRA sobre la version Q8_0 del modelo base: 2 epocas, 244 pasos de actualizacion, rango 16, alpha 16, dropout 0, adaptadores all-linear y torre de vision congelada. La optimizacion uso AdamW con tasa de aprendizaje 1e-4, scheduler cosine y warmup ratio 0.05. La entrada se limito a 1.536 tokens, con batch 1 y acumulacion de gradiente 16, calculando la perdida sobre todas las intervenciones del asistente.

El conjunto de entrenamiento consta de 1.942 dialogos y un conjunto de validacion de 172; la perdida de validacion del checkpoint final antes de cuantizar fue de aproximadamente 2,50. El checkpoint-244 se fusiono en los pesos y se convirtio a un unico GGUF Q4_K_M. Una innovacion tecnica relevante es el tratamiento de las tablas PLE (`per_layer_token_embd.weight`): se cuantizan a Q5_0 y se fuerzan a CPU con `--override-tensor`, ocupando unos 13,1 GiB de RAM del sistema en lugar de VRAM. El autor verifico que en 29.604 de 30.720 pares de factores LoRA (gate, up, down por experto y capa) los pesos cambiaron tras la cuantizacion, mientras que en 1.116 el delta original era cero.

## Capacidades

- Generacion de texto conversacional breve en japones, con respuestas tipicas de una a tres frases.
- Interpretacion de un personaje ficticio definido por system prompt (estilo coloquial, sin listas ni descripciones de acciones).
- Conversacion multi-turno de corta duracion (el ejemplo de despliegue fija 2.048 tokens de contexto).
- Respuesta tanto a entradas en japones como en chino, produciendo salida en japones segun el system prompt del autor.
- Soporte de plantilla de chat via `--jinja` en llama.cpp.
- Interruptor de modo razonamiento mediante `chat_template_kwargs.enable_thinking=false` (etiquetas think del modelo base, desactivadas en el ejemplo).
- No se documenta soporte de tool calling, function calling, agentes, vision operativa ni audio en esta variante.

## Casos de uso

- Prototipado de chatbots de personaje en japones: el modelo mantiene un registro coloquial coherente con un system prompt detallado, adecuado para demos de personajes virtuales o ficcion interactiva.
- Pruebas de integracion con llama.cpp: sirve como caso de referencia para desplegar un MoE grande cuantizado con tablas PLE en CPU mediante `--override-tensor`.
- Experimentos de ajuste fino con Unsloth sobre modelos MoE: el repositorio documenta hiperparametros, verificacion de fusion de LoRA y hashes, util como plantilla reproducible.
- Generacion de dialogos sinteticos de estilo cotidiano en japones para aumentar datasets de conversacion de dominio acotado.
- Evaluacion de tecnicas de cuantizacion: permite comparar el comportamiento de Q4_K_M con PLE en Q5_0 frente al modelo base en Q8_0 en tareas de dialogo corto.
- Educacion e investigacion sobre etica de modelos de personaje: util para estudiar como un system prompt restringe identidad, autoria y suplantacion en modelos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta perdida de validacion (~2,50) y dos ejemplos cualitativos de conversacion; no hay datos de MMLU, HumanEval, GSM8K ni metricas de dialogo estandarizadas.

## Requisitos de hardware

- VRAM estimada: unos 17.900 MiB en GPU con el GGUF Q4_K_M y las tablas PLE desplazadas a CPU (medicion del autor en NVIDIA A800 80 GB).
- RAM del sistema: aproximadamente 13,1 GiB adicionales para `per_layer_token_embd.weight` en CPU.
- GPU recomendadas: A800 80 GB verificada; A100 80 GB y H100 como alternativas por capacidad. No se ha verificado en GPUs de consumo.
- GPU de consumo: no confirmado. El tamano del archivo (33,60 GiB) y los 17,9 GiB de VRAM medidos hacen inviable su ejecucion completa en GPUs de 24 GB sin offloading adicional.
- Opciones de despliegue: llama.cpp (`llama-server`) con `-ngl 36`, `--fit off`, `--override-tensor` para PLE y `--jinja`; commit de referencia `aa16847d`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| KAF-Qwen4-35B-A3B-v4 | 56,4 B (MoE) | no disponible (ejemplo a 2048) | ja | Apache 2.0 | GGUF Q4_K_M | Ajuste de personaje, fan-made |
| Qwen4-35B-A3B (base) | 56,4 B (MoE) | no disponible | multilingue | Apache 2.0 | safetensors, GGUF | Modelo generalista de Alibaba Cloud |
| Unsloth Qwen4-35B-A3B-GGUF | 56,4 B (MoE) | no disponible | multilingue | Apache 2.0 | GGUF (Q8_0 y otras) | Conversion cuantizada del base, usada como punto de partida |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: solo genera japones y esta disenado para dialogos cortos; la precision en respuestas factuales o conversaciones largas no se ha evaluado.
- Riesgo de alucinacion alto en temas facticos; el propio autor advierte que no es apto para citar declaraciones reales de la artista.
- Mezcla de caracteres: pueden aparecer caracteres chinos simplificados dentro del japones (el ejemplo documenta "特别" en lugar de la forma japonesa).
- Sesgos: no documentados; al derivar de un modelo base multilingue y entrenarse con dialogos de estilo unico, puede reproducir estereotipos de personaje o de registro coloquial.
- Licencia: los pesos se distribuyen bajo Apache 2.0 con copyright de Alibaba Cloud para el modelo base, pero nombres de artistas, imagenes y obras de terceros quedan fuera de la licencia; el uso comercial del personaje puede tener implicaciones adicionales no cubiertas.
- Proyecto no oficial: sin respaldo de KAMITSUBAKI STUDIO ni de la artista; no debe presentarse como representacion oficial.
- Despliegue delicado: requiere flags especificos (`--override-tensor`, `--fit off`) y un commit concreto de llama.cpp; no verificado en Colab L4 ni en GPUs de consumo.
- Sin datos de benchmarks ni evaluacion de seguridad; no recomendado para produccion sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/yuan12121/KAF-Qwen4-35B-A3B-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversion Unsloth Q8_0: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Revision fija en ModelScope: https://modelscope.cn/models/unsloth/Qwen4-35B-A3B-GGUF/files?Revision=6b94cc330b7c7dad0baf05766125191a48269cd8
- Commit de llama.cpp verificado: https://github.com/ggml-org/llama.cpp/commit/aa16847d7c49c1094d076dc8e1cdd2413b485a98
