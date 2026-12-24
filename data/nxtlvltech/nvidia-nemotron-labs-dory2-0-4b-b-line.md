# nxtlvltech/NVIDIA-Nemotron-Labs-Dory2.0-4B-B-Line

## Resumen

Dory 2.0 4B B-Line es un paquete de cuantizacion optimizado para GPUs discretas y portatiles de Intel Arc, publicado por el usuario `nxtlvltech` sobre el modelo base `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` de NVIDIA. El modelo base es un hibrido denso "looped" de 4,12 B de parametros con 14 capas de preludio, 24 x K capas recurrentes repetidas y 14 capas de coda, basado en Householder-3 Gated DeltaNet y atencion GQA Pure-NoPE con 24 cabezas de consulta y 8 de clave/valor.

El paquete B-Line redistribuye capacidad y rendimiento para ejecutar el modelo en Intel Arc Pro B70 (32 GB), B60 (24 GB), B50 (16 GB), Arc B580 (12 GB) y GPU integradas de Intel Core Ultra Panther Lake (Arc B390), mediante el runtime propio B-Line v1.5.3+ y kernels SYCL con DPAS/VNNI-2. Incluye dos cuantizaciones listas para usar (`Q8_0` y `W4_G32-Q8`), una cache KV asimetrica `int4` que permite encajar hasta 256K tokens en 6,074 GiB de VRAM total y modulos opcionales de vision y memoria factual (Engram).

Su relevancia actual reside en demostrar despliegue de contexto largo con decodificacion especulativa sin pesos adicionales (`loop_draft`) sobre hardware no-NVIDIA, alcanzando 90,1 % del ancho de banda de lectura de una Arc Pro B70 (544 GB/s) y hasta 300,8 tok/s agregados con 16 slots concurrentes. La licencia aplicada al paquete es OpenMDW 1.1, mientras que los complementos Vision-Graft y Engram se publican bajo Apache-2.0 y el tower DeepSeek-Vision-Q8 bajo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido "looped": 14 capas Prelude + 24 x K capas recurrentes (Recurrent Loops) + 14 capas Coda; Householder-3 Gated DeltaNet + atencion GQA Pure-NoPE (24Q / 8KV) |
| Parametros totales | 4,12 B (modelo base denso; 52 capas fisicas, 124 capas efectivas en bucle) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | Hasta 256K tokens con cache KV `last_loop` asimetrica en grupo-32 `int4`; si modular multilenguaje no disponible |
| Tipos de cuantizacion | `Q8_0` (4,07 GiB) y `W4_G32-Q8` (2,69 GiB, pesos int4 en dummy group-32 con activaciones Q8); cache KV en `int4` grupo-32 |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; el chat usa ChatML) |
| Licencia | OpenMDW 1.1 (paquete); Vision-Graft y Engram-L1 bajo Apache-2.0; DeepSeek-Vision-Q8 bajo MIT |
| Formato de pesos | safetensors empaquetados para el runtime B-Line (`library_name: b-line`); tamano total del repo 7,8 GB |

Complementos opcionales incluidos en el repo:

| Complemento | Tamano | Proposito | Licencia |
|---|---|---|---|
| `Vision-Graft/` | 40,15 MB | Puente de vision PostDecoderLayer V3 (OCR tecnico sintetico) | Apache-2.0 |
| `DeepSeek-Vision-Q8/` | 405,8 MiB | Torre ViT DeepSeek-V4.1 (Q8-g128) | MIT |
| `Engram-L1/` | 72,05 MiB | Injerto de memoria factual Prelude Layer-1 (opt-in, desactivado por defecto) | Apache-2.0 |

## Arquitectura y entrenamiento

El backbone de Dory 2.0 es un transformer hibrido con estado recurrente: 14 capas Prelude procesan la secuencia, despues un bloque recurrente de 24 capas se aplana K veces sobre el mismo estado (0, 92 y demas niveles de reutilizacion) y finalmente 14 capas Coda reconstruyen la salida. Cada bloque usa Householder-3 Gated DeltaNet (matriz de transicion ortogonal factorizada por productos de Householder) combinado con atencion de grupo consulta-clave pura sin posiciones (NoPE) con 24 query heads y 8 KV heads. En inferencia B-Line explota la propiedad de que las capas se repiten, lo que permite bucle K=1 o K=4 (por defecto) y una decodificacion especulativa sin pesos extra (`--dory-loop-draft`) que alcanza una tasa de aceptacion media tau de 3,66-3,75 tokens por paso.

La model card no detalla la composicion del dataset original de NVIDIA ni si hubo etapas de RLHF o DPO. La informacion disponible se centra en la fase de post-procesado de cuantizacion: `Q8_0` se valida con KL medio de 0,00078 frente a BF16 y 98,62 % de coincidencia top-1 (285/289 casos en 5 dominios), mientras que `W4_G32-Q8` con KL medio de 0,04371 y 90,31 % top-1. Los complementos de vision se entrenaron sobre 11.400 imagenes tecnicas sinteticas (23.490 pares) en vqa cerrada, sin corpus externos. El injerto Engram-L1 aplica una correccion residual (alpha=0,15, tau=0,05) verificada con ganancias de NLL en 5 de 5 pruebas retenidas (-0,112 en QA factual, -0,168 en QA de codigo y 3D-CAD).

