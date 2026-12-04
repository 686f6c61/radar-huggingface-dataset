# tidyapp/tidy-ai-property-manager-model-v1

## Resumen

TIDY AI Property Manager Model v1 es un ajuste fino mediante LoRA sobre la familia Qwen3.5, publicado por TIDY como proyecto de investigación. No es un modelo conversacional generalista: es un clasificador de decisión que resuelve las seis llamadas de primera respuesta que un gestor de propiedades debe tomar ante un aviso de mantenimiento (despacho de proveedor, elección de proveedor, aprobación del propietario, emergencia, urgencia y mensaje inmediato al inquilino o huésped). Se distribuye en dos variantes, sobre Qwen3.5-0.8B y Qwen3.5-2B, con adaptadores PEFT y versiones fusionadas en GGUF Q4_K_M.

La relevancia del modelo está en su planteamiento: en lugar de generar texto libre, formula cada decisión como una pregunta independiente y lee la probabilidad del siguiente token sobre el conjunto cerrado de opciones de esa pregunta (softmax sobre los tokens de respuesta). Eso da una pasada forward por pregunta, seis por registro, con probabilidades propias del modelo. El entrenamiento se hizo en una sola época sobre 12.000 filas sintéticas cuyas etiquetas provienen de código (la política de primera respuesta de TIDY escrita como reglas), no de un LLM.

El resultado declarado es un 99,9% de decisiones correctas en la variante 2B y un 99,1% en la 0.8B sobre 300 registros retenidos, con nombres de propiedad, proveedor y plantillas de mensaje disjuntos del entrenamiento. El autor advierte explícitamente que esos registros salen del mismo generador y están etiquetados por las mismas reglas que el modelo aprendió, por lo que la métrica mide cuánto aprende un modelo pequeño una política escrita, no su robustez ante una bandeja de entrada real y desordenada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con adaptador LoRA (PEFT) |
| Parametros totales | 752.393.024 (variante 0.8B, segun safetensors); variante 2B no disponible en detalle |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (529 MB en 0.8B, 1,27 GB en 2B); adaptadores en bf16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT) y GGUF (modelo fusionado y cuantizado) |

## Arquitectura y entrenamiento

El modelo es un LoRA sobre Qwen3.5, en dos tamanos (0.8B y 2B). El pipeline es de generacion de texto, pero el uso previsto es de clasificacion: cada una de las seis preguntas se plantea en un chat independiente, con la plantilla de Qwen3.5 con el modo de razonamiento desactivado y terminando en un bloque think vacio. La respuesta se obtiene tomando la softmax de las puntuaciones del siguiente token restringida a los tokens de las opciones validas de esa pregunta. Son seis pasadas forward por registro, sin batching en la evaluacion publicada.

El entrenamiento consistio en una sola epoca sobre 12.000 filas sinteticas. Todas las etiquetas se generaron con codigo a partir de la politica de primera respuesta de TIDY expresada como reglas (`decision/rules.py`), no con un LLM. El repositorio incluye los registros de entrenamiento (`train_log.jsonl`, `data_stats.json`), los resultados de evaluacion (`eval-base.json`, `eval-tuned.json`), los 300 registros retenidos con sus respuestas (`heldout.jsonl`) y el log completo del trabajo en GPU (`job.log`). Los GGUF se generaron con una version reciente de `convert_hf_to_gguf.py`, que registra la capa MTP de Qwen3.5 en los metadatos; las builds antiguas de llama.cpp, incluida wllama 3.8.1 usada en la demo, fallan en el primer decode, por lo que la copia de la demo lleva esas dos claves de metadatos eliminadas con tensores identicos.

## Capacidades

- Clasificacion de decision cerrada en seis preguntas: `dispatch` (A: enviar proveedor ahora, B: agendar en horario normal, C: sin proveedor, intentar la solucion sin coste), `vendor` (A: proveedor preferido del oficio, B: el de respaldo, C: ninguno de la lista), `owner_approval` (si/no), `emergency` (si/no), `urgency` (1 rutina, 2 pronto, 3 mismo dia, 4 inmediato) y `message_now` (si/no).
- Salida probabilistica por opcion mediante softmax sobre los tokens de respuesta de cada pregunta, con una pasada forward por pregunta.
- Aprendizaje de una politica escrita: reproduce reglas de negocio expresadas en codigo, incluida aritmetica sencilla sobre importes y topes (la variante 2B resuelve `owner_approval` al 100%).
- Capacidad de ejecucion local: la variante 0.8B corre integra en el navegador mediante llama.cpp compilado a WebAssembly.
- No soporta tool calling, ni agentes multi-paso, ni vision, ni audio, ni modo de razonamiento extendido. El modo de pensamiento de Qwen3.5 se desactiva en el prompt.
- Multilingue: solo ingles.

