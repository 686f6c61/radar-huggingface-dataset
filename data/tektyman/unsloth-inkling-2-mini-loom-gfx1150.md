# tektyman/unsloth-Inkling-2-Mini-loom-gfx1150

## Resumen

Inkling-2-Mini en formato Loom para gfx1150 es un paquete de despliegue creado por el usuario tektyman que adapta el checkpoint GGUF `unsloth/Inkling-2-Mini-GGUF` (cuantización `UD-Q4_K_XL`, 17,6 GB) para que compile y se ejecute en la GPU integrada Radeon 890M (gfx1150, RDNA 3.5, 16 CU) del APU AMD Ryzen AI 9 HX 370. No es un modelo nuevo ni un fine-tuning: es un port del paquete `loom-fun/unsloth-Inkling-2-Mini-loom` con el kernel de atención "far" reconstruido para ajustarse a los límites de registros y ocupación de gfx1150.

El problema que resuelve es de portabilidad: el paquete original es rechazado en compilación en gfx1150 porque `g_ink_attention_flash2_far` usa un workgroup fijo de 768 workitems (24 waves wave32, 6 por SIMD) con 236 VGPR, mientras gfx1150 solo admite 4 waves por SIMD (`AMDGPU/052`). La versión de tektyman reconstruye ese kernel a 512 workitems (16 waves = 8 sub-tiles x 2 slots de cabeza, cubriendo las tres cabezas de query de una cabeza KV con dos pasadas en la rejilla x) y fija el chunk de prefill en 8192.

