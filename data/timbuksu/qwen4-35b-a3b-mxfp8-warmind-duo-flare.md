# timbuksu/Qwen4-35B-A3B-MXFP8-WARMIND-DUO-FLARE

## Resumen

`timbuksu/Qwen4-35B-A3B-MXFP8-WARMIND-DUO-FLARE` es un paquete de pesos y núcleos de ejecución nativos del runtime Flare, derivado de `Qwen/Qwen4-35B-A3B`, un modelo de mezcla de expertos (MoE) multimodal de 35.000 millones de parámetros totales y 3.000 millones activos. Lo publica el usuario `timbuksu` y combina tres fuentes: un checkpoint calibrado en MXFP8 (`timbuksu/Qwen4-35B-A3B-MXFP8-Calibrated`), la variante con decodificación especulativa DFlash2 (`RadixArk/Qwen4-35B-A3B-Dflash2`) y un sidecar de activación de rango 2 para steering (`jcartu/WARMIND-Qwen4-35B-A3B-Steering-Sidecar`).

El objetivo del paquete es servir el modelo en una única GPU NVIDIA Blackwell de 96 GiB (arquitectura `SM120` / `gb202`, como la RTX PRO 6000 Blackwell) con concurrencia 32 y decodificación especulativa activada por defecto. Incluye dos ramas (`gb202` y `gb202-fast`) con distinto equilibrio entre calidad y rendimiento, y expone un parámetro de steering por petición (`steering_scale`) que permite activar o desactivar el sidecar sin reiniciar el servidor.

Su relevancia es operativa: demuestra una cadena de cuantización MXFP8 calibrada, exportación a grafos nativos del runtime Flare y serving con decodificación especulativa, con métricas de divergencia KL y de throughput medidas sobre el propio hardware. No es un modelo nuevo entrenado desde cero, sino un artefacto de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer, multimodal (image-text-to-text) |
| Parametros totales | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (aproximado, según nomenclatura A3B) |
| Longitud de contexto | No disponible en la información proporcionada (etiqueta `long-context` presente) |
| Tipos de cuantizacion | MXFP8, FP8, GPTQ; rama `gb202` en BF16 denso, rama `gb202-fast` con MXFP8 en capas densas 4-39 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y grafos nativos del runtime Flare (`flare-runtime-core`) |
| Tamano del repo | 164,7 GB |
| Pipeline | image-text-to-text (visión y texto) |
| Hardware objetivo | GPU NVIDIA Blackwell 96 GiB, `SM120` / `gb202`, TP=1 |
| Concurrencia | 32 |
| Decodificacion especulativa | DFlash2 (MTP), desactivable con `--mtp-draft-tokens 0` |
| Sidecar de steering | `warmind-qwen4-v1-steering.safetensors`, rango 2, 598,1 KiB, capas 3-39 |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE multimodal con 35B parámetros totales y aproximadamente 3B activos por token, capaz de procesar entradas de imagen y texto. La ficha no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original Qwen4-35B-A3B y no aparecen en la información disponible.

La innovación técnica de este artefacto está en el pipeline de exportación y despliegue. Sobre el checkpoint calibrado en MXFP8 se integra DFlash2, un mecanismo de decodificación especulativa con múltiples tokens de predicción (MTP) que acelera la generación. La rama `gb202` mantiene las capas densas en BF16 para maximizar calidad (KLD 0,12957, Top-1% 91,74%), mientras que `gb202-fast` cuantiza a MXFP8 las capas densas 4-39 para priorizar throughput (KLD 0,14348, Top-1% 91,05%). El sidecar WARMIND aplica vectores de steering de rango 2 sobre el residual stream en las capas 3-39, activables por petición mediante `steering_scale` en el rango [0,0, 1,0], con valor por defecto 0,0 (comportamiento stock sin modificaciones).

## Capacidades

- Generación de texto y razonamiento en modo multimodal (entrada de imagen y texto).
- Capacidad de código y matemáticas heredada del modelo base Qwen4-35B-A3B (no cuantificada en la información disponible).
- Soporte de tool calling y function calling, con evaluación específica del autor: 100,0% Top-1% en sintaxis, nombres y claves de etiquetas de tool call (1.501/1.501) y 30/30 coincidencias exactas de nombre de herramienta y claves de parámetros en generación greedy end-to-end sobre el checkpoint fuente.
- Soporte de agentes y razonamiento multi-paso, con ventana de contexto larga (etiqueta `long-context`).
- Decodificación especulativa DFlash2 activada por defecto, desactivable en el arranque.
- Steering de activación opcional por petición (`steering_scale` de 0,0 a 1,0) sobre las capas 3-39.
- Capacidades multilingües: no disponible.
- Visión: sí, pipeline image-text-to-text.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo y tool calling para consultar sistemas internos (pedidos, estado de cuenta) mediante function calling, con la ventaja de que el paquete incluye grafos de decodificación especulativa que reducen la latencia en producción.
- Agentes de automatización con herramientas: la evaluación del autor muestra 30/30 coincidencias exactas en nombre de herramienta y claves de parámetros, lo que lo hace adecuado para pipelines agénticos donde un error de sintaxis en la llamada rompe la cadena; se puede servir con concurrencia 32 en una sola GPU.
- Análisis de documentos con imagen: al ser multimodal (image-text-to-text), permite extraer información de capturas, diagramas o documentos escaneados y combinarla con texto en una misma conversación.
- Generación de código asistida en IDE o CI/CD: el soporte de tool calling y el contexto largo permiten integrarlo en flujos donde el modelo invoca herramientas de compilación, tests o búsqueda en repositorio.
- Serving de alta densidad en una sola GPU: con 35B totales y 3B activos, más cuantización MXFP8 y decodificación especulativa, es viable atender 32 peticiones concurrentes en una RTX PRO 6000 Blackwell de 96 GiB, reduciendo coste frente a despliegues multi-GPU.
- Investigación sobre steering de activaciones: el parámetro `steering_scale` permite comparar comportamiento stock frente a comportamiento con vectores de steering en la misma instancia de servidor, útil para estudiar control de estilo o de rechazos de seguridad.
- Evaluación de cuantización: las dos ramas (`gb202` y `gb202-fast`) permiten medir en producción el compromiso entre KLD/Top-1% y throughput (27.851 frente a 30.416 tok/s de prefill; 353,1 frente a 323,8 tok/s de decode con DFlash2).

