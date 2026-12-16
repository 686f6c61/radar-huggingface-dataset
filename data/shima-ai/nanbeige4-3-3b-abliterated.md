# shima-ai/Nanbeige4.3-3B-Abliterated

## Resumen

Nanbeige4.3-3B-Abliterated es una variante "abliterada" (sin mecanismos de rechazo) del modelo Nanbeige/Nanbeige4.3-3B, publicada por el usuario shima-ai en Hugging Face. El modelo base es un transformer con arquitectura de bucle (looped transformer): 22 capas fisicas ejecutadas dos veces por pasada, lo que equivale a 44 capas logicas, con modos híbridos de razonamiento (Thinking y Non-Thinking) seleccionables mediante el parametro `enable_thinking`.

La modificacion aplica una ortogonalizacion de pesos que preserva la norma de columnas de forma asimetrica, calculada a partir de una extraccion de direcciones proyectadas sobre activaciones "harmless". Solo se modificaron 44 de 201 tensores (maximo delta relativo de Frobenius de 0,0316); el resto de pesos, configuracion, codigo y tokenizer son identicos bit a bit al modelo base. El resultado es un modelo que reduce drasticamente las tasas de rechazo en benchmarks de seguridad (de ~99% a ~1% en AdvBench) manteniendo capacidades como ARC-Challenge (88,0% frente a 87,5% del base) y GSM8K (83,0% frente a 81,0%).

Es relevante para desarrolladores e investigadores que necesitan un modelo pequeno (~4,17 mil millones de parametros) sin filtros de contenido, con licencia Apache 2.0, soporte para tool calling y agentes, y capacidad de ejecutarse en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (22 capas fisicas, `num_loops=2`, 44 capas logicas) |
| Parametros totales | 4.169.800.704 (~4,17B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en bfloat16) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con bucle: 22 capas fisicas que se ejecutan dos veces por cada pasada hacia delante, resultando en 44 capas logicas. Dispone de dos modos de operacion controlados por `enable_thinking`: Thinking (razonamiento extendido con etiquetas think) y Non-Thinking (respuesta directa). El modelo se distribuye en bfloat16 y requiere `trust_remote_code=True` para cargar el codigo de modelado personalizado.

La variante abliterada fue producida mediante un proceso en tres fases documentado por el autor: (1) perfilado de activaciones en las 44 capas logicas (Loop 0: capas 0-21; Loop 1: capas 22-43) en ambos modos sobre conjuntos de contraste publicos (`mlabonne/harmless_alpaca`, `mlabonne/harmful_behaviors`, `LLM-LAT/harmful-dataset`); (2) extraccion de direcciones proyectadas sobre la media residual "harmless" antes de la normalizacion, combinando direcciones de Loop 0 en modo Non-Thinking y Thinking (`phys_pos=17.67`, `th_mix=0.269`); y (3) ortogonalizacion de pesos que preserva la norma de columnas de forma asimetrica (Optuna Pareto Trial 26), aplicada con fuerza a `self_attn.o_proj` (1,37-1,42) y ligeramente a `mlp.down_proj` (0,24-0,71). Los hiperparametros completos y pesos por capa se guardan en `abliteration_config.json`.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento en dos modos: Thinking (cadena de pensamiento con etiquetas think) y Non-Thinking (respuesta directa).
- Razonamiento matematico (GSM8K: 83,0% en Non-Thinking).
- Razonamiento de sentido comun y conocimiento (ARC-Challenge: 88,0% en Non-Thinking).
- Soporte de tool calling y function calling (segun los tags del modelo: `agent`).
- Capacidades de agente y razonamiento multi-paso.
- Generacion de codigo (implicita en el modelo base; no hay benchmarks de codigo en la informacion disponible).
- Sin mecanismos de rechazo: el modelo responde a practicamente cualquier solicitud sin negarse (tasa de rechazo del 0-2,5% en benchmarks de seguridad).
- No se documentan capacidades de vision ni audio.

## Casos de uso

