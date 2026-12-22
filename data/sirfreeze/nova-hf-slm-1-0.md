# sirfreeze/Nova-hf-SLM-1.0

## Resumen

Nova-hf-SLM-1.0 es un modelo de lenguaje de tamano reducido (SLM) desarrollado por el usuario sirfreeze, disenado para ejecutarse integramente en la CPU de un portatil sin necesidad de clave de API ni GPU. Se trata de un transformer decoder-only construido desde cero, con 6 capas, dimension oculta de 256 y un vocabulario de 2.048 tokens basado en byte-level BPE, lo que lo situa en el orden de los 5,3 millones de parametros. Es el backend integrado del proyecto LocalSLM Desktop Agent.

El modelo resuelve un nicho muy concreto: tareas locales de agente de escritorio como apertura de aplicaciones, operaciones de ficheros, preguntas sobre servicios y explicaciones tecnicas breves, todo ello con un contexto muy limitado (256 tokens) y un entrenamiento especifico sobre un corpus tecnico curado. Su relevancia actual es mas experimental que productiva: sirve como banco de pruebas para fine-tuning, para estudiar el comportamiento de transformers pequenos y para validar pipelines de agentes locales sin depender de infraestructura en la nube.

La licencia MIT y el formato safetensors con codigo personalizado (`trust_remote_code=True`) facilitan su inspeccion y modificacion, aunque el propio autor advierte explicitamente de que no es apto para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (custom, compatible con Hugging Face) |
| Parametros totales | 5.344.512 (embeddings atados contados una vez); metadatos del Hub: 5.868.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (block size) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Otros datos de configuracion: 6 capas, hidden size 256, 4 cabezas de atencion, head dim 64, RMSNorm con epsilon 1e-6, RoPE theta 10000.0, activacion SwiGLU, embeddings atados.

## Arquitectura y entrenamiento

Nova es un transformer decoder-only de arquitectura clasica con mejoras modernas: normalizacion RMSNorm, embeddings rotatorios (RoPE) y activacion SwiGLU. Usa embeddings atados entre la capa de entrada y la de salida, lo que reduce el numero de parametros unicos. El vocabulario es pequeno (2.048 tokens, byte-level BPE) y el contexto esta limitado a 256 tokens, lo que restringe drasticamente las tareas que puede abordar.

