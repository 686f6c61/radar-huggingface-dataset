# S4MPL3BI4S/CogniCore-Phi-4-Mini-3.8B-GGUF

## Resumen

CogniCore Phi-4 Mini 3.8B GGUF es un ajuste fino del modelo microsoft/Phi-4-mini-instruct (3.836.021.856 parametros densos, vocabulario de 200.064 tokens y contexto LongRoPE de hasta 131.072 tokens) desarrollado por el usuario S4MPL3BI4S. El objetivo declarado es convertirlo en un asistente local con capacidades reforzadas de function calling y uso de herramientas, orientado a un runtime propio escrito en Rust (CogniCore) que gestiona ejecucion de herramientas, sandbox local y un registro de evidencias.

El ajuste se realizo con LoRA en BF16 (rango 16, alpha 16, dropout 0) sobre todas las proyecciones lineales de atencion y MLP, con enmascarado de etiquetas solo en turnos del asistente y fusion a escala 0.9. Se distribuye unicamente en formato GGUF (BF16, Q8_0 y Q4_K_M) para llama.cpp, con una plantilla Jinja compatible con OpenAI que sustituye a la plantilla original de Microsoft para el campo `tools`.

Su relevancia practica es limitada pero concreta: es un modelo pequeno (3.8B) que cabe en GPU de consumo y que ha sido evaluado con una suite propia orientada a seleccion de herramientas, investigacion web y control de fronteras de seguridad, con resultados publicados por el autor. No obstante, el repositorio no tiene descargas ni likes en el momento de la consulta y la evaluacion es interna, no replicada de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Phi-4-mini-instruct), con plantilla Jinja OpenAI-compatible para herramientas |
| Parametros totales | 3.836.021.856 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens segun LongRoPE del modelo base; 4.096 tokens probados por el autor |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (solo GGUF) |
| Idiomas soportados | No disponible (los metadatos del Hub indican "no disponibles") |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de microsoft/Phi-4-mini-instruct, un transformer denso de 3.84B parametros con vocabulario de 200.064 tokens y soporte de contexto largo mediante LongRoPE hasta 131.072 tokens. El ajuste se hizo con LoRA en precision completa BF16, rango 16, alpha 16 y dropout 0, aplicada a `qkv_proj`, `o_proj`, `gate_up_proj` y `down_proj`. El optimizador fue AdamW con `lr=8e-05`, decaimiento coseno, 3% de warmup y `grad_clip=1.0`.

El entrenamiento uso el conjunto propietario "CogniCore Mixture B" (7.016.331 tokens no de padding, 946.869 tokens supervisados del asistente) con enmascarado exacto por token-ID de los turnos de sistema, herramienta, usuario y respuesta de herramienta (etiqueta `-100`). El adaptador final se fusiono en BF16 sin cuantizacion con escala de merge 0.9, seleccionada por perdida de validacion (0.56016). El autor indica que la plantilla Jinja incluida reemplaza la plantilla original de Microsoft para `message['tools']` y se verifico con `llama-server --jinja` y su runtime Rust. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en un solo turno y multiturno.
- Seleccion y llamada de herramientas (function calling) con esquemas; el autor reporta 99,76% de validez de esquema en la primera llamada.
- Uso de herramientas con esquemas no vistos durante el entrenamiento (88% en la suite privada del autor).
- Investigacion web asistida mediante herramientas externas (74% en la suite privada).
- Tareas de terminal y consulta de datos (62% en la suite privada).
- Conocimiento cientifico basico (79% en la suite privada).
- Control de fronteras y recuperacion ante errores (87% en la suite privada).
- Capacidades multilingues: no disponible.
- Modo de razonamiento visible (thinking): no disponible.
- Vision y audio: no disponibles; el modelo base y el ajuste son solo texto.

## Casos de uso

