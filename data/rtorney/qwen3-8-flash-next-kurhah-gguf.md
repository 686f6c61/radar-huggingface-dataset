# RTorney/Qwen3.8-Flash-Next-Kurhah-GGUF

## Resumen

Qwen3.8-Flash-Next-Kurhah-GGUF es un conjunto de cuantizaciones GGUF de alta precisión del modelo Qwen/Qwen3.8-Flash-Next, un modelo de arquitectura MoE (mixture of experts) con 176.943.899.520 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token. Lo desarrolla Ruben Torney (RTorney) bajo el paraguas de Kurhah Local AI R&D, y su propósito es hacer viable la ejecución local del modelo base en GPUs de consumo de 24 GB y en configuraciones de 48 GB.

La relevancia de esta ficha radica en que el cuantizador no aplica poda de expertos: mantiene los 512 de 512 expertos intactos (0 % pruned), lo que preserva la distribución completa de enrutamiento del MoE original. Las cuantizaciones se generan directamente desde el checkpoint BF16 oficial, no desde versiones intermedias, lo que reduce la deriva acumulada respecto al profesor.

El modelo base emplea una arquitectura etiquetada como `qwen4exp` por el propio autor, con soporte en `llama.cpp` y una innovación operativa destacable: la separación entre pesos residentes en VRAM y pesos PLE (probablemente capas de embedding/experto) leídos de forma perezosa desde RAM o almacenamiento flash mediante `TENSOR_READ_LAZY`. Esto permite que un modelo de casi 177 000 millones de parámetros funcione con 21,74 GiB de VRAM residente en una sola RTX 3090 o RTX 4090. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (etiqueta `qwen4exp` en llama.cpp) |
| Parámetros totales | 176.943.899.520 |
| Parámetros activos | ~3 000 millones (dato de la model card) |
| Longitud de contexto | 32 768 tokens recomendados en 24 GB; 65 536 tokens en configuración 48 GB (según quickstart) |
| Tipos de cuantización | IQ1_S (24G), IQ3 (48G legacy), V2-PV (48G flagship); KV cache F16 o Q8_0; PLE en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors como formato del modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 176 943 899 520 parámetros totales y aproximadamente 3 000 millones activos por token, lo que sitúa la ratio de activación en torno al 1,7 %. El cuantizador conserva la totalidad de los 512 expertos (0 % pruned) en todas las variantes publicadas, decisión que contrasta con las cuantizaciones tipo `UD-IQ1_S` de terceros, que sí podan expertos y obtienen peor divergencia KL. La arquitectura se identifica en `llama.cpp` con la etiqueta `qwen4exp`, y el autor exige una build reciente de `llama.cpp` con soporte para dicha arquitectura.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovación técnica documentada por el cuantizador es la estrategia PLE (`TENSOR_READ_LAZY`), que mantiene en VRAM solo una fracción residente del modelo (21,74 GiB en la variante 24G, 43,64 GiB en la 48G-V2) y lee el resto de pesos bajo demanda desde RAM o almacenamiento, con cuantización Q4_0 para esos tensores. Adicionalmente, el autor reporta que la variante 48G-V2-PV logra un KLD un 22,2 % inferior al de `UD-IQ1_S` (0,2658 frente a 0,3418) y una perplejidad equiparable a `UD-IQ2_XS` (4,5166 frente a 4,5148) con menor VRAM residente (43,64 GiB frente a 43,80 GiB).

## Capacidades

- Generación de texto y razonamiento de propósito general, heredadas del modelo base Qwen3.8-Flash-Next.
- Ejecución local en GPUs de consumo gracias a la cuantización GGUF y a la carga perezosa de pesos PLE.
- Inferencia con atención flash (`-fa 1`) y KV cache cuantizada (F16 o Q8_0) para ampliar el contexto efectivo.
- Soporte de contexto largo: hasta 32 768 tokens en 24 GB y 65 536 tokens en 48 GB según la configuración recomendada.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue como servidor HTTP mediante `llama-server`.
- Capacidades específicas del modelo base (tool calling, agentes, multilingüismo, visión o modo thinking): no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en estación de trabajo local: con 32 768 tokens de contexto y tool calling (si el modelo base lo soporta), se puede integrar en editores como Continue o en pipelines de CI/CD para revisión de parches, siempre que se acepte la latencia de `tg128` en torno a 90 tok/s en una RTX 3090.
- Procesamiento de documentos largos en una sola GPU de 24 GB: la variante 24G-IQ1S-PV permite analizar contratos, informes o expedientes de hasta 32 000 tokens sin salir del equipo, algo imposible con modelos densos de tamaño equivalente.
- Servidor de inferencia para un equipo pequeño: `llama-server` con la variante 48G-V2-PV ofrece 65 536 tokens de contexto en 2× RTX 3090 o una A6000, suficiente para atender a varios usuarios concurrentes con un throughput de prefill superior a 1 700 tok/s (`pp512`).
- Investigación en eficiencia de MoE: la conservación del 100 % de los expertos y los datos de KLD y perplejidad permiten estudiar el impacto de la cuantización sin el confusor de la poda de expertos.
- Evaluación de cuantizaciones en hardware de consumo: los benchmarks de `llama-bench` publicados a distintas profundidades de contexto (d=0 a d=32 768) sirven como referencia reproducible para comparar configuraciones de KV cache y atención flash.
- Prototipado de agentes con contexto largo: la combinación de 65 536 tokens y compatibilidad con endpoints permite construir bucles multi-paso con historial extenso en hardware de 48 GB, sin depender de APIs externas.
- Despliegue educativo o de demostración: el tamaño del repo (209,5 GB) y la licencia Apache 2.0 facilitan su uso en cursos y talleres sobre cuantización y despliegue local de MoE.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. La referencia del profesor (BF16 oficial) es PPL = 4,6756 en blind 100-chunk (51 200 tokens).