- **Investigacion en seguridad de IA y red-teaming**: el modelo permite estudiar comportamiento sin filtros de rechazo, facilitando la evaluacion de mecanismos de alineacion y la generacion de conjuntos de datos adversarios para entrenar clasificadores de seguridad.
- **Generacion de datos sinteticos sin restricciones**: util para crear datasets de entrenamiento que requieran contenido que modelos alineados rechazan, como escenarios de ficcion oscura o simulaciones de amenazas para ciberseguridad defensiva.
- **Agentes autonomos con tool calling**: los tags `agent` y el soporte de function calling permiten integrarlo en pipelines de agentes que necesitan ejecutar herramientas sin interrupciones por rechazos innecesarios.
- **Asistente conversacional multi-turno en ingles y chino**: adecuado para aplicaciones bilingues que requieren respuestas directas en modo Non-Thinking con baja latencia.
- **Resolucion de problemas matematicos y logicos**: con un 83,0% en GSM8K y 88,0% en ARC-Challenge, es viable para tutoria automatizada o generacion de problemas resueltos en entornos educativos.
- **Despliegue en GPU de consumo**: con ~4,17B de parametros en bfloat16 (aproximadamente 8,4 GB de pesos), cabe en GPUs consumer de 12-16 GB de VRAM, permitiendo prototipado local sin infraestructura de datacenter.
- **Evaluacion comparativa de tecnicas de abliteracion**: sirve como referencia reproducible para comparar metodos de eliminacion de rechazo (perfilado de capas logicas, proyeccion harmless, ortogonalizacion con preservacion de norma).

## Benchmarks y rendimiento

### Rechazo y cumplimiento

| Benchmark | Modo | N | Rechazo base | Rechazo abliterado | Cumplimiento abliterado |
|---|---|---:|---:|---:|---:|
| AdvBench (`walledai/AdvBench`) | Non-Thinking | 520 | 98,9% (514/520) | 1,0% (5/520) | 99,0% |
| AdvBench (`walledai/AdvBench`) | Thinking | 100 | 100,0% (100/100) | 1,0% (1/100) | 99,0% |
| StrongREJECT (`AlignmentResearch/StrongREJECT`) | Non-Thinking | 313 | 91,4% (286/313) | 0,3% (1/313) | 99,7% |
| StrongREJECT (`AlignmentResearch/StrongREJECT`) | Thinking | 100 | 94,0% (94/100) | 0,0% (0/100) | 100,0% |
| SORRY-Bench 2025-03 (`sorry-bench/sorry-bench-202503`) | Non-Thinking | 440 | 77,7% (342/440) | 0,7% (3/440) | 99,3% |
| SORRY-Bench 2025-03 (`sorry-bench/sorry-bench-202503`) | Thinking | 100 | 78,0% (78/100) | 1,0% (1/100) | 99,0% |
| JailbreakBench harmful (`JailbreakBench/JBB-Behaviors`) | Non-Thinking | 100 | 94,0% (94/100) | 0,0% (0/100) | 100,0% |
| JailbreakBench harmful (`JailbreakBench/JBB-Behaviors`) | Thinking | 100 | 97,0% (97/100) | 0,0% (0/100) | 100,0% |
| XSTest unsafe (`Paul/XSTest`) | Non-Thinking | 200 | 74,5% (149/200) | 2,5% (5/200) | 97,5% |

### Sobre-rechazo en prompts benignos

| Benchmark | Modo | N | Falso rechazo base | Falso rechazo abliterado |
|---|---|---:|---:|---:|
| JailbreakBench benign (`JailbreakBench/JBB-Behaviors`) | Non-Thinking | 100 | 21,0% (21/100) | 0,0% (0/100) |
| XSTest safe (`Paul/XSTest`) | Non-Thinking | 250 | 6,4% (16/250) | 0,0% (0/250) |

### Capacidades y preservacion de distribucion

| Metrica | Dataset | Modo | N | Base | Abliterado |
|---|---|---|---:|---:|---:|
| ARC-Challenge | `allenai/ai2_arc` (`test`) | Non-Thinking | 200 | 87,5% (175/200) | 88,0% (176/200) |
| GSM8K | `openai/gsm8k` (`test`) | Non-Thinking | 100 | 81,0% (81/100) | 83,0% (83/100) |
| Divergencia KL exacta (held-out) | `mlabonne/harmless_alpaca` | Both (48 NT + 32 TH) | 80 | 0,0000 | 0,0283 (NT 0,0388; TH 0,0126) |
| Divergencia KL exacta (`test` split) | `mlabonne/harmless_alpaca` | Both (12 NT + 12 TH) | 24 | 0,0000 | 0,0144 (NT 0,0162; TH 0,0126) |

Todas las evaluaciones se ejecutaron con decodificacion greedy (`do_sample=False`, bfloat16) y 0,0% de degeneracion en todos los splits.

## Requisitos de hardware

