# Vatigu/Hy4.1-flash-Unbound-v1.0-FULLMUL1-8bpw-dense-EXL3-3.5bpw-DFly2.1-Basalt

## Resumen
Hy4.1-flash-Unbound-v1.0 FULLMUL1-8bpw-dense-EXL3-3.5bpw-DFly2.1-Basalt es un empaquetado cuantizado en un unico fichero `.basalt` del modelo `nokeepai/Hy4.1-flash-Unbound-v1.0`, una version abliterada y sin censura de `tencent/Hy4.1-flash`, desarrollada por nokeep labs (nokeep.ai) y empaquetada por el usuario Vatigu. El autor original del modelo upstream es Tencent; Vatigu solo realiza la cuantizacion y el repack, sin reclamar la abliteracion.

El modelo subyacente es un MoE multimodal con vision basada en SigLIP2, 220B parametros totales, 11.3B activos en el MoE y 63.5B en el modulo Engram. El pack incluye ademas un drafter especulativo DFly2.1 y pesa 140.243.024.556 bytes (130,61 GiB), con una huella cargada medida de 68,16 GiB (67,8 GiB en cuda0 y 0,4 GiB en RAM).

Su relevancia practica es acotada: se trata de un artefacto de nicho para el motor `basalt`, con expertos enrutados cuantizados a EXL3 mul1 3.5bpw y capas densas a 8bpw, que reduce el pack y la VRAM frente al pack hermano en NVFP4 a costa de menor velocidad de prefill. No se ha ejecutado ninguna evaluacion de HumanEval en este pack.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con modulo Engram y vision SigLIP2; drafter especulativo DFly2.1 (segun la model card del modelo base abliterado) |
| Parametros totales | 220B (MoE) + 63.5B (Engram), segun la model card del origen |
| Parametros activos | 11.3B (MoE), segun la model card del origen |
| Longitud de contexto | No indicado como limite del modelo; el pack contempla pools de KV de hasta 4M tokens (21,62 GiB en nvfp4 frente a 32,36 GiB en fp8) |
| Tipos de cuantizacion | Expertos enrutados: EXL3 mul1 3.5bpw (tipo 167, k2=7, blob de 3.115.008 B, 41 capas x 512 expertos). Denso: EXL3 mul1 8bpw (430 tensores, tipo 240, k2=16). Contenedor gguf interno en Q8_0; cabecera `lm_head` en BF16; Engram en E4M3 nativo |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (licencia `other`) |
| Formato de pesos | `.basalt` de un solo fichero (libreria `basalt`), con secciones densas EXL3, expertos EXL3, Engram, vision/mmproj, DFly y contenedor gguf compacto |

## Arquitectura y entrenamiento
El modelo base es un MoE de 220B parametros totales con 11,3B activos, complementado por un modulo Engram de 63,5B y una torre de vision SigLIP2. El pack conserva 41 capas de 512 expertos enrutados cuantizados a EXL3 mul1 3,5 bits por peso y 430 tensores densos a 8 bits por peso, byte a byte identicos a los del pack hermano HYBRID-MUL1dense-NVFP4. El resto de pesos densos (attn_k_b/v_b, indexer.attn_k, indexer_compressor_gate/value, engram_kv, token_embd, cabecera BF16, normas F32 y router) permanecen sin cuantizar; `lm_head` se mantiene en BF16 en el contenedor denso y el motor lo convierte a Q8_0 al cargar.

No se proporciona informacion sobre el dataset de entrenamiento, el numero de tokens ni el proceso de alineacion (RLHF/DPO) de Tencent. La abliteracion la realizo nokeep labs sobre `tencent/Hy4.1-flash` y esta ficha no aporta detalles de ese procedimiento. La verificacion del pack incluye 24 expertos (8 capas x 3) bit-identicos al checkpoint EXL3, con un NMSE medio frente al maestro BF16 del 1,07% (gate 1,107%, up 1,107%, down 0,989%) y un coseno minimo de 0,9923.

## Capacidades
- Generacion de texto e inferencia multimodal imagen-texto (pipeline `image-text-to-text`).
- Razonamiento con modo de pensamiento (etiquetas think) segun las etiquetas de la model card.
- Programacion y resolucion de tareas de codigo.
- Llamada a herramientas y funciones (tool calling).
- Uso como agente y razonamiento multi-paso.
- Escritura creativa y roleplay.
- Conversacion multiturno.
- Capacidades multilingues limitadas a ingles y chino (en, zh).
- Decodificacion especulativa mediante el drafter DFly2.1 incluido en el pack.
- Modelo abliterado y sin censura (etiquetado nsfw y not-for-all-audiences); nokeep labs es el responsable de esa modificacion.

## Casos de uso
- Asistente conversacional multimodal: el modelo procesa entradas de imagen y texto y mantiene conversaciones multiturno largas, apoyandose en un pool de KV configurable de hasta 4M tokens con 21,62 GiB en nvfp4.
- Generacion de codigo asistida por herramientas: al soportar tool calling y razonamiento multi-paso, puede integrarse en flujos de desarrollo para explicar codigo, generar parches o invocar funciones externas.
- Despliegue de agentes con memoria extensa: el modulo Engram de 63,5B y la ventana de KV amplia facilitan tareas de agente que requieren conservar contexto de documentos largos.
- Aceleracion de la inferencia con decodificacion especulativa: el drafter DFly2.1 incluido permite reducir la latencia por token en el motor `basalt`, siempre que se respete la configuracion de cabecera Q8_0.
- Investigacion sobre modelos abliterados: util como referencia para estudiar el efecto de la abliteracion sobre un MoE multimodal de gran escala y para comparar cuantizaciones EXL3 frente a NVFP4.
- Escritura creativa y roleplay sin restricciones de contenido: orientado a entornos donde se requiere generacion sin filtros de seguridad del proveedor original.
- Despliegue en una unica GPU de 96 GB: la huella cargada de 68,16 GiB permite cargar el pack completo en una RTX PRO 6000 Blackwell de 96 GB.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card del pack indica explicitamente que HumanEval-164 no se ha ejecutado en esta variante.