## Casos de uso

- Triage de avisos de mantenimiento en gestion de propiedades: el modelo recibe la descripcion del problema y devuelve las seis decisiones de primera respuesta, lo que permite enrutar automaticamente el aviso al flujo adecuado sin intervencion humana en el caso rutinario.
- Despacho automatizado de proveedores: la salida de `dispatch` y `vendor` puede alimentar directamente un sistema de asignacion que envie la orden de trabajo al proveedor preferido del oficio o al de respaldo segun disponibilidad.
- Control de aprobacion del propietario: la decision `owner_approval` aplica los topes de gasto (horario laboral frente a fuera de horario y mismo dia) y determina si hace falta autorizacion previa antes de movilizar a un proveedor.
- Clasificacion de emergencias y urgencia: las salidas `emergency` y `urgency` permiten priorizar la cola de incidencias y disparar protocolos de atencion inmediata cuando la urgencia es 4.
- Mensajeria automatica al inquilino o huesped: la senal `message_now` decide si se envia de inmediato un mensaje con la plantilla correspondiente, lo que reduce el tiempo de primera respuesta percibido por el usuario final.
- Despliegue en el borde o en navegador: la variante 0.8B en GGUF Q4_K_M (529 MB) puede ejecutarse en el cliente con llama.cpp en WebAssembly, util para demos, prototipos o entornos donde no se quiere enviar datos de la propiedad a un servidor.
- Procesamiento por lotes de bajo coste: seis pasadas forward por registro en una GPU modesta permiten clasificar grandes volumenes de avisos con un coste de computo muy bajo, segun los datos de coste publicados por el autor.

## Benchmarks y rendimiento

Evaluacion sobre 300 registros retenidos, con nombres de propiedad, proveedor y plantillas de mensaje disjuntos del entrenamiento. "Decisiones correctas" es la proporcion sobre las 1.800 llamadas individuales; "las seis correctas" es la proporcion de registros con todas las llamadas acertadas.

| Modelo | Decisiones correctas | Las seis correctas | Coste por registro | Coste para los 300 | Segundos por registro |
|---|---|---|---|---|---|
| TIDY AI Property Manager Model v1 (2B) | 99,9% | 99,7% | 0,0002 USD (GPU) | 0,06 USD | 0,6 |
| TIDY AI Property Manager Model v1 (0.8B) | 99,1% | 94,3% | 0,0002 USD (GPU) | 0,06 USD | 0,6 |
| Claude Sonnet 5.5 | 96,9% | 92,7% | 0,0055 USD | 1,65 USD | 3,0 |
| Claude Opus 5.5 | 96,0% | 90,3% | 0,0100 USD | 2,99 USD | 5,9 |
| Claude Haiku 5.5 | 94,6% | 84,7% | 0,0003 USD | 0,10 USD | 2,5 |
| gpt-oss-120b | 89,7% | 59,7% | 0,0001 USD | 0,04 USD | 8,2 |
| Qwen3.5-2B sin ajustar | 53,3% | 0,3% | 0,0002 USD (GPU) | 0,05 USD | 0,5 |
| Qwen3.5-0.8B sin ajustar | 37,3% | 0,0% | 0,0002 USD (GPU) | 0,05 USD | 0,5 |

Desglose por pregunta:

| | dispatch | vendor | owner_approval | emergency | urgency | message_now |
|---|---|---|---|---|---|---|
| 0.8B sin ajustar | 5,7% | 55,3% | 54,7% | 36,3% | 30,7% | 41,3% |
| 0.8B ajustado | 100% | 100% | 94,7% | 100% | 100% | 99,7% |
| 2B sin ajustar | 35,7% | 56,0% | 56,0% | 68,3% | 23,7% | 80,3% |
| 2B ajustado | 99,7% | 100% | 100% | 100% | 100% | 100% |

Metodologia: los modelos propios y las bases sin ajustar se ejecutaron en bf16 sobre una NVIDIA A10G (AWS g5.2xlarge), con seis pasadas forward por registro y sin batching, a un coste de GPU de 1,21 USD por hora. Los modelos alojados se consultaron via OpenRouter el 2026-10-19 con temperatura 0, recibiendo en el prompt de sistema la politica escrita de TIDY (las mismas reglas del entrenamiento) y respondiendo las seis preguntas en un unico JSON. El autor subraya que los registros retenidos provienen del mismo generador y estan etiquetados por las mismas reglas que el modelo aprendio, de modo que la comparacion mide la capacidad de un modelo pequeno de aprender una politica escrita, no el rendimiento ante casos reales.

