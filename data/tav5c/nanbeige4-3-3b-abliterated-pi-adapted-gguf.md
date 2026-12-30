# tav5c/Nanbeige4.3-3B-Abliterated-Pi-Adapted-GGUF

## Resumen

Nanbeige4.3-3B-Abliterated-Pi-Adapted-GGUF es una publicacion derivada de Nanbeige/Nanbeige4.3-3B, un transformer de 22 capas logicas con arquitectura en bucle (22x2) y aproximadamente 3B parametros. El repositorio lo mantiene el usuario tav5c y fusiona tres linajes: el modelo original, una version abliterada (sin censura) de alfiwillianz y un adaptador LoRA de harness-hub entrenado con RL (AsyncGRPO) para tareas de agente de codigo.

El resultado se distribuye unicamente en formato GGUF, cuantizado en Q4_K_M (2,40 GiB, 4,93 BPW) y Q8_0 (4,20 GiB, 8,50 BPW), pensado para inferencia local con llama.cpp. La fusion se realizo en safetensors con acumulacion en FP32 y una escala LoRA de 2.0, verificando 154/154 tensores objetivo.

Es relevante como ejemplo de pipeline de "abliteracion + adaptador RL" sobre un modelo pequeno (3B) con soporte de tool calling, orientado a agentes de codigo en GPU de 8 GB. El repositorio esta congelado: no se anaden mas cuantizaciones ni re-merges. Soporta ingles y chino, y la licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle (22x2 capas logicas, 44 efectivas) |
| Parametros totales | 4.169.800.704 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 24.576 tokens (probado en llama-server) |
| Tipos de cuantizacion | Q4_K_M (2,40 GiB, 4,93 BPW), Q8_0 (4,20 GiB, 8,50 BPW) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors base para la fusion) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea un transformer con capas en bucle: 22 bloques ejecutados dos veces (44 capas logicas). Sobre esa arquitectura, el linaje de este repositorio aplica dos modificaciones secuenciales. Primero, una abliteracion "loop-aware" y con preservacion de norma sobre las 44 capas logicas, perfilando tanto el estado de razonamiento (thinking) como el no-thinking. Segundo, un adaptador LoRA de rango 32 (alpha 64, escala 2.0) entrenado con AsyncGRPO para harness de agentes de codigo multi-turno, cubriendo 154/154 tensores objetivo.

La fusion se realizo shard a shard en safetensors con torch en CPU y acumulacion FP32, aplicando `W_new = W + 2.0 * (B @ A)` antes de volver a BF16. La conversion a GGUF se hizo con convert_hf_to_gguf.py y la cuantizacion con llama-quantize; Q4_K_M no usa imatrix. Existe un modelo draft DFlash2 (Nanbeige/Nanbeige4.3-3B-Dflash2-GGUF) para decodificacion especulativa, con una aceptacion del 64,1-65,2% frente al 69,2% del stock.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento en modo thinking y modo directo (thinking OFF), controlable via plantilla Jinja.
- Generacion de codigo en Python, incluyendo tareas de edicion y refactorizacion.
- Tool calling / function calling en formato JSON (prueba smoke de `read_file`: PASS).
- Soporte para agentes de codigo multi-turno gracias al adaptador RL pi-adapted.
- Decodificacion especulativa mediante draft model DFlash2 compatible con llama.cpp.
- Comportamiento sin censura por la abliteracion aplicada.

## Casos de uso

- Agente de codigo local en equipo de desarrollo: el modelo ejecuta bucles de lectura/edicion sobre archivos con tool calling y contexto de 24K, integrable en un servidor llama-server con endpoint OpenAI-compatible.
- Asistente de codigo en GPU de 8 GB: la cuantizacion Q4_K_M (2,40 GiB) permite servir el modelo en una RTX 4060 con 5,7 GiB de VRAM pico y 24K de contexto.
- Pipeline de CI/CD con edicion controlada: para tareas de generacion de parches donde se requiere comportamiento sin rechazos por contenido sensible, usando Q8_0 si hay fallos de edicion.
- Chat multi-turno en ingles o chino: la ventana de 24K y soporte bilingual lo adecuado para asistencia conversacional local sin dependencia de API.
- Prototipos de investigacion sobre abliteracion y adaptadores RL: sirve como referencia reproducible para estudiar el efecto de fusionar LoRA sobre pesos abliterados.
- Despliegue empotrado con llama.cpp/Ollama: el GGUF ligero cabe en portatiles y mini-PC con 8-16 GB de RAM, con opciones de especulacion DFlash2 para reduce la latencia.