| Variante | VRAM residente | KLD (blind 100ch) | Top-1 | Top-5 | PPL (blind) |
|---|---:|---:|---:|---:|---:|
| 48G-V2-PV | 43,64 GiB | 0,2658 | 82,79 % | 97,76 % | 4,5166 |
| 48G-IQ3-PV (legacy) | 43,6 GiB | 0,3438 | no disponible | no disponible | no disponible |
| 24G-IQ1S-PV | 21,74 GiB | no disponible | no disponible | no disponible | no disponible |
| Referencia BF16 | no disponible | — | — | — | 4,6756 |

Rendimiento en una RTX 3090 de 24 GB con límite de potencia a 280 W, `llama-bench -ngl 999 -fa 1`, 100 % residente en VRAM (0 % de offload de MoE):

| Profundidad de contexto | KV cache | pp512 (tok/s) | pp2048 (tok/s) | tg128 (tok/s) |
|---:|---|---:|---:|---:|
| d=0 | F16 | 1 784,8 | 2 129,8 | 94,11 |
| d=4 096 | F16 | 1 879,7 | 1 981,2 | 90,67 |
| d=8 192 | F16 | 1 776,9 | 1 866,7 | 90,04 |
| d=16 384 | F16 | 1 436,2 | 1 660,8 | 88,47 |
| d=32 768 | Q8_0 | 1 746,3 | 1 805,4 | 66,44 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM residente: 21,74 GiB para la variante 24G-IQ1S-PV; 43,64 GiB para la variante 48G-V2-PV.
- VRAM adicional para pesos PLE: 26,82 GiB en Q4_0, leídos de forma perezosa desde RAM o almacenamiento flash (`TENSOR_READ_LAZY`).
- GPU de 24 GB: RTX 3090, RTX 4090 (una sola unidad, con contexto de 32 768 tokens y KV cache Q8_0).
- GPU de 48 GB: 2× RTX 3090, A6000, L40S (contexto de 65 536 tokens).
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 de 24 GB con la variante 24G-IQ1S-PV.
- Opciones de despliegue: `llama.cpp` (build reciente con soporte `qwen4exp`), `llama-server` para endpoints HTTP. No se documenta compatibilidad con vLLM, TGI, Ollama ni otros motores en la información disponible.
- Latencia y throughput medidos: `tg128` entre 66,44 y 94,11 tok/s según profundidad de contexto; `pp512` entre 1 436,2 y 1 879,7 tok/s; `pp2048` entre 1 660,8 y 2 129,8 tok/s en RTX 3090 a 280 W.
- Almacenamiento: el repo ocupa 209,5 GB; conviene tener los pesos PLE en SSD para no degradar la latencia de lectura perezosa.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | KLD / PPL (blind 100ch) | VRAM residente | Licencia |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Kurhah 48G-V2-PV | 176,94 B / ~3 B | 65 536 | 0,2658 / 4,5166 | 43,64 GiB | Apache 2.0 |
| Qwen3.8-Flash-Next UD-IQ1_S (referencia citada) | 176,94 B / ~3 B | no disponible | 0,3418 / no disponible | no disponible | Apache 2.0 (base) |
| Qwen3.8-Flash-Next UD-IQ2_XS (referencia citada) | 176,94 B / ~3 B | no disponible | no disponible / 4,5148 | 43,80 GiB | Apache 2.0 (base) |
| Qwen3.8-Flash-Next-Kurhah 24G-IQ1S-PV | 176,94 B / ~3 B | 32 768 | no disponible | 21,74 GiB | Apache 2.0 |

Las cuantizaciones `UD-*` corresponden a una familia de terceros citada por el autor; no se dispone de sus parámetros de contexto, licencia ni disponibilidad más allá de los datos de KLD y perplejidad referenciados. No se han identificado en la información disponible otros modelos comparables de la misma categoría (MoE de ~177 B con ~3 B activos).

## Limitaciones y advertencias

- Modelo recién publicado (creado el 2026-12-04) con 0 descargas y 0 likes: no hay validación independiente de los benchmarks reportados por el autor.
- La variante 24G-IQ1S-PV no incluye métricas de calidad (KLD, Top-1, Top-5, PPL) en la model card; solo se documentan para la 48G-V2-PV y la 48G-IQ3-PV.
- La carga perezosa de pesos PLE introduce dependencia del ancho de banda de RAM y del almacenamiento; en discos lentos o con poca RAM la latencia de generación puede degradarse de forma significativa.
- Requiere una build de `llama.cpp` con soporte explícito de la arquitectura `qwen4exp`; versiones sin ese soporte no cargarán el modelo.
- El repo ocupa 209,5 GB, lo que exige planificación de almacenamiento incluso si solo se descarga una variante.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni capacidades específicas del modelo base (tool calling, agentes, visión, modo thinking).
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen/Qwen3.8-Flash-Next antes de un uso comercial en producción.
- Los benchmarks de rendimiento se han medido en una única RTX 3090 con límite de potencia a 280 W; el rendimiento en otras GPU puede diferir.
- La cuantización IQ1_S implica una precisión muy baja en parte de los tensores; para tareas sensibles a la fidelidad numérica se recomienda la variante 48G-V2-PV o el modelo base en BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RTorney/Qwen3.8-Flash-Next-Kurhah-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Perfil del autor: https://huggingface.co/RTorney
- Gráfico de benchmarks referenciado en la model card: `assets/benchmarks.svg` (ruta relativa dentro del repositorio)
