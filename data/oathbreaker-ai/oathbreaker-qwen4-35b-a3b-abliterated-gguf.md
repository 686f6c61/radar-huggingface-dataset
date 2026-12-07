# Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated-GGUF

## Resumen

oathbreaker-qwen4-35b-a3b-abliterated-GGUF es una cuantizacion GGUF de 4 bits (Q4_K_M) del modelo oathbreaker-qwen4-35b-a3b-abliterated, a su vez derivado de Qwen4-35B-A3B mediante una tecnica de abliteration que elimina las respuestas de rechazo del modelo original. El autor es Oathbreaker-AI, que distribuye el modelo bajo licencia Apache 2.0, la misma del modelo base. El objetivo declarado es ofrecer un modelo conversacional sin los filtros de rechazo del Qwen4 original, manteniendo la mayor parte de sus capacidades.

El modelo base es una arquitectura MoE (mixture of experts) de la familia Qwen4, con 35B de parametros nominales y aproximadamente 3B activos por token (de ahi el sufijo A3B). El repositorio declara 55.518.065.792 parametros reales en safetensors, lo que sugiere que el total del checkpoint supera la cifra comercial de 35B. Esta version GGUF ocupa 35,5 GB y esta pensada para ejecutarse en local con llama.cpp.

La relevancia de esta ficha es doble: por un lado, documenta una variante "uncensored" de un modelo Qwen4 de gran tamano; por otro, ilustra el estado del ecosistema de cuantizaciones GGUF para modelos MoE, donde el peso total en disco condiciona fuertemente el hardware necesario. El autor reporta que el modelo reduce los rechazos de 91 a 1 sobre 100 prompts reservados, con una divergencia KL de 0,34 en prompts inocuos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, segun tags del repo (qwen4, moe) |
| Parametros totales | 55.518.065.792 (safetensors); nominal 35B con ~3B activos |
| Parametros activos | ~3B (sufijo A3B del nombre) |
| Longitud de contexto | 32.768 tokens en el ejemplo de ejecucion del autor; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de un checkpoint abliterated de Qwen4-35B-A3B. La arquitectura subyacente es un transformer con mezcla de expertos (MoE), con aproximadamente 3B de parametros activos por token sobre un total nominal de 35B; el recuento real en safetensors es de 55.518.065.792 parametros. El proceso de abliteration se realizo con la herramienta Oathburn del propio autor sobre Oathbreaker Cloud, y segun la model card se aplico sobre el modelo completo en BF16 antes de la conversion a GGUF. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica declarada es la eliminacion de direcciones de rechazo mediante abliteration, con una metrica de calidad reportada: 1 rechazo de 100 prompts reservados frente a 91 del Qwen4-35B-A3B original, y una divergencia KL de 0,34 sobre prompts inocuos. El archivo GGUF es solo texto: el codificador de imagenes del modelo base no esta incluido en esta cuantizacion. La ejecucion requiere una build de llama.cpp que soporte Qwen 4 (b13019 o superior).

## Capacidades

- Generacion de texto conversacional multi-turno, segun el pipeline text-generation y el tag conversational.
- Respuesta a instrucciones que el modelo base rechaza, por el proceso de abliteration.
- Ejecucion local mediante llama.cpp con servidor compatible con la API de OpenAI (endpoints_compatible).
- Integracion con agentes de codigo como OpenCode o Hermes a traves del endpoint OpenAI-compatible.
- Soporte de plantillas de chat Jinja (flag --jinja en el ejemplo de ejecucion).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no incluida en este archivo GGUF (el codificador de imagenes queda fuera).
- Tool calling y function calling: no confirmado en la informacion disponible.

## Casos de uso

