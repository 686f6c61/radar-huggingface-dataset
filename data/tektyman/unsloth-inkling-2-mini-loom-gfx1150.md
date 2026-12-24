# tektyman/unsloth-Inkling-2-Mini-loom-gfx1150

## Resumen

Inkling-2-Mini (UD-Q4_K_XL) para AMD Loom en gfx1150 es un paquete de despliegue distribuido por el usuario tektyman que empaqueta el checkpoint GGUF original `unsloth/Inkling-2-Mini-GGUF` (variante UD-Q4_K_XL, 17,6 GB) para ejecutarse en GPU AMD integradas con arquitectura RDNA 3.5 y 16 unidades de computo, en concreto la Radeon 890M del APU AMD Ryzen AI 9 HX 370.

El modelo base es un transformer de arquitectura MoE, pero el paquete publicado no es un finetune: es un port de compilacion y ajuste de rendimiento del paquete `loom-fun/unsloth-Inkling-2-Mini-loom` original, que falla al compilar en gfx1150 porque el kernel `g_ink_attention_flash2_far` usa grupos de trabajo fijos de 768 workitems a 236 VGPR y gfx1150 solo admite 4 oleadas por SIMD. El autor reconstruye ese kernel a 512 workitems (16 oleadas) y ajusta el chunk de prefill a 8192.

Su relevancia radica en que demuestra inferencia local de un MoE de ~17,6 GB cuantizado en Q4_K_XL sobre una GPU integrada AMD, con ganancias medidas de 5,1x a 7,4x en prefill y 1,57x en decode frente a llama.cpp con Vulkan en la misma maquina. No obstante, la propia model card indica que el 2026-12-20 el paquete queda superseded por `tektyman/Inkling-2-Mini-Loom-890M`, con 262.144 tokens de contexto y 65.536 de salida maxima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos); arquitectura interna del base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el paquete es MoE, pero no se publica el reparto de expertos) |
| Longitud de contexto | 32.768 tokens en el preset medido de este fork (262.144 en el paquete sucesor) |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL, 17,6 GB); GEMMs densas en Q8_0 y MoE en NVFP4 segun el desglose de tiempos |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado como programa `.loom` mas `model.json`) |
| Libreria / runtime | loom (hrx-loom 0.3.0) |
| Hardware objetivo | gfx1150, RDNA 3.5, 16 CU (Radeon 890M, Ryzen AI 9 HX 370) |
| Prefill chunk | 8.192 tokens |
| Max tokens de salida medidos | 2.048 |

## Arquitectura y entrenamiento

El checkpoint base es un modelo MoE cuantizado en GGUF con cuantizacion mixta UD-Q4_K_XL. El desglose de tiempos del autor confirma la mezcla de precisiones: GEMMs agrupadas de MoE en NVFP4 (42 % del tiempo de dispositivo en prefill, limitadas por dequantizacion y barreras), GEMMs densas en Q8_0 (18,6 %), atencion (12,5 %) y controlador/elementwise (15,4 %). El kernel de atencion `g_ink_attention_flash2_far` corresponde a un esquema flash attention con cabezas de query agrupadas respecto a un KV head (tres cabezas de query por KV head).

