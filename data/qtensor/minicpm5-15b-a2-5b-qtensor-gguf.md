# Qtensor/MiniCPM5-15B-A2.5B-qtensor-GGUF

## Resumen

MiniCPM5-15B-A2.5B-qtensor-GGUF es una familia de cuantizaciones GGUF en formato llama.cpp del modelo base openbmb/MiniCPM5-15B-A2.5B, un transformer MoE de 15.002.556.640 parámetros totales con 2,5B activos, 160 expertos enrutados más uno compartido, Gated Attention con 2 cabezas KV y 524K tokens de contexto. Lo publica el usuario Qtensor, que aplica su método propietario Scale-Normalized Fisher-MILP como asignador de precisión por tensor (PTQ puro, sin QAT ni fine-tuning), y lo acompaña de un drafter de decodificación especulativa propio, DSpark-Q8_0.

La relevancia de esta release está en tres hallazgos concretos y medibles: primero, un "acantilado de precisión" de 30 MiB en attn_k/attn_v, cuyo paso a IQ3_S degrada el KLD (0,05179) más que cuantizar los 15B completos a Q4_K_M (0,04607), por lo que todos los niveles fijan attn_kv en Q8_0 y moe_router en F32; segundo, la variante QTensor-12G-Speed (8,36 GiB) reduce el KLD general de generación un 41,2% respecto al Q4_K_M oficial y ocupa 135 MiB menos; tercero, la variante QTensor-16G-Pro (11,48 GiB) alcanza un KLD de 0,00923 (PPL 9,808 frente a 9,784 en BF16) con 14,76 GiB de VRAM pico a 128K de contexto.

El repositorio ocupa 28,0 GB y acumula 3.985 descargas con licencia Apache 2.0. Todos los ficheros se ejecutan en llama.cpp upstream (>= b12847 / v1.1.1+) sin forks, y el modelo está orientado a inferencia en el borde: con la variante 8G-Turbo más DSpark cabe en 7,80 GiB de VRAM con 32K de contexto a 412,7 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated Attention (2 cabezas KV); 160 expertos enrutados + 1 experto compartido |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2,5B |
| Longitud de contexto | Hasta 524.000 tokens (524K) en el modelo base; configuraciones verificadas de 8K, 32K y 128K en este repo |
| Tipos de cuantizacion | GGUF: Q5_K_M (16G-Pro), Q4_K_S (12G-Speed), IQ3_XS (8G-Turbo); drafter DSpark en Q8_0 (conf_proj.weight en BF16 sin pérdida); attn_kv fijado en Q8_0 y moe_router en F32 en todos los niveles |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Tamaños por archivo: MiniCPM5-15B-A2.5B-QTensor-16G-Q5_K_M.gguf (11,48 GiB), MiniCPM5-15B-A2.5B-QTensor-12G-Q4_K_S.gguf (8,36 GiB), MiniCPM5-15B-A2.5B-QTensor-8G-IQ3_XS.gguf (5,80 GiB) y MiniCPM5-15B-A2.5B-DSpark-Q8_0.gguf (439 MiB). Cada GGUF incluye un manifiesto de asignación por tensor (.milp-allocation.txt) y verificación SHA-256.

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer con mezcla de expertos (160 especialistas enrutados más uno compartido) que activa 2,5B parámetros por token, y una capa Gated Attention con solo 2 cabezas de clave/valor, lo que explica su contexto de hasta 524K tokens con un coste de caché KV reducido. Esta release no entrena nada: es cuantización posentrenamiento pura con el asignador Scale-Normalized Fisher-MILP, que trata cada tensor por separado y decide su formato (Q5_K_M, Q4_K_S, IQ3_XS, Q8_0 o F32 según su papel) a partir de una métrica normalizada de sensibilidad.

