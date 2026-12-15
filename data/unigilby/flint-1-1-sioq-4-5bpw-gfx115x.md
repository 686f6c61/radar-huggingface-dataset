# unigilby/Flint-1.1-SiOQ-4.5bpw-gfx115x

## Resumen

Flint-1.1-SiOQ-4.5bpw-gfx115x es una cuantización mixta de precisión del modelo RecursiveSI/flint-v1.1, publicada por el usuario unigilby dentro del ecosistema SiOQ (Silicon-Optimized Quantization) y empaquetada en el formato propietario SIOQ0001 v0.9.0. El objetivo del modelo no es ofrecer una nueva arquitectura, sino un checkpoint optimizado para el hardware AMD Strix Halo (gfx1151, RDNA 3.5, memoria unificada de 128 GiB) que combina un formato de pesos con mmap sin copia y kernels HIP específicos para maximizar el ancho de banda de memoria en APUs.

El modelo base es un MoE de razonamiento con 39.785B de parámetros totales, del que este release ocupa 20.91 GiB en disco con una precisión efectiva de 4.51 bpw. La receta de pesos aplica HI4_ROW_U4_MSE sobre las capas MoE enrutadas de 256 expertos e HI8_ROW+ROT_HWIDE sobre atención densa, expertos compartidos y lm_head, con normas, sesgos y embeddings en BF16 nativo. Incluye soporte para decodificación especulativa mediante el drafter upstream incoai/Flint-DFlash2 y una caché KV cuantizada a Q8 con 585.38 MiB por asiento de 32K.

Su relevancia radica en que demuestra una vía de despliegue viable de un MoE de casi 40B parámetros en un APU de consumo de gama alta, con cifras verificadas de prefill (2.987 tok/s en pp2K), decodificación (116,8 tok/s con DFlash2) y carga en frío de 0,624 s, además de una paridad del 100% Top-1 frente a la referencia BF16 de 75 GiB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer mezcla de expertos, 256 expertos enrutados) |
| Parametros totales | 39.785B |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 262.144 tokens (configuración `--ctx 262144`) |
| Tipos de cuantizacion | SiOQ v0.9.0 mixed-precision: HI4_ROW_U4_MSE (MoE enrutado) + HI8_ROW+ROT_HWIDE (denso, expertos compartidos, lm_head); precisión efectiva 4.51 bpw; KV cache Q8_g32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | SIOQ0001 v0.9.0 (2 shards page-aligned de 4 KiB: 16,0 GiB + 4,91 GiB; 0 archivos safetensors) |

## Arquitectura y entrenamiento

El modelo base RecursiveSI/flint-v1.1 es un transformer de mezcla de expertos con 256 expertos enrutados y capas densas de atención, con 49 capas según la referencia de paridad BF16 mencionada en la model card. La cuantización se realizó directamente desde BF16 (revisión db1fdc0fbffecf3b1df4fa2b0d44b75e5237e469) mediante el stack SiOQ, que aplica una transformada de Hadamard con rotación por fila y cuantización entera ("zero-drain Hadamard INT") con dos recetas distintas según el tipo de capa. El header SIOQ incluye `magic=SIOQ0001`, `version=0.9.0`, `layout_abi=4 (AMD_GFX115X)`, `align=4096`, `tensors=632`, semilla de rotación `rot_seed_right=0x510c000800000001` y CRC32C validado.

El runtime asociado (gilby/TensorFold, rama sioq) implementa kernels HIP nativos para gfx1151: WMMA `iu8` con MoE agrupado `BM=64`, FlashAttention con XOR-swizzle `BKV=32`, caché KV Q8_g32 con `.sioq-kv` en disco y "Arbitrary LCP Slicing". La carga en frío usa mmap sin copia más `hipHostRegisterMapped`. Para decodificación especulativa se recomienda el drafter upstream incoai/Flint-DFlash2 (0,750 GiB BF16, Apache-2.0), cuantizado a Q4 en carga con `FLINT_DFLASH_Q4=1`, con paridad greedy exacta 0/256. No se dispone de detalles sobre el dataset de entrenamiento del modelo base, número de tokens ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional con modo de razonamiento siempre activo (etiquetas think).
- Razonamiento matemático y aritmético: 3/3 en pruebas aritméticas y 68/100 en gsm8k del quality suite.
- Conocimiento general: 53/100 en mmlu del quality suite.
- Tool calling / function calling: 20/20 en las pruebas de la suite, con 0 errores de sintaxis.
- Seguimiento de instrucciones: 16/20 en el bloque instructions.
- Contexto largo: 8/8 (100%) en el bloque long_context, con ventana de hasta 262.144 tokens.
- Decodificación especulativa compatible con incoai/Flint-DFlash2 (aceleración 1,59× en greedy T=0).
- Concurrencia multi-asiento: 4 asientos simultáneos con 48,7 tok/s por asiento.
- Caché de prefijos en disco con Arbitrary LCP Slicing para reutilización entre peticiones.
- Multilingüe: no disponible (no se especifican idiomas soportados).

