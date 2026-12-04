# tektyman/unsloth-Inkling-2-Mini-loom-gfx1150

## Resumen

Inkling-2-Mini es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) distribuido originalmente en formato GGUF por el usuario unsloth. Esta ficha concreta, publicada por tektyman, no es un nuevo modelo de pesos, sino un paquete de despliegue Loom (`.loom` más un `model.json`) que adapta el checkpoint `Inkling-2-Mini-UD-Q4_K_XL.gguf` (17,6 GB) para que compile y se ejecute en la GPU integrada Radeon 890M (gfx1150, RDNA 3.5, 16 unidades de cómputo) de la APU AMD Ryzen AI 9 HX 370.

El problema que resuelve es de portabilidad binaria: el paquete Loom publicado originalmente (`loom-fun/unsloth-Inkling-2-Mini-loom`) es rechazado en tiempo de compilación sobre gfx1150 porque su kernel de atención lejana `g_ink_attention_flash2_far` usa un workgroup fijo de 768 workitems (24 olas wave32, 6 por SIMD) con 236 VGPR, mientras que gfx1150 solo admite 4 olas por SIMD. El autor reconstruye ese kernel a 512 workitems (16 olas = 8 subtiles x 2 slots de cabeza) para que el modelo funcione en hardware de consumo AMD.

Es relevante porque demuestra inferencia MoE cuantizada a 4 bits sobre una GPU integrada de 16 CU con velocidades de prefill de 842 a 1089 tok/s y decodificación de 18,5 tok/s, entre 1,57 y 7,4 veces más rápido que llama.cpp con backend Vulkan en la misma máquina. El repo tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño declarado de 0.0 GB, lo que sugiere que los artefactos aún no se han materializado o no están indexados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), según tag `moe`; detalles de capas y atención no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (el modelo es MoE, pero no se publica el ratio de expertos activos) |
| Longitud de contexto | 32.768 tokens (contexto configurado y medido en el preset del paquete) |
| Tipos de cuantización | UD-Q4_K_XL (checkpoint GGUF de 17,6 GB); GEMM densos en Q8_0 y GEMM agrupados MoE en NVFP4 según las mediciones de perfilado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (checkpoint base `Inkling-2-Mini-UD-Q4_K_XL.gguf`), empaquetado como programa Loom (`.loom`) más `model.json` |
| Modelo base | unsloth/Inkling-2-Mini-GGUF |
| Hardware objetivo | gfx1150 (Radeon 890M, RDNA 3.5, 16 CU, AMD Ryzen AI 9 HX 370) |
| Runtime | hrx-loom 0.3.0 (0.2.0 rechaza el ABI de servicio del paquete) |
| Chunk de prefill | 8192 tokens (techo del propio paquete) |
| Máximo de tokens generados | 2048 (preset medido) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de la etiqueta `moe`: no se especifican número de capas, dimensión oculta, número de expertos, top-k de enrutamiento ni mecanismo de atención. El checkpoint que se empaqueta es el GGUF `Inkling-2-Mini-UD-Q4_K_XL.gguf` de 17,6 GB, una cuantización Unsloth Dynamic Q4_K_XL, que el autor declara como no modificada ("unmodified GGUF checkpoint").