## Capacidades

- Generacion de texto conversacional con formato ChatML y modo de razonamiento mediante etiquetas think nativas.
- Contexto largo de hasta 256K tokens con cache KV cuantizada `int4` en grupo-32, verificado con recuperacion tipo Needle-in-a-Haystack a 11K tokens.
- Decodificacion especulativa "loop-draft" sin pesos adicionales, con paridad exacta en greedy y tau medio de 3,7 tokens por paso.
- Decodificacion elastica configurable entre K=1 y K=4 (mas rapido con menor calidad en K=1, mayor calidad en K=4).
- Batching continuo multi-slot hasta C=16 peticiones concurrentes (512K de pool KV en 8,65 GiB con `Q8_0`).
- Vision tecnica experimental via injerto `Vision-Graft`: OCR de codigo (82 %), logs de terminal (76 %), tablas y facturas (48 %), diagramas de flujo UI (38 %), geometria (36 %), graficos (10 %).
- Vision general mediante torre ViT DeepSeek-V4.1 cuantizada `Q8-g128`, ejecutable en GPU (+0,41 GiB VRAM) o CPU (0,000 GiB).
- Memoria factual opcional mediante Engram-L1 (desactivada por defecto, opt-in).
- Separacion de turnos en texto puro: los turnos sin imagen no invocan el injerto de vision (0 llamadas y 0 tokens KV adicionales).

## Casos de uso

- Analisis de logs y fallos de produccion: el modelo digiere mas de 100K tokens de trazas con la cache KV `int4` y el injerto Vision-Graft permite identificar errores en capturas de consola (76 % exactitud en OCR de logs), lo que resulta practico para triaje automatico cuando no hay acceso a la fuente original.
- Revision de codigo en pipelines CI/CD: con codigos de hasta decenas de miles de tokens, el modelo reconsidera el contexto completo gracias a K=4 y modo think nativo; el injerto Vision-Graft identifica codigo en imagenes (82 %) con latencia de 0,45-0,78 s por captura en Arc Pro B70.
- Extraccion de datos de facturas y tablas en equipos portatiles: en una Arc B580 (12 GB) el paquete `W4_G32-Q8` (2,69 GiB) con Vision-Graft ocupa VRAM residual y ofrece OCR de tablas al 48 %, utilizado como primer filtro en back-office cuando el coste de un LLM grande en la nube no esta justificado.
- Agentes conversacionales multi-turno: la combinacion de 256K de contexto con C=16 slots concurrentes (300,8 tok/s agregados con `W4_G32-Q8`) permite atender un equipo pequeno de usuarios desde una sola Arc Pro B70 sin cola de espera.
- Asistencia a desarrolladores en flujos 3D-CAD: Engram-L1 reduce la NLL de respuestas en consultas de codigo y 3D-CAD en -0,168 nats, lo que mejora la precision de sugerencias sobre APIs de modelado geometrico aunque no garantiza exactitud absoluta.
- Inferencia privada on-premise en portatiles Panther Lake: el paquete `W4_G32-Q8` (2,69 GiB) cabe en los 16 GB de un Core Ultra con Arc B390 integrada, lo que permite uso offline con contexto de hasta 256K y 78-80 tok/s en modo `loop_draft`.
- Generacion de codigo con razonamiento explicable: activando las etiquetas think el modelo expone trazas intermedias que pueden auditarse antes de aceptar la sugerencia, util en entornos con requisitos de trazabilidad.

## Benchmarks y rendimiento

La model card reporta metricas verificadas en una Intel Arc Pro B70 (1 GPU, B-Line v1.5.3). No publica MMLU, HumanEval ni GSM8K.

| Metrica | Q8_0 | W4_G32-Q8 |
|---|---:|---:|
| Tamano en disco | 4,07 GiB | 2,69 GiB |
| KL medio vs BF16 | 0,00078 | 0,04371 |
| Coincidencia top-1 | 98,62 % (285/289) | 90,31 % |
| Decodificacion K=4 plana | 49,1 tok/s | 66,1 tok/s |
| K=4 con loop_draft (T=1 / greedy) | 59,5 / 63,1 tok/s (tau=3,66) | 78,5 / 80,3 tok/s (tau=3,75) |
| Decodificacion elastica K=1 | 113,0 tok/s | 150,7 tok/s |
| Prefill 4K (K=4 / K=1) | 1.027,4 / 2.502,5 tok/s | 1.042,6 / 2.547,3 tok/s |
| Concurrencia C=16 | 251,5 tok/s (16/16 OK) | 300,8 tok/s (16/16 OK) |
| Contexto maximo residente | 256K en 6,074 GiB total | 256K en cache de 7,27 GiB (C=16) |