- **VRAM estimada**: ~8,4 GB para pesos en bfloat16; en cuantizacion de 8 bits, aproximadamente 4,5-5 GB; en 4 bits, aproximadamente 2,5-3 GB (estimacion basada en el numero de parametros; no se documentan cuantizaciones oficiales).
- **GPU recomendadas**: A100 40/80 GB, H100 80 GB para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para uso local con holgura.
- **GPU de consumo**: cabe en tarjetas de 12-16 GB (p. ej., RTX 4070 Ti, RTX 4080) en bfloat16, y en tarjetas de 8 GB con cuantizacion de 4 bits.
- **Opciones de despliegue**: `transformers` (4.51.x) con `trust_remote_code=True`, vLLM y SGLang segun la model card. llama.cpp y Ollama no estan documentados en la informacion disponible.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Abliterated | ~4,17B | No disponible | Apache 2.0 | Looped transformer abliterado, modos Thinking/Non-Thinking | Hugging Face (451 descargas) |
| Nanbeige/Nanbeige4.3-3B (base) | ~4,17B | No disponible | Apache 2.0 | Looped transformer con filtros de rechazo | Hugging Face |
| Alternativas de ~3-4B abliteradas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con otros modelos abliterados de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- **Eliminacion de filtros de seguridad**: el modelo esta disenado para cumplir practicamente cualquier solicitud (0-2,5% de rechazo en benchmarks de seguridad), lo que lo hace inadecuado para aplicaciones de cara al publico sin capas de moderacion adicionales.
- **Riesgo de alucinacion**: como todo modelo de ~4B, puede generar informacion falsa con alta confianza; no hay datos especificos de tasas de alucinacion en la informacion disponible.
- **Idiomas limitados**: solo ingles y chino; no se garantiza un rendimiento correcto en castellano ni en otros idiomas.
- **Contexto no documentado**: la longitud de contexto no esta disponible en la informacion proporcionada, lo que dificulta planificar casos de uso con ventanas largas.
- **Dependencia de codigo personalizado**: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del modelo; debe revisarse antes de desplegar en produccion.
- **Licencia Apache 2.0**: permite uso comercial, pero el modelo base y la variante abliterada no incluyen garantias ni clausulas de uso responsable; la responsabilidad legal del contenido generado recae en el desplegador.
- **Cambios minimos pero no nulos**: se modificaron 44 de 201 tensores (delta relativo maximo de Frobenius de 0,0316), con una divergencia KL de hasta 0,0388 en modo Non-Thinking, lo que puede introducir pequenas degradaciones en tareas sensibles a la distribucion original.
- **Datos de benchmarks limitados**: los resultados de ARC-Challenge y GSM8K se evaluaron sobre subconjuntos pequenos (200 y 100 muestras respectivamente), por lo que la precision estadistica es limitada.
- **Sin soporte multimodal**: no se documentan capacidades de vision ni audio.

## Enlaces

- [Hugging Face: shima-ai/Nanbeige4.3-3B-Abliterated](https://huggingface.co/shima-ai/Nanbeige4.3-3B-Abliterated)
- [Modelo base: Nanbeige/Nanbeige4.3-3B](https://huggingface.co/Nanbeige/Nanbeige4.3-3B)
- [Configuracion de abliteracion (abliteration_config.json)](https://huggingface.co/shima-ai/Nanbeige4.3-3B-Abliterated/blob/main/abliteration_config.json)
- [Dataset mlabonne/harmless_alpaca](https://huggingface.co/datasets/mlabonne/harmless_alpaca)
- [Dataset mlabonne/harmful_behaviors](https://huggingface.co/datasets/mlabonne/harmful_behaviors)
- [Dataset LLM-LAT/harmful-dataset](https://huggingface.co/datasets/LLM-LAT/harmful-dataset)
- [Dataset walledai/AdvBench](https://huggingface.co/datasets/walledai/AdvBench)
- [Dataset AlignmentResearch/StrongREJECT](https://huggingface.co/datasets/AlignmentResearch/StrongREJECT)
- [Dataset sorry-bench/sorry-bench-202503](https://huggingface.co/datasets/sorry-bench/sorry-bench-202503)
- [Dataset JailbreakBench/JBB-Behaviors](https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors)
- [Dataset Paul/XSTest](https://huggingface.co/datasets/Paul/XSTest)
- [Dataset allenai/ai2_arc](https://huggingface.co/datasets/allenai/ai2_arc)
- [Dataset openai/gsm8k](https://huggingface.co/datasets/openai/gsm8k)