Este fork no entrena ni hace fine-tuning: recompila el kernel far de 768 workitems (24 oleadas wave32, 6 por SIMD, 236 VGPR) a 512 workitems (16 oleadas = 8 subtiles x 2 slots de cabeza, cubriendo las tres cabezas de query de un KV head en dos pasadas de la rejilla x), porque gfx1150 solo admite 4 oleadas por SIMD (`AMDGPU/052`). El prefill chunk se fija en 8192, el techo del propio paquete. No se publica informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF/DPO; esos datos pertenecen al checkpoint upstream `unsloth/Inkling-2-Mini-GGUF`, no incluidos aqui.

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions`), servida con `loom-serve`.
- Modo thinking opcional, controlable mediante `chat_template_kwargs` con `enable_thinking: false` (la model card menciona las etiquetas think).
- Modo agente: las gates de desarrollo cubren pruebas de agente tanto con thinking activado como desactivado.
- Decodificacion especulativa soportada: 6/6 borradores identicos al resultado sin borrador en las pruebas de desarrollo.
- Recuperacion de informacion en contexto largo: aguja plantada a ~3,4k tokens dentro de un documento de 6,8k tokens recuperada correctamente, lo que ejercita el kernel far reconstruido.
- Muestreo configurable verificado en las gates de correccion.
- Capacidades multilingues: no disponibles.
- Tool calling / function calling: no disponible (no se documenta en la informacion proporcionada).
- Capacidades adicionales de vision o audio: no disponibles.

## Casos de uso

- Asistente conversacional local en portatiles con Ryzen AI 9 HX 370: `loom-serve` expone una API compatible con OpenAI en `127.0.0.1:8080` y el modelo cabe en la GTT de 48 GiB del APU, permitiendo prototipar chatbots sin GPU dedicada.
- Procesamiento de documentos de hasta 32.768 tokens en el preset medido: la ventana de contexto permite resumir o extraer datos de articulos tecnicos y contratos, y la gate de aguja demuestra recuperacion efectiva a 3,4k tokens de profundidad dentro de 6,8k.
- Automatizacion de agentes con razonamiento en dos fases: el control de `enable_thinking` permite activar el modo de razonamiento para tareas complejas y desactivarlo para respuestas rapidas, con soporte de pruebas de agente en ambas configuraciones.
- Servicio de batch en CPU/APU compartida para equipos pequenos: con 61,9 GiB de RAM del sistema y un perfil de 18,5 tok/s en decode y ~1.000 tok/s en prefill, es viable para generacion offline de codigo, etiquetado y resumenes no interactivos.
- Investigacion de despliegue en GPUs integradas AMD: el paquete sirve como referencia reproducible de port de kernels HIP/RDNA 3.5, con evidencia de gates y comparativa de rendimiento contra llama.cpp Vulkan.
- Flujos con decodificacion especulativa verificada: el resultado 6/6 de identidad entre borradores y no borradores permite usar la tecnica para reducir latencia en generacion de texto repetitivo o estructurado (JSON, plantillas).

## Benchmarks y rendimiento

Rendimiento medido por el autor en la misma maquina, mismo checkpoint y mismos prompts; Loom cronometrado por el cliente y llama.cpp por su servidor (b1384, build 12611, Vulkan, con fix upstream PR 32704):

| Prueba | Loom 0.3.0 | llama.cpp Vulkan | Ratio |
|---|---|---|---|
| Prefill 1k | 842,8 tok/s | 164,3 | 5,1x |
| Prefill 2k | 914,1 tok/s | 156,7 | 5,8x |
| Prefill 8k | 1089,3 tok/s | 146,5 | 7,4x |
| Prefill 16k | 987,9 tok/s | 136,3 | 7,2x |
| Decode (corto) | 18,5 tok/s | 11,8 | 1,57x |

Desglose de tiempo de dispositivo en prefill (7.949 tokens): MoE NVFP4 agrupadas 42 %, GEMMs densas Q8_0 18,6 %, atencion 12,5 %, controlador/elementwise 15,4 %. Tiempo de dispositivo ocupado 7,88 s frente a 7,69 s de reloj: el autor concluye que el overhead de lanzamiento no es una palanca en este chip.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: AMD Radeon 890M (gfx1150), RDNA 3.5, 16 unidades de computo, integrada en el Ryzen AI 9 HX 370.
- Memoria: el checkpoint pesa 17,6 GB; la configuracion medida usa 61,9 GiB de RAM de sistema y 48 GiB de GTT unificada. El comando de ejemplo reserva `--memory_bytes=40000000000` (40 GB) con `--pool_backing=elastic`.
- No cabe en GPU consumer con memoria dedicada de 8 o 12 GB por el peso del Q4_K_XL; en APUs con GTT grande como la del HX 370 si es viable.
- Otros modelos de GPU (A100, H100, RTX 4090): no disponibles, al estar el paquete compilado especificamente para gfx1150.
- Despliegue: runtime `hrx-loom` 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`), servidor `loom-serve` con dispositivo `amdgpu://?completion_spin_ns=4294967295`. La version 0.2.0 rechaza el ABI de servicio del paquete.
- Comparativa de despliegue en la misma maquina: llama.cpp compilado con Vulkan funciona como alternativa, con un rendimiento 5,1x-7,4x inferior en prefill y 1,57x inferior en decode.
- Rendimiento esperado: prefill 842,8-1089,3 tok/s segun longitud, decode corto 18,5 tok/s.
- No se documentan opciones como vLLM, TGI, Ollama o llama.cpp con CUDA para este paquete concreto.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tektyman/unsloth-Inkling-2-Mini-loom-gfx1150 (Q4_K_XL) | MoE, totales no disponibles | 32.768 (preset medido) | Prefill 1k: 842,8 tok/s; decode: 18,5 tok/s | Apache 2.0 | HF, superseded desde 2026-12-20 |
| tektyman/Inkling-2-Mini-Loom-890M | MoE, totales no disponibles | 262.144; salida max. 65.536 | No disponible | Establecida en el proyecto base, no disponible en la informacion | HF, paquete sucesor recomendado |
| unsloth/Inkling-2-Mini-GGUF (base) | MoE, totales no disponibles | No disponible en la informacion | No disponible | No disponible en la informacion | HF, checkpoint original |
| Mismo checkpoint en llama.cpp Vulkan b1384 | Identico | Configurable | Prefill 1k: 164,3 tok/s; decode: 11,8 tok/s | Apache 2.0 (heredada) | Distribucion upstream de llama.cpp |