La parte de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF/DPO, innovaciones como decodificación especulativa en el propio modelo) no está detallada en la información proporcionada. Lo que sí documenta esta ficha técnica es la ablación que motivó los niveles publicados: cuantizar tan solo 30 MiB de pesos attn_k/attn_v a IQ3_S lleva el KLD a 0,05179, peor que cuantizar todo el modelo a Q4_K_M (0,04607), de ahí que attn_kv quede bloqueado a Q8_0 y moe_router a F32 en todas las variantes. El repositorio incluye además el drafter DSpark (base_model: openbmb/MiniCPM5-15B-A2.5B-DSpark) cuantizado a Q8_0 manteniendo conf_proj.weight en BF16, que actúa como modelo borrador para decodificación especulativa con --spec-type draft-dspark.

## Capacidades

- Generación de texto conversacional multi-turno, al estilo de un asistente con modo thinking opcional (--reasoning on/off).
- Razonamiento matemático en varias etapas: MATH-500 con verificación SymPy reporta 85,05% en el nivel 8G-Turbo.
- Generación de código: HumanEval 89,93% en el nivel 12G-Speed, con despliegue vía llama-server.
- Uso de herramientas y agentes: 19/20 llamadas a herramientas en pruebas agénticas con 0 bucles según el autor.
- Razonamiento de múltiples pasos en modo thinking, con ajustes de muestreo específicos recomendados (temp 1,0, top_p 0,95, min_p 0; en modo directo temp 0,7, top_p 0,80, top_k 20, presence_penalty 1,5).
- Decodificación especulativa con DSpark-Q8_0 (hasta 7 tokens borrador, -spec-draft-n-max 7), que eleva la longitud media de aceptación τ.
- Caché KV cuantizada en q8_0 para clave y valor, con -fa on (flash attention).
- Multilingüe limitado: inglés y chino (en, zh).
- Compatibilidad con endpoints: el repo está marcado como endpoints_compatible y con soporte de plantilla --jinja.

## Casos de uso

- Asistente de código en el puesto de trabajo: con la variante 12G-Speed en una GPU de 12-16 GB se obtienen 445,8 tok/s con DSpark a 32K de contexto, lo que permite autocompletado y refactorizaciones en el editor sin esperas perceptibles.
- Agentes con llamadas a herramientas: el nivel 8G-Turbo mantiene 19/20 llamadas correctas con 0 bucles, suficiente para orquestar APIs externas en un bucle agéntico sobre una GPU de 8 GB.
- Análisis de documentos largos en local: los 128K de contexto verificados en 16G-Pro (14,76 GiB de VRAM pico con -np 4) permiten resumir expedientes o libros enteros en una máquina de un solo usuario.
- Razonamiento matemático y depuración en modo thinking: MATH-500 SymPy al 85,05% en 8G-Turbo a 412,7 tok/s, útil para tutores interactivos o verificación de derivaciones paso a paso.
- Inferencia en el borde con presupuesto de 8 GB: 8G-Turbo más DSpark en 7,80 GiB con 32K de KV q8_0 demuestra que un MoE de 15B cabe en tarjetas de consumo y en estaciones de trabajo pequeñas.
- Servidor de pruebas de baja latencia para investigación: los manifiestos de asignación por tensor y la verificación SHA-256 permiten reproducir exactamente la cuantización usada en experimentos, algo poco habitual en repos GGUF.
- Despliegue en pipelines CI/CD con llama-server: el servidor HTTP expone /v1/chat/completions en --port 8080, de modo que se puede lanzar como contenedor y consumir desde scripts de revisión de código o generación de documentación (con la advertencia de pasar --min-p 0).
- Modelo borrador para acelerar inferencia en entornos sin GPU grande: DSpark-Q8_0 ocupa 439 MiB y ahorra aproximadamente 463 MiB de VRAM frente a BF16 con τ igual o superior.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card, medidos con llama.cpp en RTX 5080 (16 GB), flags -ngl 99 -fa on -ctk q8_0 -ctv q8_0 --min-p 0 --jinja, en modo solo (--spec-type none) para las evaluaciones de precisión:

| Metrica | QTensor-16G-Pro (Q5_K_M, 11,48 GiB) | QTensor-12G-Speed (Q4_K_S, 8,36 GiB) | QTensor-8G-Turbo (IQ3_XS, 5,80 GiB) | Referencia oficial Q4_K_M (8,49 GiB) | BF16 |
|---|---|---|---|---|---|
| KLD general de generación | 0,00923 | 0,02708 (-41,2%) | no disponible | 0,04607 | referencia |
| Perplejidad | 9,808 (BF16: 9,784) | no disponible | no disponible | no disponible | 9,784 |
| Precisión conjunta en retenido (N=614) | 88,11% | no disponible | no disponible | no disponible | no disponible |
| HumanEval | no disponible | 89,93% | no disponible | 89,21% | no disponible |
| MATH-500 SymPy | no disponible | no disponible | 85,05% (81,47% estricto) | no disponible | no disponible |
| MATH-500 volcados por tope de longitud | no disponible | 4,42% (vs 7,37% oficial) | no disponible | 7,37% | no disponible |
| Llamadas a herramientas agénticas | no disponible | no disponible | 19/20, 0 bucles | no disponible | no disponible |
| VRAM pico | 14,76 GiB @ 128K + DSpark | 10,32 GiB @ 32K + DSpark | 7,80 GiB @ 32K + DSpark | no disponible | no disponible |
| Velocidad con DSpark (τ) | 362,8 tok/s (5,05) | 445,8 tok/s (5,02); 530+ @ 8K | 412,7 tok/s (4,83) | 442,9 tok/s (445,8 vs 442,9 con τ, ver card) | no disponible |

El KLD de 8G-Turbo y las cifras de BF16 para HumanEval/MATH-500 no se dan en la información disponible; el autor también documenta un 30 MiB attn_kv a IQ3_S con KLD 0,05179 como evidencia de la ablación que motivó el bloqueo a Q8_0.

## Requisitos de hardware

