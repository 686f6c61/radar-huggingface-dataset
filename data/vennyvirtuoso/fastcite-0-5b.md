# vennyvirtuoso/fastcite-0.5b

## Resumen

fastcite-0.5b es un ajuste fino (LoRA, empaquetado como adaptador PEFT) sobre Qwen2.5-0.5B-Instruct, publicado por el usuario vennyvirtuoso. Su proposito no es la generacion de texto abierta, sino actuar como post-procesador determinista dentro de un pipeline RAG: recibe un conjunto de pasajes numerados y una respuesta borrador, inserta citas numericas inline ([1], [2]) alli donde una afirmacion esta respaldada por un pasaje, y marca las afirmaciones no respaldadas. Devuelve la salida exclusivamente como JSON valido conforme a RFC-8259, con cuatro campos fijos (grounded_text, citations_used, all_claims_supported, unsupported_claims).

El modelo se apoya en la arquitectura Qwen2 de 0,5B (aproximadamente 490M parametros segun la model card) y esta pensado para despliegue en el borde o en microservicios de baja latencia. La propuesta de valor es acotar el coste y la no determinacion de un LLM grande: en lugar de pedir a un modelo grande que cite, se delega esa tarea mecanica a un modelo pequeno con salida estructurada y decodificacion greedy.

Es relevante ahora porque la verificacion de citas y la deteccion de alucinaciones son pasos obligados en RAG de produccion, y un modelo especializado de 0,5B permite ejecutar ese paso en CPU o en GPU consumer con un coste marginal bajo. La licencia Apache 2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino con PEFT/LoRA sobre Qwen2.5-0.5B-Instruct |
| Parametros totales | 490M (modelo base fusionado, segun model card); recuento del repositorio sin verificar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento en bfloat16/fp16 mixto; el autor no publica variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el modelo base Qwen2.5 es multilingue, pero el autor no declara idiomas para este ajuste) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT; el repositorio ocupa 1,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only denso con atencion causal estandar y RoPE. Sobre esa base se aplica un ajuste fino supervisado con PEFT (LoRA) orientado a una tarea de transformacion estructurada: mapear pares (pasajes numerados, respuesta borrador) a un objeto JSON con texto citado y lista de afirmaciones no soportadas. La model card no detalla el rango de LoRA, la tasa de aprendizaje, el numero de epocas ni la composicion exacta del dataset.

El entrenamiento utiliza el corpus FastCite (10K pares de citacion y verificacion de afirmaciones, segun la model card). No se documenta RLHF, DPO ni decodificacion especulativa. La innovacion practica no esta en la arquitectura sino en el contrato de salida: JSON estricto sin preambulo conversacional, lo que permite parsear la respuesta sin heuristica de limpieza. La model card declara evaluacion sobre splits de test disjuntos por grupo para evitar fuga de datos.

## Capacidades

- Insercion de citas numericas inline en una respuesta borrador a partir de pasajes recuperados.
- Verificacion de soporte de afirmaciones: clasifica cada claim como respaldada o no respaldada.
- Salida estructurada en JSON RFC-8259 con esquema fijo de cuatro campos.
- Deteccion de alucinaciones a nivel de claim dentro de un contexto RAG.
- Decodificacion determinista recomendada (do_sample=False) para reproducibilidad.
- Integracion con transformers, PEFT y pipelines estandar de Hugging Face.
- No se declaran capacidades de tool calling, agentes multi-paso, vision ni audio.
- Capacidad multilingue: no disponible para este ajuste concreto.

## Casos de uso

