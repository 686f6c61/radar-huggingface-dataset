# prakharprasad/Muse-Glimmer-1.5-30B-DFlash2-Q2_K_S-MIX-GGUF

## Resumen

Muse-Glimmer-1.5-30B DFlash-2 Q2_K_S-MIX es una cuantizacion GGUF de un modelo borrador (draft model) para decodificacion especulativa de tipo DFlash-2, disenado para acelerar la inferencia del modelo objetivo Muse-Glimmer-1.5-30B. Lo publica el usuario prakharprasad sobre el GGUF oficial de unsloth, y no es un LLM autonomo: se carga junto al modelo objetivo en llama.cpp y propone tokens que el modelo grande verifica mediante rejection sampling (proceso sin perdida de calidad).

La aportacion principal es el ahorro de memoria: el archivo pesa 887,47 MiB frente a los 1.797 MiB del borrador oficial Q4_K_M, es decir, un 49,4% del tamano y unos 909 MiB menos de VRAM. Eso permite, en una unica RTX 4090 de 24 GB con el objetivo en UD-Q4_K_XL, alcanzar 992K tokens de contexto con KV cache Q8_0/Q8_0 y arrancar a 1M completo con batch reducido, manteniendo una velocidad media de decodificacion de 120,1 t/s frente a 121,2 t/s del Q4_K_M oficial (-0,9%).

