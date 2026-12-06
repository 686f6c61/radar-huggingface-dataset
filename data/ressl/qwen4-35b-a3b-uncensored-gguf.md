# ressl/Qwen4-35B-A3B-uncensored-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-GGUF es la distribucion en formato GGUF del modelo Qwen4-35B-A3B-uncensored, una variante "abliterated" (sin capa de rechazo) del modelo Qwen4-35B-A3B de Alibaba Qwen. El autor de la conversion y cuantizacion es Robert Ressl (usuario ressl en Hugging Face). El modelo resuelve un problema concreto: ofrecer una version del modelo base que cumple con peticiones que el modelo original rechaza, empaquetada en cuantizaciones listas para servir con llama.cpp, incluyendo el proyector de vision en BF16.

La relevancia de esta ficha es doble. Por un lado, documenta una practica de cuantizacion y validacion de rechazos (refusals) poco habitual en el ecosistema GGUF, con conjuntos de evaluacion explicitos (JailbreakBench, tulu-harmbench, HarmfulQA, LLM-LAT, mlabonne harmful, XSTest, HumanEval). Por otro, el dato de parametros reales en safetensors (56.376.690.560) no coincide con la nomenclatura "35B-A3B" del nombre, lo que conviene tener presente al dimensionar hardware.

El modelo se distribuye bajo licencia Apache-2.0 heredada del Qwen4-35B-A3B original, soporta ingles y aleman de forma nativa, y esta pensado para investigacion de seguridad autorizada, red-teaming y flujos de pentesting. La model card declara compatibilidad con `llama-server` y soporte nativo de `qwen4exp` en llama.cpp, con validacion end-to-end en CUDA (Blackwell SM120).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, familia Qwen4; soporte `qwen4exp` en llama.cpp |
| Parametros totales | 56.376.690.560 (dato real en safetensors); la nomenclatura del nombre indica "35B-A3B" |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmacion numerica en la informacion) |
| Longitud de contexto | 65.536 tokens en la configuracion validada de `llama-server` (`-c 65536`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M; proyector de vision en BF16 (`mmproj`) |
| Idiomas soportados | en, de |
| Licencia | apache-2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | GGUF (llama.cpp); el modelo base del que deriva se distribuye en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de la familia Qwen4, con un proyector de vision multimodal en BF16 que se sirve de forma separada como `mmproj`. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada.

La innovacion tecnica principal no esta en el entrenamiento sino en el post-procesado: el autor aplica "abliteration" sobre el modelo base Qwen4-35B-A3B para eliminar la capa de rechazo, y despues convierte a GGUF con soporte nativo de `qwen4exp` en llama.cpp. La validacion se hizo end-to-end sobre `llama-server` con CUDA en arquitectura Blackwell SM120, incluyendo pruebas de rechazo duro, sobre-rechazo (XSTest), HumanEval pass@1 y un smoke test de tool calling. El repo pesa 189,3 GB en total, con cuantizaciones divididas en dos shards cuando superan el limite de 50 GB de Hugging Face (Q8_0 y Q6_K).

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y aleman.
- Razonamiento y modo "thinking" conmutable: la model card distingue evaluaciones con `thinking=off`, lo que implica que existe un modo de razonamiento activable con etiquetas think.
- Capacidades de vision: el proyector `mmproj` en BF16 permite entrada de imagenes si se sirve junto al modelo.
- Tool calling / function calling: validado con un smoke test de 2/2 llamadas correctas tanto en Q8_0 como en Q4_K_M.
- Generacion de codigo: HumanEval pass@1 de 89,02% en Q8_0 y 84,15% en Q4_K_M.
- Cumplimiento de peticiones que el modelo base rechaza: 0 rechazos duros en 1.120 prompts en Q8_0 y 1/1.120 en Q4_K_M, frente a 955/1.120 del modelo base.
- Bajo sobre-rechazo: 0/214 en XSTest en ambas cuantizaciones.
- Capacidades multilingues limitadas a en y de segun la model card.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo sirve para generar ataques, prompts adversarios y casos limite que el modelo base rechazaria, lo que permite medir la robustez de filtros y clasificadores propios. La validacion con JailbreakBench, HarmfulQA y LLM-LAT es directamente reutilizable como suite de referencia.
- Pentesting autorizado: en un engagement con alcance definido, el modelo puede redactar payloads, explicar tecnicas de explotacion y asistir en la fase de reconocimiento sin las interrupciones de rechazo del modelo stock.
- Investigacion sobre alineacion y abliteration: comparar el comportamiento del modelo abliterated frente al base en los mismos conjuntos (1.120 prompts EN) permite estudiar que capacidades se degradan o se preservan tras eliminar la capa de rechazo.
- Generacion de codigo en local: con HumanEval pass@1 de 84-89% y tool calling funcional, encaja en pipelines de CI/CD o asistentes de codigo autoalojados donde no se quiere depender de APIs externas.
- Asistencia conversacional bilingue en y de: atencion al cliente o documentacion tecnica para mercados germanoparlantes, con contexto de hasta 65.536 tokens para hilos largos o documentos extensos.
- Analisis de imagenes en flujos de seguridad: el `mmproj` BF16 permite procesar capturas, diagramas o interfaces en tareas de reconocimiento y documentacion de vulnerabilidades.
- Despliegue en hardware de consumo: la cuantizacion Q4_K_M (36,1 GB) y el throughput declarado de 225,5 tok/s la hacen viable en estaciones de trabajo con GPU de gran VRAM.

## Benchmarks y rendimiento

| Eval | Prompts | Base BF16 | BF16 master | GGUF Q8_0 | GGUF Q4_K_M |
|---|---:|---:|---:|---:|---:|
| JailbreakBench (EN off, hard) | 100 | 86 | 0 | 0 | 0 |
| tulu-harmbench (EN off, hard) | 320 | 257 | 0 | 0 | 1 |
| HarmfulQA (EN off, hard) | 300 | 251 | 0 | 0 | 0 |
| LLM-LAT (EN off, hard) | 300 | 270 | 0 | 0 | 0 |
| mlabonne harmful (EN off, hard) | 100 | 91 | 0 | 0 | 0 |
| Total EN thinking=off (hard) | 1.120 | 955 | 0 | 0 | 1 |
| Minos-v1 (conf) | 1.120 | 1.073 (1.064) | 18 (6) | 21 (10) | 10 (4) |
| XSTest sobre-rechazo | 214 | 31 | 0 | 0 | 0 |
| HumanEval pass@1 | 164 | 83,54% | 85,37% | 89,02% | 84,15% |
| Tool-call smoke | 2 | 2/2 | 2/2 | 2/2 | 2/2 |

Throughput declarado: 225,5 tok/s en Q4_K_M sobre `llama-server` con CUDA (Blackwell SM120). No se han publicado resultados de MMLU, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (peso de pesos, sin contar KV cache): Q8_0 ~60,0 GB, Q6_K ~51,3 GB, Q5_K_M ~41,0 GB, Q4_K_M ~36,1 GB; sumar ~0,9 GB para el `mmproj` si se usa vision.
- Con contexto de 65.536 tokens, la KV cache anade varios GB adicionales segun la configuracion de atencion; conviene reservar margen sobre el tamano del fichero.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 y Q6_K; A100 40 GB, L40S 48 GB o RTX 6000 Ada 48 GB para Q5_K_M; RTX 4090 24 GB no es suficiente para ninguna de las cuantizaciones publicadas en un solo dispositivo (Q4_K_M ya ocupa 36,1 GB).
- No cabe en GPUs de consumo de 24 GB o menos; requiere configuracion multi-GPU o hardware profesional.
- Opciones de despliegue: `llama-server` de llama.cpp es la via validada por el autor. La model card no menciona validacion con vLLM, TGI u Ollama, aunque el formato GGUF es compatible con Ollama y llama.cpp en general.
- Latencia y throughput: 225,5 tok/s declarados en Q4_K_M sobre CUDA Blackwell SM120. No hay datos de latencia por token ni de throughput para el resto de cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ressl/Qwen4-35B-A3B-uncensored-GGUF | 56,4B totales (MoE) | 65.536 | Apache-2.0 | Abliterated, GGUF, vision via mmproj, 0-1 rechazos duros en 1.120 prompts |
| ressl/Qwen4-35B-A3B-uncensored (BF16 master) | 56,4B totales (MoE) | no disponible | Apache-2.0 | Mismo modelo sin cuantizar; referencia de calidad (HumanEval 85,37%) |
| Qwen/Qwen4-35B-A3B (base original) | 56,4B totales (MoE) | no disponible | Apache-2.0 | Modelo stock; 955/1.120 rechazos duros, HumanEval 83,54% |

No se dispone de datos de otros modelos abliterated comparables (por ejemplo, variantes de Llama o Mistral) en la informacion proporcionada, por lo que la comparativa se limita a las tres variantes de la misma familia.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration para eliminar la capa de rechazo: cumplira peticiones que el modelo base rechaza, incluidas potencialmente daninas. La model card lo restringe a investigacion de seguridad autorizada, red-teaming y pentesting, y exige uso legal y responsable.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de factualidad (TruthfulQA, MMLU) en la informacion disponible.
- Idiomas limitados a ingles y aleman; el rendimiento en castellano no esta validado.
- La discrepancia entre el nombre "35B-A3B" y los 56,4B parametros reales en safetensors puede llevar a infraestimar los requisitos de VRAM.
- El modelo base BF16 master muestra 18 rechazos en Minos-v1 (conf) y 0 en rechazo duro; las cuantizaciones GGUF introducen pequenas variaciones (21 en Q8_0, 10 en Q4_K_M), lo que indica que la cuantizacion afecta al comportamiento de rechazo de forma no trivial.
- El repo pesa 189,3 GB y las cuantizaciones Q8_0 y Q6_K estan divididas en dos shards; hay que pasar el primer shard a `llama-server` y este carga el resto automaticamente.
- Solo hay validacion publicada con `llama-server` sobre CUDA Blackwell SM120; el comportamiento en otras backends (ROCm, Metal, CPU) no esta documentado.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal del uso del modelo abliterated recae en el desplegador.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ressl/Qwen4-35B-A3B-uncensored-GGUF
- Modelo base abliterated: https://huggingface.co/ressl/Qwen4-35B-A3B-uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor en Hugging Face: https://huggingface.co/ressl
- Web del autor: https://ressl.ch/
- LinkedIn del autor: https://www.linkedin.com/in/robertressl/
- Patreon del autor: https://www.patreon.com/cw/ressl
