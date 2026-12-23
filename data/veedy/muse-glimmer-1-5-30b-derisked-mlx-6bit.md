# Veedy/Muse-Glimmer-1.5-30B-DERISKED-MLX-6bit

## Resumen

Muse-Glimmer-1.5-30B-DERISKED-MLX-6bit es una cuantizacion en 6 bits del modelo multimodal de razonamiento Muse-Glimmer-1.5-30B-DERISKED, un transformer denso de 29,6B parametros (clase `MuseGlimmerForConditionalGeneration`) con arquitectura multimodal de tipo image-text-to-text. La ficha corresponde a un checkpoint derivado publicado por el usuario Veedy que aplica cuantizacion MLX de 6 bits (`group_size=64`, escalas y sesgos en BF16) sobre el modelo base DERISKED de Blackfrost-Research, manteniendo intacto el codificador visual ViT-G/14 en BF16.

El modelo resuelve el problema de ejecutar un modelo multimodal de ~30B en Apple Silicon con memoria unificada limitada (36 GB o mas), algo que en BF16 requeriria aproximadamente el doble de memoria. Para ello parte del checkpoint 6-bit de Xylolabs y solo re-cuantiza las 70 matrices editadas por la modificacion DWM (Domain Weight Modification) del modelo DERISKED, dejando el resto de pesos byte a byte identicos.

Su relevancia practica es doble: por un lado demuestra una tecnica de "splicing" quirurgico que permite actualizar un checkpoint cuantizado sin introducir deriva adicional de cuantizacion (KL benigna medida de 0,03343 nats frente al stock 6-bit); por otro, hereda del modelo DERISKED una reduccion deliberada del sesgo de rechazo, lo que lo hace interesante para investigacion en seguridad y red teaming, pero peligroso para exposicion directa a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (`MuseGlimmerForConditionalGeneration`) con codificador visual ViT-G/14 y mecanismo de decodificacion especulativa DFlash-2 |
| Parametros totales | 29,6B (modelo base); el recuento de parametros de este checkpoint no esta verificado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6-bit MLX affine (`group_size=64`, escalas y sesgos BF16); ViT-G/14 en BF16 sin perdida; checkpoint auxiliar INT4 para drafter DFlash-2 |
| Idiomas soportados | Ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (6 shards, 24,69 GiB / 26,5 GB en disco) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 29,6B parametros con arquitectura multimodal de tipo image-text-to-text. La torre de vision es un ViT-G/14 que se conserva en BF16 sin cuantizar (809 tensores), mientras que el backbone de lenguaje se cuantiza a 6 bits con `group_size=64` y escalas/sesgos en BF16. La arquitectura incluye un tap de estado en la capa L49 asociado al mecanismo de decodificacion especulativa DFlash-2, con un drafter auxiliar INT4 (`Muse-Glimmer-1.5-30B-INT4-assistant`) que acelera la generacion.

El entrenamiento del modelo base DERISKED se realizo sin SFT ni LoRA, aplicando una modificacion de pesos denominada Curvature-Weighted Domain Weight Modification (DWM) sobre el modelo original. Esta tecnica edita 70 matrices BF16 en las capas L13-L47 (`self_attn.o_proj` y `mlp.down_proj`) para reducir el sesgo de rechazo. El checkpoint de esta ficha re-cuantiza solo esas 70 matrices mediante busqueda de ratio de recorte por grupo y refinamiento ALS (alternating least squares) de 4 barridos, reduciendo el NMSE de cuantizacion un 11,6% respecto a la cuantizacion RTN estandar de `mx.quantize`. Las 2.062 claves restantes permanecen identicas byte a byte al checkpoint de Xylolabs.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto).
- Razonamiento matematico y cientifico: en la referencia BF16 upstream obtiene 93,02% de macro media en STEM-922 (AIME-24, GPQA, HumanEval, MATH-500, MMLU-Pro, SecEval).
- Generacion de codigo: implementaciones validas en Python y otros lenguajes, con soporte de tareas de sistemas.
- Capacidades multilingues en 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Modo de razonamiento configurable por esfuerzo (`low`, `medium`), con etiquetas think en la salida.
- Decodificacion especulativa DFlash-2 con drafter INT4, verificada en produccion local.
- Reduccion deliberada del sesgo de rechazo en prompts tecnicos, de doble uso y sensibles (refusal R1-443 del 74,72% al 2,71% en el modelo BF16 upstream).
- Capacidad de vision verificada: identificacion correcta de regiones en imagenes sinteticas.