La cuantizacion es mixta y calibrada con una importance matrix de 59 tensores capturada sobre 7.296 tokens de decodificacion, con precisiones distintas por componente (IQ2_XXS en el FFN SwiGLU, IQ2_S/IQ3_S en atencion, BF16 en el selector, Q8_0 en las tablas del selector y F32 en normas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model DFlash-2 (5 capas con sliding_window = 2048) sobre transformer; fusiona capas del objetivo [1, 13, 25, 37, 49] |
| Parametros totales | 2.772.159.744 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Depende del modelo objetivo; probado hasta 1.048.576 tokens con KV cache del objetivo en Q8_0 |
| Tipos de cuantizacion | Mezcla de IQ2_XXS, IQ2_S, IQ3_S, Q4_K, Q8_0, BF16 y F32 (calibrada con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa DFlash-2 con 5 capas y ventana deslizante de 2.048 tokens en todas ellas. Incluye un modulo de fusion de caracteristicas (`fc.weight`) que combina las activaciones de las capas 1, 13, 25, 37 y 49 del modelo objetivo, un selector (`selector_hidden`) con tablas de predecesor y sucesor que guia la seleccion de candidatos, y convoluciones dinamicas (`attn_conv_proj`, `ffn_conv_proj`) ademas de atencion y FFN SwiGLU convencionales. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

La cuantizacion se hizo en una sola pasada desde el BF16 de `unsloth/Muse-Glimmer-1.5-30B-GGUF` con una importance matrix de 59 tensores (1,62 MB, 7.296 tokens de decodificacion) generada con un parche `dflash-imatrix.patch`. El reparto de precision es: FFN SwiGLU (71,9% del peso) en IQ2_XXS, proyecciones Q/output en IQ2_S, K/V en IQ3_S, convoluciones en IQ3_S (ahorro de 165,7 MiB frente a BF16), fusion en Q4_K, selector en BF16 y tablas del selector en Q8_0 (cuantizarlas a Q4_K costaba 12,5 t/s en `code512`), y 32 tensores de normas y bases de convolucion en F32.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa DFlash-2 en llama.cpp (requiere `llama.cpp` b13517 o superior y `--spec-type draft-dflash2`).
- Verificacion sin perdida: el modelo objetivo valida cada token propuesto mediante rejection sampling.
- Compatible con el modo de razonamiento del objetivo (`--reasoning-effort xhigh`) y con plantillas Jinja.
- Uso con KV cache del borrador en f16 (`-ctkd f16 -ctvd f16`) sin coste extra de VRAM frente a q4_0, gracias a la ventana deslizante de 2.048.
- No es un modelo autonomo: no genera respuestas por si solo ni tiene capacidades propias de tool calling, agentes o multilingues.
- No dispone de modo de pensamiento, vision ni audio propios.

## Casos de uso

- Aceleracion de inferencia local de Muse-Glimmer-1.5-30B en una RTX 4090: se carga como `--spec-draft-model` junto al objetivo en UD-Q4_K_XL y se obtienen 120,1 t/s de decodificacion media con `--spec-draft-n-max 7`, frente a la decodificacion sin borrador.
- Contexto ultra-largo en 24 GB de VRAM: con `-c 1015808 -b 256 -ub 128` y KV cache del objetivo en Q8_0/Q8_0 se alcanzan 992K tokens (961.125 tokens de relleno verificado con 198 MiB libres); con `-c 1048576 -b 128 -ub 64` se arranca a 1M completo.
- Servidores de un solo usuario con contexto masivo: el ahorro de 909 MiB frente al Q4_K_M permite dedicar mas VRAM a la KV cache del objetivo, util en tareas de analisis de repositorios o documentos largos.
- Despliegue con llama-server y API compatible con endpoints: el modelo se integra en el mismo servidor llama.cpp (`--jinja --parallel 1`) sin infraestructura adicional.
- Evaluacion de cuantizaciones de borradores: sirve como referencia para medir el impacto de precisiones mixtas en acceptance rate y velocidad (por ejemplo, 68,4% vs 73,6% de aceptacion a 258K tokens frente al Q4_K_M).
- Inferencia en equipos con 24 GB y 60 GiB de RAM: el entorno de pruebas (RTX 4090, 60,7 GiB RAM) es representativo de estaciones de trabajo de gama alta para desarrollo local.

## Benchmarks y rendimiento

Entorno: 1x RTX 4090 (24.108 MiB), 60,7 GiB RAM, objetivo `Muse-Glimmer-1.5-30B-UD-Q4_K_XL`, llama.cpp commit `075e6c75d9` (b13517), CUDA sm_89, `-ctk q8_0 -ctv q8_0 -ctkd f16 -ctvd f16 -b 256 -ub 128 --spec-type draft-dflash2 --spec-draft-n-max 7 -ngl 99 -ngld 99 -fit off -fa on --jinja --reasoning-effort xhigh --parallel 1`, `cache_prompt: false`.

Cinco dominios, dos semillas (`temp=1.0`, `top_p=0.95`, `top_k=64`, 512 tokens, `-c 131072`):

| Dominio | Q4_K_M (1.797 MiB) | Q2_K_S-MIX (887 MiB) | Delta decodificacion |
|---|---:|---:|---:|
| Python (`py_lru`) | 114,4 t/s (25,8% acc) | 116,5 t/s (26,2% acc) | +1,8% |
| Rust (`rust_rb`) | 110,6 t/s (24,5% acc) | 106,9 t/s (22,8% acc) | -3,3% |
| Matematicas (`math`) | 163,0 t/s (43,0% acc) | 160,2 t/s (41,6% acc) | -1,7% |
| OpenAPI 3.1 (`json_api`) | 112,1 t/s (24,9% acc) | 109,2 t/s (23,5% acc) | -2,6% |
| Prosa (`arch`) | 105,6 t/s (22,7% acc) | 107,6 t/s (23,1% acc) | +1,9% |
| Media (10 ejecuciones) | 121,2 t/s (28,2% acc) | 120,1 t/s (27,4% acc) | -0,9% |

Contexto largo (`-c 884736`, `temp=0.0`, KV del borrador en f16):

| Longitud de prompt | Borrador | Prefill | Decode | Aceptacion (accepted/drafted) | Retrieval | VRAM usada / libre |
|---|---|---:|---:|---:|---|---:|
| 258.592 tok | Q4_K_M | 1.750,3 t/s | 168,0 t/s | 106/144 (73,6%) | Pass | 23.774 / 334 MiB |
| 258.592 tok | Q2_K_S-MIX | 1.746,9 t/s | 154,0 t/s | 104/152 (68,4%) | Pass | 22.866 / 1.242 MiB |
| 517.004 tok | Q4_K_M | 1.295,3 t/s | 110,6 t/s | 102/164 (62,2%) | Pass | 23.774 / 334 MiB |
| 517.004 tok | Q2_K_S-MIX | 1.295,9 t/s | 111,2 t/s | 102/164 (62,2%) | Pass | 22.866 / 1.242 MiB |

Verificacion de limite de contexto (Q2_K_S-MIX, KV del borrador en f16):

| Flags | Arranque | VRAM usada / libre | Prefill | Decode | Notas |
|---|---:|---:|---:|---:|---|
| `-c 983040 -b 256 -ub 128` | - | 23.568 / 540 MiB | - | - | Sonda de arranque |
| `-c 1015808 -b 256 -ub 128` | 2,17 s | 23.910 / 198 MiB | 895,9 t/s | 83,8 t/s | Relleno de 961.125 tokens, 56.859 MiB RAM libres, 103/161 acc; seccion correcta, checksum fallado en 128 tokens de salida |
| `-c 1048576 -b 128 -ub 64` | 1,97 s | 23.978 / 130 MiB | - | 199,2 t/s | Sonda de generacion corta (103/162 acc) |

## Requisitos de hardware

- VRAM del borrador: 887,47 MiB en Q2_K_S-MIX (frente a 1.797 MiB del Q4_K_M oficial, -909,24 MiB).
- VRAM total en el escenario medido: 22.866 MiB usados y 1.242 MiB libres con objetivo UD-Q4_K_XL, KV del objetivo Q8_0/Q8_0 y KV del borrador f16 a 258K-517K de contexto.
- GPU recomendada: RTX 4090 de 24 GB (escenario de pruebas); modelos con menos VRAM no permiten el contexto de 992K-1M con el objetivo en UD-Q4_K_XL.
- No cabe en GPUs consumer de 16 GB o menos con el objetivo de 30B en Q4_K_XL y KV Q8_0; en configuraciones mas pequenas el borrador en si solo ocupa 887 MiB.
- Despliegue: llama.cpp b13517 o superior (`llama-server` con `--spec-draft-model` y `--spec-type draft-dflash2`); no se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: 120,1 t/s de decodificacion media (512 tokens, 5 dominios), 1.746,9 t/s de prefill a 258K y 1.295,9 t/s a 517K; arranque de 2,17 s en la sonda de 992K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B DFlash-2 Q2_K_S-MIX (este) | 2,77B (borrador) | Hasta 1M con objetivo Q8_0 KV | 120,1 t/s media, -0,9% vs Q4_K_M | Apache 2.0 | GGUF en HF |
| DFlash-2 Q4_K_M oficial (mismo base) | 2,77B (borrador) | Hasta 864K con objetivo Q8_0 KV | 121,2 t/s media, 1.797 MiB | Apache 2.0 | GGUF en unsloth/Muse-Glimmer-1.5-30B-GGUF |
| Modelo objetivo Muse-Glimmer-1.5-30B (UD-Q4_K_XL) | 30B | Depende de la KV cache | Verificado como objetivo en las pruebas | Apache 2.0 | GGUF en unsloth/Muse-Glimmer-1.5-30B-GGUF |

No hay datos publicados sobre otros borradores DFlash-2 de terceros para comparar.

## Limitaciones y advertencias

- No es un LLM autonomo: solo funciona como borrador dentro de llama.cpp con `--spec-type draft-dflash2`; no puede generar respuestas por si mismo.
- Requiere llama.cpp b13517 o superior; versiones anteriores no soportan DFlash-2 ni el flag `--spec-type`.
- El acceptance rate cae con el contexto (73,6% a 258K, 62,2% a 517K en Q4_K_M; 68,4% y 62,2% en Q2_K_S-MIX), lo que reduce la ventaja de velocidad en contextos muy largos.
- El Q2_K_S-MIX pierde rendimiento frente al Q4_K_M en Rust (-3,3%) y OpenAPI (-2,6%), aunque la media es -0,9%.
- La sonda de 992K (961.125 tokens de relleno) paso la seccion pero fallo el checksum dentro de un presupuesto de salida de 128 tokens; el contexto de 1M con `-b 128 -ub 64` tiene menor throughput de prefill.
- Sesgos conocidos: no disponibles (no hay informacion sobre el modelo base ni sobre el borrador).
- Riesgo de alucinacion: no aplica directamente al borrador, ya que la verificacion por rejection sampling es sin perdida; cualquier alucinacion proviene del modelo objetivo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base de unsloth debe verificarse por separado.
- Los datos de benchmarks proceden de una unica configuracion (RTX 4090, llama.cpp b13517, CUDA sm_89) y no se han replicado en otras GPUs o backends.
- El repositorio tiene 308 descargas y 0 likes; no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/prakharprasad/Muse-Glimmer-1.5-30B-DFlash2-Q2_K_S-MIX-GGUF
- Modelo base en GGUF: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