Rendimiento del OCR tecnico sintetico (300 items no vistos): 145/300 = 48,33 % global, 36,25x por encima del azar (1,33 %) y +4,66 puntos frente a un sistema Cascade 3 de 30B. Grounding visual `VAL60` frente a `SHUF60`: 45,00 % vs 6,67 %.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,07 GiB en disco para `Q8_0` (6,07 GiB residentes con contexto 256K), 2,69 GiB en disco para `W4_G32-Q8`. Batching C=16 con `Q8_0` requiere 8,65 GiB de pool KV; con `W4_G32-Q8` 7,27 GiB. Sumando +0,41 GiB si se activa `--vision 1` en GPU.
- Concurrencia y ahorro de memoria: `--vision-cpu 1` ejecuta el injerto de vision en CPU con 0,000 GiB de VRAM adicional.
- GPUs recomendadas segun la model card: Intel Arc Pro B70 (32 GB), B60 (24 GB), B50 (16 GB), Arc B580 (12 GB) e Intel Core Ultra Panther Lake (Arc B390). No se publican datos para NVIDIA, AMD ni Apple Silicon, ya que el runtime B-Line utiliza kernels SYCL para Intel.
- Cabe en GPU de consumo: si, en Arc B580 (12 GB) y en portatiles Panther Lake con 16 GB, ademas de todas las Arc Pro/B-series de escritorio.
- Opciones de despliegue: runtime B-Line (v1.5.3+), con servidor incluido (`bline-server`) y flags `--dory-loop-draft`, `--vision`, `--vision-cpu`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: por item OCR, 0,45-0,78 s en GPU `--vision 1`; tasas de generacion y prefill arriba. Aprovechamiento de ancho de banda documentado: 90,1 % del roofline de lectura de una Arc Pro B70 (544 GB/s).
- Fault tolerance: las mediciones declaradas se realizaron con `FAULT_DELTA = 0` en pruebas live; no se documenta tolerancia a ECC o errores de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---:|---|---|---|
| NVIDIA Nemotron-Labs Dory 2.0 4B B-Line (este) | 4,12 B densos, looped | 256K con KV `int4` | OpenMDW 1.1 | Intel Arc Pro/B-series, Panther Lake | 49-80 tok/s LLM, 48,33 % OCR tecnico |
| NVIDIA Nemotron-Labs Dory 2.0 4B BF16 (base) | 4,12 B densos, looped | no disponible en la info | no disponible | Multi-GPU NVIDIA | Punto de referencia de calidad (KL 0) |
| DeepSeek-V4.1 ViT-Only Vision Tower (Q8-g128) | no disponible | no aplica (solo vision) | MIT | GPU o CPU | Tower de vision embebida como add-on |
| Cascade 3 30B (referencia citada en la model card) | aprox. 30 B | no disponible | no disponible | no disponible | 43,67 % frente a 48,33 % en OCR tecnico sintetico |

No se dispone de comparativas frente a alternativas habituales de 4B (Llama 3.2 3B, Qwen3 4B, Gemma 3 4B) en la informacion proporcionada.

## Limitaciones y advertencias

- La lista de idiomas no se declara; no hay garantia de capacidades multilingues mas alla del entrenamiento del base.
- El OCR tecnico sintetico acierta al 48,33 %, por debajo del 50 % global; aunque es 36,25x mejor que el azar, en la mayoria de casos el resultado no sera exacto. En graficos baja a 10 %.
- La vision del injerto se entreno solo con 11.400 imagenes sinteticas; en imagenes naturales o diagramas reales no vistos el acierto cae a 1/6 (16,67 %), fuera de dominio. No debe sustituir a un pipeline OCR productivo sin validacion con videos propios.
- Engram-L1 esta desactivado por defecto y es experimental; las ganancias de NLL no implican exactitud factual en produccion.
- El paquete depende de hardware Intel con soporte SYCL y del runtime B-Line v1.5.3+; en GPU NVIDIA o AMD no hay soporte demostrado.
- La licencia OpenMDW 1.1 es distinta de Apache-2.0 y MIT; las condiciones de uso comercial del peso base NVIDIA y del paquete deben verificarse respecto a los terminos del autor original.
- El uso de cuantizacion `W4_G32-Q8` introduce 0,04371 de divergencia KL y 9,7 % de perdida top-1 respecto al BF16; no recomendable para tareas sensibles a la salida exacta.
- El modelo es denso pero "looped"; el comportamiento con K=1 frente a K=4 cambia la calidad, y reducir K para acelerar pierde precision.
- No hay validacion publica de seguridad de contenido, sesgo ni tasa de alucinacion; antes de exponerlo a usuarios finales conviene envolverlo con filtros y evaluacion propia.
- No se documentan benchmarks estandar (MMLU, HumanEval, GSM8K) del modelo base en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nxtlvltech/NVIDIA-Nemotron-Labs-Dory2.0-4B-B-Line
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Runtime B-Line: https://github.com/nxtlvlyt/b-line
- Licencia OpenMDW 1.1: https://openmdw.ai/