El trabajo técnico de este paquete no está en los pesos sino en los kernels. El kernel de atención lejana `g_ink_attention_flash2_far` del paquete original se compila con un workgroup fijo de 768 workitems (24 olas wave32, 6 por SIMD) y 236 VGPR, configuración que gfx1150 rechaza porque admite solo 4 olas por SIMD. El autor lo reconstruye a 512 workitems (16 olas, 8 subtiles x 2 slots de cabeza) y cubre las tres cabezas de query de una cabeza KV mediante dos pasadas en el eje x de la rejilla. El perfilado del dispositivo muestra que los GEMM agrupados NVFP4 del MoE consumen el 42% del tiempo de prefill y están limitados por dequantización y barreras, seguidos de los GEMM densos Q8_0 (18,6%), la atención (12,5%) y el controlador/elementwise (15,4%). No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno mediante API compatible con `/v1/chat/completions`.
- Modo de razonamiento conmutable: el paquete acepta `chat_template_kwargs` con `enable_thinking` verdadero o falso, y las pruebas de agente se ejecutaron con thinking activado y desactivado.
- Decodificación especulativa: las puertas de desarrollo reportan 6/6 respuestas idénticas entre borrador y no borrador.
- Recuperación de contexto largo: una aguja insertada a ~3,4k tokens de profundidad en un documento de 6,8k tokens se recupera correctamente, lo que ejercita el kernel lejano reconstruido.
- Soporte de agentes y razonamiento multi-paso: la puerta `agent` de desarrollo pasa con thinking on y off.
- Muestreo configurable: la puerta `sampling` pasa en las pruebas del autor.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia local en APU AMD de consumo: el paquete está afinado para la Radeon 890M de 16 CU del Ryzen AI 9 HX 370, de modo que un portátil o mini-PC con esta APU puede servir un modelo MoE cuantizado a Q4 sin GPU dedicada, usando 48 GiB de GTT unificada y un pool elástico de 40 GB.
- Asistente conversacional de contexto medio: con 32.768 tokens de ventana y prefill de 842 a 1089 tok/s, es viable mantener conversaciones multi-turno con documentos de decenas de páginas adjuntos sin penalización severa en el primer token.
- Procesamiento por lotes de documentos largos: el prefill de 1089 tok/s a 8k tokens permite indexar o resumir lotes de documentos en local; la recuperación de aguja a 3,4k tokens valida el comportamiento en el rango medio del contexto.
- Desarrollo y validación de kernels ROCm: sirve como caso de referencia para portar kernels de atención a gfx1150, ya que documenta el conflicto de olas por SIMD y la solución de workgroup a 512 workitems con dos pasadas en la rejilla.
- Benchmarking comparativo de runtimes en hardware AMD: el paquete incluye mediciones frente a llama.cpp Vulkan en la misma máquina y los mismos prompts, útil para evaluar Loom frente a otras pilas de inferencia en iGPU.
- Prototipado de agentes con razonamiento conmutable: la posibilidad de activar o desactivar el modo thinking por petición permite alternar entre respuestas rápidas y cadenas de razonamiento en el mismo servidor, útil en flujos de agente con presupuesto de latencia variable.
- Evaluación de decodificación especulativa en hardware limitado: las pruebas 6/6 idénticas entre borrador y no borrador permiten estudiar el coste y beneficio de esta técnica en una iGPU de 16 CU.

## Benchmarks y rendimiento

Mediciones del autor en la misma máquina (Ryzen AI 9 HX 370, Radeon 890M), mismo checkpoint y mismos prompts. Loom cronometrado por el cliente; llama.cpp por su servidor.

| Fila | Loom 0.3.0 | llama.cpp Vulkan | Ratio |
|---|---|---|---|
| Prefill 1k | 842,8 tok/s | 164,3 tok/s | 5,1x |
| Prefill 2k | 914,1 tok/s | 156,7 tok/s | 5,8x |
| Prefill 8k | 1089,3 tok/s | 146,5 tok/s | 7,4x |
| Prefill 16k | 987,9 tok/s | 136,3 tok/s | 7,2x |
| Decode (corto) | 18,5 tok/s | 11,8 tok/s | 1,57x |

