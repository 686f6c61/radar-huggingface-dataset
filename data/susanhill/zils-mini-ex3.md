# SusanHill/zils-mini-ex3

## Resumen

zils-mini-ex3 es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-4B, publicado por el usuario SusanHill bajo licencia Apache 2.0. El modelo se presenta como parte de la familia "zils" y, segun la model card, se ha entrenado sobre el "d3-mini soup" con datos publicos de particion de entrenamiento orientados a tareas de decision: tool calling, razonamiento, analisis de sentimiento y emociones, inferencia en lenguaje natural y recuperacion de informacion. Con 4.539.265.536 parametros y un repositorio de 9,1 GB en formato safetensors, se posiciona como un modelo compacto de ~4,5B parametros.

La relevancia de este modelo radica en su especializacion: en lugar de ser un modelo generalista, el ajuste se ha orientado explicitamente a tareas de clasificacion y decision (decision items), lo que lo hace potencialmente util para pipelines de enrutamiento, moderacion, analisis de sentimiento y function calling en entornos con recursos limitados. Al estar construido sobre Qwen3.5-4B, hereda la arquitectura y las capacidades base de esa familia, aunque la model card no detalla cambios estructurales.

No obstante, la informacion publicada es muy escasa: no se especifican idiomas soportados, no hay resultados de benchmarks, no se detalla la composicion exacta del dataset ni el proceso de entrenamiento mas alla de la mencion a LoRA y a las fuentes de datos. Esto limita la evaluacion rigurosa del modelo y obliga a tratar muchas especificaciones como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | 4.539.265.536 (~4,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se asume compatibilidad con cuantizacion estandar, pero no se confirma) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA sobre Qwen/Qwen3.5-4B, un transformer de ~4,5B parametros. La model card indica que se entrena sobre el "d3-mini soup" actual, un concepto que sugiere una mezcla (soup) de checkpoints o adaptadores previos, aunque no se detalla la tecnica exacta de fusion ni los hiperparametros del entrenamiento. El ajuste se realiza sobre datos publicos de particion de entrenamiento ("public train-split decision items"), lo que implica que se usan conjuntos de entrenamiento estandar de las tareas mencionadas.

Las categorias de datos de entrenamiento son: tool calling (Glaive), razonamiento (SIQA, PIQA, CSQA, GSM8K, BIG-bench), artes/analisis afectivo (emotion, irony, sarcasm, sentiment), lenguaje (MNLI, ANLI, RTE, STS-B) y recuperacion (20 Newsgroups, Banking77, QNLI, CLINC). No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La etiqueta "custom_code" en los tags sugiere que el repositorio incluye codigo personalizado para cargar o ejecutar el modelo, pero no se detalla su contenido.

## Capacidades

- Generacion de texto y razonamiento: entrenado con datos de GSM8K, SIQA, PIQA, CSQA y BIG-bench, lo que sugiere capacidad para resolver problemas de razonamiento logico y matematico basico.
- Tool calling / function calling: el dataset Glaive se orienta explicitamente a llamadas a herramientas, por lo que el modelo deberia soportar la generacion de llamadas estructuradas.
- Clasificacion y decision: entrenado en tareas de inferencia en lenguaje natural (MNLI, ANLI, RTE, STS-B) y clasificacion de intenciones (Banking77, CLINC, QNLI), lo que lo hace adecuado para tareas de enrutamiento y decision.
- Analisis de sentimiento y emociones: datos de emotion, irony, sarcasm y sentiment indican capacidad para detectar tono afectivo y figuras retoricas.
- Recuperacion y clasificacion de documentos: el uso de 20 Newsgroups y QNLI sugiere capacidad para tareas de retrieval y clasificacion de pares pregunta-respuesta.
- Capacidades multilingues: no disponible; la model card no especifica idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponible; no se mencionan en la informacion proporcionada.

## Casos de uso

