# orqan137/Kanana-Korean-GroundedQA-3B

## Resumen

Kanana-Korean-GroundedQA-3B es un modelo de generacion de texto especializado en pregunta-respuesta fundamentada (grounded QA) sobre documentos en coreano. Lo publica el autor independiente orqan137 bajo la etiqueta "OR137 Docs", y se construye como un ajuste fino mediante LoRA sobre el modelo base kakaocorp/kanana-2-3b-instruct, desarrollado por Kakao. Su proposito es concreto: dada una pregunta y un pasaje de contexto en coreano, devolver una respuesta estructurada en JSON con el fragmento literal del documento que la sustenta, o abstenerse con `{"answer": null}` cuando la respuesta no esta soportada por el texto.

El modelo resuelve un problema clasico en sistemas RAG y de atencion documental: forzar a un LLM a citar evidencia textual en lugar de generar respuestas plausibles pero no verificables. Al restringir la salida a un span literal del contexto, facilita la validacion automatica y reduce el riesgo de alucinacion en pipelines de extraccion de informacion. Es relevante para equipos que construyen asistentes documentales en coreano y necesitan trazabilidad de las respuestas.

Tecnicamente es un transformer denso de 3.180.636.672 parametros (unos 3,18 mil millones), con pesos BF16 fusionados tras el entrenamiento LoRA. El presupuesto de secuencia usado en entrenamiento es de 2.048 tokens incluyendo prompt y respuesta, y la evaluacion se realizo con decodificacion greedy y un maximo de 192 tokens nuevos. La licencia es la kanana-open-license, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3ForCausalLM, familia Qwen3) |
| Parametros totales | 3.180.636.672 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible como limite declarado; presupuesto de entrenamiento de 2.048 tokens (prompt + respuesta), calidad en contexto largo no probada |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | coreano (ko) |
| Licencia | kanana-open-license (license: other) |
| Formato de pesos | safetensors (BF16 fusionado, sin adaptador separado) |

## Arquitectura y entrenamiento

El modelo parte de kakaocorp/kanana-2-3b-instruct, un transformer denso de la familia Qwen3 con unos 3,18 mil millones de parametros. Sobre esa base se entreno un adaptador LoRA de 54.001.664 parametros aplicado a las 32 capas del transformer, que posteriormente se fusiono en pesos BF16 independientes. El resultado se carga con `AutoModelForCausalLM` estandar sin codigo de modelo personalizado ni adaptador separado. La model card indica que se uso la plantilla de chat original sin modo de razonamiento (no-think) y un prompt de evaluacion especifico definido en `tasks.py`.

El entrenamiento se orienta a una tarea unica: extraccion de spans. El dataset de referencia es klue/klue, en concreto la validacion publica de KLUE MRC, y el objetivo es que el modelo emita `{"answer": "span literal"}` o `{"answer": null}`. El presupuesto de secuencia es de 2.048 tokens incluyendo prompt y respuesta, y no se documentan tecnicas de RLHF o DPO especificas mas alla del ajuste supervisado sobre la base instruct. La innovacion principal no es arquitectonica sino de contrato de salida: la generacion se restringe a un span verificable del documento suministrado.

## Capacidades

- Generacion de respuestas extractivas en coreano a partir de un pasaje y una pregunta.
- Salida estructurada en JSON con la forma `{"answer": "..."}` o abandono explicito `{"answer": null}`.
- Abstención controlada cuando la respuesta no esta soportada por el contexto.
- Extraccion de spans literales del documento fuente, lo que permite validacion automatica.
- Integracion como herramienta (tool) en agentes y aplicaciones web mediante el paquete `or137` (`Tool`, `tool.schema`, `tool.invoke`, `tool.ainvoke`).
- Validacion de salida mediante `output_guard.py`, que rechaza claves JSON duplicadas, campos o etiquetas desconocidas, tipos incorrectos, salidas sobredimensionadas y texto generado que no sea un span literal del contexto.
- No realiza recuperacion: el documento lo aporta la aplicacion; el modelo no busca ni verifica hechos en vivo.

## Casos de uso

