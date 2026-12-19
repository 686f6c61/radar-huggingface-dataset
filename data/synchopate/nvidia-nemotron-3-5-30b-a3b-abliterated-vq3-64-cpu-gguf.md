# Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-Abliterated-VQ3-64-CPU-GGUF

## Resumen

Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-Abliterated-VQ3-64-CPU-GGUF es una cuantizacion GGUF de 13,30 GiB del modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B, en su variante "abliterated" (filtros de rechazo desactivados) y optimizada para inferencia en CPU con 16 GB de RAM. El modelo base es una arquitectura hibrida Mamba-2 + Mixture-of-Experts con 31,58 mil millones de parametros totales y 3,5 mil millones activos por token. La cuantizacion emplea tipos de tensor personalizados (`GGML_TYPE_FRACTAL_64 = 44` y `GGML_TYPE_VQ3_64 = 45`) que no son compatibles con `llama.cpp` estandar, Ollama ni LM Studio: requieren el runtime `llama-modchip v4.2.0+`.

La relevancia de esta ficha radica en que combina tres factores poco habituales: un modelo MoE de 30B comprimido a 13,30 GiB para ejecutarse en equipos de 16 GB de RAM sin GPU, una ventana de contexto que el autor declara soportar hasta 256K tokens, y una variante sin filtros de seguridad orientada a investigacion en seguridad autorizada. El checkpoint deriva de `HangGlidersRule/Darkstar-Nemotron-3.5-Lightning-30B-A3B-Abliterated-BF16` y se distribuye bajo licencia OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 SSM + Sparse MoE + GQA-2 Attention (52 bloques: 23 Mamba-2, 23 MoE, 6 atencion GQA-2) |
| Parametros totales | 31.577.940.288 (31,58B) |
| Parametros activos | 3,5B por token (Top-6 activo, sin poda) |
| Longitud de contexto | Hasta 256K tokens (32K medidos por el autor en 16 GB de RAM) |
| Tipos de cuantizacion | GGUF con tipos personalizados `FRACTAL_64` (44) y `VQ3_64` (45); requiere `llama-modchip` |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (terminos permisivos de NVIDIA; revisar antes de uso comercial) |
| Formato de pesos | GGUF (14.282.559.488 bytes, 13,30 GiB / 14,28 GB) |
| SHA256 del archivo | 75da8372f3896bfacd103f3cb85bf22b729d39cb1efce82fb3c838ab2af53e57 |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 |
| Modelo intermedio | HangGlidersRule/Darkstar-Nemotron-3.5-Lightning-30B-A3B-Abliterated-BF16 |
| Runtime requerido | llama-modchip v4.2.0+ (minimo v3.1.1) |
| Libreria | gguf |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina capas Mamba-2 (State Space Model) con capas de atencion GQA-2 y capas Sparse MoE. En total son 52 bloques: 23 de Mamba-2 SSM, 23 de MoE disperso con Top-6 activo y 6 de atencion GQA-2. Esta mezcla busca reducir el coste de atencion cuadratica en contextos largos (hasta 256K) manteniendo el rendimiento de un transformer convencional. Los parametros activos son 3,5B de un total de 31,58B, lo que explica que un modelo de 30B pueda ejecutarse en CPU a velocidades utiles.

La variante "abliterated" proviene de un proceso de eliminacion de la geometria de rechazo (refusal removal) aplicado sobre los pesos del modelo alineado, lo que desactiva los filtros de seguridad estandar de NVIDIA. Sobre esa variante se aplica una cuantizacion hibrida `LUT-VQ3-64 + Fractal-64` que comprime el checkpoint BF16 de 58,84 GiB a 13,30 GiB. Segun el autor, la actualizacion a los tipos 44/45 no modifica ningun byte del payload (SHA256 del payload identico al de la version v2.5.4). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso mediante modo thinking (etiquetas think en la plantilla Jinja por defecto).
- Razonamiento con presupuesto de tokens configurable: el autor recomienda `max_tokens >= 4096` con thinking activado, o desactivarlo con `chat_template_kwargs={"enable_thinking": false}` / `--reasoning-budget 0`.
- Capacidad de codigo y uso en entornos tipo Claude Code (etiqueta `claude-code` en el modelo).
- Soporte de contexto largo: hasta 256K tokens segun el autor, con 32K medidos en 16 GB de RAM.
- Ejecucion en CPU con instrucciones AVX-512 y AVX2.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible explicitamente en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad autorizada y auditoria de vulnerabilidades: el checkpoint sin filtros de rechazo permite evaluar respuestas en escenarios de CTF y analisis defensivo sin que el modelo se niegue a procesar consultas tecnicas legitimas.
- Evaluacion academica de alineacion y refusal geometry: util para estudios sobre como se comporta un modelo tras eliminar los filtros de rechazo, comparando su distribucion de respuestas frente a la variante alineada `VQ3-64`.
- Inferencia local en equipos sin GPU con 16 GB de RAM: el modelo cabe en 13,30 GiB en disco y consume entre 14,3 y 16,0 GiB de RAM a 32K de contexto, lo que permite ejecutar un MoE de 30B en portatiles o servidores modestos.
- Desarrollo offline con contexto largo: la ventana de hasta 256K tokens permite procesar documentos extensos (informes, codigo fuente, expedientes) en local sin depender de APIs externas.
- Generacion de codigo en entornos aislados: la etiqueta `claude-code` sugiere uso como asistente de programacion en pipelines locales donde no se quiere enviar codigo a la nube.
- Prototipado de agentes conversacionales con razonamiento: el modo thinking con presupuesto configurable permite ajustar entre respuestas directas en JSON y cadenas de razonamiento largas segun la tarea.
- Analisis de textos tecnicos extensos con presupuesto de memoria acotado: gracias a la combinacion Mamba-2 + MoE, el coste de atencion crece de forma mas contenida que en un transformer denso equivalente.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa parcial entre el BF16 original (58,84 GiB), `Fractal-64` (14,36 GiB), `VQ3-64` alineado (13,30 GiB) y esta variante `Abliterated-VQ3-64` (13,30 GiB), medida en un AMD Zen 5 de 16 nucleos. Los datos publicados en la informacion disponible son incompletos (la tabla aparece truncada):

