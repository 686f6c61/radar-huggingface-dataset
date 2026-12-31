# saddestmartian/Mistral-5-Nano-95B-EXL3-ENDER-H2-Uncensored

## Resumen

Mistral-5-Nano-95B-EXL3-ENDER-H2-Uncensored es un paquete de pesos cuantizados en formato propietario `.jane`, derivado del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (una variante fine-tuneada del ecosistema Mistral 5) a través de `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored`. El autor, saddestmartian, lo publica como variante "H2-trunk" de mayor precisión para su runtime Phylotic, orientado a GPU Blackwell (`sm_120a`).

El modelo conserva la arquitectura Mixture-of-Experts del original, con 95B parámetros totales y aproximadamente 7B activos por token (denominación A7B). La principal novedad del paquete es la combinación de cuantización EXL3 con un tronco denso y de atención a 5/6 bits por peso y expertos enrutados a 2/2.5 bpw, junto con un drafter especulativo Tree-DFlash2 de 5 capas en NVFP4 afinado on-policy. La card declara soporte de contexto GPU-residente de 512K (K8V8) y 1M (K4V4).

Su relevancia radica en que demuestra un flujo de despliegue extremo en una única RTX 5090 de 32 GB para un MoE de 95B, con decodificación especulativa exacta, checkpoints de prefijo en VRAM O(1) y batching continuo. No obstante, el repositorio no incluye resultados de benchmarks propios y las capacidades de "uncensored" conllevan advertencias relevantes de gobernanza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) denso + expertos enrutados; tronco y atención en EXL3 `mul1`; drafter especulativo Tree-DFlash2 de 5 capas en NVFP4 |
| Parametros totales | 95B (según la denominación 95B del modelo base; valor exacto no disponible) |
| Parametros activos | ~7B (denominación A7B) |
| Longitud de contexto | 512K con cache K8V8 y 1M con cache K4V4, GPU-residente |
| Tipos de cuantizacion | EXL3 (`mul1`): tronco/atención a 5.0/6.0 bpw; expertos enrutados a 2.0/2.5 bpw; drafter en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`) |
| Formato de pesos | `.jane` (`JANEv001`), más `tokenizer.json` (Hugging Face); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un MoE derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, sobre el que se aplicó un procedimiento de "uncensoring" vía `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` y posteriormente cuantización EXL3 con reempaquetado cero para Blackwell `sm_120a`. La variante H2-trunk incrementa la precisión del tronco y de la atención a 5/6 bpw respecto al paquete por defecto de 2.12 bpw, a costa de unos 1.15 GiB adicionales por paso de atención y aproximadamente un 10% menos de velocidad de decodificación.

El despliegue se acompaña de un drafter especulativo de 5 capas NVFP4 afinado on-policy denominado Tree-DFlash2 con B=8 y predicción exacta (`TVD=0`). A esto se suman batching continuo (`c=2..64`), checkpoints de prefijo en VRAM de orden O(1) para rangos de 256K a 1M y una aceleración de edición de código SAM K=63. La información disponible no detalla volumen de tokens de entrenamiento, composición del dataset ni si se empleó RLHF o DPO. Las etiquetas `phylotic`, `jane`, `blackwell`, `sm_120a`, `exl3`, `dflash2`, `uncensored` y `1m-context` describen el runtime y las características técnicas.

## Capacidades

- Generación de texto y razonamiento en contextos muy largos (hasta 512K/1M declarados).
- Edición y generación de código con aceleración específicaSAM K=63.
- Decodificación especulativa exacta mediante drafter Tree-DFlash2 integrado.
- Batching continuo para servir a múltiples peticiones concurrentes (`c=2..64`).
- Checkpoints de prefijo en VRAM para reanudar contextos largos sin recomputar.
- Comportamiento "uncensored", orientado a reducir rechazos en consultas sensibles.
- Soporte multilingüe: no disponible (la card no enumera idiomas).
- Tool calling / function calling: no disponible (no documentado en la card).
- Capacidades de visión y audio: no disponible / no documentado.

## Casos de uso

- Atención al cliente de largo alcance con memoria persistente: los checkpoints de prefijo O(1) permiten reanudar conversaciones de hasta 512K o 1M tokens con el contexto de atención ya calculado, evitando latencia en el primer token.
- Asistencia de programación en editors/CI: la edición SAM K=63 y el formato EXL3 sobre una única GPU de 32 GB permiten servir un MoE de 95B en entornos de desarrollo sin provoked clustering.
- Razonamiento sobre corpus extensos (codebases, contratos, logs): la ventana de 1M tokens en K4V4 hace viable analizar documentos largos en una sola pasada.
- Despliegue en una RTX 5090 de 32 GB para laboratorios e investigación: el paquete ocupa 26.4 GiB de tronco más 0.8 GiB de drafter, encajando con el runtime Phylotic.
- Servicio multi-usuario con batching continuo: el diseño de batching `c=2..64` admite servidores locales con concurrencia moderada.
- Aplicaciones que requieren menor tasa de rechazo en contenidos sensibles: el procedimiento "uncensored" reduce filtros que bloquean consultas legítimas en dominios como seguridad ofensiva o derechos.
- Evaluación comparativa de cuantizaciones: sirve para medir el compromiso precisión–velocidad frente al paquete de 2.12 bpw.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos de esta variante H2-trunk en la información disponible. La card sí reporta resultados del paquete hermano `Mistral-5-Nano-95B-EXL3-ENDER-Uncensored` (2.12 bpw) sobre un conjunto de 154 ítems a K8V8, 68K y T=0.6:

| Benchmark | Resultado (paquete 2.12 bpw hermano) |
|---|---|
| Conjunto completo (154 ítems) | 135/154 (87.7%), 0 capped |
| MMLU-Pro | 32/42 |
| GPQA | 34/40 |
| IFEval | 58/60 |
| LCB v6 | 11/12 (101/114 en total) |

Para la variante H2-trunk el autor indica que la ejecución equivalente está "tracked separately", por lo que no hay datos que mostrar. No inventar cifras: estos resultados corresponden al paquete no H2 y no deben atribuirse a esta versión.

Notas de rendimiento declaradas (1× RTX 5090 32 GB, Phylotic v3.3):

| Métrica | Paquete default 2.12 bpw | H2-trunk (este) |
|---|---|---|
| Velocidad | 667 t/s | ~10% más lento |
| Tamaño de tronco | 25.26 GiB | 26.405 GiB |

## Requisitos de hardware

- VRAM estimada: ~26.4 GiB de tronco + ~0.8 GiB de drafter + tokenizer. Operativamente el conjunto cabe en 32 GB con margen (los datos verificados son de una RTX 5090 de 32 GB con `sm_120a`).
- GPU recomendadas: RTX 5090 (32 GB) para uso verificado; GPUs Blackwell con capacidad `sm_120a` (compatibilidad limitada fuera de Blackwell según la card). Otras GPUs (A100/H100) no están documentadas para este formato `.jane` específico.
- ¿Cabe en consumer GPU? Sí, en `RTX 5090` de 32 GB según los datos del autor. Otras GPUs consumistas con menos VRAM no están verificadas.
- Opciones de despliegue: exclusivamente el runtime Phylotic (`phylotic pull`, `phylotic run`); los formatos vLLM, llama.cpp, Ollama, TGI y GGUF no están documentados para este paquete.
- Contexto GPU-residente: 512K con cache K8V8 y 1M con K4V4.
- Latencia y throughput: ~10% más lento que el paquete default (que alcanza 667 t/s según el autor); valor exacto no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| H2-trunk (este) | 95B (A7B MoE) | 512K/1M | No documentado | Mistral 5 Ecosystem Open-Weight | HF `saddestmartian/...` | +1.15 GiB tronco, ~10% más lento |
| Mistral-5-Nano-95B-EXL3-ENDER-Uncensored (2.12 bpw) | 95B (A7B MoE) | 512K/1M | 135/154 (87.7%) | Mistral 5 Ecosystem Open-Weight | HF `saddestmartian/...` | Paquete hermano default, 667 t/s, 25.26 GiB |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B (A7B MoE) | No disponible | No disponible | Mistral (base) | HF `mistralai/...` | Modelo base oficial no cuantizado ni "uncensored" |
| `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` | 95B (A7B MoE) | No disponible | No disponible | No disponible | HF `OpenUncensored/...` | Paso intermedio sin cuantizar |

Otros MoE comparables de 90–100B activos con contexto largo (por ejemplo, modelos de la familia Mistral con contexto extendido) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados; el procedimiento "uncensored" puede amplificar contenido sensible o sesgos en dominios delicados. No se ha publicado una evaluación de sesgos.
- Riesgo de alucinación: no cuantificado en la información disponible; el autor no publica adversarial testing más allá de los 154 ítems del paquete hermano.
- Idiomas: no se enumeran; el comportamiento multilingüe no es verificable.
- Compatibilidad: el formato `.jane`/EXL3 exige el runtime Phylotic y está optimizado para Blackwell `sm_120a`; fuera de esa combinación no hay soporte documentado.
- Licencia: la Mastral 5 Ecosystem Open-Weight License incluye cláusulas sobre Model-as-a-Service e ingresos comerciales; el uso comercial está sujeto a esas condiciones (ver `LICENSE.md` en el repo). No es una licencia completamente permisiva.
- Producción: el repositorio tiene 0 descargas y 0 likes en la fecha consultada (2026-12-30), lo que indica una validación comunitaria nula. El autor declara los resultados propios de la variante H2 como pendientes.
- Censura: el bloque de "uncensored" implica un filtrado reducido; debe evaluarse cuidadosamente antes de exponerlo a usuarios finales sin capas de moderación adicionales.
- Formato de cuantización propietario: mayor riesgo de obsolescencia y de reproducibilidad frente a formatos estándar como GGUF o safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/saddestmartian/Mistral-5-Nano-95B-EXL3-ENDER-H2-Uncensored
- Paquete hermano default: https://huggingface.co/saddestmartian/Mistral-5-Nano-95B-EXL3-ENDER-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Paso intermedio "uncensored": https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Runtime Phylotic: https://github.com/saddestmartian/phylotic
- Licencia (en el repo): LICENSE.md
