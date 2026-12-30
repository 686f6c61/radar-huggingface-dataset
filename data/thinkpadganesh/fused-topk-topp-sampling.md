# thinkpadganesh/fused-topk-topp-sampling

## Resumen
`thinkpadganesh/fused-topk-topp-sampling` no es un modelo de lenguaje, sino un repositorio de kernels Triton publicados en el Hub bajo la librería `kernels`. Su objetivo es acelerar el muestreo de tokens (top-k, top-p o nucleus, y Gumbel-Max) en la decodificación de LLM, eliminando la ordenación completa del vocabulario que requieren las implementaciones eager de PyTorch.

El kernel ofrece tres modos de ejecución: inferencia, entrenamiento y compatibilidad con `torch.compile(fullgraph=True)`, y se construye con la herramienta `kernel-factory` del autor. Según los benchmarks publicados en la model card (NVIDIA L4, bfloat16, con vaciado de L2 de 256 MB en HBM), alcanza reducciones de latencia de entre 15,4x y 20,5x frente a la ordenación completa en eager, lo que lo hace relevante para servidores de inferencia que muestrean sobre vocabularios muy grandes (Qwen3 con 152.064 tokens, Gemma con 256.000).

El repositorio cuenta con 0 descargas y 0 likes en el momento de la consulta, está etiquetado con `kernels`, `triton`, `pytorch` y `region:us`, y no proporciona información sobre licencia ni idiomas. Es un componente de infraestructura, no un modelo entrenado, por lo que muchos campos de esta ficha no aplican.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica: kernel Triton (operación de muestreo fused top-k + top-p + Gumbel-Max), no un modelo neuronal |
| Parámetros totales | No aplica (no es un modelo de pesos) |
| Parámetros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantización | No disponible; el benchmark usa `bfloat16` en el vocabulario activado |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | No disponible |
| Formato de pesos | No disponible; el repositorio usa la librería `kernels` del Hub de Hugging Face (kernel Triton + PyTorch) |

## Arquitectura y entrenamiento
Se trata de un kernel escrito en Triton, con implementaciones para tres regímenes: inferencia, entrenamiento y `torch.compile(fullgraph=True)`. La operación que implementa fusiona tres etapas de muestreo clásicas (top-k, top-p/nucleus y Gumbel-Max) en un solo kernel para evitar la ordenación completa del vocabulario (`torch.sort` sobre tensores de decenas o cientos de miles de logits, por lote).

No hay entrenamiento ni datos de entrenamiento: los benchmarks se han medido en una NVIDIA L4 con precisión `bfloat16` y con vaciado de caché L2 de 256 MB para forzar accesos a HBM (condición Cold-HBM). Los datos publicados comparan un baseline eager (`full sort`) frente a los modos Inference y Compile.

| Workload (`bfloat16`, Cold-HBM en L4) | Eager (full sort) | Inference | Compile (`fullgraph`) |
|---|---:|---:|---:|
| `qwen3_sample_B32_V152064_K64` | 3.295 ms | 0.214 ms (15.4x) | 0.214 ms (15.4x) |
| `gemma_sample_B32_V256000_K64` | 5.973 ms | 0.295 ms (20.3x) | 0.292 ms (20.5x) |

## Capacidades
- Muestreo fusionado top-k + top-p (nucleus) + Gumbel-Max en una única pasada sobre los logits.
- Compatible con `torch.compile(fullgraph=True)`, lo que facilita su integración en grafos compilados sin recompilaciones por grafos partidos.
- Funciona en modo entrenamiento además de inferencia (necesario, por ejemplo, en RLHF o destilación con muestreo durante el entrenamiento).
- Elimina la ordenación completa del vocabulario, lo cual reduce el coste O(V log V) a un coste lineal o casi lineal en el tamaño del vocabulario.
- Al no ser un modelo, no tiene capacidades lingüísticas, de visión, de tool calling ni de agentes.
- API pública no documentada en la model card: no se detalla la firma de la función ni los parámetros exactos del kernel.

