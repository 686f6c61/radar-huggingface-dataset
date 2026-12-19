# ZeroYeanyi/Qwen4-HOPE-P37.5-Uncensored-Basalt-NVFP4

## Resumen

Qwen4-HOPE-P37.5-Uncensored-Basalt-NVFP4 es un paquete de pesos cuantizados en formato NVFP4 para el motor de inferencia Basalt, derivado de `aadeshdev/Qwen4-35B-A3B-HOPE` (una variante podada a 160 expertos enrutados por capa del modelo Qwen4-35B-A3B) sobre la que se ha fusionado un LoRA de atencion "uncensored" procedente de `benthecarman/Qwen4-35B-A3B-uncensored`. El autor del paquete es ZeroYeanyi y el resultado es un unico fichero `.basalt` de 35,90 GiB que integra pesos, tokenizer, chat template, PLE en Q8_0, vision y bloque MTP.

El modelo mantiene la arquitectura MoE del backbone HOPE P37.5 con 160 expertos enrutados por capa y 8 activos, pero sustituye las 100 proyecciones de atencion/GDN por las del LoRA fusionado (r=32, alpha=32, scaling=1.0). El interes practico reside en que demuestra que es posible ejecutar un MoE de ~35B parametros totales en GPUs consumer Blackwell (sm_120) de 8-12 GB de VRAM mediante cuantizacion NVFP4, cache de expertos y decodificacion especulativa con MTP, a costa de leer expertos desde SSD cuando la memoria es insuficiente.

