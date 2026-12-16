# ronke21/rlcl-Qwen2.5-1.5B-Instruct-igbo-s124

## Resumen

`ronke21/rlcl-Qwen2.5-1.5B-Instruct-igbo-s124` es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicado por el usuario ronke21 en Hugging Face. El identificador sugiere un experimento de *reinforcement learning con regularizacion de olvido catastrofico* (RLCL, por sus siglas en ingles de *Reinforcement Learning with Catastrophic Forgetting mitigation*) aplicado sobre un corpus en igbo, con un checkpoint identificado como `s124` (probablemente el paso 124 de entrenamiento). El repositorio tiene 0 descargas y 0 likes, y el acceso esta restringido (gated), lo que indica que se trata de un experimento academico o de investigacion personal mas que de un modelo listo para produccion.

El modelo conserva la arquitectura base de Qwen2.5-1.5B-Instruct: un transformer decoder-only de 1.543.714.304 parametros (aproximadamente 1,54 mil millones), con una ventana de contexto de 32.768 tokens en la version original y soporte nativo para generacion de texto conversacional. Los tags `lora-merged` indican que se aplico un adaptador LoRA y posteriormente se fusiono con los pesos base, lo que produce un artefacto de pesos completos en formato safetensors de 3,1 GB.

La relevancia de este modelo radica en su proposito experimental: evaluar tecnicas de mitigacion del olvido catastrofico cuando se adapta un modelo multilingue pequeno a un idioma de bajos recursos como el igbo. No obstante, la ausencia de documentacion, licencia, idiomas declarados y resultados de evaluacion limita seriamente su uso fuera de un contexto de investigacion controlado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 (~1,54 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-1.5B-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos safetensors en fp16/bf16; cuantizaciones GGUF/INT8/INT4 no publicadas en el repo) |
| Idiomas soportados | No disponibles (el identificador sugiere igbo como idioma objetivo del ajuste, pero no se declara oficialmente) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,1 GB |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Metodo de ajuste | LoRA fusionado (`lora-merged`) sobre el modelo base |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1,54 mil millones de parametros entrenado por Alibaba. Qwen2.5 introduce mejoras sobre Qwen2 en calidad de datos, soporte de contextos largos (hasta 32.768 tokens en la version Instruct) y alineacion mediante instrucciones. La arquitectura emplea atencion con RoPE, normalizacion RMSNorm y un tokenizador BPE multilingue con un vocabulario amplio.

Sobre esta base se aplico un ajuste fino con LoRA, que posteriormente se fusiono en los pesos del modelo (de ahi el tag `lora-merged`). El nombre del repositorio sugiere el uso de una tecnica de *reinforcement learning* con mitigacion de olvido catastrofico (RLCL) sobre datos en igbo, con el checkpoint `s124` como resultado de un paso intermedio o final del entrenamiento. Sin embargo, no se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni hiperparametros del proceso. Tampoco se documenta si el ajuste se realizo con datos paralelos, instrucciones traducidas o generacion sintetica.

## Capacidades