## Casos de uso
- Servidores de inferencia con vocabularios grandes: sustituir `torch.topk`/`torch.sort` + top-p + Gumbel por este kernel en el bucle de decodificación de modelos como Qwen3 (152.064 tokens) o Gemma (256.000 tokens). La ganancia medida (15,4x–20,5x) se traduce en un mayor throughput por GPU sin cambios en la lógica del pipeline.
- Batching de alta concurrencia (B=32 o superior): el benchmark publicado usa B32, escenario típico de servidores con continuous batching; el ahorro de latencia por paso de decodificación crece con B.
- Integración con `torch.compile`: en modelos servidos con `fullgraph=True` el kernel evita gráficos partidos y mantiene la ganancia completa en el modo Compile (0.292 ms frente a 5.973 ms en Gemma).
- Muestreo durante entrenamiento o ajuste (RLHF, DPO con muestreo, destilación): el modo Training permite usar el mismo kernel en fases donde se generan secuencias.
- Optimización de pipelines de generación en L4 u otras GPU de inferencia: el benchmark apunta específicamente a NVIDIA L4; serviría como referencia para dimensionar latencia de muestreo por token en ese hardware.
- Evaluación comparativa de kernels: usar los workloads de la model card como suite de referencia para validar otras implementaciones Triton o alternativas en PyTorch.

## Benchmarks y rendimiento

| Workload (`bfloat16`, Cold-HBM L4) | Eager (full sort) | Inference | Compile (`fullgraph`) |
|---|---:|---:|---:|
| `qwen3_sample_B32_V152064_K64` | 3.295 ms | 0.214 ms (15.4x) | 0.214 ms (15.4x) |
| `gemma_sample_B32_V256000_K64` | 5.973 ms | 0.295 ms (20.3x) | 0.292 ms (20.5x) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, throughput con presupuesto de pila de tokens o comparación con kernels de la comunidad) en la información disponible.

## Requisitos de hardware
- Benchmark medido en NVIDIA L4 (Cold-HBM, `bfloat16`, vaciado de L2 de 256 MB).
- No se dispone de datos de consumo de memoria ni de VRAM del kernel; la memoria adicional depende de los tensores de entrada (B × V en bfloat16: aproximadamente 9,7 MB para B=32 y V=152.064, y 16,4 MB para V=256.000 solo en logits).
- No hay información sobre compatibilidad con GPU de consumidor (RTX 4090, etc.), aunque al ser un kernel Triton es esperable que funcione en GPU NVIDIA con soporte Triton; no está confirmado en la información disponible.
- Opciones de despliegue: integración vía la librería `kernels` de Hugging Face y PyTorch; no se documentan puntos de entrada para vLLM, llama.cpp, Ollama ni TGI.
- Latencia estimada por paso de muestreo según los datos publicados: 0,214 ms (Qwen3, V=152.064, B=32) y 0,292–0,295 ms (Gemma, V=256.000, B=32).
- No hay datos de latencia en otras GPU (A100, H100) ni de throughput en tokens/s.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye comparativas con otras implementaciones de muestreo fusionado (por ejemplo, kernels de terceros o implementaciones nativas de PyTorch), más allá del baseline eager `full sort` incluido en la propia tabla de benchmarks.

| Alternativa | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- No es un modelo: cualquier ficha de uso como modelo de generación de texto (MMLU, HumanEval, GSM8K, etc.) no aplica.
- Licencia no declarada en el Hub: el uso comercial está en cuestión hasta que el autor publique una licencia explícita.
- La única evidencia de rendimiento son dos workloads sobre una NVIDIA L4; no hay datos sobre H100, A100, ni sobre GPU de consumidor.
- El benchmark usa Cold-HBM con vaciado de L2; los resultados en entornos con caché caliente pueden variar, y no se publica variación ni desviación estándar.
- No se documenta la API (nombre de la función, parámetros, manejo de máscaras, cómo se aplica el filtro top-p y la escala de temperatura); la integración requiere leer el código del repositorio.
- Repositorio sin descargas ni valoraciones en el momento de la consulta, y creado el 2026-12-30: no hay evidencia de uso en producción ni mantenimiento continuado.
- El kernel depende de Triton y de la compilación compatible con `torch.compile(fullgraph=True)`; habrá que vigilar posibles incompatibilidades con versiones concretas de PyTorch y de la librería `kernels`.

## Enlaces
- Hugging Face: https://huggingface.co/thinkpadganesh/fused-topk-topp-sampling
- kernel-factory (repositorio citado en la model card): https://github.com/gan3sh500/kernel-factory
- No se han encontrado otros enlaces (papers, blogs, demos, repos adicionales) en la información disponible.
