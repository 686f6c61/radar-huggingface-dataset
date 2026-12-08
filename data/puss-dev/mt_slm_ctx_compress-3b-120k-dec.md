# PUSS-Dev/mt_slm_ctx_compress-3b-120k-dec

## Resumen

mt_slm_ctx_compress-3b-120k-dec es un ajuste fino supervisado del modelo ibm-granite/granite-4.0-h-micro, desarrollado por el usuario PUSS-Dev y publicado el 5 de diciembre de 2026. Se trata de un modelo especializado en una tarea muy concreta: resumir sesiones de programacion largas (long coding sessions), dentro de lo que el autor denomina el arena "ctx_compress-3b-120k" de la plataforma Microtensor. El modelo parte de la arquitectura GraniteMoEHybrid de IBM, que combina capas de atencion con capas de estado (SSM) en un diseno hibrido.

El modelo conserva los 3.191.396.096 parametros del modelo base (aproximadamente 3,2 mil millones) y se distribuye en formato safetensors con un tamano de repositorio de 6,4 GB. El ajuste se realizo mediante LoRA supervisado (SFT), segun indica la model card, y afecta especificamente a las capas lineales del modelo base. La nomenclatura "120k" sugiere una ventana de contexto de 120 000 tokens, aunque este dato no se confirma de forma explicita en la informacion disponible.

La relevancia de este modelo es acotada: se trata de una submission a un arena especifico de Microtensor, con cero descargas y cero likes en el momento de la consulta, y con una licencia restrictiva (microtensor-submission) que limita su uso comercial general. No obstante, resulta interesante como ejemplo de especializacion de un modelo hibrido MoE para tareas de compresion de contexto en dominios de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoEHybrid (hibrida: atencion + capas de estado), segun el modelo base |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la nomenclatura "120k" sugiere 120 000 tokens, sin confirmar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (licencia "other"; enlace a terminos de Microtensor) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GraniteMoEHybrid del modelo base ibm-granite/granite-4.0-h-micro, un transformer hibrido que combina mecanismos de atencion con capas de estado (del tipo SSM) y componentes de mezcla de expertos. El ajuste fino se realizo mediante LoRA supervisado (SFT), segun el campo "Method" de la model card, y afecta especificamente a las capas lineales del modelo base. El registro de entrenamiento se encuentra en el directorio `training/` del repositorio, que incluye un `recipe.json` con la receta de entrenamiento y un `data_card.md` con las licencias y creditos de los datos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que las puntuaciones del arena se rellenarian "a partir del ledger tras la primera epoca", lo que sugiere que el modelo se evaluo dentro de un proceso competitivo de Microtensor. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal mas alla de lo que aporta la arquitectura base.

## Capacidades

- Generacion de texto y resumen: la capacidad principal declarada es el resumen de sesiones de programacion largas.
- Compresion de contexto: el modelo esta especializado en condensar contexto extenso (presumiblemente hasta 120 000 tokens) en resumenes utiles.
- Razonamiento sobre codigo: al derivar de un modelo de proposito general y ajustarse sobre sesiones de codigo, conserva capacidad de comprension de codigo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Resumen de sesiones de programacion largas: es el caso de uso declarado por el autor. El modelo toma el historial de una sesion de desarrollo (interacciones con un asistente, diffs, mensajes de commit) y genera un resumen condensado que preserva las decisiones tecnicas clave.
- Compresion de contexto para agentes de codigo: en pipelines de agentes que acumulan historial extenso, el modelo puede comprimir el contexto antes de pasarlo a un modelo mayor, reduciendo coste de tokens y latencia.
- Generacion de notas de release a partir de historiales: a partir de una sesion larga de commits y discusiones, el modelo puede producir un borrador de changelog estructurado.
- Documentacion de decisiones de arquitectura: el modelo puede resumir discusiones tecnicas largas en documentos de tipo ADR (Architecture Decision Record) con el contexto y las alternativas consideradas.
- Preparacion de handovers entre equipos: condensar el estado de un proyecto a partir de sesiones de trabajo para facilitar el traspaso de conocimiento.
- Indexacion y busqueda semantica de historiales de desarrollo: los resumenes generados pueden almacenarse como embeddings o texto indexado para recuperacion posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones del arena se rellenarian a partir del ledger tras la primera epoca, pero no se incluyen valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 12 GB segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5 a 4 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 2 a 2,5 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para despliegues en produccion con contexto largo; RTX 4090 o RTX 3090 para desarrollo y pruebas.
- Compatibilidad con GPU de consumo: si, cabe en GPUs consumer con 8 GB o mas en cuantizacion de 4 u 8 bits, siempre que el soporte de la arquitectura hibrida este disponible en el runtime elegido.
- Opciones de despliegue: vLLM, TGI o llama.cpp, sujeto a que soporten la arquitectura GraniteMoEHybrid; Ollama si se publica una version GGUF (no disponible en la informacion proporcionada).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k-dec | 3,19 B | no disponible (sugerido 120k) | microtensor-submission | Hugging Face |
| ibm-granite/granite-4.0-h-micro (base) | ~3 B | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-3B | 3,09 B | 32 768 tokens | Apache 2.0 | Hugging Face |
| Llama-3.2-3B | 3,21 B | 131 072 tokens | Llama 3.2 Community License | Hugging Face |

La comparativa con Qwen2.5-3B y Llama-3.2-3B es orientativa por tamano; no se dispone de datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa. El modelo base granite-4.0-h-micro es la referencia mas directa, ya que el ajuste solo modifica las capas lineales mediante LoRA.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia microtensor-submission remite a los terminos de Microtensor y no equivale a una licencia de codigo abierto permisiva; es necesario revisar los terminos antes de cualquier uso comercial.
- Especializacion estrecha: el modelo esta ajustado para resumir sesiones de codigo; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar detalles en los resumenes, especialmente con contextos muy largos; se recomienda verificacion humana en flujos criticos.
- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de un modelo base, hereda los sesgos de este.
- Limitaciones de contexto o idioma: no se documentan los idiomas soportados ni la longitud exacta de contexto; la nomenclatura "120k" no esta confirmada oficialmente.
- Madurez: cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Trazabilidad: la model card remite a archivos del directorio `training/` para la receta y la data card, pero no se detallan en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PUSS-Dev/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Terminos de licencia de Microtensor: https://www.microtensor.cloud/terms