| Metrica | BF16 (58,84 GiB) | Fractal-64 (14,36 GiB) | VQ3-64 alineado (13,30 GiB) | Abliterated-VQ3-64 (13,30 GiB) |
|---|---|---|---|---|
| Tamano en disco | 58,84 GiB | 15.420.034.624 B | 14.282.559.040 B | 14.282.559.488 B |
| Delta KLD vs alineado | no disponible | no disponible | referencia | 0,0308 nats |
| WikiText-2 PPL | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el checkpoint esta disenado para CPU; no se indica requisito de VRAM para GPU).
- RAM: 14,3 a 16,0 GiB medidos por el autor a 32K de contexto en hosts de 16 GB; hasta 256K de contexto requiere memoria adicional de KV/estado.
- GPU recomendadas: no disponible para este checkpoint concreto; el runtime `llama-modchip` soporta macOS Apple Silicon Metal y Windows CUDA/CPU, pero no se publican requisitos especificos de GPU.
- Compatibilidad con GPU consumer: no disponible.
- CPU: requiere AVX-512 o AVX2; el autor publica binarios estaticos Linux con `libgomp` portable y GLIBC_2.30.
- Opciones de despliegue: exclusivamente `llama-modchip v4.2.0+` (minimo v3.1.1). No es compatible con `llama.cpp` estandar, Ollama ni LM Studio. El autor ofrece un gemelo GGUF estandar de 16 GB (`Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-MaxQ-16GB-GGUF`) para esos runtimes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / Runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-Abliterated-VQ3-64-CPU-GGUF | 31,58B totales / 3,5B activos | Hasta 256K | GGUF con tipos 44/45, `llama-modchip` | OpenMDW-1.1 | Sin filtros de rechazo; 13,30 GiB |
| Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-VQ3-64-CPU-GGUF | 31,58B totales / 3,5B activos | Hasta 256K | GGUF con tipos 44/45, `llama-modchip` | OpenMDW-1.1 | Variante alineada; mismo tamano |
| Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-Fractal-64-CPU-GGUF | 31,58B totales / 3,5B activos | Hasta 256K | GGUF con tipos 44/45, `llama-modchip` | OpenMDW-1.1 | 14,36 GiB, cuantizacion Fractal-64 |
| Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-MaxQ-16GB-GGUF | 31,58B totales / 3,5B activos | No disponible | GGUF estandar (`ggml <= 42`) | OpenMDW-1.1 | Alineado, compatible con `llama.cpp`, Ollama y LM Studio |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 31,58B totales / 3,5B activos | No disponible | BF16 (58,84 GiB) | OpenMDW-1.1 | Modelo base oficial |

## Limitaciones y advertencias

- Checkpoint sin filtros de rechazo: no debe exponerse en endpoints publicos o sin moderacion externa. El autor lo restringe a investigacion en seguridad autorizada, CTF, auditoria de vulnerabilidades y desarrollo local offline.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; el proceso de abliteration puede alterar la calibracion del modelo.
- Incompatibilidad de runtime: no carga en `llama.cpp` estandar, Ollama ni LM Studio. Requiere `llama-modchip v4.2.0+` (minimo v3.1.1), lo que limita su portabilidad frente a GGUF convencionales.
- Licencia OpenMDW-1.1: es permisiva pero con terminos propios de NVIDIA; debe revisarse antes de cualquier despliegue comercial.
- Idiomas soportados no documentados: no se puede asumir un rendimiento multilingue equivalente al de modelos con cobertura declarada.
- Contexto: aunque se declara soporte hasta 256K, solo se han medido 32K en 16 GB de RAM; contextos mayores requieren memoria adicional de KV/estado.
- Modo thinking activado por defecto: sin `max_tokens >= 4096` o sin desactivar el thinking, las respuestas pueden truncarse.
- Delta KLD de 0,0308 nats frente a la variante alineada: indica una divergencia medible en la distribucion de salida, no despreciable en tareas sensibles.
- El modelo esta marcado como `inference: false` en la model card, lo que sugiere que el autor no garantiza un flujo de inferencia estandar fuera de su runtime.

## Enlaces

- Hugging Face: https://huggingface.co/Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-Abliterated-VQ3-64-CPU-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Modelo intermedio abliterated: https://huggingface.co/HangGlidersRule/Darkstar-Nemotron-3.5-Lightning-30B-A3B-Abliterated-BF16
- Runtime llama-modchip: https://github.com/synchopate/llama-modchip
- Release v4.2.0: https://github.com/synchopate/llama-modchip/releases/tag/v4.2.0
- Gemelo GGUF estandar 16 GB: https://huggingface.co/Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-MaxQ-16GB-GGUF
- Variante alineada VQ3-64: https://huggingface.co/Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-VQ3-64-CPU-GGUF
- Variante Fractal-64: https://huggingface.co/Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-Fractal-64-CPU-GGUF
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Gemelos de investigacion 32 GB y 64 GB: https://huggingface.co/Synchopate/Qwen3.8-Flash-Next-MaxQ-32GB-Abliterated-GGUF y https://huggingface.co/Synchopate/Qwen3.8-Flash-Next-MaxQ-64GB-Abliterated-GGUF