Es relevante porque demuestra inferencia MoE cuantizada en un APU de consumo con memoria unificada (48 GiB GTT), con cifras de rendimiento medidas frente a llama.cpp Vulkan en la misma máquina, y porque el modelo base es un MoE (según los tags) con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según tags del repo; detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (preset medido) |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (17,6 GB); el paquete también menciona GEMMs densos Q8_0 y NVFP4 en el camino MoE |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programa `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con capas MoE, según los tags del repositorio (`moe`) y la descripción del perfil de ejecución, que atribuye el 42% del tiempo de dispositivo en prefill a GEMMs agrupados NVFP4 del bloque MoE, el 18,6% a GEMMs densos Q8_0, el 12,5% a atención y el 15,4% a controlador y operaciones elementwise. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica de este paquete es de kernel, no de entrenamiento: el kernel de atención "far" se recompila a 512 workitems para caber en la ocupación de gfx1150, se usa un chunk de prefill de 8192 (el techo del propio paquete) y se habilita decodificación especulativa, que según las pruebas del autor produce 6/6 borradores idénticos al resultado sin especulación. El runtime es hrx-loom 0.3.0; la versión 0.2.0 rechaza el ABI de servicio del paquete.

## Capacidades

- Generación de texto conversacional mediante API compatible con `/v1/chat/completions`.
- Modo de razonamiento ("thinking") activable o desactivable por petición con `enable_thinking` en `chat_template_kwargs`.
- Decodificación especulativa verificada (6/6 coincidencias en las pruebas de desarrollo).
- Recuperación en contexto largo: una aguja colocada a ~3,4k tokens de profundidad en un documento de 6,8k tokens se recupera correctamente, lo que ejercita el kernel "far" reconstruido.
- Soporte de agentes: las pruebas de desarrollo (`LEVEL=dev NO_LLAMA=1`) incluyen gates de consistencia, agente (con thinking activado y desactivado) y muestreo.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Visión y audio: no disponible.

## Casos de uso

- Asistente conversacional local en portátil con APU AMD Ryzen AI 9 HX 370: el paquete está ajustado exactamente a esa GPU integrada y a 48 GiB de GTT, de modo que se puede servir un MoE cuantizado sin GPU dedicada mediante `loom-serve` con backend elástico.
- Procesamiento de documentos largos en local: con 32.768 tokens de contexto y recuperación verificada de agujas a ~3,4k tokens, es apto para resumen y preguntas sobre contratos, informes o documentación técnica de decenas de miles de tokens.
- Agentes de múltiples pasos con modo thinking conmutable: el gate de agente con thinking on/off permite usar el mismo despliegue para tareas rápidas (thinking desactivado) y para razonamiento encadenado (thinking activado) sin cambiar de modelo.
- Servidor de inferencia compatible con OpenAI en red local: la API `/v1/chat/completions` permite conectar clientes existentes (SDKs de OpenAI, interfaces de chat) apuntando a `127.0.0.1:8080` sin adaptadores propios.
- Evaluación y benchmarking de kernels en hardware AMD: el paquete sirve como referencia reproducible para comparar Loom frente a llama.cpp Vulkan en gfx1150, con cifras de prefill y decode ya medidas.
- Prototipado de decodificación especulativa: al estar verificada la coincidencia 6/6 entre borradores y salida sin especular, es un banco de pruebas para medir ganancias de latencia en GPUs integradas.
- Despliegue en entornos con memoria unificada y sin VRAM dedicada: el uso de `--pool_backing=elastic` y `--memory_bytes=40000000000` permite reservar un presupuesto de memoria explícito sobre RAM del sistema compartida con la GPU.

## Benchmarks y rendimiento

Rendimiento medido por el autor en la misma máquina (Ryzen AI 9 HX 370, Radeon 890M gfx1150, 16 CU, 61,9 GiB de RAM, 48 GiB GTT), mismo checkpoint y mismos prompts; Loom cronometrado por el cliente y llama.cpp por su servidor:

| Fila | Loom 0.3.0 | llama.cpp Vulkan | Ratio |
|---|---|---|---|
| Prefill 1k | 842,8 tok/s | 164,3 tok/s | 5,1x |
| Prefill 2k | 914,1 tok/s | 156,7 tok/s | 5,8x |
| Prefill 8k | 1089,3 tok/s | 146,5 tok/s | 7,4x |
| Prefill 16k | 987,9 tok/s | 136,3 tok/s | 7,2x |
| Decode (corto) | 18,5 tok/s | 11,8 tok/s | 1,57x |

La referencia de llama.cpp es la build b1384 con Vulkan, compilada desde el arreglo upstream de loop-scale (PR 32704, merge 690b87d8, build 12611). El autor señala que el dispositivo estuvo ocupado 7,88 s frente a 7,69 s de tiempo de pared para 7.949 tokens, por lo que el overhead de lanzamiento no es una palanca de mejora en este chip. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM / memoria: el checkpoint pesa 17,6 GB en `UD-Q4_K_XL`; la configuración medida usa 40.000.000.000 bytes de presupuesto de memoria (`--memory_bytes=40000000000`) sobre 48 GiB de GTT en memoria unificada.
- GPU objetivo: AMD Radeon 890M (gfx1150, RDNA 3.5, 16 CU) integrada en el Ryzen AI 9 HX 370. El paquete está compilado y ajustado para esa pieza concreta.
- Cabe en GPU de consumo: sí, en GPU integrada de APU con memoria unificada; no hay datos para GPUs dedicadas NVIDIA o AMD de escritorio.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, descarga con `loom-fetch huggingface:tektyman/unsloth-Inkling-2-Mini-loom-gfx1150:chat --materialize=copy --output=Inkling-2-Mini` y servicio con `loom-serve --model=Inkling-2-Mini/model.json --memory_bytes=40000000000 --pool_backing=elastic --device='amdgpu://?completion_spin_ns=4294967295'`.
- Latencia y throughput: prefill entre 842,8 y 1089,3 tok/s según longitud; decode de 18,5 tok/s en respuestas cortas.
- Preset medido: rows 1, contexto 32.768, prefill 8.192, máximo 2.048 tokens generados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini (paquete Loom gfx1150) | no disponible (MoE) | 32.768 | apache-2.0 | Hugging Face, librería `loom` | Ajustado a gfx1150; 18,5 tok/s decode en Radeon 890M |
| Inkling-2-Mini GGUF (unsloth) | no disponible (MoE) | no disponible | apache-2.0 | Hugging Face, GGUF | Checkpoint base sin empaquetar para Loom |
| unsloth-Inkling-2-Mini-loom (loom-fun) | no disponible (MoE) | no disponible | no disponible | Paquete Loom original | Rechazado en compilación en gfx1150 por ocupación de registros |
| llama.cpp Vulkan (mismo checkpoint) | no disponible (MoE) | no disponible | apache-2.0 | Runtime genérico | 11,8 tok/s decode y 136-164 tok/s prefill en la misma máquina |

No se dispone de datos de otros modelos de la misma categoría (MoE de tamaño comparable) en la información proporcionada.

## Limitaciones y advertencias

- El paquete está compilado específicamente para gfx1150 (Radeon 890M, 16 CU); no hay garantía de que funcione en otras arquitecturas AMD ni en GPUs NVIDIA.
- El kernel de atención "far" fue reconstruido por el autor; las pruebas unitarias de los kernels `g_ink*` no se incluyen porque provienen de un generador que no está en el árbol público `loom-fun/loom-port`, y `program/llm.loom` es la única fuente de referencia.
- Divergencia numérica: una respuesta greedy de 128 tokens coincide carácter a carácter con llama.cpp durante los primeros 360 caracteres y después diverge en un empate cercano; no es una réplica bit a bit.
- Requiere hrx-loom 0.3.0; la versión 0.2.0 rechaza el ABI de servicio del paquete.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, y un tamaño de repo de 0,0 GB: es un artefacto muy reciente y poco validado por terceros.
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera del inglés en la documentación disponible.
- La licencia Apache 2.0 del paquete y del checkpoint base permite uso comercial, pero conviene verificar las condiciones del modelo base `unsloth/Inkling-2-Mini-GGUF` antes de producción.
- Riesgo de alucinación: no evaluado en la información disponible; las pruebas publicadas cubren consistencia, agente, muestreo y recuperación de aguja, no exactitud factual.
- La model card indica explícitamente que el texto fue generado por un agente de IA en nombre de su usuario, por lo que las afirmaciones de rendimiento deben tratarse como no auditadas de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tektyman/unsloth-Inkling-2-Mini-loom-gfx1150
- Checkpoint base: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Paquete Loom original: https://huggingface.co/loom-fun/unsloth-Inkling-2-Mini-loom
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Árbol de ports Loom: https://github.com/loom-fun/loom-port
- Referencia llama.cpp PR 32704 (loop-scale fix): https://github.com/ggml-org/llama.cpp/pull/32704