## Benchmarks y rendimiento

Evaluacion propia del autor sobre RTX 4060 8 GB (sm_89), llama-server commit a08d6ab, contexto 24576, KV q5_1, draft DFlash2 Q4_K_M, temperature=0:

| Metrica | Stock Nanbeige4.3-3B Q4_K_M | Merge Q4_K_M |
|---|---|---|
| Prefill de prompt Rust (prompt_n=55) | 1580,6 tok/s | 1613,8 tok/s |
| Decode de prompt Rust | 99,5 tok/s | 96,8-98,6 tok/s |
| Aceptacion DFlash2 | 69,2% (148/214) | 64,1-65,2% |
| HumanEval pass@1 (thinking OFF) | 137/164 (83,54%) | 130/164 (79,27%) |
| MBPP+ pass@1 (thinking OFF) | 284/378 (75,13%) | 272/378 (71,96%) |
| Tool call (read_file JSON) | PASS | PASS |
| VRAM pico | 5717 MiB | 5732 MiB |

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~2,4 GiB en pesos; pico medido 5,7 GiB con contexto 24K y KV q5_1/q5_1 en RTX 4060.
- Q8_0: ~4,2 GiB en pesos, recomendado para evitar bucles de edicion.
- GPU probada: RTX 4060 8 GB (sm_89). GPU con 8 GB o mas (RTX 3070/4060/4070) son suficientes en Q4_K_M.
- No cabe en GPU con menos de 6 GB salvo reduciendo contexto o cuantizando KV.
- Despliegue: llama.cpp (llama-server) con --jinja, -fa on, KV cache q5_1; compatible con Ollama al ser GGUF; draft DFlash2 opcional para especulacion.
- Rendimiento: ~1,6K tok/s prefill y ~97-99 tok/s decode en RTX 4060 con draft DFlash2.
- CPU alternativa: i3-12100F + 16 GB DDR4 probado como host; inferencia CPU no reportada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B (base) | ~3B | 24K | Apache-2.0 | safetensors/GGUF | Referencia stock del merge; +4,27% HumanEval |
| Nanbeige4.3-3B-Abliterated (alfiwillianz) | ~3B | 24K | Apache-2.0 | safetensors/GGUF | Base abliterada sin adaptador RL |
| Nanbeige4.3-3B-pi-adapted (harness-hub) | ~3B | 24K | Apache-2.0 | safetensors | Adaptador LoRA solo |
| Este merge (tav5c) | 4,17B (metadatos) | 24K | Apache-2.0 | GGUF | Abliterado + LoRA agentica |

## Limitaciones y advertencias

- Repositorio congelado (static one-shot release): sin mantenimiento ni futuras cuantizaciones.
- Sin imatrix en Q4_K_M: puede degradar en edicion precisa de cadenas; usar Q8_0 si aparecen bucles de edicion.
- Deriva por aproximacion lineal: el LoRA pi-adapted se aplico sobre pesos abliterados distintos de los de entrenamiento, reduciendo HumanEval en ~4 puntos.
- Aceptacion DFlash2 ~5% menor que stock; el draft model sigue pesos stock.
- Alucinacion: no se han publicado tasas especificas.
- Sesgos: la abliteracion elimina rechazos de seguridad; supervisar contenidos generados en produccion.
- Idioma: solo en y zh; comportamiento en castellano no evaluado en la model card.
- Contexto 24K probado, no documentado como limite maximo absoluto del modelo base.
- Tool calling probado solo en smoke test; robustez multi-tool no exhaustiva.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de filtros de seguridad puede implicar responsabilidad del desplegador.

## Enlaces

- Repo Hugging Face: https://huggingface.co/tav5c/Nanbeige4.3-3B-Abliterated-Pi-Adapted-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Base abliterada: https://huggingface.co/alfiwillianz/Nanbeige4.3-3B-Abliterated
- Abliterated GGUF: https://huggingface.co/onemunanoyo/Nanbeige4.3-3B-Abliterated-GGUF
- LoRA agentica: https://huggingface.co/harness-hub/Nanbeige4.3-3B-pi-adapted
- Draft DFlash2 GGUF: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2-GGUF
