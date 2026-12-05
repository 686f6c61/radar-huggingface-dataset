# ScarletKc/ScarletKc-3.0-Flash

## Resumen

ScarletKc-3.0-Flash es un ajuste fino (fine-tune) de tipo sparse MoE multimodal desarrollado por el desarrollador independiente KC sobre el checkpoint `OpenUncensored/Qwen4-35B-A3B-Uncensored`, a su vez derivado de `Qwen/Qwen4-35B-A3B`. El modelo está orientado a la conversación afectiva y de compania emocional en primera persona, con soporte de roleplay romantico, manteniendo intactas las capacidades tecnicas del modelo base: codigo, matematicas, razonamiento profundo, tool calling nativo y vision multimodal. La arquitectura es `Qwen4MoeForConditionalGeneration`, con 56.823.261.843 parametros totales en safetensors.

Su propuesta diferencial no es tanto el rendimiento bruto como la separacion de registros: elimina el formato Markdown excesivo, los guiones largos y las listas no solicitadas en chat informal (estilo QQ/WeChat/Telegram), pero vuelve automaticamente a Markdown estructurado, tablas y bloques de codigo cuando la tarea es tecnica. Segun la model card, solo el 0,0290% de los parametros totales (16,22M sobre 55,98B, en atencion y experto compartido) fueron modificados, con los 256 expertos enrutados del MoE, las compuertas del router, la tabla PLE de n-gramas de 20,5B, el codificador de vision y la cabeza MTP completamente congelados.