- Enrutamiento de consultas en atencion al cliente: el modelo puede clasificar la intencion del usuario (Banking77, CLINC) y decidir a que departamento o herramienta derivar la consulta, gracias a su entrenamiento en clasificacion de intenciones y tool calling.
- Moderacion de contenido y deteccion de sarcasmo/ironia: los datos de emotion, irony, sarcasm y sentiment permiten usar el modelo para etiquetar comentarios en foros o redes sociales y activar revisiones humanas cuando se detecte tono negativo o ironico.
- Function calling en pipelines de automatizacion: su entrenamiento con Glaive facilita la generacion de llamadas a APIs estructuradas, integrable en flujos de trabajo que requieran invocar herramientas externas (calendario, busqueda, bases de datos).
- Clasificacion de tickets de soporte: con datos de MNLI, ANLI y RTE, el modelo puede evaluar si un ticket implica una contradiccion, una implicacion o una neutralidad respecto a una politica interna, ayudando a priorizar casos.
- Analisis de sentimiento en resenas de productos: el modelo puede procesar resenas y emitir una etiqueta de sentimiento o emocion, util para dashboards de monitorizacion de opinion publica.
- Recuperacion y re-ranking de documentos: entrenado con 20 Newsgroups y QNLI, puede puntuar la relevancia de pares pregunta-documento en un sistema RAG, actuando como re-ranker ligero en entornos con poca VRAM.
- Razonamiento matematico basico en asistentes educativos: los datos de GSM8K permiten resolver problemas aritmeticos de varios pasos, adecuado para tutores automaticos de primaria y secundaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~4,5B parametros, en precision FP16 requeriria aproximadamente 9 GB de VRAM solo para los pesos, mas overhead de activaciones y cache KV (estimacion orientativa, no confirmada por el autor).
- En cuantizacion de 8 bits, la VRAM estimada rondaria los 5-6 GB; en 4 bits, alrededor de 3-4 GB, aunque no se confirma que el modelo sea compatible con cuantizacion GGUF/AWQ.
- GPU recomendadas: para FP16, una RTX 4090 (24 GB) o A100/H100 son suficientes; para cuantizacion 4 bits, podria caber en GPUs consumer de 8 GB como RTX 3060 Ti o RTX 4060, siempre que exista soporte de cuantizacion.
- Opciones de despliegue: al ser un modelo basado en Qwen con etiqueta custom_code, se recomienda usar transformers con trust_remote_code=True; no se confirma soporte para vLLM, llama.cpp, Ollama o TGI, aunque al derivar de Qwen es probable que herramientas compatibles con la familia Qwen funcionen, previa verificacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-mini-ex3 | ~4,5B | no disponible | Apache 2.0 | Hugging Face (25 descargas) | Ajuste LoRA especializado en decision items |
| Qwen/Qwen3.5-4B | ~4B | no disponible | Apache 2.0 (segun modelo base) | Hugging Face | Modelo base generalista, sin especializacion en decision |
| Modelos de ~4B especializados en clasificacion | no disponible | no disponible | variable | variable | No se dispone de comparativas publicadas para este ajuste concreto |

No se dispone de datos de rendimiento comparativo entre zils-mini-ex3 y alternativas, por lo que la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre datasets publicos como Glaive, SIQA o 20 Newsgroups, puede heredar sesgos presentes en esas fuentes.
- Riesgo de alucinacion: no evaluado; al ser un ajuste fino sobre un modelo base de 4,5B, el riesgo de generar informacion falsa en tareas generativas sigue presente.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados; la model card esta en ingles y no menciona capacidades multilingues.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen3.5-4B y de los datasets de entrenamiento (Glaive, BIG-bench, etc.) por posibles restricciones adicionales.
- Caveat para produccion: el modelo tiene solo 25 descargas y 0 likes, sin benchmarks publicados ni documentacion detallada; no se recomienda su uso en produccion sin una evaluacion propia en el dominio objetivo.
- La etiqueta custom_code implica que la carga del modelo puede requerir codigo personalizado, lo que anade un riesgo de seguridad y mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/SusanHill/zils-mini-ex3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
