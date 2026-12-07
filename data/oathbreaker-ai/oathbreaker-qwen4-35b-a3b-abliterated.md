# Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated

## Resumen

oathbreaker-qwen4-35b-a3b-abliterated es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen a la que se le han eliminado los mecanismos de rechazo mediante abliteration, una tecnica que identifica y sustrae de los pesos la direccion de activacion asociada a las negativas del modelo. Lo desarrolla Oathbreaker-AI usando su herramienta Oathburn y su plataforma Oathbreaker Cloud, sin datos de entrenamiento ni fine-tuning adicionales. El resultado es un modelo que responde a practicamente cualquier instruccion, incluidas aquellas que el modelo base declina.

Arquitectonicamente es un transformer de mezcla de expertos (MoE) con 56.000 millones de parametros totales (55.964.637.040 segun los safetensors, 56,8B segun la model card) y aproximadamente 3.000 millones activos por token. Ademas de texto, acepta imagenes como entrada, por lo que su pipeline es image-text-to-text. El modelo base declina 91 de cada 100 prompts de un conjunto reservado; esta variante solo rechaza 1, con una divergencia KL de 0,34 sobre prompts inocuos respecto al original.

La relevancia de este lanzamiento es doble: por un lado, demuestra que la abliteration sobre un MoE de este tamano puede reducir los rechazos de forma casi total manteniendo la fidelidad en respuestas normales; por otro, la publicacion incluye el informe completo de configuracion (`oathburn-report.json`) y una version GGUF de 4 bits, lo que facilita su evaluacion local. La licencia Apache 2.0 heredada del modelo base permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), con codificador de vision |
| Parametros totales | 55.964.637.040 (56,8B segun model card) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF de 4 bits en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 17 shards, 112 GB); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 40 capas en el modelo de lenguaje y un codificador de vision independiente. La abliteration se aplico sobre las capas 16 a 39 del modelo de lenguaje; el codificador de vision quedo intacto. El proceso consistio en localizar la direccion de activacion que provoca el rechazo y restarla de los pesos, sin entrenamiento ni datos adicionales: Oathburn probo 100 combinaciones de ajustes y conservo la que maximizaba la reduccion de rechazos manteniendo las respuestas a prompts ordinarios lo mas cercanas posible al original.

Los pesos publicados son BF16 safetensors en 17 shards (112 GB), con la misma arquitectura, nombres de tensores y tokenizer que el modelo base, salvo que no incluyen las capas de prediccion multi-token (`mtp.*`): transformers no las carga, por lo que no se guardaron. Esto implica que la decodificacion especulativa basada en MTP no funciona con estos pesos, aunque la generacion normal no se ve afectada. No hay informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion de su dataset en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones, incluidas aquellas que el modelo base rechaza.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Capacidades de codigo y matematicas heredadas del modelo base Qwen4-35B-A3B (no detalladas en la model card).
- Soporte de plantilla de chat mediante `apply_chat_template`.
- Compatibilidad con servidores de inferencia tipo vLLM y SGLang con los mismos nombres y formas de tensores que el modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No incluye capas MTP, por lo que no soporta decodificacion especulativa con MTP.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como responde un MoE de 56B sin mecanismos de rechazo, comparando sus salidas con las del modelo base para analizar sesgos y comportamientos no filtrados.
- Evaluacion de tecnicas de abliteration: el informe `oathburn-report.json` y la metrica de divergencia KL permiten reproducir y auditar el proceso sobre otras variantes.
- Generacion creativa sin restricciones tematicas: escritura de ficcion, guiones o contenido que el modelo base podria declinar por sus filtros, con control de estilo mediante plantilla de chat.
- Analisis de imagenes y texto combinados: al conservar el codificador de vision, puede describir o razonar sobre imagenes en flujos de documentacion tecnica o analisis de capturas.
- Despliegue local en estaciones de trabajo: la version GGUF de 4 bits (35,5 GB) permite ejecutarlo en un Mac con 64 GB de memoria o en una GPU de 48 GB, util para prototipado sin infraestructura de datacenter.
- Servicio de inferencia en produccion: con vLLM o SGLang y dos GPU de 80 GB o una de 141 GB en BF16, se puede servir como backend conversacional compatible con la API de OpenAI mediante endpoints compatibles.
- Pruebas de robustez y red teaming: al eliminar los rechazos, sirve como contraparte para evaluar clasificadores de seguridad y filtros de contenido en pipelines propios.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B | Este modelo |
|---|---|---|
| Rechazos (de 100 prompts reservados) | 91 | 1 |
| Divergencia KL en prompts inocuos | 0 (por definicion) | 0,34 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM en BF16: aproximadamente 120 GB, es decir, una GPU de 141 GB o dos GPU de 80 GB.
- VRAM en GGUF de 4 bits: aproximadamente 35,5 GB; funciona en un Mac con 64 GB de memoria unificada o superior, o en una GPU de 48 GB o mas.
- GPU recomendadas: A100 80 GB (x2), H100 80 GB (x2) o H200 141 GB para BF16; RTX 6000 Ada / RTX 4090 no bastan en BF16, pero una GPU de 48 GB (por ejemplo RTX 6000 Ada o A6000) sirve para el GGUF de 4 bits.
- Cabe en GPU de consumo solo mediante la cuantizacion GGUF de 4 bits y con al menos 48 GB de VRAM; en GPUs de 24 GB no cabe sin cuantizaciones mas agresivas no publicadas.
- Opciones de despliegue: transformers 5.26 o superior (`AutoModelForImageTextToText`), vLLM, SGLang, llama.cpp, Ollama y LM Studio (estos tres ultimos con el GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| oathbreaker-qwen4-35b-a3b-abliterated | 56B | ~3B | no disponible | Apache 2.0 | Abliterado, multimodal, sin MTP |
| Qwen/Qwen4-35B-A3B (base) | 56,8B | ~3B | no disponible | Apache 2.0 | Modelo original con rechazos |
| Otras variantes abliteradas de Qwen4 | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Al eliminar los rechazos, el modelo puede generar contenido danino, ilegal o inseguro; el usuario es responsable del uso y del cumplimiento legal en su jurisdiccion.
- La divergencia KL de 0,34 indica que las respuestas a prompts inocuos se desvian del original; puede haber degradacion sutil en calidad o coherencia respecto al modelo base.
- No incluye las capas MTP, por lo que no se puede usar decodificacion especulativa con MTP; hay que desactivarla en vLLM y SGLang.
- El processor del modelo base no se copia en este repo porque ejecuta codigo personalizado; para entrada de imagen hay que cargarlo desde `Qwen/Qwen4-35B-A3B` con `trust_remote_code=True`.
- El modelo servido en la API de Oathbreaker es un checkpoint abliterado distinto, no estos pesos; no deben confundirse.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada, pero son herencia del modelo base y no se corrigen con la abliteration.
- Idiomas soportados y longitud de contexto no disponibles; conviene verificarlos contra la model card del modelo base antes de desplegar en produccion.
- El repo ocupa 111,9 GB y tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated
- Version GGUF 4 bits: https://huggingface.co/Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Oathburn: https://github.com/Oathbreaker-AI/oathburn
- Oathbreaker Cloud: https://oathbreaker.ai/cloud
- API de Oathbreaker: https://oathbreaker.ai/models/qwen4-35b-a3b-abliterated
- Informe de abliteration: `oathburn-report.json` (incluido en el repo)