Notas del autor sobre las mediciones: llama.cpp es la build b1384, compilada desde el arreglo upstream de loop-scale (PR 32704, merge 690b87d8, build 12611) con Vulkan. El dispositivo estuvo ocupado 7,88 s frente a 7,69 s de tiempo de pared con 7.949 tokens, lo que indica que el overhead de lanzamiento no es una palanca en esta APU. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/GTT estimada: el checkpoint pesa 17,6 GB en Q4_K_XL; el preset medido usa `--memory_bytes=40000000000` (40 GB) con `--pool_backing=elastic` sobre 48 GiB de GTT unificada y 61,9 GiB de RAM de sistema.
- GPU objetivo: gfx1150, es decir, Radeon 890M (RDNA 3.5, 16 CU) integrada en el AMD Ryzen AI 9 HX 370. El paquete está compilado específicamente para esta parte y no se declara compatible con otras.
- GPU dedicadas: no hay datos de ejecución en A100, H100 o RTX 4090; el paquete es específico de gfx1150 y no se ha validado en otras arquitecturas.
- Cabe en GPU de consumo: sí, en una iGPU AMD de la familia Strix Point con memoria unificada; no se documenta su comportamiento en GPUs discretas de consumo.
- Opciones de despliegue: `loom-serve` de hrx-loom 0.3.0 con `--device='amdgpu://?completion_spin_ns=4294967295'`; la descarga se hace con `loom-fetch` y `pipx install "hrx-loom[hf]==0.3.0"`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en este paquete.
- Latencia y throughput: prefill de 842,8 tok/s a 1k, 914,1 tok/s a 2k, 1089,3 tok/s a 8k y 987,9 tok/s a 16k; decodificación de 18,5 tok/s en respuestas cortas. Overhead de lanzamiento despreciable (7,88 s de dispositivo frente a 7,69 s de pared en 7.949 tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la misma máquina | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tektyman/unsloth-Inkling-2-Mini-loom-gfx1150 | no disponible (MoE, GGUF Q4 17,6 GB) | 32.768 | Prefill 842-1089 tok/s; decode 18,5 tok/s (Loom 0.3.0) | Apache 2.0 | Paquete Loom para gfx1150 |
| unsloth/Inkling-2-Mini-GGUF (base) | no disponible | no disponible | no disponible con Loom en gfx1150 (el paquete original no compila) | Apache 2.0 (heredada) | GGUF en Hugging Face |
| loom-fun/unsloth-Inkling-2-Mini-loom (paquete original) | no disponible | no disponible | Rechazado en compilación sobre gfx1150 por límite de olas por SIMD | Apache 2.0 | Paquete Loom genérico |
| Inkling-2-Mini vía llama.cpp Vulkan | no disponible | no disponible | Prefill 136-164 tok/s; decode 11,8 tok/s | Apache 2.0 | Build b1384 con Vulkan |

La comparativa se limita al mismo checkpoint ejecutado con distintas pilas de inferencia, ya que la información disponible no incluye otros modelos de la misma categoría con parámetros y benchmarks publicados.

## Limitaciones y advertencias

- Paquete específico de hardware: compilado y validado únicamente para gfx1150 (Radeon 890M, 16 CU). No hay garantía de que compile o funcione en otras GPUs AMD, NVIDIA o en CPU.
- Dependencia estricta de versión: requiere hrx-loom 0.3.0; la versión 0.2.0 rechaza el ABI de servicio del paquete.
- Ausencia de tests unitarios de kernel: los kernels `g_ink*` provienen de un generador que no forma parte del árbol público `loom-fun/loom-port` ni del starter kit, por lo que `program/llm.loom` es la única fuente de referencia.
- Divergencia en generación: una respuesta greedy de 128 tokens coincide carácter a carácter con llama.cpp en sus primeros 360 caracteres y luego diverge en un empate cercano, lo que indica que no hay equivalencia bit a bit garantizada.
- Sesgos conocidos: no disponible; no se documenta ninguna evaluación de sesgo.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas: no se declaran idiomas soportados.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la licencia del modelo base debe verificarse en `unsloth/Inkling-2-Mini-GGUF` antes de un despliegue en producción.
- Madurez del artefacto: 0 descargas, 0 likes y tamaño de repo de 0.0 GB en el momento de la consulta; conviene verificar que los artefactos estén efectivamente materializados antes de integrarlo.
- Contexto y memoria: el preset medido reserva 40 GB de memoria con pool elástico sobre 48 GiB de GTT; en configuraciones con menos memoria unificada habrá que reducir contexto, chunk de prefill o tokens máximos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tektyman/unsloth-Inkling-2-Mini-loom-gfx1150
- Modelo base GGUF: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Paquete Loom original: https://huggingface.co/loom-fun/unsloth-Inkling-2-Mini-loom
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Árbol de portado Loom: `loom-fun/loom-port` (referenciado en la model card, sin URL directa)
- Pull request de llama.cpp citado (PR 32704, merge 690b87d8, build 12611): no disponible como URL directa en la información proporcionada