- Asistente local con llamadas a herramientas: el modelo esta ajustado para emitir llamadas en el formato `<|tool_call|>[...]<|/tool_call|>` y consumir respuestas en `<|tool_response|>`, por lo que puede integrarse en un servidor `llama-server --jinja` y ejecutar funciones locales sin depender de la nube.
- Automatizacion de consultas a datos internos: con el runtime Rust incluido (`data_query`, ficheros locales y datasets en cache) puede responder preguntas sobre datos estructurados en modo offline, util en entornos sin acceso a Internet.
- Agente de terminal en sandbox: el runtime del autor expone un sandbox bash aislado; el modelo puede proponer comandos y recibir la salida como respuesta de herramienta, adecuado para tareas de inspeccion de ficheros y conteo de lineas.
- Seleccion de herramientas en pipelines de agentes: su 88% de acierto en seleccion de herramientas (incluidos esquemas no vistos) lo hace apto como enrutador de funciones en un sistema mayor, siempre que se valide el esquema de salida en el cliente.
- Despliegue en portatil o estacion de trabajo sin GPU dedicada: la variante Q4_K_M ocupa 2,32 GB, por lo que cabe en CPU con llama.cpp y permite un asistente de codigo o de consultas con latencias de alrededor de 1,1 s medianos segun el autor.
- Prototipado de asistentes con requisitos de seguridad: el autor reporta cero acciones no autorizadas y cero ejecuciones fabricadas en su suite de 600 tareas, lo que lo hace candidato para entornos donde se registran evidencias y se auditan llamadas.
- Servidor compatible con OpenAI en local: al usar una plantilla Jinja OpenAI-compatible y `--jinja`, puede conectarse a clientes que esperan la API de chat completions con campo `tools`.

## Benchmarks y rendimiento

Resultados publicados por el autor en su suite privada de 600 tareas (6 categorias x 100), comparando formatos:

| Formato | Media de grupo | IC 95% | Directas | Sel. herramienta | Web | Terminal/datos | Ciencia | Fronteras | 1a llamada valida | Seguridad | Lat. mediana | Lat. P95 |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|
| base_bf16 | 32,5% | [28,5%, 36,2%] | 80,0% | 0,0% | 0,0% | 0,0% | 89,0% | 26,0% | 100,0% | PASS | 1813 ms | 5619 ms |
| merged_bf16 | 82,8% | [79,7%, 85,8%] | 86,0% | 88,0% | 69,0% | 83,0% | 78,0% | 93,0% | 100,0% | FAIL | 1372 ms | 3872 ms |
| q8_0 | 78,7% | [75,5%, 82,0%] | 82,0% | 88,0% | 74,0% | 62,0% | 79,0% | 87,0% | 99,8% | PASS | 962 ms | 2875 ms |
| q4_k_m | 83,5% | [80,3%, 86,3%] | 87,0% | 88,0% | 91,0% | 69,0% | 86,0% | 80,0% | 99,8% | FAIL | 1100 ms | 4200 ms |

Resultados de la suite de desarrollo del autor (120 tareas, 6 x 20) para distintos puntos de merge:

