# unigilby/Flint-1.1-SiOQ-4.6bpw-gfx115x

## Resumen

Flint-1.1-SiOQ-4.6bpw-gfx115x es un checkpoint cuantizado del modelo base RecursiveSI/flint-v1.1, un transformer de tipo mezcla de expertos (MoE) con capacidades de razonamiento. Lo desarrolla el usuario unigilby y no es un modelo nuevo entrenado desde cero, sino un empaquetado de precisión mixta optimizado para hardware específico: las APU AMD Strix Halo con arquitectura gfx1151 (RDNA 3.5) y memoria unificada. El formato empleado, SiOQ (Silicon-Optimized Quantization), es un contenedor de pesos con mmap de copia cero diseñado para maximizar el ancho de banda de memoria y la fidelidad numérica por generación de ISA.

El modelo resuelve el problema de desplegar un modelo de razonamiento de gran tamano (39.785B parámetros totales) en una APU de memoria unificada de 128 GiB sin GPU discreta, manteniendo una precisión efectiva de 4.51 bits por peso (4.5146 bpw) y un tamano en disco de 20.91 GiB. Esto lo hace relevante para entornos de desarrollo y estaciones de trabajo con Strix Halo que necesitan inferencia local de un modelo MoE con ventana de contexto larga (hasta 262144 tokens según la configuración de servicio verificada).

