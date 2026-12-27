# tav5c/Nanbeige4.3-3B-Abliterated-Pi-Adapted-GGUF

## Resumen

Nanbeige4.3-3B-Abliterated-Pi-Adapted-GGUF es una exportación cuantizada en formato GGUF de un modelo derivado de Nanbeige4.3-3B (3B parámetros de un transformer con bucle de 22x2 capas lógicas) al que se le han aplicado dos modificaciones sucesivas: una ablación de rechazos ("abliteration") con preservación de normas sobre las 44 capas lógicas, y un merge lineal de un LoRA de agente de código entrenado con RL (AsyncGRPO) sobre el modelo base. El resultado es un modelo de 3B parámetros orientado a generación de texto y agentes de programación, sin los filtros habituales de rechazo de la versión original.

Lo publica el usuario tav5c como release estático en Hugging Face, con dos cuantizaciones (Q4_K_M y Q8_0) listas para llama.cpp. La relevancia práctica está en su tamaño reducido: el Q4_K_M ocupa 2,40 GiB y se ejecuta con aproximadamente 5,7 GiB de VRAM pico en una RTX 4060 de 8 GB con contexto de hasta 24.576 tokens, lo que lo hace viable en hardware de consumo para tareas de asistencia a código y tool calling.

No obstante, el propio autor documenta degradaciones medibles frente al modelo original: una caída de entre 3 y 4 puntos porcentuales en HumanEval y MBPP+, y una reducción de la tasa de aceptación del modelo borrador DFlash2 del 69,2 % al 64,1-65,2 %, atribuibles al desplazamiento de distribución que introduce el merge lineal del LoRA sobre pesos ablacionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (22 capas fisicas x 2 capas logicas = 44 capas logicas) |
| Parametros totales | 4.169.800.704 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 24.576 tokens (configuracion de prueba reportada con KV q5_1; longitud nativa no indicada) |
| Tipos de cuantizacion | Q4_K_M (2,40 GiB, 4,93 BPW) y Q8_0 (4,20 GiB, 8,50 BPW) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido desde BF16 con convert_hf_to_gguf.py) |

## Arquitectura y entrenamiento

El modelo subyacente Nanbeige4.3-3B emplea un transformer con bucle: 22 capas fisicas que se recorren dos veces, dando lugar a 44 capas logicas. La ablación se aplico sobre las 44 capas logicas con una técnica "loop-aware" y con preservación de normas, perfilando tanto el estado de pensamiento (thinking) como el no-thinking. Posteriormente se aplico un LoRA de agente de código (r=32, alpha=64, scale 2,0, sobre 154/154 tensores objetivo) entrenado con AsyncGRPO para entornos de agente de código multi-turno.

El merge se realizo shard a shard en safetensors con acumulación en FP32 antes de volver a BF16, mediante la formula W_new = (W.float() + 2.0 * (B.float() @ A.float())).to(torch.bfloat16), verificando 154/154 coincidencias de claves LoRA. La cuantizacion se hizo con llama-quantize de llama.cpp sin matriz de importancia (imatrix) en el caso de Q4_K_M.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo de pensamiento conmutable (thinking activado/desactivado).
- Generacion de codigo en Python; evaluado en HumanEval y MBPP+.
- Tool calling / function calling: el autor reporta una prueba exitosa de llamada `read_file` con JSON (`PASS`).
- Flujo de agente de codigo multi-turno, gracias al LoRA entrenado con AsyncGRPO para harnesses de agente.
- Compatible con decodificacion especulativa emparejando un modelo borrador DFlash2 (`Nanbeige4.3-3B-Dflash2-Q4_K_M.gguf`).
- Comportamiento sin filtrar rechazos ("uncensored") por efecto de la ablacion.

## Casos de uso

- Asistencia de codigo local en portatil o sobremesa con GPU de 8 GB: el Q4_K_M ocupa 2,40 GiB y corre con ~5,7 GiB de VRAM pico, permitiendo autocompletado y edicion de codigo sin depender de la nube.
- Agente de refactorizacion multi-turno: el LoRA pi-adapted fue entrenado para harnesses de agente; puede encadenar lecturas de fichero y ediciones con tool calling dentro de una ventana de 24.576 tokens.
- Chat multilingue ingles-chino en entornos de privacidad estricta, al ejecutarse localmente con llama.cpp sin envio de datos a terceros.
- Evaluacion academica de tecnicas de ablacion y merge de LoRA: sirve como ejemplo reproducible de merge lineal sobre pesos ablacionados con metricas A/B documentadas.
- Inferencia acelerada con decodificacion especulativa: emparejado con el borrador DFlash2, aunque con una aceptacion del 64,1-65,2 % frente al 69,2 % del modelo original.
- Servidor compatible con la API de OpenAI mediante llama-server (`--jinja`, endpoints compatibles), para prototipado rapido de aplicaciones conversacionales.