Comparativas basadas en datos proporcionados por el autor; no se dispone de resultados de benchmarks independientes para ternas de modelos equivalentes. Otros modelos de la misma categoria: no disponibles.

## Limitaciones y advertencias

- Paquete obsoleto: la model card avisa explicitamente de que `Inkling-2-Mini-Loom-890M` lo sustituye (contexto 262.144, salida 65.536 y evidencia de gates completa). Solo es razonable para usuarios con despliegues fijados al commit anterior.
- Ambito de hardware extremadamente restringido: compila solo para gfx1150 (RDNA 3.5, 16 CU); no es portable a otras GPU sin recompilar kernels.
- Requiere `hrx-loom` 0.3.0 exacto; la 0.2.0 rechaza el ABI de servicio.
- Los tests unitarios de kernels no se incluyen: los kernels `g_ink*` provienen de un generador que no esta en el arbol publico `loom-fun/loom-port` ni en el kit de inicio; el unico registro fuente es `program/llm.loom`.
- Divergencia frente a llama.cpp: una respuesta greedy de 128 tokens coincide caracter por caracter con llama.cpp solo en los primeros 360 caracteres y luego diverge en un empate cercano de muestreo, comportamiento esperable pero a tener en cuenta en validaciones de reproducibilidad.
- Especificaciones del modelo base incompletas en este paquete: no se publican parametros, idiomas, datos de entrenamiento ni evaluaciones estandar, lo que dificulta evaluar calidad frente a alternativas.
- Riesgo de alucinacion generico de modelos cuantizados en Q4 y en contexto largo; la gate de aguja es de un unico caso plantado a ~3,4k tokens y no sustituye a una bateria de evaluacion.
- Licencia Apache 2.0 heredada del proyecto; conviene verificar la licencia del checkpoint `unsloth/Inkling-2-Mini-GGUF` antes de uso comercial en produccion.
- La propia model card indica que fue generada por un agente de IA, por lo que las afirmaciones de rendimiento deberian verificarse de forma independiente.

## Enlaces

- Repositorio HF: https://huggingface.co/tektyman/unsloth-Inkling-2-Mini-loom-gfx1150
- Paquete sucesor: https://huggingface.co/tektyman/Inkling-2-Mini-Loom-890M
- Checkpoint GGUF base: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Repositorio del port de referencia: https://github.com/loom-fun/loom-port (citado en la model card)
