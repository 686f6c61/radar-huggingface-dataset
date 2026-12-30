# rudrajadaun/JQTrim-0.6B

## Resumen

JQTrim-0.6B es un modelo de generacion de texto de 596 millones de parametros desarrollado por el usuario de Hugging Face rudrajadaun, afinado a partir de Qwen/Qwen3-0.6B. Su proposito no es conversacional generalista, sino sintetizar filtros `jq 1.7` a partir de intenciones en lenguaje natural y esquemas JSON compactos para comprimir cargas utiles JSON antes de inyectarlas en el contexto de un LLM de mayor tamano. El problema que aborda es el consumo desmedido de ventana de contexto cuando se vuelcan respuestas crudas de APIs como Slack, GitHub, Jira, Sentry o Datadog.

La propuesta tecnica es que el modelo lea un esqueleto de esquema de unos 350 tokens, emita un filtro `jq` de alrededor de 25 tokens y que este se ejecute con `jq 1.7.1` antes de la ingestion. El autor reporta una reduccion media de tokens del 92,0 % con un 0,00 % de alucinacion de valores, al estar la transformacion delegada a un ejecutable determinista.

Es relevante ahora porque se publica en un momento en que las arquitecturas de agentes con MCP (Model Context Protocol) y tool calling acumulan salidas JSON voluminosas en cada paso, y porque demuestra que un modelo de menos de 600M parametros, ejecutable en CPU en 378 MiB en cuantizacion `Q4_K_M`, puede resolver una subtarea estrecha mejor que el modelo base del que deriva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-0.6B); no se detalla configuracion interna en la model card |
| Parametros totales | 596.049.920 (596M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explicitamente; el modelo base Qwen3-0.6B emplea 32 768 tokens, pero la model card no confirma el valor efectivo tras el afinado |
| Tipos de cuantizacion | GGUF (`Q4_K_M` verificado a 378,3 MiB); safetensors en bfloat16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-0.6B`, un transformer decoder-only de 596M parametros con plantilla de chat propia basada en `<|im_start|>` y `<|im_end|>` y soporte de un modo de razonamiento opcional que se desactiva mediante `enable_thinking=False` en la plantilla de chat. La model card no describe cambios arquitectonicos respecto al modelo base: el trabajo se concentra en el ajuste fino supervisado (`round2_sft`) sobre pares de esquema, intencion y filtro `jq`, con un prompt de sistema que restringe la salida a una unica expresion `jq 1.7` valida, sin bloques de codigo ni texto explicativo.

El autor declara auditorias automaticas de contaminacion con cero coincidencias frente a `nl2jq-bench@1.0.0`, `PidgeyUsedGust/jqBench` (15 338 peticiones) y `MCPTrim-OOD` antes del entrenamiento, asi como una evaluacion unica de `nl2jq-bench@1.0.0` tras congelar el checkpoint final. Se publican hashes SHA-256 del banco de pruebas y de las predicciones. No se reportan datos sobre volumen de tokens de entrenamiento, composicion del dataset, RLHF ni DPO. La model card menciona etiquetas think en el prompt de `llama.cpp`, que aparecen vacias cuando el modo de razonamiento esta desactivado.

## Capacidades

- Sintesis de filtros `jq 1.7`: transforma instrucciones en lenguaje natural mas un esquema o JSON crudo en una expresion `jq` ejecutable.
- Compresion de carga util JSON para integraciones MCP y APIs REST, con modos `trim_strict`, `trim_safe` y `exact`.
- Acceso seguro a nulos mediante operadores defensivos (`// []`, `?`, `// null`) en campos opcionales.
- Generacion de codigo restringida a un dominio: salida sin cercas markdown ni explicaciones cuando se usa el prompt de sistema indicado.
- Ejecucion en CPU con `llama.cpp` u Ollama, con `enable_thinking=False` para inferencia determinista (`do_sample=False`).
- Compatibilidad con `transformers`, `text-generation-inference` y endpoints compatibles.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- No se documenta soporte de tool calling generico, vision, audio ni agentes multi-paso fuera del uso como paso intermedio en un pipeline de agente.

## Casos de uso

- Compresion de respuestas de APIs de observabilidad antes de llamar a un LLM de frontera: se pasa el esqueleto del JSON de Sentry o Datadog y la intencion ("errores por servicio"), el modelo emite un filtro `jq` que recorta la carga util un 92-96 % antes de la ingestion.
- Integraciones MCP en agentes: en cada llamada a una herramienta que devuelva JSON voluminoso, JQTrim actua como etapa previa que reduce el payload manteniendo los identificadores primarios, con un coste de 378 MiB en CPU o una pequena cuota de GPU.
- Pipelines CI/CD de analisis de despliegues: extraer de la respuesta de una API de despliegues solo los campos `id`, `service` y `error` de las ejecuciones fallidas antes de pasarlos al modelo de diagnostico.
- Enriquecimiento de contextos largos en asistentes de codigo: recortar el JSON de un ticket de Jira o de un pull request de GitHub para que quepa en la ventana reservada a herramienta sin superar el presupuesto de tokens.
- Preprocesado en gateways de API: normalizar y proyectar cargas JSON de terceros antes de reenviarlas a un backend, reduciendo coste de tokens y ruido en los logs de trazabilidad.
- Evaluacion de seguridad de agentes: al ejecutar `jq` fijado a la version 1.7.1, la transformacion es determinista y auditable, lo que permite certificar que no se inyectan valores inventados en el contexto del LLM.
- Extraccion de entidades concretas de respuestas de facturacion o comercio electronico (Shopify, SendGrid): construir filtros que conserven importes, estados e identificadores con recuperacion de entidades reportada entre el 45 % y el 97 % segun la API.

## Benchmarks y rendimiento

`nl2jq-bench@1.0.0` (400 elementos congelados, 0 % de solapamiento de campos, `jq 1.7.1` fijado):

| Modelo | Parametros / tamano | pass@1 global | Valid@1 | T5 (beyond-grammar) |
|---|---:|---:|---:|---:|
| Qwen3-0.6B (base) | 0,6B | 1,0 % | no disponible | 2,0 % |
| nl2jq-qwen3-0.6b (SFT LoRA) | 0,6B | 40,0 % | no disponible | 20,0 % |
| nl2jq-qwen3.5-2b (3,3x mayor) | 2,0B | 46,0 % | no disponible | 13,0 % |
| JQTrim-0.6B (`Q4_K_M`) | 596M (378 MiB) | 40,5 % (162/400) | 75,8 % (303/400) | 15,0 % |
| Claude Opus 4.8 (referencia) | no disponible | 96,0 % | no disponible | 90,0 % |

Desglose por nivel en `nl2jq-bench@1.0.0`: T1 51,7 % (78,3 % validos), T2 55,0 % (86,0 %), T3 42,0 % (75,0 %), T4 31,3 % (77,5 %), T5 15,0 % (55,0 %).

`MCPTrim-OOD` (300 elementos en 12 APIs no vistas): compresion media de tokens 91,98 %, ejecucion valida de `jq` en modo trim 92,08 % (90,67 % global), alucinacion de valores 0,00 %, tasa de identidad (`.`) 0,00 %, recall de entidades requeridas verbatim 63,23 % frente a 16,17 % con truncado por cabecera (3,9x) y 2,5 % del Qwen3-0.6B base.

| API no vista | Ejecucion valida | Recall de entidades | Reduccion de tokens |
|---|---:|---:|---:|
| Cloudflare | 100,0 % | 96,6 % | 86,7 % |
| Discord | 96,0 % | 89,2 % | 85,8 % |
| Sentry | 100,0 % | 88,3 % | 95,9 % |
| Twilio | 100,0 % | 87,2 % | 93,3 % |
| Confluence | 100,0 % | 86,2 % | 89,9 % |
| Supabase | 80,0 % | 80,0 % | 93,2 % |
| Datadog | 100,0 % | 76,2 % | 95,4 % |
| Vercel | 100,0 % | 66,9 % | 97,1 % |
| Shopify | 100,0 % | 55,3 % | 97,4 % |
| SendGrid | 84,0 % | 45,8 % | 93,3 % |
| Notion | 100,0 % | 19,2 % | 96,8 % |
| Linear | 28,0 % | 0,0 % | 100,0 % |

`PidgeyUsedGust/jqBench` (n=200 por division): `jqStackEasy` 44,5 % de ejecucion valida y 11,5 % pass@1; `jqStack` 37,0 % de ejecucion valida y 4,5 % pass@1; `jqSpider` no evaluado por un esquema de entrada no-list en el JSONL original.

## Requisitos de hardware

- Inferencia en cuantizacion `Q4_K_M`: 378,3 MiB de pesos, ejecutable integramente en CPU con un rendimiento declarado de 76,9 tok/s.
- Opciones en `bf16`: pesos de aproximadamente 1,2 GB mas activaciones y cache KV; cabe en cualquier GPU consumer con 4 GB o mas (RTX 3050, RTX 4060, RTX 4090, portatiles con Apple Silicon).
- GPU recomendadas para servidor: innecesarias para el modelo, pero A100 o H100 solo si se comparte el servidor con modelos mayores; el modelo puede convivir en la misma GPU con presupuesto minimo de memoria.
- Despliegue: Ollama (`ollama run hf.co/rudrajadaun/JQTrim-0.6B:Q4_K_M`), `llama.cpp` CLI, `transformers` con `dtype=torch.bfloat16` y `device_map="auto"`, y text-generation-inference con endpoints compatibles.
- Latencia y throughput: 76,9 tok/s en CPU para el tamano `Q4_K_M` segun el autor; no se publican cifras de GPU ni de latida extremo a extremo.
- Tamano del repositorio en el Hub: 2,2 GB, que incluye safetensors, GGUF y activos graficos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JQTrim-0.6B | 596M | no disponible | 40,5 % pass@1 y 75,8 % valid@1 en `nl2jq-bench@1.0.0` | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen3-0.6B (base) | 596M | 32 768 (modelo base) | 1,0 % pass@1 en `nl2jq-bench@1.0.0` | Apache 2.0 | Hugging Face |
| nl2jq-qwen3-0.6b (SFT LoRA) | 596M | no disponible | 40,0 % pass@1; T5 20,0 % | no disponible | no disponible |
| nl2jq-qwen3.5-2b | 2,0B | no disponible | 46,0 % pass@1; T5 13,0 % | no disponible | no disponible |
| Claude Opus 4.8 | no disponible | no disponible | 96,0 % pass@1 en el mismo banco | propietaria | API comercial |

JQTrim-0.6B iguala en pass@1 global a un ajuste SFT especifico de Qwen3-0.6B y a un modelo 3,3 veces mayor, con ventaja clara en compresion de payload (MCPTrim-OOD) y licencia permisiva, aunque queda muy lejos de referencias propietarias en tareas de sintesis fuera de distribucion (T5).

## Limitaciones y advertencias

- Modelo de un solo dominio: su utilidad fuera de la sintesis de `jq` y la compresion JSON es marginal y el propio autor advierte que debe usarse con el prompt de sistema restringido y `enable_thinking=False`.
- Idiomas: solo ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- riesgo de alucinacion de filtros: la model card reporta 0,00 % de alucinacion de valores al ejecutar `jq` fijado, pero no cubre fallos de sintaxis ni filtros semanticamente erroneos; el 24,2 % de salidas no validas en `nl2jq-bench@1.0.0` debe manejarse con reintentos o validacion previa a la ejecucion.
- Casos fuera de distribucion: en APIs con estructuras profundas o indirectas (Linear con GraphQL anidado) la tasa de ejecucion valida cae al 28 % y el recall de entidades al 0 %; en Notion el recall es del 19,2 %.
- Dependencia externa: el beneficio de seguridad depende de fijar `jq 1.7.1`; con otra version los filtros pueden comportarse de forma distinta.
- Contexto: no se especifica la longitud de contexto efectiva tras el ajuste, por lo que no conviene asumir los 32 768 tokens del modelo base sin validacion.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia, sin historial de uso comunitario; conviene tratar los resultados como autocertificados por el autor y reproducir las evaluaciones antes de llevarlo a produccion.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones de Qwen3-0.6B; conviene revisar la model card del modelo base por si hay clausulas adicionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rudrajadaun/JQTrim-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Banco de evaluacion citado: `nl2jq-bench@1.0.0`
- Banco de evaluacion citado: `PidgeyUsedGust/jqBench`
- Atestacion de predicciones (ruta citada en la model card): `evals/nl2jq_bench_attestation.json` dentro del repositorio