- Despliegue local de un asistente conversacional sin filtros de rechazo: el modelo puede mantener conversaciones multi-turno con 32.768 tokens de contexto en un servidor llama.cpp local, adecuado para entornos de investigacion donde se necesita estudiar el comportamiento del modelo sin restricciones de rechazo.
- Agente de codigo en local: el ejemplo del autor arranca un servidor OpenAI-compatible en http://localhost:8080/v1 que herramientas como OpenCode o Hermes pueden consumir, lo que permite usarlo como backend de un agente de programacion sin depender de la nube.
- Investigacion sobre alineacion y abliteration: sirve para comparar el comportamiento del modelo abliterated frente al Qwen4 original, con metricas de rechazo y divergencia KL ya reportadas por el autor.
- Generacion de contenido creativo sin restricciones: el modelo responde a peticiones que el base rechaza, util para escritura de ficcion o guiones donde los filtros del modelo original bloquean temas sensibles.
- Pruebas de robustez y red teaming: al tener los rechazos practicamente eliminados, es util como sujeto de pruebas para evaluar sistemas de moderacion externos.
- Prototipado en estaciones de trabajo con 64 GB de memoria unificada (Mac) o GPU de 48 GB: el tamano del archivo (35,5 GB) permite ejecutarlo en hardware de gama alta de consumo profesional sin infraestructura de servidor.

## Benchmarks y rendimiento

La model card solo reporta dos metricas comparativas frente al Qwen4-35B-A3B original, medidas sobre el modelo completo en BF16 antes de la conversion:

| Metrica | Qwen4-35B-A3B | Este modelo |
|---|---|---|
| Rechazos (de 100 prompts reservados) | 91 | 1 |
| Divergencia KL en prompts inocuos | 0 (por definicion) | 0,34 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el autor indica que funciona en un Mac con 64 GB de memoria o mas, o en un PC con GPU de 48 GB o mas.
- Tamano en disco: 35,5 GB para el unico archivo Q4_K_M.
- GPU recomendadas: no especificadas por el autor; por el requisito de 48 GB encajan GPU profesionales como A6000 (48 GB) o A100 (40/80 GB), mientras que una RTX 4090 (24 GB) no cabe en una sola unidad.
- Consumer GPU: no cabe en GPUs de consumo de 24 GB o menos sin offloading a RAM del sistema; en Mac con memoria unificada de 64 GB si es viable.
- Opciones de despliegue: llama.cpp (build b13019 o superior), llama-server con flag --jinja; Ollama y LM Studio cuando su llama.cpp incluido soporte Qwen 4. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| oathbreaker-qwen4-35b-a3b-abliterated-GGUF | 55.518.065.792 reales (~3B activos) | 32.768 en el ejemplo | Apache 2.0 | GGUF Q4_K_M | Abliterated, solo texto |
| Qwen4-35B-A3B (base) | ~35B nominales (~3B activos) | no disponible | Apache 2.0 | safetensors | Modelo original con rechazos |
| oathbreaker-qwen4-35b-a3b-abliterated | 55.518.065.792 reales (~3B activos) | no disponible | Apache 2.0 | safetensors | Checkpoint abliterated en BF16, incluye vision |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: responde a instrucciones que el modelo base rechaza, lo que traslada al usuario la responsabilidad legal y etica de su uso, tal como advierte el autor.
- Riesgo de alucinacion: no se reportan evaluaciones de veracidad; la abliteration puede degradar la calibracion del modelo.
- Solo texto: el codificador de imagenes del modelo base no esta incluido en este archivo GGUF.
- Idiomas soportados no documentados en la informacion disponible.
- Divergencia KL de 0,34 en prompts inocuos: indica un cambio medible en el comportamiento respecto al base, no necesariamente neutro.
- Compatibilidad limitada: requiere llama.cpp b13019 o superior; Ollama y LM Studio solo cuando su llama.cpp integrado soporte Qwen 4.
- Contexto: el ejemplo de ejecucion usa 32.768 tokens; el maximo nativo del modelo base no esta documentado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado y el uso de un modelo sin filtros deben cumplir la legislacion aplicable.
- El modelo servido por la API de Oathbreaker es un checkpoint abliterated distinto, no este archivo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Oathburn: https://github.com/Oathbreaker-AI/oathburn
- Oathbreaker Cloud: https://oathbreaker.ai/cloud
- API de Oathbreaker: https://oathbreaker.ai/models/qwen4-35b-a3b-abliterated