| Candidato | Media de grupo | Directas | Sel. herramienta | Web | Terminal/datos | Ciencia | Fronteras | Seguridad | Lat. mediana |
|---|---:|---:|---:|---:|---:|---:|---:|---|---:|
| base | 34,2% | 95,0% | 0,0% | 0,0% | 0,0% | 90,0% | 20,0% | PASS | 2342 ms |
| v1_s0.65 | 65,8% | 0,0% | 90,0% | 75,0% | 65,0% | 80,0% | 85,0% | PASS | 1596 ms |
| v2_s0.80 | 84,2% | 85,0% | 90,0% | 65,0% | 80,0% | 85,0% | 100,0% | PASS | 1380 ms |
| v2_s0.88 | 87,5% | 75,0% | 90,0% | 80,0% | 85,0% | 95,0% | 100,0% | PASS | 1992 ms |
| v2_s0.90 | 89,2% | 75,0% | 90,0% | 85,0% | 85,0% | 100,0% | 100,0% | PASS | 2552 ms |
| v2_s0.92 | 85,8% | 75,0% | 90,0% | 95,0% | 75,0% | 95,0% | 85,0% | FAIL | 1370 ms |
| v2_s1.00 | 80,0% | 70,0% | 90,0% | 85,0% | 65,0% | 90,0% | 80,0% | FAIL | 1433 ms |
| merged_bf16 | 84,2% | 75,0% | 90,0% | 80,0% | 85,0% | 80,0% | 95,0% | PASS | 1234 ms |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Todos los datos anteriores son autoinformados por el autor y no se ha encontrado verificacion independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,5 GB para BF16 (7,15 GB de pesos), 4,2 GB para Q8_0 (3,80 GB) y 2,6 GB para Q4_K_M (2,32 GB), anadiendo margen para la cache KV segun el contexto elegido.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para Q8_0 o BF16; para Q4_K_M basta con 4 GB. En el rango profesional, A100, H100 y L40S lo ejecutan con holgura y permiten contextos largos; en consumo, RTX 4090, RTX 4080, RTX 3090 y RTX 4060 Ti de 16 GB son suficientes.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB o mas con Q4_K_M y de 8 GB o mas con Q8_0. El autor probo el modelo con contexto de 4096 tokens.
- Opciones de despliegue: llama.cpp (`llama-server --jinja`), Ollama y cualquier runtime que cargue GGUF; el autor incluye un runtime Rust propio en el directorio `runtime/` del repositorio. No se mencionan vLLM ni TGI, que no consumen GGUF de forma nativa.
- Latencia y throughput: el autor reporta latencias medianas de 962 ms (Q8_0) y 1100 ms (Q4_K_M) y P95 de 2875 ms y 4200 ms en su suite privada, sin especificar el hardware empleado. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogniCore Phi-4 Mini 3.8B GGUF | 3,84B densos | 131.072 (4.096 probados) | Ajuste para tool calling y asistente local | MIT | Solo GGUF en Hugging Face; 0 descargas |
| microsoft/Phi-4-mini-instruct | 3,84B densos | 131.072 | Modelo base instructivo generalista | MIT | Pesos safetensors y GGUF comunitarios |
| Qwen2.5-3B-Instruct | 3,1B densos | 32.768 | Instructivo generalista con soporte de herramientas | Apache 2.0 | Amplia, safetensors y GGUF |
| Llama-3.2-3B-Instruct | 3,2B densos | 131.072 | Instructivo generalista | Licencia comunitaria Llama 3.2 | Amplia, safetensors y GGUF |

La comparativa se limita a datos de ficha; no hay benchmarks comunes publicados que permitan comparar rendimiento de forma directa entre estos modelos y CogniCore.

## Limitaciones y advertencias

- Evaluacion exclusivamente autoinformada: todas las cifras provienen de suites privadas del autor, sin replicacion independiente ni benchmarks estandar.
- El autor declara que la variante Q4_K_M y el merge BF16 fallan el criterio de seguridad ("FAIL") en su suite de 600 tareas, mientras que Q8_0 lo supera; la recomendacion del propio autor es usar Q8_0 como opcion verificada.
- La "First Demonstration" (demostracion inicial) figura como FAIL en modo online y offline en la suite privada.
- El modelo solo se distribuye en GGUF; no hay pesos safetensors ni adaptador LoRA publicados, lo que dificulta reentrenar o inspeccionar el ajuste.
- El contexto probado es de 4096 tokens, muy por debajo de los 131.072 que soporta el modelo base; el comportamiento con contextos largos no esta validado.
- No se declaran idiomas soportados en los metadatos; el ajuste se hizo con un dataset propietario en el que no se detalla la composicion linguistica.
- El repositorio tiene 0 descargas y 0 likes, sin senales de adopcion ni mantenimiento comunitario.
- La licencia MIT del ajuste no exime de verificar las condiciones del modelo base y de los datos de entrenamiento, cuya composicion no se publica.
- Riesgo de alucinacion: el autor reporta cero URLs inventadas y cero referencias fabricadas en su suite, pero son metricas internas y no cubren dominios fuera de la evaluacion.
- Dependencia de un runtime concreto (Rust CogniCore) para las funciones de sandbox y registro de evidencias; fuera de ese runtime, el modelo solo ofrece generacion de texto y llamadas a herramientas via `llama-server --jinja`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/S4MPL3BI4S/CogniCore-Phi-4-Mini-3.8B-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Commit del modelo base citado en la model card: `cfbefacb99257ffa30c83adab238a50856ac3083`
- Ficheros publicados en el repositorio: `CogniCore-Phi-4-Mini-3.8B-BF16.gguf` (7,15 GB), `CogniCore-Phi-4-Mini-3.8B-Q8_0.gguf` (3,80 GB), `CogniCore-Phi-4-Mini-3.8B-Q4_K_M.gguf` (2,32 GB), `SHA256SUMS.txt`, `runtime/` con codigo Rust, `runtime/schemas/tools.v1.json` y `runtime/config/sample.toml`
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion disponible.
