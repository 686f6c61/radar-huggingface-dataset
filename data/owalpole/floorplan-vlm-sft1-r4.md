# owalpole/floorplan-vlm-sft1-r4

## Resumen

floorplan-vlm-sft1-r4 es un ajuste fino (SFT) del modelo multimodal Qwen2.5-VL-3B-Instruct, publicado por el usuario owalpole en Hugging Face. Por el nombre del repositorio y el modelo base, se trata presumiblemente de un modelo especializado en la interpretacion de planos de planta (floorplans), aunque la model card no documenta explicitamente la tarea, el dataset ni los objetivos del entrenamiento. El entrenamiento se ha realizado con la libreria TRL (version 0.22.2) sobre Transformers 4.56.2 y PyTorch 2.15.0.

El modelo hereda la arquitectura de Qwen2.5-VL-3B-Instruct: un transformer multimodal con aproximadamente 3.750 millones de parametros que combina un codificador visual con un decoder de lenguaje, capaz de procesar imagenes y texto de forma conjunta. El repositorio ocupa 2,7 GB en formato safetensors, coherente con un modelo de ~3B en precision bf16/fp16.

La relevancia de esta ficha es limitada: se trata de un experimento personal de ajuste fino con cero descargas y cero likes en el momento de la consulta, sin licencia declarada, sin idiomas especificados y sin resultados de evaluacion publicados. Debe tratarse como un artefacto de investigacion no validado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), derivada de Qwen2.5-VL-3B-Instruct |
| Parametros totales | ~3.750 millones (heredados del modelo base; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-VL-3B-Instruct soporta hasta 128K tokens, segun documentacion de Qwen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF/AWQ no publicada por el autor) |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados) |
| Licencia | no disponible (la model card incluye un campo "licence: license" sin contenido) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del checkpoint Qwen/Qwen2.5-VL-3B-Instruct, que emplea una arquitectura transformer multimodal con atencion por ventanas en el componente visual (ViT con atencion windowed) y un decoder de lenguaje de ~3B parametros. El ajuste se realizo con TRL 0.22.2, lo que implica el uso de `SFTTrainer` sobre un dataset conversacional no documentado en la model card.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, si hubo etapas de RLHF/DPO posteriores, hiperparametros (learning rate, epochs, batch size) ni tecnicas de regularizacion como LoRA o QLoRA. La model card solo declara el framework y las versiones. El nombre "sft1-r4" sugiere la primera iteracion SFT con una revision 4, pero no hay confirmacion. Tampoco se documenta ninguna innovacion tecnica adicional mas alla de las inherentes al modelo base (atencion windowed en vision, MRoPE para alineacion temporal/espacial).

## Capacidades

- Generacion de texto y razonamiento multimodal: al heredar Qwen2.5-VL-3B-Instruct, conserva capacidad de describir y razonar sobre imagenes.
- Procesamiento de imagenes: entrada visual compatible con el pipeline de Qwen2.5-VL (imagenes y posiblemente video, segun el modelo base).
- Comprension de planos de planta: capacidad presumible (por el nombre del modelo), pero no documentada ni evaluada.
- Tool calling / function calling: no documentado en la model card; el modelo base lo soporta parcialmente.
- Razonamiento multi-paso y agentes: no documentado para este ajuste.
- Capacidades multilingues: no declaradas; heredadas del modelo base (Qwen2.5-VL soporta principalmente chino e ingles, con cobertura limitada de otras lenguas).
- Capacidades especiales (thinking mode, audio): no disponibles.

## Casos de uso

- Analisis de planos de planta para inmobiliarias: el modelo podria recibir una imagen de un plano y generar descripciones textuales de estancias, distribucion y superficies, aprovechando la componente visual del modelo base. Requiere validacion previa, ya que no hay evaluacion publicada.
- Extraccion de metadatos de planos en pipelines de digitalizacion: integrado en un flujo de OCR + VLM para convertir planos escaneados en representaciones estructuradas (habitaciones, puertas, ventanas). La idoneidad es plausible pero no demostrada.
- Asistencia a arquitectos en revision de bocetos: el modelo podria comentar elementos visibles en un plano preliminar. Uso experimental, no apto para produccion sin evaluacion.
- Generacion de descripciones accesibles: producir texto alternativo para planos de planta en sitios web de inmobiliarias o administraciones publicas.
- Prototipado de asistentes conversacionales sobre imagenes tecnicas: al ser un modelo de 3B, puede desplegarse en GPUs de consumo para demos interactivas.
- Investigacion academica sobre VLM especializados: sirve como punto de partida para experimentos de fine-tuning en dominios de vision tecnica (planos, esquemas, diagramas).
- Clasificacion y etiquetado de planos en datasets: uso como anotador automatico auxiliar, siempre con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion, comparaciones con el modelo base ni resultados en tareas de vision o lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: ~7,5-8 GB (3,75B parametros x 2 bytes + overhead de KV cache y activaciones).
- VRAM estimada en cuantizacion 8-bit: ~4-5 GB; en 4-bit (si se genera una version GGUF/AWQ): ~2,5-3 GB.
- GPU recomendadas: A100 40GB, H100, L40S para despliegue en produccion; RTX 4090 (24 GB) para inferencia comoda en bf16.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en bf16; en RTX 3060/4060 Ti (8-16 GB) solo con cuantizacion.
- Opciones de despliegue: transformers (pipeline), vLLM (soporte para Qwen2.5-VL), TGI, llama.cpp/Ollama (requiere conversion a GGUF, no publicada por el autor).
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| floorplan-vlm-sft1-r4 (este) | ~3,75B | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-VL-3B-Instruct (base) | ~3,75B | 128K (segun Qwen) | Apache 2.0 (segun Qwen) | Ampliamente disponible |
| Qwen/Qwen2.5-VL-7B-Instruct | ~8B | 128K | Apache 2.0 | Ampliamente disponible |
| InternVL2.5-4B | ~4B | 32K-128K (segun version) | MIT (segun InternVL) | Disponible en Hugging Face |

El ajuste no aporta mejoras documentadas frente a su modelo base; la unica diferencia es el entrenamiento SFT especifico, sin evaluacion publica. Para uso general, el modelo base Qwen2.5-VL-3B-Instruct es preferible por licencia clara y soporte de la comunidad.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card no describe dataset, tarea, hiperparametros ni evaluacion; imposible reproducir o validar el ajuste.
- Licencia no declarada: el campo "licence: license" no especifica terminos; no se puede asumir uso comercial. El modelo base Qwen2.5-VL-3B-Instruct es Apache 2.0, pero el autor no confirma la licencia del derivado.
- Riesgo de alucinacion: al ser un VLM de 3B ajustado con SFT sin RLHF documentado, la probabilidad de generar descripciones incorrectas de planos es alta.
- Idiomas no declarados: no se garantiza soporte de castellano; el modelo base esta optimizado para chino e ingles.
- Sesgos heredados: los sesgos del modelo base (culturales, linguisticos, de representacion visual) persisten y no han sido mitigados segun la informacion disponible.
- Cero adopcion: 0 descargas y 0 likes implican ausencia de validacion por la comunidad; no hay reportes de terceros.
- Inconsistencia en la model card: el ejemplo de codigo usa el identificador "twindinx/floorplan-vlm-sft1-r4", distinto del ID real "owalpole/floorplan-vlm-sft1-r4", lo que sugiere copia de plantilla y falta de revision.
- No apto para produccion sin evaluacion propia: cualquier despliegue debe acompanarse de un conjunto de validacion especifico del dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/owalpole/floorplan-vlm-sft1-r4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Repositorio TRL: https://github.com/huggingface/trl