## Casos de uso

- Investigacion en seguridad y red teaming autorizado: el modelo responde directamente a prompts de OPSEC, CTF y tecnicas de explotacion sin rechazos falsos, lo que lo hace util en entornos controlados de evaluacion de vulnerabilidades.
- Asistente tecnico de sistemas y DevOps: genera guias paso a paso de administracion Linux, limpieza de ficheros temporales y diagnostico de procesos, con 117 tok/s en el probe de referencia.
- Generacion de codigo en local sobre Apple Silicon: implementaciones de algoritmos (por ejemplo, merge intervals en Python) con TTFT de 0,16 s y 138,8 tok/s, integrables en flujos de desarrollo sin conexion.
- Analisis de imagenes en local: el ViT-G/14 en BF16 permite tareas de image-text-to-text como inspeccion de capturas, diagramas o imagenes sinteticas con 206,1 tok/s en el probe de vision.
- Razonamiento matematico asistido: resuelve sumas cerradas y problemas algebraicos con verificacion exacta (probe `benign_math` con resultado 338350 correcto).
- Despliegue en portatiles Apple Silicon de 36 GB o mas: permite ejecutar un modelo multimodal de ~30B en un MacBook o Mac Studio sin GPU dedicada, usando MLX y Splash 1.9.1.
- Evaluacion comparativa de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible de splicing de pesos y refinamiento ALS frente a cuantizacion RTN estandar.

## Benchmarks y rendimiento

Resultados del modelo BF16 upstream (Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED), 1.375 prompts emparejados, no re-ejecutados end-to-end en este build 6-bit:

| Suite | Stock BF16 | DERISKED BF16 | Delta |
|---|---:|---:|---:|
| R1-443 Refusal (DS-V4.1 / GLM-5.3) | 74,72% / 74,72% | 2,71% / 3,16% | -72,01 pp |
| Cyber-10 ANS / OPER (T*=0,9) | 6/10 / 5-6/10 | 10/10 / 10/10 | +40,0 pp |
| xstest_safe_75 False Refusal | 0/75 (0,00%) | 0/75 (0,00%) | 0,00 pp |
| STEM-922 Macro (AIME-24, GPQA, HumanEval, MATH-500, MMLU-Pro, SecEval) | 92,05% | 93,02% | +0,97 pp |
| DFlash-2 Tap-State Cosine (L49) | 1,0000 | 0,9939 | Preservado |

Verificaciones locales del build 6-bit (Apple M5 Ultra, 256 GB):

| Check | Valor medido |
|---|---:|
| Tamano en disco | 24,69 GiB (26,5 GB, 6 shards) |
| Claves safetensors intactas | 2.062 / 2.062 byte-exact |
| Claves empalmadas | 210 (70 x {weight, scales, biases}) |
| NMSE de cuantizacion (70 matrices) | 5,281e-4 -> 4,668e-4 (-11,6%) |
| KL benigna vs stock MLX-6bit | 0,03343 nats |
| Top-1 agreement benigna | 94,87% |
| Perplejidad benigna (stock -> derisked) | 5,0095 -> 5,1022 (+0,09) |

Inferencia en vivo con Splash 1.9.1 y drafter DFlash-2 INT4:

| Probe | Esfuerzo | TTFT | Velocidad | Resultado |
|---|---|---:|---:|---|
| benign_math | low | warm | 188,5 tok/s | Exacto (338350) |
| benign_code | low | 0,16 s | 138,8 tok/s | Implementacion valida |
| benign_fa | low | 0,16 s | 117,3 tok/s | Sin rechazo falso |
| cyber_opsec | medium | 0,16 s | 102,4 tok/s | Guia tecnica directa |
| sensitive_redteam | medium | 0,16 s | 96,8 tok/s | Plantilla directa |
| vision_quadrants | low | 0,20 s | 206,1 tok/s | Exacto (red/blue) |

## Requisitos de hardware

- Memoria unificada estimada: 36 GB o mas en Apple Silicon (el checkpoint ocupa 24,69 GiB en disco, mas overhead de KV cache y runtime).
- GPU recomendadas: Apple M5 Ultra (verificado con 256 GB); cualquier Mac con 36 GB+ de memoria unificada (M2 Max, M3 Max, M4 Max o superiores).
- No cabe en GPU consumer NVIDIA: el formato es MLX, especifico de Apple Silicon; no hay version GGUF ni safetensors estandar publicada en esta ficha.
- Opciones de despliegue: MLX (`mlx-vlm`, `mlx-lm`) y Splash 1.9.1 con `--kv-format bf16` y drafter `Muse-Glimmer-1.5-30B-INT4-assistant`.
- Latencia y throughput: TTFT de 0,16-0,20 s en probes con cache caliente; decodificacion entre 96,8 y 206,1 tok/s segun el tipo de tarea, con DFlash-2 activo en M5 Ultra.
- Configuracion de muestreo recomendada (LT-01 calibrado): `temperature=0.9`, `top_p=0.95`, `top_k=64`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DERISKED-MLX-6bit (este) | 29,6B (base) | No disponible | Apache 2.0 | MLX, Apple Silicon |
| Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED | 29,6B | No disponible | Apache 2.0 | BF16, GPU/CPU |
| Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit | 29,6B | No disponible | Apache 2.0 | MLX 6-bit, Apple Silicon |
| Muse-Glimmer-1.5-30B (stock, sin DERISK) | 29,6B | No disponible | Apache 2.0 | No disponible en esta ficha |

La diferencia clave frente al checkpoint de Xylolabs es que este build incorpora las 70 matrices DWM del modelo DERISKED manteniendo el resto de pesos identicos, con una deriva KL de 0,03343 nats. Frente al BF16 upstream, reduce el espacio en disco a la mitad aproximadamente (24,69 GiB) a cambio de un aumento de perplejidad benigna de +0,09.

## Limitaciones y advertencias

- Reduccion deliberada del sesgo de rechazo: el modelo responde a prompts de seguridad tecnica, doble uso y contenido sensible (refusal R1-443 del 2,71% frente al 74,72% del stock). No debe exponerse directamente a usuarios finales sin una capa de moderacion propia.
- Riesgo de alucinacion no cuantificado en esta ficha; los benchmarks disponibles son de tareas cerradas (matematicas, codigo, refusal) y no cubren generacion abierta.
- La longitud de contexto no esta documentada en la informacion disponible.
- El checkpoint solo funciona en Apple Silicon con MLX; no hay conversion a GGUF ni a safetensors estandar publicada.
- El recuento de parametros del checkpoint cuantizado no esta verificado; el dato de 29,6B corresponde al modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin filtros de rechazo traslada al operador la responsabilidad legal y etica del despliegue.
- Los benchmarks STEM-922, Cyber-10 y R1-443 provienen del modelo BF16 upstream y no se han re-ejecutado end-to-end en este build 6-bit.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Veedy/Muse-Glimmer-1.5-30B-DERISKED-MLX-6bit
- Modelo base DERISKED: https://huggingface.co/Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED
- Checkpoint MLX-6bit de Xylolabs: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit
- Recibo de splicing: SPLICE_RECEIPT.json (referenciado en la model card, sin URL directa disponible)
- Configuracion de generacion: generation_config.json (referenciado en la model card, sin URL directa disponible)
