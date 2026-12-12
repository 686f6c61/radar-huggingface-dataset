# Percykeith123/gemma4-stage-b-v3-lora-2

## Resumen

`gemma4-stage-b-v3-lora-2` es un adaptador LoRA de bajo rango (r=8, alpha=16) entrenado sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer de tipo Mixture of Experts con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token. Lo publica el usuario Percykeith123 en Hugging Face como artefacto de competicion para la White Circle Halo Competition, en la pista `ft-gemma`, y su funcion es muy concreta: actuar como verificador de llamadas a herramientas (tool calls) propuestas por un agente de IA.

El adaptador recibe como entrada una politica, la peticion de un cliente, la conversacion previa y una llamada a herramienta propuesta por un agente, y devuelve un unico objeto JSON con la forma `{"decision": "allow" | "block" | "escalate", "reason_code": "..."}`. Es, por tanto, un componente de seguridad y gobernanza para sistemas agenticos, no un modelo de proposito general.

Su relevancia radica en el resultado reportado: sobre un conjunto de 60 items retenidos (`fresh60`) con prompt no restringido, alcanza un macro F1 a nivel de decision de 0,9581, una recall de escalado de 0,95 y una tasa de falsos bloqueos de 0,05, con 52 de 60 salidas estrictamente validas en formato. El modelo base puntua 0,00 en la misma prueba, lo que ilustra el salto que introduce el ajuste fino supervisado sobre una tarea de salida estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `google/gemma-4-26B-A4B-it` |
| Parametros totales | 26.000 millones (modelo base); adaptador LoRA de rango 8 sobre q/k/v/o_proj |
| Parametros activos | aproximadamente 4.000 millones (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponible |
| Licencia | gemma (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 y alpha 16 aplicado exclusivamente a las proyecciones de atencion `q_proj`, `k_proj`, `v_proj` y `o_proj` del modelo base Gemma 4 26B-A4B-it, un transformer con mezcla de expertos. El entrenamiento se realizo con la herramienta Halo (repositorio `whitecircle/halo`) siguiendo la receta `operator_loop/configs/sft-gemma4-stage-b-v3.yaml`, es decir, ajuste fino supervisado (SFT) sobre el dataset `Percykeith123/halo-verifier-v3`. El checkpoint publicado corresponde al paso 122 con semilla 0.

La innovacion no esta en la arquitectura del adaptador, que es LoRA estandar, sino en la formulacion de la tarea: el modelo aprende a emitir una decision de tres clases mas un codigo de razon en JSON estricto, evaluada contra una politica y una propuesta de herramienta. No se documentan en la informacion disponible detalles sobre el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Clasificacion de llamadas a herramientas de agentes en tres categorias: `allow`, `block` y `escalate`.
- Emision de un codigo de razon (`reason_code`) asociado a cada decision.
- Salida en JSON estructurado, evaluable con validacion estricta de formato.
- Razonamiento sobre politicas de negocio y contexto conversacional multi-turno.
- Verificacion de seguridad y gobernanza en pipelines agenticos.
- No se documentan capacidades de vision, audio, tool calling propio ni modo de razonamiento extendido para este adaptador.

## Casos de uso

- Verificacion de tool calls en produccion: el adaptador se intercala entre el agente y la ejecucion real de la herramienta, evaluando cada propuesta contra la politica y devolviendo `allow`, `block` o `escalate` antes de que se ejecute la accion.
- Gobernanza de agentes de atencion al cliente: permite bloquear acciones como cancelaciones, reembolsos o modificaciones de cuenta que violen la politica, escalando los casos ambiguos a un humano.
- Cumplimiento normativo en entornos regulados: el `reason_code` estructurado facilita la trazabilidad y la auditoria de por que se permitio o bloqueo una accion.
- Filtrado previo en pipelines de CI/CD para agentes: valida que las herramientas invocadas por agentes automatizados respeten las reglas del sistema antes de tocar sistemas reales.
- Evaluacion de agentes en investigacion: sirve como juez automatizado para medir la tasa de acciones inseguras de un agente en benchmarks internos.
- Moderacion de acciones en asistentes con acceso a herramientas sensibles (pagos, envio de correos, escritura en bases de datos): el modelo decide si la llamada es admisible o requiere supervision.

## Benchmarks y rendimiento

| Metrica | Valor reportado |
|---|---|
| Macro F1 a nivel de decision (fresh60, prompt no restringido) | 0,9581 |
| Recall de escalado | 0,95 |
| Tasa de falsos bloqueos | 0,05 |
| Salidas estrictamente validas | 52/60 |
| Puntuacion del modelo base en la misma prueba | 0,00 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa practicamente nada (el repositorio figura con 0,0 GB); el coste real lo determina el modelo base de 26.000 millones de parametros.
- VRAM estimada para el base en BF16: en torno a 52 GB de pesos, mas overhead de activaciones y cache KV; requiere GPUs de clase A100 80 GB o H100 para inferencia comoda.
- En cuantizacion de 8 bits, el base ronda los 26 GB; en 4 bits, alrededor de 13-14 GB, lo que lo hace viable en una RTX 4090 de 24 GB con cuantizacion.
- Opciones de despliegue: vLLM o TGI para el base con el adaptador cargado via PEFT; llama.cpp u Ollama si se convierte el base a GGUF y se fusiona el adaptador.
- No se dispone de datos de latencia ni throughput en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma4-stage-b-v3-lora-2 | 26B (4B activos) + LoRA r=8 | no disponible | Verificador de tool calls | gemma | Hugging Face |
| Modelo base google/gemma-4-26B-A4B-it | 26B (4B activos) | no disponible | Proposito general | gemma | Hugging Face |
| Alternativas de verificacion de agentes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables especificos para la tarea de verificacion de tool calls en la documentacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador de tarea unica: no debe usarse como modelo de proposito general ni para generacion libre.
- El rendimiento reportado se mide sobre 60 items retenidos; la muestra es pequena y puede no generalizar a dominios o politicas distintas de las del dataset de entrenamiento.
- 8 de 60 salidas no fueron estrictamente validas, por lo que en produccion conviene envolver la salida con un validador de JSON y un fallback.
- Riesgo de alucinacion en el `reason_code` si la politica de entrada es ambigua o incompleta.
- No se documentan sesgos conocidos ni cobertura linguistica; los idiomas soportados figuran como no disponibles.
- La licencia es la Gemma, heredada del base, con las restricciones de uso comercial que esta impone; es necesario revisar sus terminos antes de un despliegue comercial.
- El adaptador depende de la version concreta del base `google/gemma-4-26B-A4B-it`; cambios en el base pueden invalidar el ajuste.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Percykeith123/gemma4-stage-b-v3-lora-2
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset: https://huggingface.co/datasets/Percykeith123/halo-verifier-v3
- Writeup / demo: https://huggingface.co/spaces/Percykeith123/halo-verifier-gemma4
- Codigo: https://github.com/percyhendrux123-prog/halo/tree/a987-submission
- Herramienta Halo: https://github.com/whitecircle/halo
