# saddestmartian/Muse-Glimmer-1.5-30B-NVFP4-VAL-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-VAL-Uncensored es una variante "abliterated" (sin censura) del modelo meta-models/Muse-Glimmer-1.5-30B-NVFP4, publicada por el usuario saddestmartian. El modelo base tiene 30.000 millones de parámetros y está cuantizado en NVFP4 (formato de 4 bits nativo de las GPU Blackwell), empaquetado como un bundle de ejecución propietario `.jane` para el motor Phylotic, desarrollado por el mismo autor.

Se trata de un fine-tune que aplica ortogonalización ortogonal dirigida (denominada "Oblique Ridge-LDA v2") sobre 18 capas `attn.o_proj` (L21–L36, L40 y L46) sin modificar ninguna capa MLP, con el objetivo de eliminar los mecanismos de rechazo o censura del modelo original. El paquete incluye además un borrador de decodificación especulativa exacta (Tree-DFlash2, TVD=0) y soporte declarado para contexto de 1 millón de tokens en 22,57 GiB de VRAM.

Es relevante ahora porque apunta a GPU Blackwell consumer (RTX 5090, sm_120a) con cuantización NVFP4 y decodificación especulativa propia, lo que lo sitúa en la tendencia de modelos de 30B optimizados para inferencia local de alta velocidad y contexto extremo. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Muse-Glimmer-1.5-30B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 30B (segun el nombre del modelo; no se especifica el desglose exacto) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1M tokens (declarado; verificado con 9/9 needles de 1K a 1M en 22,57 GiB) |
| Tipos de cuantizacion | NVFP4 (block-16, NVFP4-g16); KV cache en k8v8 o nvfp4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.jane` (JANEv001, bundle propietario de Phylotic v3; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B-NVFP4 emplea una arquitectura transformer con cuantización NVFP4 de 4 bits (bloque de 16 elementos) y fue entrenado o adaptado por meta-models. El número de tokens de entrenamiento, la composición del dataset y si se aplicó RLHF o DPO no se detallan en la información proporcionada.

La variante publicada por saddestmartian aplica una técnica de "abliteration" denominada Oblique Ridge-LDA v2 (identificador O004) que ortogonaliza los pesos de 18 capas `attn.o_proj` concretas (L21–L36, L40, L46) sin tocar ninguna capa MLP, eliminando la dirección asociada al rechazo. El paquete incluye un borrador de decodificación especulativa `Tree-DFlash2` (1,742 GiB) con verificación exacta (TVD=0) y decodificación `SAM K=63` para edición de código. La motorización en Phylotic v3 añade prefill MLP con TMA 2D de 2 términos, Global NoPE en FP16-TC (489,5 TF), batching continuo hasta c=64 y gestión de KV cache por CUDA VMM con respaldo perezoso en NVMe.

## Capacidades

- Generación de texto y razonamiento con contexto extendido de hasta 1 millón de tokens.
- Edición de código de alta velocidad mediante decodificación especulativa `SAM K=63` (1.626–2.513 t/s declarados).
- Razonamiento multi-paso y tareas de evaluación tipo MMLU-Pro, GPQA, IFEval y LiveCodeBench v6.
- Eliminación de mecanismos de rechazo (variante "uncensored") mediante ortoriginalización de pesos en capas de atención.
- Decodificación especulativa exacta con borrador Tree-DFlash2 y verificación de TVD=0.
- Soporte de batching continuo hasta 64 peticiones concurrentes (c=64).
- No se documenta soporte explícito de tool calling, function calling, visión, audio ni otros modos especiales en la información disponible.

## Casos de uso

- Atención al cliente con contexto largo: el modelo mantiene 1M de tokens en 22,57 GiB de VRAM, lo que permite conservar historiales de conversación extensos o bases documentales completas en memoria GPU sin paginación a disco.
- Edición de código en pipelines de CI/CD: con 1.626–2.513 t/s en modo SAM K=63 y 13,35K pp/s de prefill a 64K, puede integrarse en revisión automática de diffs o parcheado de ficheros con latencia baja.
- Análisis de documentos largos (informes, expedientes, código legado): el soporte de 1M de contexto verificado con needles de 1K a 1M permite consultas sobre corpus que superan el contexto de modelos de 128K.
- Despliegue local en estación de trabajo con RTX 5090 32 GB: el bundle `.jane` y el motor Phylotic permiten servir el modelo en una GPU consumer con KV cache en NVMe y arranque en 1,5 s.
- Evaluación comparativa sin censura: útil para investigadores que necesitan medir el impacto de la abliteración sobre evaluaciones como MMLU-Pro (33/42) o GPQA (33/40) frente al modelo original.
- Servicio multi-cliente de generación: con batching continuo hasta c=64 (6.253,2 t/s en peticiones cortas y 2.857,0 t/s a 64K), puede desplegarse como backend para múltiples usuarios concurrentes.
- Investigación sobre cuantización NVFP4: el paquete sirve como referencia práctica de precisión y velocidad de NVFP4 en sm_120a con protocolo de evaluación de 154 ítems.

## Benchmarks y rendimiento

Datos declarados por el autor para la variante uncensored en `--kv-mode nvfp4`, contexto 128K, T=0,6, ledger de 154 ítems:

| Benchmark | Resultado | Comparación con modelo base (stock) |
|---|---|---|
| MMLU-Pro | 33/42 (78,6%) | +1 |
| GPQA | 33/40 (82,5%) | Empate exacto |
| IFEval | 52/60 (86,7%) | No disponible el diferencial |
| LiveCodeBench v6 | 8/12 (66,7%) | Empate exacto |
| Total ledger | 126/154 (81,8%) | -2 ítems |
| Efectividad de decoding | 355,0 eff / 357,4 t/s | No disponible |

Métricas de motor declaradas en 1× RTX 5090 32 GB (sm_120a, Phylotic v3):

| Escenario | Rendimiento |
|---|---|
| Speculative decode c=1 (TVD=0) | 431–543 t/s (pico 1.332) |
| Speculative decode a 64K NVFP4 | 475 t/s |
| Speculative decode a 1M | 221–262 t/s |
| SAM K=63 (código) | 1.626–2.513 t/s |
| Decode plano T=1 | 99,7 t/s |
| Prefill 8K | 16,7K pp/s |
| Prefill 64K K8V8 | 13,35K pp/s |
| Prefill 64K NVFP4 | 12,1K pp/s |
| TTFT 64K en RAM | 18,0 ms |
| Restauración de KV en NVMe | 473,5 ms |
| Batching continuo c=8 | 890,9 t/s steady |
| Batching continuo c=64 (corto) | 6.253,2 t/s steady |
| Batching continuo c=64 (64K) | 2.857,0 t/s steady |

## Requisitos de hardware

- VRAM para inferencia: el autor declara 22,57 GiB de pico con KV cache nvfp4 a 1M de contexto (cabe en GPU de 24 GB); el tamaño del repo es 17,6 GB y los pesos NVFP4 del `.jane` son 14,597 GiB, más 1,742 GiB del borrador Tree-DFlash2.
- GPU objetivo nativa: Blackwell sm_120a (RTX 5090 32 GB, según los datos del autor). No hay información sobre compatibilidad con arquitecturas anteriores.
- Opciones de despliegue: exclusivamente el motor Phylotic v3 del autor (`phylotic pull` y `phylotic run`); no hay pesos en safetensors ni GGUF, por lo que no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI.
- Ahorro con CUDA VMM (KV perezoso): -7,41 GiB en k8v8 y -3,69 GiB en nvfp4 en reposo.
- Arranque en NVMe: 1,53–1,56 s.
- Latencia: TTFT cálido de 18 ms a 64K en RAM; restauración de KV en NVMe 473,5 ms.
- Throughput: hasta 543 t/s por petición en c=1 con decodificación especulativa; hasta 6.253 t/s en batching c=64 en contextos cortos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-VAL-Uncensored (este) | 30B | 1M | NVFP4 (`.jane`) | Apache 2.0 | HF (saddestmartian), requiere Phylotic |
| Muse-Glimmer-1.5-30B-NVFP4 (base) | 30B | No disponible | NVFP4 | Apache 2.0 | HF (meta-models) |
| Muse-Glimmer-1.5-30B-NVFP4-assistant | No disponible | No disponible | NVFP4 | Apache 2.0 | HF (meta-models) |
| Otros modelos de 30B similares | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos numéricos disponible es frente al modelo base (ver sección de benchmarks); no se han proporcionado métricas de terceros.

## Limitaciones y advertencias

- La variante "uncensored" elimina deliberadamente los mecanismos de rechazo mediante abliteración; puede producir contenido sensible, sesgado o inapropiado en ausencia de filtros externos.
- La ligera degradación frente al modelo base en el ledger de 154 ítems (-2 ítems, 81,8%) sugiere un compromiso entre seguridad y calidad.
- Riesgo de alucinación no cuantificado en la información disponible; no se han publicado evaluaciones específicas de factualidad.
- Formato `.jane` propietario: no es interoperable con ecosistemas estándar (llama.cpp, vLLM, Ollama); requiere el motor Phylotic del autor, lo que supone dependencia de un proyecto de un único desarrollador.
- Etiquetas `sm_120a` y `blackwell`: no se declara compatibilidad con GPU NVIDIA anteriores a Blackwell; el despliegue en otras arquitecturas no está documentado.
- Idiomas soportados no disponibles; no se ha documentado cobertura lingüística.
- El modelo fue creado el 21 de diciembre de 2026 y actualizado el 24 de diciembre de 2026; sin descargas ni likes registrados, la validación externa es nula.
- La licencia Apache 2.0 se hereda del modelo base; debe verificarse la procedencia del modelo base `meta-models/Muse-Glimmer-1.5-30B-NVFP4` antes de uso comercial, ya que no se ha podido confirmar en fuentes independientes.
- Los benchmarks reportados (33/42, 33/40, 52/60, 8/12) son de autor y con protocolo propio; no equivalen a resultados oficiales de los benchmarks.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/saddestmartian/Muse-Glimmer-1.5-30B-NVFP4-VAL-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4 (referenciado en la model card, no verificado)
- Modelo asistente/base pairing: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant (referenciado en la model card, no verificado)
- Motor Phylotic: https://github.com/saddestmartian/phylotic
