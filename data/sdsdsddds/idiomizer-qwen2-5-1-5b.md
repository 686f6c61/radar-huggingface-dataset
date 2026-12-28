# sdsdsddds/Idiomizer-Qwen2.5-1.5B

## Resumen

Idiomizer-Qwen2.5-1.5B es un modelo de reescritura de ingles idiomatico derivado de Qwen/Qwen2.5-1.5B-Instruct y publicado por el usuario sdsdsddds en Hugging Face. Su proposito es transformar enunciados de hablantes no nativos en ingles natural e idiomatico, respetando el registro social solicitado y conservando nombres propios, cifras, detalles tecnicos y la polaridad de las negaciones. El modelo genera directamente la reescritura, sin traza de razonamiento visible.

Se trata de un fine-tuning de 1.543.714.304 parametros (aproximadamente 1,54B) en bfloat16, con arquitectura Qwen2 y una ventana de contexto heredada del modelo base. La relevancia tecnica esta en el metodo de destilacion: un proceso de on-policy distillation con doble profesor (ponderando los logits top-64 de un modelo de 32B y el vocabulario completo de un asistente profesor de 8B), seguido de GKD en directo con rollouts del estudiante y un pulido final con GRPO autojuzgado por dos LoRA del modelo de 32B.

El resultado declarado por el autor es una mejora sustancial sobre el modelo base en las metricas internas de reescritura (CalqElim, Bi-NLI y nativeness juzgada por un evaluador de 32B) sin activar modo de pensamiento, lo que lo hace adecuado para despliegue de baja latencia en produccion. La licencia Apache 2.0 permite uso comercial con las obligaciones habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (derivado de Qwen/Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (aprox. 1,54B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No documentados por el autor; el repo distribuye pesos en bfloat16, compatible con cuantizacion posterior del ecosistema (GGUF/AWQ/GPTQ) no verificada |
| Idiomas soportados | No disponibles (la tarea descrita es reescritura en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer denso de 1,54B parametros en formato bfloat16, y se especializa mediante un pipeline de destilacion en tres fases documentado por el autor: (1) warmup con logits suaves de doble profesor, combinando al 50% los logits top-64 de Idiomizer-Qwen3-32B-GRPO-R2 y al 50% el vocabulario completo de Idiomizer-Qwen3-8B-TA sobre los 1,54B parametros; (2) GKD on-policy en directo con 1.280 rollouts del estudiante supervisados token a token por el profesor de 8B usando Skewed Reverse KL con alpha=0,85; y (3) pulido con GRPO autojuzgado mediante dos LoRA del modelo de 32B (Meaning y Nativeness), con 640 rollouts on-policy y G=8. El objetivo es transferir el comportamiento de un modelo de 32B a un estudiante 21 veces menor manteniendo la calidad de reescritura.

El modelo se presenta como "production standalone" y con "zero thinking trace": en inferencia no emite etiquetas think ni trazas de razonamiento, sino unicamente el texto reescrito. El prompt de sistema incluido en la model card instruye al modelo a actuar como reescritor nativo de ingles y a conservar personas nombradas, numeros, detalles tecnicos o academicos, clausulas y polaridad de negaciones. No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO clasico.

## Capacidades

- Reescritura de ingles no nativo a ingles idiomatico nativo, adaptada al registro social indicado (por ejemplo, everyday_social).
- Preservacion de entidades nombradas, cifras, detalles tecnicos y academicos, clausulas y polaridad de negaciones.
- Generacion directa sin traza de pensamiento, lo que reduce latencia y tokens de salida.
- Tarea de un solo turno orientada a reescritura; no se documenta soporte de tool calling ni function calling.
- No se documentan capacidades de agentes, razonamiento multi-paso, vision, audio ni multilingues.
- Se distribuye con plantilla de chat compatible con el formato de Qwen y con etiquetas de text-generation-inference y endpoints_compatible.

## Casos de uso

- Correccion y naturalizacion de mensajes de soporte: reescribir respuestas de agentes no nativos antes de enviarlas al cliente, conservando numeros de ticket, importes y condiciones, con una pasada unica de generacion de baja latencia.
- Pulido de documentacion tecnica redactada por equipos internacionales: el modelo mantiene terminos tecnicos y cifras mientras mejora la fluidez, adecuado para pipelines de revision previa a publicacion.
- Normalizacion de resenas y feedback de usuarios: convertir opiniones escritas en ingles no nativo en texto idiomatico para analisis de sentimiento o publicacion, respetando el registro social.
- Generacion de variantes de registro en marketing o comunicacion: reescribir un mismo mensaje en registros distintos (formal, informal, everyday_social) manteniendo el contenido factual.
- Preprocesado en pipelines de datos: limpiar y naturalizar utterances de hablantes no nativos antes de entrenar o evaluar otros modelos, sin anadir explicaciones ni trazas.
- Despliegue en entornos con GPU de consumo o CPU: al ser un modelo de 1,54B sin traza de pensamiento, puede ejecutarse en infraestructura modesta para tareas de reescritura en tiempo casi real.
- Composicion con modelos mayores: usar este 1,5B como etapa de postprocesado de salidas de modelos mas grandes para reducir coste por peticion en la capa de pulido linguistica.

## Benchmarks y rendimiento

Resultados declarados por el autor en benchmarks internos y JFLEG, sin traza de pensamiento:

| Modelo | test_v1 CalqElim | test_v1 Bi-NLI | test_v1 32B-Nativeness | test_v2_hard CalqElim | test_v2_hard Bi-NLI | JFLEG 32B-Nativeness |
|---|---|---|---|---|---|---|
| Base Qwen2.5-1.5B-Instruct | 94,79% | 67,14% | 55,36% | 94,79% | 57,03% | 62,11% |
| Idiomizer-Qwen2.5-1.5B (Prod) | 97,92% | 76,16% | 78,81% | 96,88% | 83,52% | 78,24% |

Las metricas CalqElim, Bi-NLI y 32B-Nativeness son evaluaciones definidas por el autor; la nativeness se juzga con un modelo de 32B. No se han publicado datos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 3,1 GB solo para pesos (tamano del repo 3,1 GB), mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para contexto moderado.
- Cuantizacion a 8 bits: aproximadamente 1,6-2 GB de pesos; a 4 bits: aproximadamente 0,8-1 GB, siempre que se aplique una herramienta de cuantizacion del ecosistema, no verificada por el autor.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; cabe en RTX 3060 12 GB, RTX 4070, RTX 4090, A10G, L4 y superiores; tambien en A100/H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: si, incluidas GPUs de gama media con 6-8 GB o mas en bfloat16, y GPUs de 4 GB con cuantizacion.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta text-generation-inference), Endpoints compatible con el Hub; vLLM, llama.cpp y Ollama son plausibles para un modelo Qwen2, pero no estan documentados por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada; la ausencia de traza de pensamiento reduce el numero de tokens generados por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Idiomizer-Qwen2.5-1.5B | 1,54B | No disponible | JFLEG 32B-Nativeness 78,24% (segun autor) | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54B | No disponible | JFLEG 32B-Nativeness 62,11% (mismo evaluador) | Apache 2.0 | Hugging Face |
| Idiomizer-Qwen3-8B-TA | No disponible | No disponible | No disponible | No disponible | Hugging Face (sdsdsddds) |
| Idiomizer-Qwen3-32B-GRPO-R2 | No disponible | No disponible | No disponible | No disponible | Hugging Face (sdsdsddds) |

La comparativa directa con el modelo base es la mas solida: misma arquitectura y tamano, con mejoras de entre 1 y 13 puntos porcentuales en las metricas del autor. No se dispone de datos de otros modelos de reescritura idiomatica comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado en reescritura de ingles; no se documenta su comportamiento en otras tareas ni en otros idiomas.
- Riesgo de alucinacion y de alteracion de contenido: aunque el prompt exige preservar entidades, cifras y negaciones, no hay garantia formal y la evaluacion depende de metricas internas del autor.
- Las metricas presentadas incluyen evaluadores basados en modelos (32B-Nativeness, Bi-NLI) definidos por el autor; no son benchmarks independientes ni revisados por pares.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.
- No se documentan sesgos, limites de contexto ni comportamiento fuera de la tarea de reescritura.
- Licencia Apache 2.0: permite uso comercial con atribucion y avisos de licencia; conviene revisar tambien la licencia del modelo base Qwen2.5-1.5B-Instruct.
- El metodo de entrenamiento (destilacion de un modelo de 32B) puede heredar sesgos y estilos del profesor; no se documenta analisis al respecto.
- Para produccion, validar la fidelidad de la reescritura en el dominio concreto, especialmente en textos con cifras, negaciones y terminologia tecnica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdsdsddds/Idiomizer-Qwen2.5-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Profesor de 32B: https://huggingface.co/sdsdsddds/Idiomizer-Qwen3-32B-GRPO-R2
- Asistente profesor de 8B: https://huggingface.co/sdsdsddds/Idiomizer-Qwen3-8B-TA