## Casos de uso

- Inferencia local en APU Strix Halo: el checkpoint está empaquetado específicamente para gfx1151 con memoria unificada de 128 GiB, permitiendo servir un MoE de 39,785B parámetros en un único dispositivo sin GPU discreta, con carga en 0,624 s y 20,91 GiB de pesos.
- Asistentes de razonamiento de contexto largo: con ventana de 262.144 tokens y 100% en el bloque long_context, es adecuado para analizar documentos extensos, repositorios completos o transcripciones largas en una sola pasada.
- Agentes con tool calling en producción: la tasa de 20/20 sin errores de sintaxis en pruebas de tool calling lo hace apto para pipelines de agentes que invocan APIs, aunque conviene validar el formato de salida en el dominio concreto.
- Servicio multiusuario en un solo nodo: la configuración `--seats 4` con caché KV Q8 (585,38 MiB por asiento de 32K) permite atender hasta 4 conversaciones concurrentes con 48,7 tok/s por asiento, útil para equipos pequeños o entornos de desarrollo compartidos.
- Aceleración de latencia con decodificación especulativa: emparejado con Flint-DFlash2 en Q4 se alcanzan 116,8 tok/s en greedy T=0 frente a 73,6 tok/s en modo plano, adecuado para aplicaciones interactivas sensibles a la latencia.
- Evaluación e investigación de cuantización: el release incluye métricas de paridad (100% Top-1 y 0,9983 de coseno frente a la referencia BF16 de 75 GiB) y un quality suite reproducible de 228 ítems, lo que lo convierte en una referencia práctica para estudiar el impacto de la cuantización mixta en MoE.
- Reutilización de prefijos en cargas repetidas: la caché `.sioq-kv` en disco con Arbitrary LCP Slicing reduce el coste de prefill en escenarios con prompts compartidos, como sistemas RAG con instrucciones de sistema largas.

## Benchmarks y rendimiento

Mediciones verificadas en AMD Strix Halo (gfx1151, 128 GiB) con `--ctx 262144 --seats 4` y drafter incoai/Flint-DFlash2 en Q4:

| Metrica | Resultado | Notas |
|---|---:|---|
| Prefill pp2K / pp8K / pp32K | 2.987,0 / 2.242,1 / 1.156,0 tok/s | +19,5% / +17,6% frente a v0.8.1 |
| TTFT en caliente (2K+64) | 139,9 ms | — |
| Decode greedy T=0 c=1 (DFlash2 / plano) | 116,8 / 73,6 tok/s | Paridad especulativa 0/256, 1,59× |
| Decode greedy T=0 concurrente c=4 | 194,8 tok/s (48,7 tok/s por asiento) | 512 tokens en 2,61 s |
| Carga en frío del modelo | 0,624 s | 2,1× más rápido que v0.8.1 |
| Quality suite (228 ítems) | 145/228 (63,6%) | T=0, modo think por defecto, 0 sin puntuar |
| — gsm8k / mmlu / instructions / long_context | 68/100 / 53/100 / 16/20 / 8/8 | 100% en long_context |
| Tool calling (20 pruebas) / aritmética (3 pruebas) | 20/20 (100%) / 3/3 (100%) | 0 errores de sintaxis |
| Paridad frente a referencia BF16 de 49 capas | 100,0% Top-1, coseno 0,9983 | KL_f64 = 0,0963 PP / 0,1099 M1 |

Nota de la model card: el quality suite aplica un límite fijo de 512 tokens de completion por ítem, por lo que los ítems que agotan el presupuesto dentro de un bloque think sin cerrar se puntúan como fallo.

## Requisitos de hardware