- VRAM pico verificada (RTX 5080, nvidia-smi, llama-server): 7,80 GiB para 8G-Turbo a 32K + DSpark (-np 1); 10,32 GiB para 12G-Speed a 32K + DSpark (-np 4); 14,76 GiB para 16G-Pro a 128K + DSpark (-np 4).
- Cabe en GPUs de consumo: 16G-Pro en RTX 5080, 4080 y 5060 Ti de 16 GB; 12G-Speed en GPUs de 12 GB o más; 8G-Turbo en GPUs de 8 GB con DSpark y 32K de KV, o en GPUs de 6 GB en modo solo con 8K-16K de KV.
- El drafter DSpark-Q8_0 ocupa 439 MiB y ahorra unos 463 MiB de VRAM respecto a BF16.
- El repositorio completo pesa 28,0 GB, pero basta descargar el GGUF del nivel elegido más DSpark (por ejemplo, 8,36 GiB + 439 MiB).
- Despliegue: llama.cpp upstream >= b12847 (v1.1.1+) con llama-server, soporte minicpm5_moe y --spec-type draft-dspark. También se puede usar vía -hf/-hff para descarga directa desde Hugging Face. Otros runtimes (vLLM, Ollama, TGI) no están confirmados en la información disponible.
- Flags de referencia: -ngl 99 -fa on -ctk q8_0 -ctv q8_0 --min-p 0 --jinja; con DSpark añadir -md <drafter.gguf> --spec-type draft-dspark --spec-draft-n-max 7 -ngld 99.
- Throughput medido en RTX 5080: 530+ tok/s a 8K en matemáticas y código con 12G-Speed; 445,8 tok/s a 32K; 362,8 tok/s a 128K con 16G-Pro.
- Muestreo recomendado: modo thinking temp 1,0 / top_p 0,95 / min_p 0; modo directo temp 0,7 / top_p 0,80 / top_k 20 / min_p 0 / presence_penalty 1,5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-qtensor-GGUF (este repo) | 15B totales / 2,5B activos | 524K (base); 128K verificado | KLD 0,00923 (16G-Pro); HumanEval 89,93% (12G-Speed); MATH-500 SymPy 85,05% (8G-Turbo) | Apache 2.0 | GGUF en Hugging Face, llama.cpp >= b12847 |
| openbmb/MiniCPM5-15B-A2.5B (modelo base en safetensors) | 15B totales / 2,5B activos | 524K | No cuantizado; BF16 PPL 9,784 | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B-DSpark | Modelo borrador (drafter) | No disponible | No disponible (acelera decodificación) | Apache 2.0 | Hugging Face; aquí en Q8_0 |
| Q4_K_M oficial de MiniCPM5-15B-A2.5B (referencia de la card) | 15B totales / 2,5B activos | 524K (base) | KLD 0,04607; HumanEval 89,21%; MATH-500 tope 7,37% | Apache 2.0 | GGUF estándar, 8,49 GiB |
| Otros modelos MoE comparables de 15B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de comparativas frente a modelos de otros autores (por ejemplo, MoE de tamaño similar); la única referencia cuantizada con cifras es el Q4_K_M oficial citado en la propia model card.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el modelo base está expuesto a los sesgos típicos de los datos de entrenamiento en inglés y chino, que la cuantización no corrige.
- Riesgo de alucinación: la cuantización a IQ3_XS (8G-Turbo) introduce pérdida frente a BF16 (KLD no publicado para ese nivel), mayor que en 12G-Speed (0,02708) y 16G-Pro (0,00923); a mayor compresión, más deriva.
- La documentación del autor advierte de un comportamiento específico de llama.cpp: sin --min-p 0 se pueden producir bucles de repetición; es un parámetro obligatorio, no opcional.
- Las evaluaciones de precisión se hicieron en modo solo (--spec-type none) para evitar la deriva de verificación por lotes de la decodificación especulativa; en producción con DSpark activo el comportamiento puede diferir de las cifras publicadas.
- Contexto: aunque el modelo base soporta 524K, solo hay configuración verificada hasta 128K (16G-Pro); por encima no hay datos de VRAM ni de calidad.
- Multilingüe: solo inglés y chino; el castellano no está entre los idiomas declarados.
- Licencia Apache 2.0: permite uso comercial y modificación, pero exige conservar avisos de copyright y licencia; no impone restricciones adicionales de uso según la información disponible.
- Requiere llama.cpp >= b12847 (v1.1.1+) para el tipo de arquitectura minicpm5_moe y para --spec-type draft-dspark; versiones anteriores no cargan los GGUF correctamente.
- Compatibilidad: vLLM, Ollama y TGI no están confirmados en la información disponible; el soporte documentado es llama.cpp y llama-server.
- Los manifiestos de asignación por tensor son parte del valor añadido (reproducibilidad y verificación SHA-256), pero el método Fisher-MILP de QTensor no tiene un paper ni una especificación pública referenciada en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Qtensor/MiniCPM5-15B-A2.5B-qtensor-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Modelo borrador base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Archivos GGUF por nivel: MiniCPM5-15B-A2.5B-QTensor-16G-Q5_K_M.gguf, MiniCPM5-15B-A2.5B-QTensor-12G-Q4_K_S.gguf, MiniCPM5-15B-A2.5B-QTensor-8G-IQ3_XS.gguf, MiniCPM5-15B-A2.5B-DSpark-Q8_0.gguf (todos dentro del repositorio anterior)
- Manifiestos de asignación por tensor: MiniCPM5-15B-A2.5B-QTensor-16G-Q5_K_M.milp-allocation.txt, MiniCPM5-15B-A2.5B-QTensor-12G-Q4_K_S.milp-allocation.txt, MiniCPM5-15B-A2.5B-QTensor-8G-IQ3_XS.milp-allocation.txt (dentro del repositorio)
- Paper, blog, demo o repositorio de llama.cpp: no disponible en la información proporcionada