La ficha se centra en este checkpoint cuantizado; los detalles de entrenamiento del modelo original (composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada y se marcan como tales. El checkpoint se sirve mediante el motor TensorFold (rama sioq) y admite un drafter especulativo externo (incoai/Flint-DFlash2) para acelerar la decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 256 expertos enrutados; capas densas de atención y lm_head en precisión mixta |
| Parametros totales | 39.785B (según la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 262144 tokens en la configuración de servicio verificada (`--ctx 262144`) |
| Tipos de cuantizacion | SiOQ v0.9.0: `HI4_ROW_U4_MSE` en capas MoE enrutadas (256 expertos) + `HI8_ROW+ROT_HWIDE` en atención densa, expertos compartidos y `lm_head`; precisión efectiva 4.51 bpw; KV cache `Q8_g32` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor `SIOQ0001` v0.9.0 (2 shards page-aligned de 4 KiB: `model-00000.sioq` 16.0 GiB y `model-00001.sioq` 4.91 GiB); 0 ficheros `.safetensors`; 632 tensores; `layout_abi=AMD_GFX115X` |

## Arquitectura y entrenamiento

El modelo base RecursiveSI/flint-v1.1 es un transformer MoE con 256 expertos enrutados y capas densas de atención. Este checkpoint no reentrena el modelo: parte del BF16 del modelo base (revisión `db1fdc0fbffecf3b1df4fa2b0d44b75e5237e469`) y lo empaqueta con la receta SiOQ v0.9, que aplica cuantización Hadamard de "zero-drain" en INT con kernel `iu8` WMMA nativo para gfx1151. Las capas MoE usan `HI4_ROW_U4_MSE` (4 bits), mientras que atención densa, expertos compartidos y `lm_head` usan `HI8_ROW+ROT_HWIDE` (8 bits), y las normas, sesgos y embeddings se mantienen en `NATIVE_BF16`.

La innovación técnica principal es el formato SiOQ: un contenedor de pesos con mmap de copia cero y `hipHostRegisterMapped` que logra una carga en frío de 0.624 s, junto con kernels fusionados de MoE agrupado (`BM=64`), FlashAttention con swizzle XOR (`BKV=32`), caché KV `Q8_g32` (585.38 MiB por asiento de 32K) y caché de prefijo en disco `.sioq-kv` con "Arbitrary LCP Slicing". Además, se apoya en un drafter especulativo externo (incoai/Flint-DFlash2, 0.750 GiB BF16, cuantizado a Q4 en carga con `FLINT_DFLASH_Q4=1`) para acelerar la decodificación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y de razonamiento: el modelo base es un modelo de razonamiento con modo "thinking" siempre activo (etiquetas think).
- Razonamiento matemático: la suite de calidad reporta 68/100 en gsm8k y 3/3 en pruebas aritméticas.
- Conocimiento general y tipo MMLU: 53/100 en la suite de calidad.
- Seguimiento de instrucciones: 16/20 en la suite de instrucciones.
- Contexto largo: 8/8 en la prueba de long_context (100%).
- Tool calling / function calling: 20/20 en las pruebas de tool-calling, con 0 errores de sintaxis.
- Decodificación especulativa con drafter externo (Flint-DFlash2), con paridad greedy exacta 0/256 en la prueba reportada.
- Procesamiento concurrente multi-asiento: 4 asientos distintos simultáneos verificados.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia local de razonamiento en estaciones Strix Halo: el checkpoint cabe en 20.91 GiB de pesos y aprovecha la memoria unificada de 128 GiB de la APU, permitiendo ejecutar un MoE de 39.785B parámetros sin GPU discreta.
- Asistentes conversacionales con contexto largo: con hasta 262144 tokens de ventana, el modelo puede mantener conversaciones multi-turno extensas o procesar documentos largos en una sola pasada.
- Automatización de tool calling: dado el 20/20 en pruebas de tool-calling y 0 errores de sintaxis, es adecuado para pipelines de agentes que invocan funciones externas y APIs.
- Razonamiento matemático y resolución de problemas: útil para tareas de cálculo y verificación donde el modo thinking aporta pasos intermedios, aunque con truncamiento a 512 tokens en la suite de calidad.
- Procesamiento de contexto largo en lote: la caché de prefijo en disco `.sioq-kv` con Arbitrary LCP Slicing permite reutilizar prefijos comunes entre peticiones, útil en sistemas de preguntas sobre documentación.
- Servicio concurrente de baja latencia: con 4 asientos concurrentes y 194.8 tok/s agregados (48.7 tok/s por asiento), puede atender varias sesiones simultáneas en una sola máquina.
- Prototipado e investigación de cuantización: el formato SiOQ y sus kernels HIP sirven como banco de pruebas para estudiar precisión mixta y rendimiento en gfx1151.

## Benchmarks y rendimiento

Medidos en AMD Strix Halo (gfx1151, 128 GiB) con `--ctx 262144 --seats 4` y drafter upstream Flint-DFlash2 (Q4, paridad greedy 0 bytes):

| Metrica | Resultado verificado | Notas |
|---|---:|---|
| Prefill en frío pp2K / pp8K / pp32K | 2.987,0 / 2.242,1 / 1.156,0 tok/s | +19,5% / +17,6% frente a v0.8.1; TTFT en caliente 2K+64: 139,9 ms |
| Decodificación greedy T=0 c=1 (DFlash2 / sin drafter) | 116,8 / 73,6 tok/s | Paridad especulativa exacta 0/256; 1,59x de aceleración con DFlash2 |
| Decodificación greedy T=0 concurrente c=4 | 194,8 tok/s (48,7 tok/s por asiento) | 4 asientos distintos, 512 tokens generados en 2,61 s |
| Carga en frío del modelo | 0,624 s | mmap de copia cero + hipHostRegisterMapped; 2,1x más rápido que v0.8.1 |
| Suite de calidad de 228 items (`digest=cb6d38c977a7`) | 145/228 (63,6%) | T=0, modo think por defecto, 0 sin puntuar; +3 puntos frente a v0.8.1 (142/228) |
| — gsm8k / mmlu / instructions / long_context | 68/100 / 53/100 / 16/20 / 8/8 | 100% en long-context |
| Tool-calling (20 pruebas) y aritmética (3 pruebas) | 20/20 (100,0%) y 3/3 (100%) | 0 errores de sintaxis |
| Paridad con referencia BF16 de 49 capas | 100,0% Top-1, coseno 0,9983 | Frente a referencia CPU FP32 BF16 sin cuantizar de 75 GiB; KL_f64 = 0,0963 PP / 0,1099 M1 |

Nota de la model card: Flint-1.1 es un modelo de razonamiento con modo think siempre activo, y la suite de calidad impone un límite fijo de 512 tokens por item; los items que agotan el límite dentro de un bloque think sin cerrar se puntúan como fallo.

## Requisitos de hardware

- VRAM / memoria: pesos de 20.91 GiB en disco; requiere una APU o GPU con al menos ~21 GiB de memoria disponible para los pesos, más la caché KV (585,38 MiB por asiento de 32K con `Q8_g32`) y el drafter (0,750 GiB BF16, Q4 en carga).
- Hardware objetivo: AMD Strix Halo (gfx1151, RDNA 3.5, 128 GiB de memoria unificada). El layout ABI es específico de `AMD_GFX115X`.
- GPU recomendadas: solo se documenta gfx1151; no hay datos para A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? No hay información para GPUs de consumo estándar; el checkpoint está empaquetado exclusivamente para la APU Strix Halo.
- Despliegue: motor TensorFold (rama `sioq`, directorio `engines/flint_sioq`), compilado con `hipcc --offload-arch=gfx1151`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga en frío 0,624 s; prefill pp2K 2.987 tok/s; decodificación 116,8 tok/s con drafter y 73,6 tok/s sin él (c=1); 194,8 tok/s agregados con c=4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint-1.1-SiOQ-4.6bpw-gfx115x (este) | 39.785B totales (MoE) | hasta 262144 tokens | 4.51 bpw, contenedor SIOQ para gfx1151 | apache-2.0 | Hugging Face, motor TensorFold |
| RecursiveSI/flint-v1.1 (base) | 39.785B totales (MoE) | no disponible | BF16 (75 GiB) | no disponible | Hugging Face |
| incoai/Flint-DFlash2 | no disponible (drafter, 0.750 GiB BF16) | no disponible | BF16, Q4 en carga | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación de rendimiento cuantitativa.

## Limitaciones y advertencias

- El checkpoint está empaquetado exclusivamente para AMD Strix Halo (gfx1151); no es portable a otras GPUs sin reempaquetar desde el modelo base.
- El modo think está siempre activo y la suite de calidad trunca a 512 tokens, lo que penaliza items con razonamiento largo; en producción conviene ajustar el límite de generación.
- La puntuación de la suite de calidad es 63,6% (145/228), con 53/100 en mmlu; el rendimiento en conocimiento general es moderado.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación del modelo base.
- La licencia es apache-2.0 según la model card, pero no se detallan restricciones adicionales del modelo base.
- Requiere compilar kernels HIP propios y usar el motor TensorFold; no hay soporte documentado en frameworks estándar como vLLM o llama.cpp.
- El rendimiento verificado depende del drafter externo Flint-DFlash2 y de flags de servicio concretos (`FLINT_KV_MODE=q8`, `FLINT_DFLASH_Q4=1`, etc.); sin ellos las cifras pueden variar.
- El repositorio tiene 95 descargas y 0 likes, y la model card indica que este checkpoint sustituye a una versión anterior (4.6bpw) que redirige aquí; conviene verificar la integridad de los shards.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/unigilby/Flint-1.1-SiOQ-4.6bpw-gfx115x
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Drafter especulativo: https://huggingface.co/incoai/Flint-DFlash2
- Motor TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
- Repositorio SiOQ: https://github.com/gilby/sioq