## Benchmarks y rendimiento

Comparativa A/B publicada por el autor. Hardware: RTX 4060 8 GB (sm_89), i3-12100F, 16 GB DDR4, llama-server (commit a08d6ab), contexto 24.576, KV q5_1/q5_1, borrador DFlash2 Q4_K_M (n-max=2, ubd=256), temperatura 0.

| Metrica | Nanbeige4.3-3B stock Q4_K_M | Merge Q4_K_M |
|---|---|---|
| Prefill prompt Rust (prompt_n=55) | 1580,6 tok/s | 1613,8 tok/s |
| Decode prompt Rust | 99,5 tok/s | 96,8-98,6 tok/s |
| Aceptacion DFlash2 | 69,2 % (148/214) | 64,1-65,2 % |
| HumanEval pass@1 (thinking OFF) | 137/164 (83,54 %) | 130/164 (79,27 %) |
| MBPP+ pass@1 (thinking OFF) | 284/378 (75,13 %) | 272/378 (71,96 %) |
| Tool call (read_file, JSON) | PASS | PASS |
| VRAM pico | 5717 MiB | 5732 MiB |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 5,7 GiB pico con Q4_K_M y contexto de 24.576 tokens usando KV cache q5_1/q5_1; el Q8_0 ocupa 4,20 GiB solo en pesos, por lo que requiere mas VRAM total con el mismo contexto.
- GPU recomendada segun el autor: RTX 4060 de 8 GB (probado). Caben tambien GPUs de consumo con 8 GB o mas; en GPUs de 6 GB el Q4_K_M con contexto reducido puede ser viable (no verificado en la informacion).
- Despliegue: llama.cpp (llama-server), probado con los commits a08d6ab y b13723; decodificacion especulativa con modelo borrador DFlash2.
- Latencia y throughput reportados: prefill 1613,8 tok/s y decode 96,8-98,6 tok/s con Q4_K_M en la configuracion de prueba citada.
- Opciones adicionales como vLLM, Ollama o TGI: no disponibles en la informacion proporcionada (el artefacto distribuido es GGUF orientado a llama.cpp).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B stock (Q4_K_M) | 4,17 B | 24.576 (prueba) | HumanEval 83,54 %, MBPP+ 75,13 %, aceptacion DFlash2 69,2 % | Apache 2.0 | Hugging Face (`Nanbeige/Nanbeige4.3-3B`) |
| Nanbeige4.3-3B-Abliterated | 4,17 B | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face (`alfiwillianz/Nanbeige4.3-3B-Abliterated`, GGUF por `onemunanoyo`) |
| Este merge (Q4_K_M) | 4,17 B | 24.576 (prueba) | HumanEval 79,27 %, MBPP+ 71,96 %, aceptacion DFlash2 64,1-65,2 % | Apache 2.0 | Hugging Face (este repo) |

## Limitaciones y advertencias

- El repositorio es un release estatico no mantenido: no habra nuevas cuantizaciones, imatrix ni re-merges.
- Deriva de aproximacion lineal: el LoRA se entreno sobre pesos stock y se aplico linealmente sobre pesos ablacionados; el autor advierte de posibles bucles o fallos en reintentos de edicion de cadenas exactas, y recomienda Q8_0 si se producen fallos repetidos de diff.
- Caida de rendimiento medible frente al stock: HumanEval -4,27 puntos y MBPP+ -3,17 puntos (thinking OFF); aceptacion del borrador DFlash2 cayendo ~5 puntos porcentuales.
- Q4_K_M cuantizado sin imatrix, con la perdida de calidad que ello implica.
- La ablacion de rechazos elimina filtros de seguridad: puede producir contenido sensible o inapropiado sin advertencia; el riesgo de alucinacion no se ha evaluado en la informacion disponible.
- Idiomas limitados a ingles y chino; capacidades en otros idiomas no verificadas.
- La longitud de contexto maxima nativa del modelo base no se documenta; 24.576 es la configuracion de prueba con KV cuantizada.
- Licencia Apache 2.0 en este repo, aunque conviene revisar las condiciones de los modelos base y adaptadores encadenados.

## Enlaces

- Repo Hugging Face: https://huggingface.co/tav5c/Nanbeige4.3-3B-Abliterated-Pi-Adapted-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Base ablacionada: https://huggingface.co/alfiwillianz/Nanbeige4.3-3B-Abliterated
- LoRA pi-adapted: https://huggingface.co/harness-hub/Nanbeige4.3-3B-pi-adapted
- Borrador especulativo DFlash2 GGUF: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2-GGUF
- Hermano GGUF de la ablacion (mencionado por el autor): `onemunanoyo/Nanbeige4.3-3B-Abliterated-GGUF` (URL no proporcionada en la informacion; se infiere el ID)