- VRAM / memoria: 20,91 GiB de pesos en disco; el objetivo declarado es AMD Strix Halo con 128 GiB de memoria unificada. Con caché KV Q8 a 585,38 MiB por asiento de 32K, 4 asientos a 32K consumen aproximadamente 2,3 GiB adicionales de KV.
- GPU recomendadas: exclusivamente AMD Strix Halo (gfx1151, RDNA 3.5). El layout ABI está fijado a `AMD_GFX115X`, por lo que no es portable a GPUs NVIDIA ni a otras generaciones AMD sin reempaquetado.
- GPU de consumo: sí, en APUs Strix Halo con memoria unificada suficiente; no cabe en GPUs de consumo con 24 GiB o menos por el tamaño de pesos más KV y buffers de runtime.
- Opciones de despliegue: stack propietario gilby/TensorFold (rama sioq) con `engines/flint_sioq` y la librería `libflint_sioq_hip.so` compilada con hipcc para `--offload-arch=gfx1151`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, ni formato GGUF o safetensors.
- Latencia y throughput: carga en frío 0,624 s; TTFT en caliente 139,9 ms; prefill pp2K 2.987 tok/s; decode 116,8 tok/s con DFlash2 en c=1 y 194,8 tok/s agregados en c=4.
- Variables de entorno de producción recomendadas en la model card: `FLINT_KV_MODE=q8`, `FLINT_KV_Q8=1`, `FLINT_PREFILL_BM64=1`, `FLINT_GRAMMAR_FORCE=1`, `FLINT_DFLASH_Q4=1`, `FLINT_DFLASH_TRIM_VOCAB=32768`, `TF_RECALL_MIN_MATCH=8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint-1.1-SiOQ-4.5bpw-gfx115x | 39,785B (MoE) | 262.144 | SIOQ0001, solo gfx1151 | Apache-2.0 | Hugging Face (unigilby) |
| Flint-1.1-SiOQ-4.6bpw-gfx115x | 39,785B (MoE) | no disponible | SIOQ, solo gfx1151 | Apache-2.0 | Redirige al 4.5bpw |
| RecursiveSI/flint-v1.1 (BF16) | 39,785B (MoE) | no disponible | BF16, referencia de 75 GiB | no disponible | Hugging Face (RecursiveSI) |
| incoai/Flint-DFlash2 | no disponible (drafter) | no disponible | BF16 0,750 GiB, Q4 en carga | Apache-2.0 | Hugging Face (incoai) |

No se dispone de datos de benchmarks de modelos alternativos de terceros en la información proporcionada, por lo que no se incluye comparación de rendimiento frente a ellos.

## Limitaciones y advertencias

- El formato SIOQ0001 con `layout_abi=AMD_GFX115X` está atado a AMD Strix Halo (gfx1151); no es ejecutable en otras GPUs sin reempaquetado y kernels específicos.
- No hay archivos safetensors ni GGUF: la carga requiere compilar `libflint_sioq_hip.so` desde gilby/TensorFold (rama sioq) y gilby/sioq, lo que añade fricción operativa y dependencia de un repositorio de terceros.
- El modelo es de razonamiento con modo think siempre activo; con límites de completion ajustados (por ejemplo, 512 tokens) los ítems pueden agotar el presupuesto dentro del bloque think y puntuarse como fallo, como indica la propia model card.
- El quality suite reporta 63,6% global (145/228), con mmlu en 53/100: el rendimiento en conocimiento general es moderado y conviene validar por dominio.
- La model card no documenta idiomas soportados, sesgos conocidos ni detalles del dataset de entrenamiento del modelo base.
- Riesgo de alucinación no cuantificado en la información disponible; al ser un modelo de razonamiento con modo think, el consumo de tokens de salida es mayor que en modelos no razonadores.
- La licencia Apache-2.0 del release cubre el empaquetado; la licencia y condiciones del modelo base RecursiveSI/flint-v1.1 no se detallan en la información proporcionada y deben verificarse antes de uso comercial.
- El drafter Flint-DFlash2 se distribuye por separado desde incoai/Flint-DFlash2; sin él, la decodificación cae de 116,8 a 73,6 tok/s en el escenario medido.
- El número de descargas (96) y likes (0) indica un release reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/unigilby/Flint-1.1-SiOQ-4.5bpw-gfx115x
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Drafter especulativo: https://huggingface.co/incoai/Flint-DFlash2
- Runtime TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
- Repositorio SiOQ: https://github.com/gilby/sioq
- Release anterior (redirige al actual): https://huggingface.co/unigilby/Flint-1.1-SiOQ-4.6bpw-gfx115x
