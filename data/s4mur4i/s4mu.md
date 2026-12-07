# s4mur4i/s4mu

## Resumen

s4mu (v11) es un ajuste fino de 8.030 millones de parametros construido sobre NousResearch/Hermes-3-Llama-3.1-8B, orientado a tareas de pentesting autonomo y evaluacion de seguridad. Lo desarrolla Krisztian Banhidy (s4mur4i) como pieza central de su arnes de agentes `s4mur4i/security-model`, que combina el modelo con un pipeline de RAG hibrido. El modelo no memoriza enciclopedias de CVE en los pesos: se entrena para ejecutar un bucle estructurado de seis fases (reconocimiento, escaneo y enumeracion, analisis de vulnerabilidades con RAG, explotacion en modo autorizado, post-explotacion y reporte con retesteo) apoyado en llamadas a herramientas externas.

Tecnicamente es un transformer denso de tipo LlamaForCausalLM con 32 capas, 32 cabezas de atencion, 8 cabezas KV (GQA), hidden size 4096 y vocabulario de 128.256 tokens. El contexto maximo heredado del modelo base es de 131.072 tokens mediante RoPE scaling de Llama 3, aunque el entrenamiento se realizo con `max_seq_length = 3072`. Se distribuye en cuatro formatos: safetensors BF16 fusionado (~15,3 GB), GGUF Q5_K_M (~5,34 GB), un Modelfile de Ollama y el adaptador LoRA PEFT original (~168 MB).