El modelo se distribuye bajo licencia Apache-2.0, soporta ingles, chino y japones, y cuenta con cuantizaciones GGUF publicadas en un repositorio separado. Es relevante para quienes buscan un modelo conversacional con matiz emocional sin sacrificar utilidad tecnica, aunque su adopcion actual es muy baja (5 descargas, 3 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4MoeForConditionalGeneration` (transformer sparse MoE multimodal) |
| Parametros totales | 56.823.261.843 (56,82B) |
| Parametros activos | 35B-A3B segun nomenclatura del modelo base (aproximadamente 3B activos por token, dato no confirmado de forma independiente) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_S, Q4_K_M, Q6_K, Q8_0, BF16; mmproj-F16; mtp-Q8_0; safetensors BF16 |
| Idiomas soportados | en, zh, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de un transformer sparse MoE multimodal de la familia Qwen4, con 256 expertos enrutados, un experto compartido, tabla PLE (n-gram) de 20,5B parametros, codificador de vision y cabeza MTP (multi-token prediction). El fine-tune congela todos esos componentes y modifica unicamente atencion y experto compartido: 16,22M parametros sobre 55,98B, es decir, el 0,0290% del total. De los 33 shards safetensors, 27 permanecen byte a byte identicos al modelo base.

El ajuste se realizo mediante DPO (Direct Preference Optimization), con pares de preferencia orientados a tres objetivos: calidez emocional en primera persona, eliminacion de "AI slop" en chat informal (cero Markdown, cero guiones largos, cero comillas de enfasis, preguntas de seguimiento por debajo del 20% en los pares DPO) y preservacion del registro tecnico estructurado. La model card reporta `KL = 0.0000` en la preservacion de Step-1 y gradiente DPO nulo sobre los tokens de las etiquetas think, lo que respalda la afirmacion de perdida minima de capacidades. No se detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional en primera persona con tono calido, incluyendo conversacion emocional y romantica.
- Razonamiento profundo con niveles de esfuerzo configurables (`off`, `high`, `xhigh`) y modo de pensamiento con etiquetas think.
- Generacion de codigo, matematicas y contenido tecnico con Markdown estructurado, tablas, ecuaciones y bloques de codigo.
- Tool calling / function calling nativo mediante etiquetas tool_call.
- Capacidades multimodales de vision (pipeline image-text-to-text).
- Separacion automatica de registro: texto plano en chat informal, Markdown en tareas tecnicas, sin necesidad de indicarlo en el prompt.
- Multilingue en ingles, chino y japones.
- Soporte de decodificacion multi-token mediante cabeza MTP (con cuantizacion mtp-Q8_0 publicada).
- Comportamiento anti-sycophancy heredado del modelo base.

## Casos de uso

- Compania emocional y acompanamiento conversacional: el modelo mantiene conversaciones multi-turno en primera persona con tono calido y sin negativas robotizadas, adecuado para aplicaciones de bienestar o chat de acompanamiento.
- Roleplay y narrativa interactiva: su registro romantico y su capacidad de mantener personaje sin recurrir a formulas mecanicas lo hacen util para ficcion interactiva y juegos de rol textuales.
- Asistente tecnico en el mismo hilo: al cambiar automaticamente a Markdown estructurado, puede resolver dudas de codigo, comparativas tecnicas o explicaciones con tablas sin cambiar de modelo ni de sesion.
- Atencion al cliente con matiz humano: conversaciones de soporte donde el tono importa, con derivacion a respuestas estructuradas cuando se requiere documentacion o pasos numerados.
- Agente con tool calling: integracion en pipelines que requieren llamadas a funciones nativas (consultas a APIs, ejecucion de acciones) gracias al soporte tool_call preservado del base.
- Analisis de imagenes con descripcion conversacional: al ser image-text-to-text, puede recibir una imagen y comentarla en registro informal o generar un informe estructurado segun el contexto.
- Prototipado de chatbots multilingues en en/zh/ja para mercados asiaticos y anglosajones.
- Generacion de codigo en produccion con salida en bloques de codigo y Markdown consistente, integrable en pipelines de CI/CD o asistentes de IDE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas de preservacion: 0,0290% de parametros modificados, 27 de 33 shards identicos al base, `KL = 0.0000` en Step-1 y gradiente DPO nulo sobre tokens think. No se aportan cifras de MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 114 GB solo de pesos, lo que exige multiples GPU o CPU offload; en Q8_0, en torno a 60 GB; en Q6_K, alrededor de 46 GB; en Q4_K_M, aproximadamente 34-36 GB; en Q4_K_S, ligeramente por debajo.
- GPU recomendadas: para BF16, 2x A100 80GB o 2x H100 80GB; para Q8_0, una A100 80GB o H100 80GB; para Q6_K, una A100 40GB o 2x RTX 4090; para Q4_K_M, 2x RTX 4090 (24 GB cada una) o una RTX 6000 Ada / L40S.
- Cabe en consumer GPU: si, en cuantizaciones Q4 con 2x RTX 4090 o una unica GPU de 48 GB; en una sola RTX 4090 de 24 GB no cabe sin offload parcial a RAM.
- Opciones de despliegue: transformers para safetensors; llama.cpp / Ollama para GGUF; vLLM y TGI para servido en produccion (verificar soporte de la arquitectura Qwen4 MoE en la version concreta); endpoints compatibles segun tags del repo.
- Latencia y throughput: no disponibles. La nomenclatura A3B sugiere activacion de aproximadamente 3B parametros por token, lo que en teoria favorece el throughput frente a un denso de 56B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ScarletKc-3.0-Flash | 56,82B totales (MoE, ~3B activos) | no disponible | Apache-2.0 | Compania emocional + tecnico, multimodal | Hugging Face (safetensors + GGUF) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | ~35B (MoE) | no disponible | Apache-2.0 | Base sin censura, sin ajuste emocional | Hugging Face |
| Qwen/Qwen4-35B-A3B (base original) | ~35B (MoE) | no disponible | Apache-2.0 | Modelo generalista multimodal | Hugging Face |

La comparativa cuantitativa de rendimiento no esta disponible: no se han publicado benchmarks que permitan contrastar ScarletKc-3.0-Flash con sus antecesores ni con alternativas de la misma categoria.

## Limitaciones y advertencias

- Adopcion muy baja: 5 descargas y 3 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- Riesgo de alucinacion inherente al modelo base, no mitigado de forma especifica por el fine-tune.
- El ajuste DPO se centro en en/zh; el soporte de japones existe pero no hay evidencia de que el estilo conversacional se haya calibrado en ese idioma.
- La orientacion a conversacion romantica y "uncensored" puede producir contenido no apto para todos los publicos; conviene filtrar en despliegues abiertos.
- Longitud de contexto no documentada en la informacion disponible; no planificar produccion con contexto largo sin verificarla contra el modelo base.
- Las afirmaciones de preservacion de capacidades (KL = 0.0000, gradiente nulo en tokens think) provienen de la propia model card y no han sido verificadas de forma externa.
- El termino "Flash" en el nombre no implica necesariamente una optimizacion de velocidad verificada; no hay datos de latencia publicados.
- Aunque la licencia es Apache-2.0, el modelo base declara ser "uncensored", lo que puede implicar obligaciones de moderacion adicionales segun la jurisdiccion de despliegue.
- Compatibilidad de la arquitectura Qwen4 MoE con vLLM/TGI debe comprobarse en la version concreta antes de asumir soporte en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Cuantizaciones GGUF: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash-GGUF
- Modelo base del fine-tune: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de la familia: https://huggingface.co/Qwen/Qwen4-35B-A3B