## Requisitos de hardware

- VRAM estimada: la variante 0.8B en GGUF Q4_K_M ocupa 529 MB en disco; la 2B, 1,27 GB. Ambas caben con holgura en cualquier GPU de consumo actual con 4 GB o mas de VRAM.
- GPU de referencia en la evaluacion publicada: NVIDIA A10G (AWS g5.2xlarge) en bf16. Cualquier GPU con soporte bf16 sirve; el modelo no requiere A100 ni H100.
- GPU de consumo: si, cabe en RTX 3060, RTX 4060, RTX 4090 y equivalentes, e incluso en CPU para la variante cuantizada.
- Despliegue: llama.cpp (los GGUF requieren una build reciente que lea la capa MTP de Qwen3.5; las builds antiguas fallan en el primer decode), PEFT con Transformers para cargar los adaptadores, y llama.cpp en WebAssembly para ejecucion en navegador. No se mencionan vLLM ni TGI.
- Latencia y throughput: 0,6 segundos por registro en la evaluacion publicada con seis pasadas forward sin batching sobre A10G, para ambas variantes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decisiones correctas (300 registros) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TIDY AI Property Manager Model v1 (2B) | 2B (LoRA sobre Qwen3.5-2B) | no disponible | 99,9% | apache-2.0 | Hugging Face |
| TIDY AI Property Manager Model v1 (0.8B) | 752 M (LoRA sobre Qwen3.5-0.8B) | no disponible | 99,1% | apache-2.0 | Hugging Face |
| Qwen3.5-2B sin ajustar | 2B | no disponible | 53,3% | no disponible | Hugging Face |
| Claude Haiku 5.5 | no disponible | no disponible | 94,6% | propietaria | API (OpenRouter) |
| gpt-oss-120b | 120B | no disponible | 89,7% | no disponible | API (OpenRouter) |

La comparacion no es homogenea: los modelos alojados reciben la politica en el prompt de sistema y responden las seis preguntas en una sola llamada, mientras que el modelo ajustado se entrena con 12.000 ejemplos de esa misma politica. La ventaja de los modelos propietarios es su generalidad fuera del dominio; la del ajuste, el coste por registro y la capacidad de ejecucion local.

## Limitaciones y advertencias

- Sesgo de evaluacion: los 300 registros retenidos salen del mismo generador sintetico y estan etiquetados por las mismas reglas que el modelo aprendio. La metrica no mide robustez ante avisos reales, ambiguos o mal redactados.
- Dominio cerrado: solo responde las seis preguntas definidas y solo con las opciones validas de cada una. No es un modelo conversacional ni un agente.
- Punto debil conocido: `owner_approval` en la variante 0.8B (94,7%), la unica decision que exige aritmetica sobre tres hechos (el presupuesto, el tope aplicable y la existencia de un proveedor utilizable). La variante 2B lo resuelve al 100%.
- Idioma: solo ingles. No hay soporte declarado de castellano ni de otros idiomas.
- Contexto maximo: no disponible en la informacion proporcionada.
- Dependencia del prompt: el formato de chat debe respetarse exactamente, con la linea de sistema tal como se escribio en el entrenamiento (incluido el nombre en clave de investigacion) y el bloque think vacio. Desviarse del formato puede degradar las probabilidades.
- Compatibilidad GGUF: las builds antiguas de llama.cpp, incluida wllama 3.8.1, fallan al decodificar los GGUF originales por la capa MTP de Qwen3.5 registrada en los metadatos. Hay que usar una build reciente o la copia de la demo con las claves eliminadas.
- Licencia apache-2.0, que permite uso comercial, pero el autor declara el modelo como investigacion y no como producto de TIDY; no hay garantias ni soporte asociados.
- Riesgo de alucinacion bajo en la tarea objetivo por estar restringido a opciones cerradas, pero las probabilidades son las del modelo y no estan calibradas como confianzas.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tidyapp/tidy-ai-property-manager-model-v1
- Demo en navegador (0.8B con llama.cpp en WebAssembly): https://huggingface.co/spaces/tidyapp/tidy-ai-property-manager-model-v1-demo
- Entrada de blog de lanzamiento: https://www.tidy.com/blog/tidy-ai-property-manager-model-v1
- Sitio de TIDY: https://www.tidy.com
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