- Atencion al cliente sobre base documental: el modelo recibe el pasaje relevante recuperado por el sistema RAG y devuelve la respuesta citando el fragmento exacto, lo que permite mostrar la fuente al usuario y auditar respuestas.
- Extraccion de datos en formularios y contratos: dado un documento coreano y una pregunta concreta (por ejemplo, una fecha o un horario), devuelve el span literal que la responde o se abstiene si no aparece.
- Verificacion de respuestas en pipelines de QA: al restringir la salida a spans del contexto, `output_guard.py` puede validar automaticamente que la respuesta existe en el documento, reduciendo la revision manual.
- Asistentes documentales internos: integrado como tool en un agente, responde preguntas sobre manuales, politicas o normativa en coreano manteniendo trazabilidad de la evidencia.
- Moderacion de contenido factual: el mecanismo de abandono (`null`) sirve para marcar preguntas no respondibles por la documentacion disponible, derivandolas a un humano.
- Automatizacion de back-office: extraccion de campos desde correos o tickets en coreano con salida JSON lista para consumir por sistemas posteriores, sin necesidad de postprocesar texto libre.
- Evaluacion de calidad de recuperacion: al medir cuantas preguntas obtienen un span valido frente a un `null`, se puede diagnosticar si el retriever esta aportando contexto suficiente.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Grounded QA | KLUE MRC public validation (split validation) | Character ROUGE-W (referencia KLUE, generacion JSON) | 83,4072 |

No se han publicado en la informacion disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 6,4 GB solo para pesos (el tamano del repo es de 6,4 GB), mas memoria para KV cache y overhead del runtime; en la practica se recomienda disponer de 8 GB o mas en BF16.
- Cuantizacion: no se publican variantes GGUF ni cuantizadas; el despliegue documentado es BF16 con transformers.
- GPU consumer: con 3,18 mil millones de parametros, el modelo cabe en GPUs consumer de 8-12 GB de VRAM en BF16 (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080); en GPUs de 8 GB puede requerir cuantizacion no oficial o carga en precision reducida.
- GPU profesionales: A100, H100 o L40S sobradas para inferencia; utiles para alto throughput por batching.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` (documentado), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; el repo incluye un CLI (`run.py`) y un SDK propio (`or137`). No se documenta soporte oficial de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor documenta un lock de dependencias para CPU (Linux x86-64, Python 3.12) orientado a inferencia local, pero sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana-Korean-GroundedQA-3B | 3,18 B | entrenamiento 2.048 tokens | QA extractiva coreana con salida JSON y abandono | kanana-open-license | Hugging Face, pesos safetensors BF16 |
| kakaocorp/kanana-2-3b-instruct (base) | ~3 B | no disponible | instruct general coreano | kanana-open-license | Hugging Face |
| Otros modelos de grounded QA coreano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada; la comparacion se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Ambito restringido: solo responde preguntas sobre un pasaje suministrado; no recupera documentos ni verifica hechos en vivo. La recuperacion y las citas son responsabilidad de la aplicacion.
- Calidad en contexto largo no probada: el entrenamiento uso 2.048 tokens incluyendo prompt y respuesta, por lo que el comportamiento con documentos mas largos es incierto.
- Riesgo de respuesta no soportada: la propia model card advierte que una coincidencia literal no garantiza correccion; es necesario validar el JSON y comprobar que el texto citado aparece en la fuente.
- Solo coreano: el modelo esta entrenado y evaluado unicamente en ko; no se garantiza calidad en otros idiomas.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de un modelo base coreano puede heredar sesgos de sus datos de entrenamiento.
- Licencia: kanana-open-license (license: other); es necesario revisar el archivo LICENSE antes de uso comercial, ya que las condiciones no son las de una licencia permisiva estandar.
- Dependencias de reproduccion: el stack de `requirements.txt` tiene avisos de seguridad conocidos y no es una base de despliegue endurecida; se recomienda entorno aislado y no cargar repositorios, codigo Python, pickle ni artefactos PT2 no confiables.
- Metrica no verificada: el resultado ROUGE-W de 83,4072 es declarado por el autor y no ha sido verificado de forma independiente.
- La validacion de salida (`output_guard.py`) es mas estricta que el benchmark historico; las metricas no se reasignan silenciosamente a nuevas dependencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- README en coreano: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B/blob/main/README_KO.md
- Guia de integracion del SDK: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B/blob/main/sdk/README.md
- Pagina del autor (todos los modelos OR137): https://huggingface.co/orqan137
- Dataset KLUE: https://huggingface.co/datasets/klue/klue