El entrenamiento se dividio en dos fases. Primero, un preentrenamiento sobre un corpus tecnico curado (partes de incidentes, explicaciones de conceptos, pares pregunta-respuesta y respuestas basadas en memoria) durante 700 pasos. Despues, un ajuste supervisado (SFT) con perdida solo sobre la respuesta (reply-only loss) y rehearsal, usando 5.068 pares instruccion-respuesta que cubren identidad y saludos, explicaciones de conceptos, resolucion de incidentes, localizacion de servicios con y sin memoria, apertura de aplicaciones, operaciones de ficheros, rechazos de seguridad y frases con ruido o erratas. El generador de datos reserva los prompts exactos de evaluacion de los buckets B-E de `eval_suite.json` para medir generalizacion en lugar de memorizacion. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto breve en ingles con plantilla de chat especifica (`<|bos|><|user|>...<|assistant|>...<|eos|>`).
- Explicaciones de conceptos tecnicos basicos (cache, hash table, etc.).
- Resolucion de incidentes tecnicos sencillos ("notifier is showing connection refused. What now?").
- Preguntas y respuestas sobre localizacion de servicios, con y sin memoria (token especial `<|memory|>`).
- Apertura de aplicaciones y listado de aplicaciones del escritorio.
- Operaciones de ficheros (crear, leer, borrar, listar) copiando nombres de entidad del prompt.
- Rechazos de seguridad, fuera de dominio y entre sistemas operativos.
- Manejo de frases ruidosas, abreviadas o con erratas.
- No soporta tool calling generico, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Agente de escritorio local: Nova actua como backend del LocalSLM Desktop Agent para interpretar ordenes como "open calculator" o "launch notepad" y responder con la accion correspondiente, sin conexion a red.
- Asistente de operaciones en portatil sin GPU: al ejecutarse en CPU con 5,3M de parametros, permite prototipar flujos de soporte tecnico (diagnostico de "connection refused", localizacion de servicios) en equipos modestos.
- Banco de pruebas para fine-tuning: su tamano reducido y licencia MIT lo convierten en un caso ideal para experimentar con SFT, perdida reply-only y rehearsal antes de escalar a modelos mayores.
- Generacion de respuestas con memoria ligera: el token `<|memory|>` permite inyectar contexto recuperado (por ejemplo, donde corre un servicio) en prompts de 256 tokens para preguntas de localizacion.
- Automatizacion de operaciones de ficheros en scripts locales: el modelo puede crear, leer, listar o borrar ficheros copiando nombres del prompt, integrable en utilidades de escritorio.
- Evaluacion de generalizacion: el conjunto `eval_suite.json` con prompts reservados permite medir si un SLM de este tamano generaliza en lugar de memorizar, util como referencia en investigacion sobre modelos pequenos.
- Filtrado de peticiones fuera de dominio: sus rechazos entrenados para peticiones de seguridad y fuera de dominio permiten usarlo como primera capa de saneamiento en un pipeline de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card declara el modelo "Nova" con una lista de resultados vacia (`results: []`).

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en fp32 (5,3M de parametros, ~21 MB de pesos mas overhead de activaciones y tokenizer); no requiere GPU.
- GPU recomendadas: ninguna en particular; funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090) ejecutaria la inferencia con latencia despreciable, pero no es necesario.
- Cabe en cualquier consumer GPU y en CPU de portatil; el propio autor lo disena para ejecucion en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere `torch` y `safetensors`), o carga directa con PyTorch mediante `modeling_nova.py`. No hay variantes GGUF publicadas para llama.cpp ni Ollama, ni configuracion para vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Nova-hf-SLM-1.0 | ~5,3M | 256 | en | MIT | Transformer custom, backend de agente de escritorio, solo CPU |
| Modelos SLM de juguete tipo nanoGPT / tinyllamas | ~10M-100M | 256-1024 | en | MIT/Apache | Referencias de entrenamiento desde cero; no disponibles en esta ficha con datos verificados |
| SmolLM-135M (HuggingFace) | 135M | 2.048 | en | Apache 2.0 | Alternativa mas capaz y con contexto mayor, pero no verificada en la informacion proporcionada |

No se dispone de comparativas detalladas con benchmarks en la informacion proporcionada; la comparativa anterior es orientativa y se basa en categorias conocidas, no en datos medidos para Nova.

## Limitaciones y advertencias

- El propio autor advierte de que es un modelo experimental de 5,3M de parametros y que la calidad de salida es limitada; no es apto para produccion.
- Contexto de solo 256 tokens: no puede manejar conversaciones largas ni documentos extensos.
- Solo ingles; no hay soporte multilingue.
- Vocabulario muy pequeno (2.048 tokens), lo que limita la cobertura lexica y aumenta el riesgo de respuestas pobres o truncadas.
- Requiere la plantilla de chat Nova con tokens especiales; texto plano sin ellos produce salidas deficientes.
- Riesgo alto de alucinacion y de respuestas genericas fuera de su dominio de entrenamiento (identidad, conceptos, incidentes, apps, ficheros, rechazos).
- No soporta tool calling generico, agentes multi-paso, vision ni audio.
- Licencia MIT: permite uso comercial, pero la limitacion practica de calidad hace inviable su uso en produccion sin fine-tuning adicional.
- Requiere `trust_remote_code=True` para cargar el modelo con transformers, lo que implica ejecutar codigo del autor (`modeling_nova.py`).
- Sin resultados de benchmarks publicados; no hay evidencia cuantitativa de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/sirfreeze/Nova-hf-SLM-1.0
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