Es relevante ahora porque ilustra el estado del arte en despliegue local de MoE de gran tamano con cuantizacion de 4 bits nativa de Blackwell, y porque publica mediciones reales de rendimiento en hardware consumer (RTX 5070 Ti Laptop 12 GB y RTX 5060 Laptop 8 GB), incluyendo el comportamiento de degradacion del motor cuando no caben todos los expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B con backbone HOPE P37.5, 160 expertos enrutados por capa, 8 activos) |
| Parametros totales | ~35B (denominacion del modelo base: Qwen4-35B-A3B) |
| Parametros activos | ~3B (denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 131072 tokens en las pruebas publicadas; el motor admite 262K, 512K y 1M segun la tabla de observaciones |
| Tipos de cuantizacion | NVFP4 (formato Basalt); PLE en Q8_0; KV cache en int8 o nvfp4 |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (paquete unico propietario del motor Basalt); el base model esta en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture-of-Experts derivado de Qwen4-35B-A3B. El backbone HOPE P37.5 poda los expertos enrutados de 256 a 160 por capa manteniendo 8 activos, lo que reduce el tamano del checkpoint sin tocar las capas de atencion. Sobre esa base se fusiona un LoRA de atencion de `benthecarman/Qwen4-35B-A3B-uncensored` con rango 32, alpha 32 y scaling 1.0, aplicado a 100 modulos de proyeccion de atencion y GDN. La fusion se realiza con `W + scaling · (B @ A)` promoviendo A y B a float64, acumulando en float64 y haciendo un unico redondeo RNE en la frontera double→bf16. Los tensores no afectados (expertos, router, PLE, vision, lm_head y bloque MTP de 256 expertos) se copian byte a byte sin modificacion.

El paquete incluye el bloque MTP (Multi-Token Prediction) de 256 expertos, que actua como cabeza de decodificacion especulativa: con `--spec 8` se observan tasas de aceptacion del 54-63% y ganancias de ~20% en decode (121 → 144 tok/s a 16K de contexto). El motor Basalt gestiona los expertos con una cache configurable (`--expert-cache auto` o fija) y, cuando el modelo no cabe en VRAM+RAM, degrada a lectura de expertos desde SSD en lugar de fallar. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en chino e ingles con modo de razonamiento configurable (`--reasoning-effort high`, presupuesto de pensamiento de 16000 tokens).
- Razonamiento matematico: 97-99% en GSM8K (100 muestras).
- Seguimiento de instrucciones: 71,0% prompt-level y 79,1% inst-level en IFEval (loose, 100 muestras).
- Conocimiento en chino: 82,1% en C-Eval (3 subconjuntos, 56 preguntas).
- Capacidad de vision integrada en el paquete (se puede desactivar con `--vision off`).
- Decodificacion especulativa mediante el bloque MTP incluido.
- Contexto largo verificado hasta 88.911 tokens de entrada sin OOM en una GPU de 8 GB.
- El LoRA "uncensored" reduce la tendencia de rechazo del modelo base, aunque el autor advierte que la propension a rechazar depende del backbone y no se ha medido con XSTest.
- No hay informacion disponible sobre soporte de tool calling, function calling o uso como agente multi-paso.

## Casos de uso

- Despliegue local en GPU consumer Blackwell: el paquete esta pensado para ejecutarse en RTX 50 series (sm_120) con 8-12 GB de VRAM. En una RTX 5070 Ti Laptop 12 GB alcanza 144 tok/s con MTP a 16K de contexto, lo que permite uso interactivo en estacion de trabajo sin servidor dedicado.
- Razonamiento matematico asistido: con 97-99% en GSM8K y modo de razonamiento con presupuesto de 16000 tokens, es adecuado para resolver problemas aritmeticos de varios pasos en un entorno local con datos sensibles.
- Procesamiento de documentos largos en chino e ingles: el contexto de 131K tokens (y hasta 1M segun las observaciones del motor) permite resumir o extraer informacion de contratos, informes o articulos extensos sin trocear.
- Generacion de texto sin filtros editoriales: el LoRA uncensored lo hace util para investigacion sobre sesgos, red teaming y evaluacion de mecanismos de rechazo, donde se necesita un modelo que no decline peticiones por defecto.
- Prototipado de pipelines de inferencia MoE: al publicar el script de fusion `tools/merge_lora.py`, el generador de perfiles `tools/gen_profile.py` y manifiestos de merge, sirve como referencia reproducible para estudiar fusion de LoRA sobre MoE cuantizados.
- Evaluacion comparativa de poda de expertos: la comparacion 160 vs 256 expertos (97% vs 98% en GSM8K) lo convierte en un caso de estudio para medir el impacto de reducir el numero de expertos enrutados.
- Servicio de chat multilingue zh/en en entornos con VRAM limitada: con KV int8 y `--max-running 1` funciona en 6,9 GiB de VRAM estables en una RTX 5060 Laptop de 8 GB, aunque a 18-37 tok/s.

## Benchmarks y rendimiento

| Test | HOPE P37.5 Uncensored (160 expertos) | Original 256 expertos Uncensored |
|---|---|---|
| GSM8K | 97% (100 muestras; 99% en repeticion) | 98% (100 muestras) |
| IFEval (prompt / inst, loose) | 71,0% / 79,1% (100 muestras) | no disponible |
| C-Eval (3 subconjuntos) | 82,1% (56 preguntas, 46 correctas) | no disponible |

Rendimiento medido en RTX 5070 Ti Laptop 12 GB (Basalt v0.7.1, contexto 131072, KV int8, `--max-running 1`, `--spec 8`):

| Metrica | Valor |
|---|---|
| Carga | 13,3 GiB (cuda0 9,2 + RAM 4,1), 7,6 s |
| KV cache (131072, int8) | 0,3 / 1,7 GiB |
| Decode a 16K ctx sin especulacion | 121 tok/s |
| Decode a 16K ctx con MTP | 144 tok/s (aceptacion 63%, dl=2,0) |
| Decode a 131072 ctx con MTP | 135 tok/s (aceptacion 54%, acierto de expertos 95,7%) |

Rendimiento en RTX 5060 Laptop 8 GB / 15,7 GiB RAM (KV int8, `--expert-cache auto --spec 8`):

| Contexto | Arranca | Carga (s) | Decode (tok/s) | Prefill (tok/s) | VRAM (GiB) | RAM (GiB) |
|---|---|---|---|---|---|---|
| 8192 | si | 4,2 | 18,6 | 2358 | 6,9 | 13,7 |
| 16384 | si | 1,0 | 24,3 | 2578 | 6,9 | 13,6 |
| 32768 | si | 0,5 | 25,4 | 1622 | 6,9 | 12,9 |
| 65536 | si | 1,0 | 37,2 | 2479 | 6,9 | 12,4 |
| 131072 | si | 6,6 | 33,0 | 2997 | 6,9 | 12,7 |

No se han publicado resultados de MMLU-Pro, BFCL-v4, LiveCodeBench, LongBench v2 ni XSTest en la informacion disponible.

## Requisitos de hardware

- GPU Blackwell (sm_120, RTX 50 series) obligatoria para ejecutar el formato NVFP4.
- VRAM minima observada: 8 GB (RTX 5060 Laptop, 6,9 GiB de VRAM estables con degradacion a SSD). Recomendado 12 GB o mas (RTX 5070 Ti Laptop usa 9,2 GiB en cuda0).
- Memoria RAM: 16 GB es el minimo practico; con 15,7 GiB el motor lee 5,6 GiB de expertos desde SSD y el decode cae a 18-37 tok/s. Con 32 GB o mas se evita el cuello de botella de RAM.
- No cabe en GPUs consumer no Blackwell (RTX 30/40) ni en GPUs sin soporte NVFP4.
- Despliegue exclusivamente mediante el motor Basalt (`basalt serve`), con opciones `--kv int8|nvfp4`, `--expert-cache auto`, `--ple-io direct` (obligatorio; `buffered` es rechazado), `--spec 0|8`, `--vision on|off`, `--fit-max-tokens`.
- Perfil de MTP: para activar `--spec 8` se recomienda generar `data/profiles/qwen4exp-40x160.prof` con `tools/gen_profile.py`; la version semilla sin calibrar solo garantiza el arranque.
- Throughput estimado: 121-144 tok/s en RTX 5070 Ti Laptop 12 GB; 18-37 tok/s en RTX 5060 Laptop 8 GB; prefill entre 1,6k y 3,0k tok/s en el equipo de 8 GB.
- Observaciones de parametros en la maquina de 12 GB: `--expert-cache auto` da 91,4% de acierto y 156,1 tok/s; cache fija de 80/120/160 expertos baja el acierto al 9-15% y el decode a 87-91 tok/s; KV nvfp4 reduce el prefill a 3499 tok/s frente a 4665 con int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-HOPE-P37.5-Uncensored-Basalt-NVFP4 | ~35B totales / ~3B activos (160 expertos) | 131K (hasta 1M segun observaciones) | 97% | Apache-2.0 | `.basalt` NVFP4 |
| Qwen4-35B-A3B Uncensored NVFP4 (256 expertos, original) | ~35B totales / ~3B activos (256 expertos) | no disponible | 98% | Apache-2.0 (heredada) | `.basalt` NVFP4 |
| aadeshdev/Qwen4-35B-A3B-HOPE (base sin LoRA) | ~35B totales / ~3B activos (160 expertos) | no disponible | no disponible | Apache-2.0 | safetensors BF16 / P37.5 |
| Qwen/Qwen4-35B-A3B (upstream) | ~35B totales / ~3B activos | no disponible | no disponible | Apache-2.0 | safetensors |

La diferencia principal frente al paquete de 256 expertos es la poda de expertos (160 vs 256), que cuesta un punto en GSM8K (97% vs 98%) a cambio de un checkpoint mas pequeno y menor huella de memoria. Frente al base HOPE sin LoRA, la unica diferencia son las 100 proyecciones de atencion/GDN fusionadas.

## Limitaciones y advertencias

- Requiere GPU Blackwell (sm_120) y al menos 12 GB de VRAM segun el autor; con 8 GB funciona pero degradado (18-37 tok/s).
- El rendimiento depende criticamente de la RAM: con 16 GB el motor lee expertos desde SSD y el decode cae a una quinta o cuarta parte.
- El LoRA uncensored reduce los rechazos pero no los elimina de forma garantizada; la propension a rechazar depende del backbone y no se ha medido con XSTest.
- Solo se han evaluado GSM8K, IFEval y C-Eval con muestras pequenas (56-100 elementos); MMLU-Pro, BFCL-v4, LiveCodeBench, LongBench v2 y XSTest no estan medidos.
- El LoRA se entreno sobre `Qwen/Qwen4-35B-A3B` y se fusiona sobre HOPE P37.5; el autor valida que las 100 proyecciones de atencion no fueron tocadas por la poda, pero no hay evaluacion independiente de esa suposicion.
- Los 160 expertos usan el router generico de Basalt, con rendimiento ligeramente inferior a la ruta fusionada.
- El modelo base solo declara soporte de chino e ingles; el rendimiento en castellano no esta documentado.
- El formato `.basalt` es propietario del motor Basalt: no se puede cargar en vLLM, llama.cpp, Ollama ni TGI.
- El perfil MTP sin calibrar (`qwen4exp-40x160.prof` semilla) solo garantiza el arranque, no el orden optimo de cache.
- El paquete es una conversion de formato y fusion de LoRA; no implica aval de los autores upstream para usos concretos. Hay que respetar tambien los terminos del LoRA de `benthecarman`.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El rendimiento en produccion con `--max-running 1` limita la concurrencia a una peticion simultanea.

## Enlaces

- Hugging Face: https://huggingface.co/ZeroYeanyi/Qwen4-HOPE-P37.5-Uncensored-Basalt-NVFP4
- Modelo base HOPE P37.5: https://huggingface.co/aadeshdev/Qwen4-35B-A3B-HOPE
- LoRA uncensored: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Modelo upstream Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