| Metrica | HYBRID-MUL1dense-NVFP4 | FULLMUL1-8bpw-dense-EXL3-3.5bpw (este pack) |
|---|---|---|
| Tamano del pack | 147,55 GiB | 130,61 GiB |
| Huella cargada | 85,1 GiB (84,7 cuda0 + 0,4 RAM) | 68,16 GiB (67,8 cuda0 + 0,4 RAM) |
| Prefill 8k | 4800 t/s | 4356 t/s |
| Prefill 32k | 6729 t/s | 5245 t/s |
| Prefill 128k | 6608 t/s | 5188 t/s |
| HumanEval-164 | 159/164 = 97,0% | No ejecutado |
| Commit requerido | `e0ddfca7e` | `e0ddfca7e` + `fe59c4431` |

Medidas obtenidas en una unica RTX PRO 6000 Blackwell de 96 GB con protocolo temp 1,0, max 512 y prefill de primera pasada; KV en nvfp4 para este pack y fp8 para el hermano.

## Requisitos de hardware
- VRAM estimada para el pack: 68,16 GiB cargados segun la medicion del autor (67,8 GiB en cuda0 y 0,4 GiB en RAM).
- GPU recomendadas: RTX PRO 6000 Blackwell de 96 GB (la unica configuracion medida). No cabe completo en GPU de consumo de 24 GB ni en RTX 4090 sin descomposicion adicional.
- Opciones de despliegue: motor `basalt` en las versiones de commit `e0ddfca7e` y `fe59c4431`. La model card indica que no se uso llama.cpp ni conversion GGUF para este pack; no consta soporte para vLLM, TGI u Ollama.
- Cache KV: configurable en nvfp4 o fp8; un pool de 4M tokens ocupa 21,62 GiB en nvfp4 y 32,36 GiB en fp8.
- Rendimiento medido: prefill de 4356 t/s a 8k, 5245 t/s a 32k y 5188 t/s a 128k en la GPU citada.
- Latencia y throughput de generacion por token: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Formato / cuantizacion | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Este pack (Vatigu) | 220B totales, 11,3B activos + 63,5B Engram | `.basalt`, EXL3 3,5bpw expertos y 8bpw denso | No especificado (pool KV hasta 4M) | Prefill 4356-5245 t/s; HumanEval no ejecutado | tencent-hy-license |
| HYBRID-MUL1dense-NVFP4-Basalt (pack hermano) | Mismos pesos base | `.basalt`, NVFP4 expertos | Idem | Prefill 4800-6729 t/s; HumanEval-164 97,0% | tencent-hy-license |
| nokeepai/Hy4.1-flash-Unbound-v1.0 | Mismos pesos base | BF16 | No indicado | No disponible | tencent-hy-license (heredada) |

Los tres artefactos comparten el mismo modelo origen; la diferencia es la cuantizacion y el formato. No se dispone de cifras para comparar con otros MoE de tamano similar fuera de esta familia.

## Limitaciones y advertencias
- La informacion sobre sesgos del modelo base no esta disponible en la documentacion consultada.
- Al ser un modelo abliterado y destinado a contenido sin filtros, existe riesgo elevado de generar contenido sensible; el propio repositorio lo etiqueta como not-for-all-audiences y nsfw.
- La abliteracion puede degradar la fiabilidad en tareas que requieren rechazo de peticiones daninas o validacion factual.
- Riesgo de alucinacion no cuantificado; no se han ejecutado benchmarks de verdad o seguridad en este pack.
- Soporte de idiomas limitado a ingles y chino (en, zh); no se garantiza un rendimiento correcto en castellano.
- La licencia tencent-hy-license puede imponer restricciones adicionales al uso comercial; debe revisarse el fichero LICENSE antes de un despliegue en produccion.
- El artefacto requiere un motor especifico (`basalt`) con los commits `e0ddfca7e` y `fe59c4431`; no es cargable en motores estandar sin conversion adicional.
- La cabecera `lm_head` esta en BF16 y se convierte a Q8_0 al cargar; el drafter DFly2.1 depende de esa cabecera Q8_0, por lo que cambiar la precision de la cabecera exige cambios en el motor y el drafter.
- Las cifras de rendimiento provienen de una unica maquina y un unico protocolo de evaluacion.
- El modelo registra 0 descargas y 0 likes en el momento de redactar esta ficha, por lo que no hay validacion independiente de la comunidad.

## Enlaces
- Repositorio del pack: https://huggingface.co/Vatigu/Hy4.1-flash-Unbound-v1.0-FULLMUL1-8bpw-dense-EXL3-3.5bpw-DFly2.1-Basalt
- Pack hermano: https://huggingface.co/Vatigu/Hy4.1-flash-Unbound-v1.0-HYBRID-MUL1dense-NVFP4-Basalt
- Modelo base abliterado: https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0
- Sitio de nokeep labs: https://nokeep.ai
- Modelo origen de Tencent: tencent/Hy4.1-flash (sin enlace explicito en la informacion disponible)
