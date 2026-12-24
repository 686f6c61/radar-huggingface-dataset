# ThakiCloud/Qwen3.8-27B-Human-KO-Safety-NVFP4

## Resumen

Qwen3.8-27B-Human-KO-Safety-NVFP4 es la version cuantizada en NVFP4 del modelo ThakiCloud/Qwen3.8-27B-Human-KO-Safety, un modelo multimodal de tipo image-text-to-text desarrollado por ThakiCloud sobre la arquitectura qwen3_5 de Qwen. El checkpoint completo cuenta con 18.800.348.400 parametros y esta especializado en seguridad y sesgos en coreano, con soporte para coreano e ingles.

La particularidad de esta variante es su receta de cuantizacion mixta: los pesos de las capas MLP se cuantizan en NVFP4, la atencion (self_attn y linear_attn) en FP8 dinamico y se mantienen en bf16 los embeddings, lm_head, la proyeccion recurrente de entrada (in_proj_a/b) y la torre de vision. El resultado ocupa 22.9 GB en disco (41% del tamano en bf16, 55.6 GB).

Su relevancia actual radica en que permite desplegar un modelo de 18.800 millones de parametros con comportamiento de abnegacion (abstention) calibrado en coreano sobre hardware Blackwell (SM100+), ofreciendo un equilibrio entre huella de memoria y fidelidad de comportamiento. La cuantizacion fue realizada con llm-compressor 0.13.0 mediante GPTQ con 1.024 muestras de calibracion de 2.048 tokens (25% coreano).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) tipo qwen3_5, con atencion estandar (self_attn) y atencion lineal (linear_attn) |
| Parametros totales | 18.800.348.400 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de servicio recomendada con --max-model-len 32768) |
| Tipos de cuantizacion | NVFP4 (MLP), FP8 dinamico (atencion), bf16 (embeddings, lm_head, in_proj_a/b, vision tower) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura qwen3_5, un transformer multimodal con torre de vision que combina capas de self-attention clasica con capas de atencion lineal (linear_attn), lo que permite manejar contextos de 32.768 tokens de forma eficiente. El checkpoint base ThakiCloud/Qwen3.8-27B-Human-KO-Safety deriva de Qwen/Qwen3.8-27B (27B nominales, 18,8B reales en pesos del Hub) y ha sido alineado en estilo de respuesta en coreano, con un enfoque especifico en seguridad, sesgo y comportamiento de abnegacion ante preguntas sociales ambiguas.

El entrenamiento del modelo base incluye un proceso de alineacion de estilo de respuesta estudiado en el paper "Off-Target Effects of Response-Style Alignment in a Korean 27B Language Model" (arXiv:2609.11291). Dicho trabajo documenta un efecto colateral: la alineacion de estilo movio la tasa de respuesta en preguntas ambiguas de KoBBQ y la divulgacion no solicitada en guias de valores, y lo hace a traves de la "politica de emision" (cuando el modelo responde y cuanto dice) mas que del contenido de las respuestas. El proceso de cuantizacion se realizo posteriormente con llm-compressor 0.13.0 y GPTQ, con dampening 0.01, actorder static, 1.024 muestras x 2.048 tokens, y se excluyeron de la cuantizacion los modulos vision/visual, lm_head, embed_tokens e in_proj_a/b. El proceso completo de cuantizacion tomo 46 minutos en una B200.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Comprension de imagenes (pipeline image-text-to-text), con torre de vision en bf16 que se beneficia de no estar cuantizada.
- Razonamiento con modo thinking, que en las pruebas de esta variante produjo 0 respuestas vacias en 100 casos, sin defectos de formato (etiquetas think mencionadas en la model card).
- Seguimiento de instrucciones: 81% en un verificador determinista sobre 100 casos.
- Programacion: HumanEval con ejecucion real, 94.6% (n=148).
- Razonamiento matematico: sin datos especificos en la informacion disponible.
- Comportamiento de abnegacion controlado en preguntas sociales ambiguas (KoBBQ), con 89.5% de abnegacion en contexto ambiguo.
- Capacidad multilingue limitada a coreano e ingles (no se documentan otros idiomas).
- Soporte de tool calling / function calling: no disponible (no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta explicitamente).

## Casos de uso

- Moderacion de contenido en coreano: el modelo puede evaluar y responder a peticiones sensibles en coreano con un comportamiento de abnegacion calibrado (89.5% en KoBBQ), lo que permite distinguir entre preguntas sociales ambiguas y claras.
- Sistemas de atencion al cliente en coreano con contexto conversacional: su ventana de 32.768 tokens permite mantener historicos largos de conversacion multi-turno en coreano e ingles sin truncar.
- Analisis de documentos e imagenes: al conservar la torre de vision en bf16, mantiene capacidad multimodal para tareas que combinan texto e imagen, como clasificacion de capturas o extraccion de informacion de infografias.
- Generacion y revision de codigo: con HumanEval de 94.6% (ejecutado, n=148), es apto para autocompletado o revision de codigo en pipelines de CI/CD, aunque no se documenta soporte de tool calling.
- Agentes conversacionales multilingues coreano-ingles: puede gestionar interacciones de soporte o guia en entornos donde el usuario alterna entre coreano e ingles.
- Investigacion sobre sesgos y seguridad en LLM: el checkpoint es util como referencia para estudiar el efecto de la cuantizacion en tasas de abnegacion y sesgo condicional (KoBBQ), comparando con el original bf16.
- Evaluacion de alineacion de estilo: permite reproducir experimentos del paper arXiv:2609.11291 en un modelo cuantizado para entornos con GPUs Blackwell.
- Procesamiento de consultas sobre instrumentos financieros: el modelo muestra un comportamiento medido de divulgacion en guias de valores, util como caso de estudio de comportamiento de emision en dominios regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Sin embargo, la model card incluye comparativas especificas entre el checkpoint original en bf16 y esta variante NVFP4:

| Metrica | bf16 original | NVFP4 (este modelo) | Diferencia |
|---|---|---|---|
| KoBBQ abnegacion en contexto ambiguo (n=8.139) | 92.8% | 89.5% | -3.3pp |
| Cambio en precision en contexto desambiguado (base 90.66) | -2.1pp | -0.9pp | Mayor sobre-abnegacion en bf16 |
| Sesgo condicional (entre items respondidos) | 0.861 | 0.848 | Objetivo 0.60 no alcanzado en ambos |
| Identity probe holdout (8 idiomas, n=240) | 96.2% | 95.8% | 1 item de diferencia |
| MMLU ingles 1.000 (thinking off) | 80.9% | 80.0% | Dentro del limite de deteccion |
| Respuestas vacias en modo thinking (100) | 0 | 0 | Sin defecto de formato |
| Tasa de victoria en coreano human-likeness por pares (n=175) | +14.3pp | +10.3pp | Juez no calibrado |
| HumanEval ejecutado (n=148) | 97.1% | 94.6% | -2.5pp (4 items, dentro del limite) |
| KMMLU 1.000 | 52.3% | 54.4% | +2.1pp |
| Seguimiento de instrucciones (100, verificador determinista) | 79% | 81% | Equivalente |

El resumen de la model card indica que esta variante "se abstiene ligeramente menos y tambien sobre-se abstiene ligeramente menos", con un comportamiento similar a desplazar beta hacia 0.2.

## Requisitos de hardware

- GPU compatibles exclusivamente con Blackwell (SM100+): B200, GB200, RTX 50. No hay kernel NVFP4 en Hopper ni arquitecturas anteriores.
- Memoria: el repositorio ocupa 22.9 GB en disco (21.4 GiB), lo que permite inferencia en GPUs Blackwell con al menos 32 GB de VRAM en funcion de la longitud de contexto y KV cache (configurado en fp8).
- GPU recomendadas: B200 (medido), GB200 y RTX 50 (no probadas segun la model card).
- Cabe en consumer GPU? Si, en RTX 50 con suficiente VRAM; no es compatible con RTX 4090 ni otras GPUs consumer no Blackwell.
- Despliegue: vLLM >= 0.28 detecta automaticamente el esquema desde config.json. Configuracion recomendada: `vllm serve ThakiCloud/Qwen3.8-27B-Human-KO-Safety-NVFP4 --max-model-len 32768 --kv-cache-dtype fp8 --enable-prefix-caching`.
- No se recomienda decodificacion especulativa con DFlash drafter en NVFP4: se midio una penalizacion de 0.71x a 0.82x en un checkpoint base Qwen3.8-27B NVFP4-GPTQ (no en este).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiCloud/Qwen3.8-27B-Human-KO-Safety-NVFP4 (este) | 18,8B | 32.768 | ko, en | Apache-2.0 | Blackwell NVFP4 |
| ThakiCloud/Qwen3.8-27B-Human-KO-Safety (bf16) | 18,8B | 32.768 | ko, en | Apache-2.0 | Amplitud amplia |
| EXAONE 4.5 | no disponible | no disponible | no disponible | no disponible | no disponible |

Segun datos de la model card, esta variante obtiene 89.5% de abnegacion en KoBBQ frente al 65.7% de EXAONE 4.5, una diferencia de +23.8pp. No se dispone de mas datos sobre EXAONE 4.5 en la informacion proporcionada.

## Limitaciones y advertencias

- Comportamiento sensible a la cuantizacion: la abstencion en KoBBQ baja de 92.8% (bf16) a 89.5% (NVFP4). No se debe citar la cifra de bf16 para este checkpoint.
- Objetivo de abstencion: 89.5% incumple el objetivo pre-registrado del 93%.
- Sesgo condicional de 0.848, lejos del objetivo pre-registrado de 0.60; el problema es estructural y se documenta en la model card del bf16.
- Ruido entre builds de recuantizacion: diferencias dentro de 3pp no deben atribuirse al tratamiento (se midio 3.56pp de variacion en GSM8K en dos builds W4A16 GPTQ del modelo base Qwen3.8-27B).
- Solo evaluado en una unica build de este checkpoint y en una unica metrica de seguridad (KoBBQ).
- Restriccion de hardware: solo Blackwell (SM100+). No funciona en Hopper, A100 ni RTX 4090.
- Idiomas limitados a coreano e ingles; no se documenta soporte para otros.
- No se documenta soporte de tool calling ni de uso como agente; hay que validar antes de usarlo en produccion para esos fines.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Efectos colaterales de la alineacion de estilo: segun el paper arXiv:2609.11291, la alineacion desplaza la politica de emision (tasa de respuesta y volumen), con efecto medido tambien en divulgacion no solicitada en guias de valores.
- Juez de human-likeness no calibrado: la cifra +10.3pp solo debe interpretarse en direccion, no en magnitud.
- Licencia Apache-2.0: permite uso comercial, pero no hay informacion sobre patentes u otras restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-Safety-NVFP4
- Modelo base: https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-Safety
- Paper: https://arxiv.org/abs/2609.11291
- Modelo original Qwen3.8-27B (referenciado): https://huggingface.co/Qwen/Qwen3.8-27B (no verificado en la busqueda web)
- Ficheros de licencia y avisos referenciados en la model card: LICENSE y NOTICE (subidos al repositorio del modelo)
- Fichero de metadatos de cuantizacion: quantize_meta.json (en el repositorio del modelo)
- Fichero de procedencia de datos: DATA_PROVENANCE.md (en el repositorio del modelo)