## Benchmarks y rendimiento

Métricas publicadas por el autor sobre RTX PRO 6000 Blackwell (medidas sobre los checkpoints fuente sin steering y sobre los núcleos stock de `timbuksu/Qwen4-35B-A3B-MXFP8-FLARE`; el serving en vivo de los núcleos DUO y el comportamiento con `steering_scale > 0` no se han medido por separado):

| Rama / referencia | KLD ↓ | Top-1% ↑ | Prefill (~20K) | Decode c=1 (DFlash2) | Decode c=1 (sin MTP) |
|---|---|---|---|---|---|
| `gb202` (recomendada) | 0,12957 | 91,74% | 27.851 tok/s | 353,1 tok/s (razonamiento 437,5) | 151,0 tok/s |
| `gb202-fast` | 0,14348 | 91,05% | 30.416 tok/s | 323,8 tok/s (razonamiento 399,1) | 170,7 tok/s |
| `eidonix` RTN (referencia) | 0,15482 | 90,52% | 25.654 tok/s | 284,6 tok/s (razonamiento 377,7) | 166,4 tok/s |

Evaluación de tool calling frente a BF16 exacto (checkpoint fuente `bf16-dense`, 30 prompts de un solo hilo):

| Métrica | `bf16-dense` | `main` |
|---|---|---|
| Top-1% sintaxis/nombres/claves de tool call | 100,0% (1.501/1.501) | 99,87% |
| Coincidencia exacta nombre de herramienta (greedy end-to-end) | 30/30 | 28/30 |
| Coincidencia exacta claves de parámetros | 30/30 | 26/30 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el repo ocupa 164,7 GB, pero el despliegue objetivo es una única GPU NVIDIA Blackwell de 96 GiB (`gb202`, `SM120`); el tamaño en VRAM efectivo tras cargar solo la rama activa no se detalla en la información disponible.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GiB, `SM120`/`gb202`), según las pruebas del autor; no se documenta compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el runtime Flare y los grafos exportados están orientados a `gb202` y TP=1, por lo que no hay evidencia de que quepa en consumer GPU.
- Opciones de despliegue: runtime Flare (`flare run`) con grafos nativos; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 27.851–30.416 tok/s a ~20K de contexto y decode de 323,8–353,1 tok/s con DFlash2 (hasta 437,5 tok/s en modo razonamiento) en RTX PRO 6000 Blackwell.
- Almacenamiento de embeddings: opción `--embedding-table-storage ram`.
- Arranque desatendido: requiere aprobar el publicador `timbuksu` y la huella SHA-256 de su clave Ed25519 (`05eccfc726b6877c0d7fdcefacd3fb041650754753fabc00aceb1526c9cf1e09`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `timbuksu/Qwen4-35B-A3B-MXFP8-WARMIND-DUO-FLARE` | 35B totales / ~3B activos | No disponible (`long-context`) | Apache 2.0 | Hugging Face, runtime Flare | Incluye sidecar de steering y DFlash2 |
| `timbuksu/Qwen4-35B-A3B-MXFP8-FLARE` | 35B totales / ~3B activos | No disponible | Apache 2.0 | Hugging Face | Misma base sin sidecar de steering |
| `RadixArk/Qwen4-35B-A3B-Dflash2` | 35B totales / ~3B activos | No disponible | No disponible | Hugging Face | Checkpoint fuente con decodificación especulativa |
| `eidonix/Qwen4-35B-A3B-MXFP8` | 35B totales / ~3B activos | No disponible | No disponible | Hugging Face | Referencia RTN, KLD 0,15482 y Top-1% 90,52% |

## Limitaciones y advertencias

- El sidecar de steering puede reducir los rechazos de seguridad estándar y alterar el comportamiento de respuesta respecto al modelo stock; el autor recomienda dejar `steering_scale` en 0,0 para comportamiento stock o usar la variante sin sidecar.
- Las métricas de calidad y velocidad en vivo se midieron sobre los checkpoints fuente sin steering y sobre núcleos stock; el serving en vivo de los núcleos DUO y el comportamiento con `steering_scale > 0` no se han medido por separado.
- El runtime Flare exige aprobar el publicador y una huella de clave Ed25519; el arranque desatendido requiere flags `--dangerously-accept-publisher` y `--dangerously-approve-key`, lo que implica confiar en la firma del publicador.
- Compatibilidad de hardware restringida a GPU Blackwell `SM120`/`gb202` con TP=1; no hay evidencia de funcionamiento en otras arquitecturas.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplican los del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los checkpoints derivados deben cumplir sus propias condiciones; el autor no detalla restricciones adicionales.
- El repo es de gran tamaño (164,7 GB) y las descargas registradas son 0 con 1 like en el momento de la consulta, lo que indica un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-WARMIND-DUO-FLARE
- Variante sin sidecar: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-FLARE
- Checkpoint calibrado MXFP8: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-Calibrated
- Rama BF16 denso: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-Calibrated/tree/bf16-dense
- Checkpoint DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-Qwen4-35B-A3B-Steering-Sidecar
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia RTN: https://huggingface.co/eidonix/Qwen4-35B-A3B-MXFP8