- Generacion de texto conversacional en el estilo del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones heredadas del modelo base.
- Generacion de codigo y matematicas a nivel de modelo pequeno (capacidad limitada por el tamano de 1,5 B).
- Soporte de tool calling y function calling heredado de Qwen2.5-Instruct (no verificado tras el ajuste).
- Capacidades multilingues del modelo base, potencialmente degradadas o sesgadas hacia el igbo tras el ajuste.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Investigacion sobre olvido catastrofico en modelos multilingues: el modelo sirve como caso de estudio para medir cuanto conocimiento del modelo base (Qwen2.5-1.5B-Instruct) se pierde tras el ajuste en igbo, comparando evaluaciones antes y despues del fine-tuning en tareas como MMLU, generacion en ingles o comprension de codigo.
- Traduccion y generacion de texto en igbo: si el ajuste ha sido efectivo, el modelo puede emplearse para tareas de generacion y traduccion en igbo en entornos de investigacion, aunque sin garantias de calidad por falta de evaluacion publicada.
- Experimentos de adaptacion de bajo coste: al ser un modelo de 1,54 B con LoRA fusionado, puede servir como plantilla para replicar el pipeline RLCL en otros idiomas de bajos recursos con recursos computacionales modestos.
- Evaluacion de tecnicas de regularizacion durante el fine-tuning: el checkpoint `s124` permite analizar la evolucion del olvido a lo largo del entrenamiento comparando checkpoints intermedios.
- Prototipado de asistentes conversacionales para comunidades igbo-hablantes: el modelo puede integrarse en demos locales con transformers o text-generation-inference para validar la viabilidad de un asistente en igbo.
- Analisis de sesgos y calidad linguistica: util como objeto de estudio para medir la calidad de generacion en un idioma de bajos recursos y detectar artefactos introducidos por el ajuste.
- Base para distillation o merging: los pesos fusionados pueden combinarse con otros adaptadores o usarse como punto de partida para experimentos de model merging.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y KV cache (estimacion tipica de 4-6 GB para contextos moderados).
- VRAM estimada en cuantizacion INT8: alrededor de 1,6-2 GB; en INT4 (si se genera con herramientas externas): aproximadamente 1-1,5 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede ejecutar el modelo en fp16 o cuantizado; para despliegue en produccion se recomienda A10G, L4 o A100 para mayor throughput.
- Cabe en GPU consumer: si, en tarjetas con 6-8 GB de VRAM usando cuantizacion o contextos cortos.
- Opciones de despliegue: transformers (libreria declarada en el repo), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); vLLM, llama.cpp u Ollama no estan confirmados en la informacion disponible, aunque al ser safetensors de arquitectura Qwen2 son compatibles con vLLM y con conversion a GGUF mediante herramientas externas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ronke21/rlcl-Qwen2.5-1.5B-Instruct-igbo-s124 | 1,54 B | 32.768 (heredado, no confirmado) | No disponible | Gated, 0 descargas | Fine-tuning LoRA fusionado en igbo con tecnica RLCL |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 | Apache 2.0 (segun el modelo base) | Publico, ampliamente usado | Modelo base sin ajuste en igbo; mejor documentado y evaluado |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | 32.768 | Apache 2.0 (segun el modelo base) | Publico | Mayor capacidad, mayor coste de inferencia |
| Meta-Llama-3.2-1B-Instruct | 1,24 B | 128.000 | Llama 3.2 Community License | Publico (gated) | Alternativa de tamano similar con contexto mucho mayor |

## Limitaciones y advertencias

- Ausencia total de model card: no hay documentacion sobre datos de entrenamiento, hiperparametros, evaluacion ni uso previsto, lo que impide validar su calidad.
- Licencia no disponible: no se puede determinar si el uso comercial esta permitido; ademas, el acceso esta restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face.
- Riesgo de olvido catastrofico: el propio nombre del modelo sugiere que el ajuste puede haber degradado capacidades del modelo base en otros idiomas o tareas; no hay evaluaciones que cuantifiquen esta degradacion.
- Riesgo de alucinacion: al ser un modelo de 1,54 B ajustado con datos posiblemente limitados en igbo, la probabilidad de generar contenido incorrecto o inventado en igbo y en otros idiomas es alta.
- Idiomas no declarados: no se especifica oficialmente que idiomas soporta tras el ajuste; el uso en produccion multilingue no esta garantizado.
- Contexto no verificado: aunque Qwen2.5-1.5B-Instruct soporta 32.768 tokens, no se confirma que el ajuste preserve esta ventana.
- Uso en produccion desaconsejado sin evaluacion previa: 0 descargas y 0 likes indican que el modelo no ha sido validado por la comunidad.
- Posible sesgo hacia el igbo: el ajuste puede sesgar las respuestas hacia este idioma incluso cuando se solicita otro, dependiendo de la composicion del dataset de entrenamiento.
- Repositorio de 3,1 GB para un modelo de 1,54 B: el tamano sugiere pesos en fp32 o bf16 con posibles archivos adicionales; conviene verificar el formato exacto antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-1.5B-Instruct-igbo-s124
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Perfil del autor: https://huggingface.co/ronke21