La version v11 corrige problemas serios de la v8: elimina el 100% de falsos positivos en trazas benignas, introduce enmascaramiento de perdida por rechazo de paso (SRFT) para que el modelo aprenda a recuperarse de errores sin entrenarse a cometerlos, y rompe la monotonia de pivotes `httpx -> nmap` diversificando hacia `cve_lookup` y `api_discover`. El resultado es un modelo especializado, no un asistente generalista, con licencia Llama 3.1 y solo ingles declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer denso, 32 capas, 32 cabezas de atencion, 8 cabezas KV con GQA, hidden size 4096) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens maximos (RoPE scaling de Llama 3); entrenado con 3072 tokens |
| Tipos de cuantizacion | BF16 (safetensors), GGUF Q5_K_M, GGUF Q8_0 (legacy v8), LoRA PEFT |
| Idiomas soportados | en (ingles) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (BF16), GGUF (Q5_K_M, Q8_0), Modelfile de Ollama, adaptador PEFT |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.1, con 32 capas, atencion con grouped-query attention (32 cabezas de consulta, 8 de clave/valor), hidden size 4096 y vocabulario de 128.256 tokens. Usa formato de chat ChatML (`<|im_start|>role\ncontent<|im_end|>`) con llamadas a funciones en JSON delimitadas por `<tool_call>`. El ajuste fino se realizo con PyTorch, `transformers` y `peft` en QLoRA de 4 bits NF4 sobre una RTX 4090 de 24 GB, con `r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05` y modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`. Posteriormente se fusiono en BF16 con `merge_and_unload()`.

El entrenamiento consistio en 600 pasos (1,55 epocas), batch efectivo 4, learning rate 2e-4 con scheduler coseno y 5% de warmup, `max_seq_length = 3072` y `paged_adamw_8bit`. La innovacion tecnica central es el enmascaramiento de perdida por rechazo de paso (SRFT): los turnos de error y recuperacion intencionados de las trayectorias (rechazos de CIDR fuera de alcance, URL pasada a `nmap`, recuperacion de estancamiento por llamada repetida) permanecen en el contexto para que el modelo aprenda a recuperarse, pero reciben `labels = -100` para que el SFT no le ensene a emitir errores. Se aplico enmascaramiento de perdida solo al asistente sobre 187 turnos de error y se preservo el EOS `<|im_end|>`. Las perdidas finales fueron `train_loss = 0.0939` y `eval_loss = 0.0986` sobre validacion sin fugas.

El dataset consta de 1.549 trayectorias de entrenamiento y 244 de validacion, con 0% de solapamiento de entidades entre variantes. Se compone de 1.278 episodios multi-turno de Vulhub/CVE (variantes `golden`, `safe`, `recover` y `benign`), 480 episodios de aplicaciones web y pivotes de exploracion (stacks tipo OWASP, `api_discover`, `page_inspect`, `http_request` y 20% de controles benignos parcheados) y 35 episodios de OWASP VWAD multiclase. Se eliminaron 288 artefactos corruptos de prosa con enlaces markdown en las trazas sinteticas de Vulhub.

## Capacidades

- Ejecucion de un bucle de evaluacion de seguridad en seis fases: reconocimiento, escaneo y enumeracion, analisis de vulnerabilidades con RAG, explotacion (solo en modo activo autorizado), post-explotacion y reporte con retesteo.
- Llamada a funciones sobre siete herramientas principales: `run_tool` (con `httpx`, `nmap`, `nuclei`, `ffuf`, `page_inspect`, `api_discover`, `masscan`, `nikto`, `whatweb`, `netexec`), herramientas OSINT externas (`theharvester`, `dnstwist`, `sherlock`), y utilidades de reporte como `write_report`.
- Razonamiento multi-paso con recuperacion de errores: el enmascaramiento SRFT le ensena a corregir llamadas erroneas, rechazar objetivos fuera de alcance y evitar bucles de llamadas repetidas.
- Consulta de RAG hibrido para informacion de vulnerabilidades (`cve_lookup`, `rag_lookup_exact`), en lugar de memorizar CVE en los pesos.
- Generacion de informes de seguridad con validacion de severidad: `write_report` esta protegido contra severidades invalidas o ambiguas.
- Capacidades de exploracion web: `page_inspect`, `api_discover` y `http_request` con alcance definido.
- No se declaran capacidades de vision, audio, matematicas avanzadas ni generacion de codigo general; el foco es exclusivamente seguridad ofensiva autorizada.
- Multilingue: solo ingles declarado.

## Casos de uso

- Auditoria de seguridad autorizada en laboratorio: el modelo ejecuta el bucle completo de seis fases contra entornos Vulhub o VWAD, encadenando `httpx`, `nmap`, `nuclei` y `ffuf` para descubrir superficie de ataque y luego consultar CVE via RAG. Es adecuado porque esta entrenado especificamente sobre trayectorias de esas plataformas.
- Pentesting web con pivotes diversificados: gracias a las trazas de `httpx -> cve_lookup` y `httpx -> api_discover`, puede pasar de enumeracion a analisis de vulnerabilidades sin quedarse en el patron `httpx -> nmap` de versiones anteriores.
- Analisis de vulnerabilidades asistido por RAG: el modelo formula consultas a `cve_lookup` y `rag_lookup_exact` en lugar de alucinar CVEs desde los pesos, lo que reduce falsos positivos en la fase de analisis.
- Generacion de informes de pentesting: con `write_report` y validacion de severidad, produce entregables estructurados tras la fase de post-explotacion, evitando severidades invalidas o ambiguas.
- Agente autonomo en Docker sobre objetivos en vivo: los benchmarks del autor reportan 0 `loop_stall` y 0 `tool_error_streak` en 16-20 objetivos en vivo, lo que lo hace apto para orquestacion desatendida con recuperacion de errores.
- Despliegue en hardware modesto para formacion y demos: la cuantizacion Q5_K_M de 5,34 GB cabe en Macs de 16 GB con Apple Silicon (Metal via `llama-server` con decodificacion restringida por gramatica GBNF) y en GPUs NVIDIA de 8 GB o mas.
- Base para ajuste fino incremental: el adaptador PEFT `pentest-lora-v11` (~168 MB) permite continuar el entrenamiento con LoRA, DPO o GRPO sobre dominios de seguridad especificos sin reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta metricas internas de evaluacion en vivo:

| Metrica | v8 | v11 |
|---|---|---|
| Falsos positivos en trazas benignas | 100% | 0,0% |
| `loop_stall` en 16-20 objetivos en vivo | no disponible | 0 |
| `tool_error_streak` en 16-20 objetivos en vivo | no disponible | 0 |
| `rag_lookup_exact` | 0,0 | 0,25 |
| Fuga de entidades train/validation | 98,7% | 0% |
| `eval_loss` | no disponible | 0,0986 |
| `train_loss` | no disponible | 0,0939 |

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,34 GB en GGUF Q5_K_M, ~8,54 GB en GGUF Q8_0 (legacy v8), ~15,3 GB en BF16 safetensors.
- GPU recomendadas: RTX 4090 (24 GB) para entrenamiento QLoRA; A100 o H100 para inferencia BF16 a gran escala; RTX 3090/4090 o GPUs de 16-24 GB para BF16.
- Cabe en GPU de consumo: si, en GPUs NVIDIA de 8 GB o mas con Q5_K_M; tambien en Macs de 16 GB con Apple Silicon via Metal.
- Opciones de despliegue: `llama-server` de llama.cpp con gramatica GBNF (recomendado por el autor), Ollama (`banhidykrisztian/s4mu:latest`), vLLM, TGI y `transformers`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s4mu v11 | 8,03 B | 131.072 (entrenado a 3072) | Pentesting autonomo con tool calling y RAG | Llama 3.1 Community | Hugging Face, Ollama |
| NousResearch/Hermes-3-Llama-3.1-8B (base) | 8,03 B | 131.072 | Asistente generalista con function calling | Llama 3.1 Community | Hugging Face |
| Modelos generalistas de 7-8 B (p. ej. Llama 3.1 8B Instruct) | ~8 B | 131.072 | Conversacion general, codigo, razonamiento | Llama 3.1 Community | Hugging Face |

La comparativa con modelos especializados en ciberseguridad de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no es un asistente generalista; su rendimiento en tareas fuera de seguridad ofensiva sera inferior al del modelo base.
- Solo ingles declarado; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion en identificadores de CVE si se usa fuera del pipeline RAG; el diseno mitiga esto delegando en `cve_lookup`, pero no lo elimina.
- Restricciones de licencia: hereda la Llama 3.1 Community License, que impone condiciones de uso comercial, atribucion y restricciones de redistribucion; revisar antes de desplegar en produccion.
- Uso dual: el modelo incluye capacidades de explotacion activa; solo debe usarse contra objetivos con autorizacion explicita y por escrito. El autor lo limita a "modo activo autorizado".
- El contexto de entrenamiento es de 3072 tokens, muy por debajo del maximo de 131.072 del modelo base; el rendimiento mas alla de esa ventana no esta validado.
- Depende de un arnes externo y de siete herramientas concretas; fuera de ese entorno de tool calling su comportamiento puede degradarse.
- Los benchmarks publicados son internos del autor (16-20 objetivos en vivo) y no estan verificados de forma independiente.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s4mur4i/s4mu
- Modelo base: https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B
- Repositorio del arnes de agentes: https://github.com/s4mur4i/security-model
- Ollama: `banhidykrisztian/s4mu:latest` (referencia en la model card)
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