- Post-procesado de respuestas RAG en atencion al cliente: tras recuperar pasajes de una base documental, el modelo inserta las citas correspondientes en la respuesta generada por un LLM mayor, de modo que el usuario final puede trazar cada afirmacion a su fuente.
- Verificacion de claims en pipelines de compliance: antes de publicar un resumen generado, se ejecuta fastcite-0.5b para marcar afirmaciones sin respaldo documental y bloquear o revisar la salida.
- Auditoria de respuestas en asistentes internos: el campo unsupported_claims permite registrar que frases del borrador no tenian evidencia en los pasajes recuperados, alimentando metricas de calidad del retriever.
- Microservicio de grounding de baja latencia: al ser un modelo de 0,5B, se puede desplegar en CPU o en una GPU consumer junto al servicio principal y ejecutarse en cada respuesta sin dominar el coste computacional.
- Generacion de informes con trazabilidad: en herramientas de analisis documental, el modelo reescribe el borrador anadiendo referencias numericas a los fragmentos fuente, listo para exportar a PDF o Markdown.
- Evaluacion offline de sistemas RAG: se usa como juez de grounding en suites de test, comparando la salida citada contra el conjunto de pasajes y midiendo la tasa de afirmaciones no soportadas entre versiones del pipeline.
- Filtrado previo en agentes: antes de que un agente ejecute una accion basada en un borrador, el verificador confirma que las afirmaciones clave estan respaldadas por el contexto recuperado.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card, sobre el split de test retenido:

| Metrica | Resultado |
|---|---|
| Citation exact match (fine-tuned) | 100,00% |
| Citation exact match baseline zero-shot | 1,50% |
| Ganancia en citation exact match | +98,50% |
| Claim support verifier accuracy (fine-tuned) | 100,00% |
| Claim support verifier accuracy baseline | 35,50% |
| Ganancia absoluta del verificador | +64,50% |
| Tasa de JSON valido parseable | 100,00% |
| Latencia de grounding por respuesta | 402,49 ms |
| Parametros del modelo | 490M |

No se han publicado resultados en benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los valores de 100% deben interpretarse con cautela: proceden de una evaluacion del propio autor sobre su distribucion de test y no de un benchmark independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1 GB para pesos, mas overhead de activaciones y cache KV; en la practica cabe en GPUs con 4 GB o mas.
- Cabe en GPU consumer: RTX 3060, RTX 4060, RTX 4090 y cualquier GPU con al menos 4 GB de VRAM. Tambien es viable en CPU para lotes pequenos.
- GPU recomendadas para alto throughput: A100, H100 o L40S para servir muchas peticiones concurrentes; para una sola peticion, cualquier GPU moderna es suficiente.
- Opciones de despliegue: transformers con PEFT, vLLM o TGI para servir el modelo fusionado, llama.cpp/Ollama si se convierte a GGUF (no publicado por el autor).
- Latencia declarada: 402,49 ms por respuesta en la configuracion de evaluacion del autor. El throughput no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastcite-0.5b | 490M | no disponible | Grounding de citas y verificacion de claims en JSON | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5B | 32K (segun el modelo base) | Instrucciones generales | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (segun el modelo base) | Instrucciones generales | Apache 2.0 | Hugging Face |
| MiniCheck (familia) | variable | no disponible | Verificacion de factualidad | variable | Hugging Face |

La comparacion con MiniCheck u otros verificadores especializados no puede cuantificarse porque el autor no publica evaluaciones cruzadas. Frente a Qwen2.5-0.5B-Instruct sin ajustar, la model card reporta una mejora de +98,50 puntos en citation exact match, aunque esa cifra procede de la evaluacion del propio autor.

## Limitaciones y advertencias

- Los resultados de 100% en citation exact match y verificacion proceden de la evaluacion del autor sobre su propio split; no hay validacion independiente y el riesgo de sobreajuste al formato del dataset FastCite es alto.
- El modelo esta especializado en una unica tarea: no debe usarse como generador de texto general ni como sustituto de un LLM conversacional.
- No se documentan sesgos; al heredar Qwen2.5-0.5B-Instruct, puede arrastrar sesgos del corpus del modelo base.
- Riesgo de alucinacion en la propia salida JSON: si el prompt se sale del formato esperado, el modelo podria generar citas inexistentes o marcar incorrectamente claims como soportadas.
- La longitud de contexto no esta documentada; con pasajes largos o muchos fragmentos el rendimiento puede degradarse.
- Idiomas soportados no declarados: el ajuste parece orientado a ingles por los ejemplos de la model card; el comportamiento en castellano no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente y sin validacion de la comunidad.
- El recuento de parametros del repositorio no esta verificado; el tamano de 1,0 GB del repositorio incluye el adaptador y posibles artefactos, no solo pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vennyvirtuoso/fastcite-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset FastCite: https://huggingface.co/datasets/FastCite
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
