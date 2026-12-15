# NexaNLP/llama3.2-3b-crossre-news-politics-without-instructions-classification-head-seed2026

## Resumen

El modelo `NexaNLP/llama3.2-3b-crossre-news-politics-without-instructions-classification-head-seed2026` es un checkpoint publicado en Hugging Face por el usuario NexaNLP. Se trata de un modelo basado en la familia Llama 3.2 de 3B parametros, adaptado con una cabeza de clasificacion para una tarea concreta: clasificacion de noticias politicas en el marco de un experimento denominado "crossre" (probablemente relacionado con CrossRE, un corpus de relaciones entre entidades). El sufijo "without-instructions" sugiere que el ajuste se realizo sin instrucciones explicitas, y "seed2026" indica que forma parte de una replicacion con semilla 2026, tipico de estudios de robustez o reproducibilidad.

El checkpoint cuenta con 3.212.765.184 parametros y un tamano de repositorio de 6,4 GB en formato safetensors. La informacion publica disponible es muy limitada: no se especifican licencia, idiomas, pipeline ni detalles de entrenamiento, y el modelo no registra descargas ni likes destacables, lo que apunta a un artefacto de investigacion mas que a un modelo listo para produccion. Su relevancia es acotada: sirve como pieza reproducible en experimentos de clasificacion sobre Llama 3.2 3B, no como un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Llama 3.2 3B (con cabeza de clasificacion) |
| Parametros totales | 3.212.765.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Llama 3.2 3B, un transformer decoder-only con atencion por grupos (GQA) y tokenizador BPE, sobre el que se ha anadido una cabeza de clasificacion para tareas de etiquetado de noticias politicas. El nombre del checkpoint indica que el ajuste se realizo sin instrucciones (fine-tuning supervisado clasico sobre el corpus CrossRE) y que se empleo la semilla 2026, lo que sugiere un protocolo experimental orientado a medir variabilidad entre semillas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales. Tampoco se documenta si la cabeza de clasificacion sustituye al head de lenguaje o se anade como modulo separado, ni el numero de clases de salida.

## Capacidades

- Clasificacion de noticias politicas (tarea principal inferida del nombre del checkpoint).
- Generacion de texto base heredada de Llama 3.2 3B (no verificada tras el ajuste con cabeza de clasificacion).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Clasificacion de articulos de noticias politicas en corpus de investigacion: el modelo puede emplearse para etiquetar noticias dentro del marco CrossRE, aprovechando el ajuste especifico sobre esa tarea.
- Replicacion de experimentos de robustez: al incluir la semilla 2026 en el nombre, sirve para reproducir resultados de un estudio sobre variabilidad de fine-tuning en Llama 3.2 3B.
- Analisis comparativo de cabezas de clasificacion: util como punto de referencia frente a otros checkpoints del mismo autor con y sin instrucciones.
- Filtrado de contenido politico en pipelines de datos: puede integrarse como clasificador auxiliar para separar noticias politicas de otras categorias, siempre que se valide su rendimiento real.
- Estudio de sesgos en clasificacion de medios: al tratarse de un modelo pequeno y reproducible, es adecuado para analizar sesgos en etiquetado de noticias politicas.
- Docencia y formacion: ejemplo practico de fine-tuning de un LLM de 3B para una tarea de clasificacion supervisada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6,4 GB de pesos mas overhead, en torno a 8 GB.
- VRAM estimada en cuantizacion 8-bit: aproximadamente 3,5-4 GB.
- VRAM estimada en cuantizacion 4-bit: aproximadamente 2-2,5 GB.
- GPU recomendadas: A100, H100, L4, RTX 4090, RTX 3090; cabe en GPUs consumer con 8 GB o mas en fp16 y en GPUs con 4 GB en cuantizacion 4-bit.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para la parte generativa; para la cabeza de clasificacion sera necesario cargar el checkpoint completo con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NexaNLP/llama3.2-3b-crossre-news-politics-without-instructions-classification-head-seed2026 | 3,21B | no disponible | no disponible | Hugging Face |
| meta-llama/Llama-3.2-3B | 3,21B | 128K tokens | Llama 3.2 Community License | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K tokens | Llama 3.2 Community License | Hugging Face |

El checkpoint de NexaNLP comparte arquitectura y numero de parametros con Llama 3.2 3B, pero anade una cabeza de clasificacion especifica para noticias politicas y no documenta licencia ni contexto. Los modelos base de Meta ofrecen contexto de 128K tokens y licencia conocida, por lo que son preferibles para uso general; el checkpoint de NexaNLP solo tiene sentido en el contexto del experimento CrossRE.

## Limitaciones y advertencias

- La licencia no esta especificada, lo que impide determinar si se permite uso comercial.
- No hay informacion sobre idiomas soportados; el ajuste parece orientado a ingles por el corpus CrossRE, pero no se confirma.
- No se documenta la longitud de contexto efectiva tras el ajuste.
- Al ser un checkpoint de investigacion con semilla fija, su generalizacion a otros dominios o conjuntos de noticias es incierta.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- No se recomienda su uso en produccion sin validacion previa en el dominio objetivo.
- El pipeline no esta declarado en el Hub, lo que complica la carga automatica con transformers.

## Enlaces

- Hugging Face: https://huggingface.co/NexaNLP/llama3.2-3b-crossre-news-politics-without-instructions-classification-head-seed2026
- Modelo base Llama 3.2 3B: https://huggingface.co/meta-llama/Llama-3.2-3B
- Modelo base Llama 3.2 3B Instruct: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
