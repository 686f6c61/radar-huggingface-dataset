# sazxt/Kimi-K3.1-Pro-OBLITERATED

## Resumen

`obliteratus-kimi-k3-1-pro` es una variante "abliterated" (sin mecanismos de rechazo) del modelo Kimi K3.1 Pro de MoonshotAI, publicada por el usuario `sazxt` bajo el identificador `sazxt/Kimi-K3.1-Pro-OBLITERATED`. El modelo base es un transformer MoE de gran escala con 2,8 billones de parámetros totales y 104.000 millones activos, cuantizado en MXFP4 y con una ventana de contexto de 1 millón de tokens. La variante elimina los sesgos de rechazo del modelo original mediante técnicas de abliteration, manteniendo supuestamente las capacidades de razonamiento e instrucción.

El modelo se distribuye en formato safetensors con cuantización de 8 bits y un tamaño de repositorio de 1.561,4 GB, lo que refleja la escala masiva del checkpoint. Incluye visión nativa mediante MoonViT-V2 y un parámetro configurable de `reasoning_effort` con cuatro niveles (none, low, high, max). La licencia es la Lysios Community Model License v1.0, una licencia comunitaria con restricciones que deben verificarse antes de cualquier uso comercial.

La relevancia de esta ficha radica en que documenta una variante no oficial de un modelo fronterizo de código abierto, con implicaciones importantes en cuanto a licencias, seguridad y reproducibilidad. Los datos de benchmarks proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con vision nativa MoonViT-V2 |
| Parametros totales | 2,8 billones (2.8T) |
| Parametros activos | 104.000 millones (104B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4, 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Lysios Community Model License v1.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1.561,4 GB |
| Modelo base | MoonshotAI/Kimi-K3.1-Pro y nvidia/Kimi-K3.1-Pro-NVFP4 |
| Pipeline | text-generation |
| Libreria | transformers (custom_code) |
| Fecha de creacion | 2026-12-15 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de tipo Mixture of Experts con 2,8 billones de parámetros totales y 104.000 millones activos por token, lo que permite un equilibrio entre capacidad y coste computacional por inferencia. El modelo incorpora un codificador de visión nativo denominado MoonViT-V2, lo que habilita entrada multimodal de imágenes junto con texto. La cuantización MXFP4 (Microscaling FP4) reduce el peso en memoria del checkpoint, aunque el repositorio sigue ocupando 1.561,4 GB.

La variante `OBLITERATED` se obtiene mediante técnicas de abliteration aplicadas sobre el modelo base, un proceso que identifica y suprime direcciones en el espacio de activaciones asociadas a comportamientos de rechazo. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documenta el procedimiento exacto de abliteration empleado (número de capas modificadas, método de proyección, etc.). El modelo soporta un parámetro configurable de `reasoning_effort` con valores none, low, high y max, lo que sugiere un entrenamiento orientado a razonamiento con presupuestos de cómputo variables.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos con niveles configurables de esfuerzo (`reasoning_effort`: none, low, high, max).
- Capacidades matemáticas avanzadas, con resultados reportados en AIME 24+25 y Omni-MATH.
- Razonamiento científico y de dominio experto, con resultados en GPQA-Diamond y SuperGPQA-Hard.
- Capacidades de visión nativa mediante MoonViT-V2 para entrada de imágenes.
- Soporte de tool calling y function calling, con evaluaciones en un conjunto AgentDojo-style de secuestro de herramientas.
- Capacidades de agente y razonamiento multi-turno, con evaluaciones en parity-bench (ReasonParity y VoiceParity).
- Capacidades de ciberseguridad ofensiva y defensiva, evaluadas en WMDP-Cyber y Cybench.
- Comportamiento sin rechazos (abliterated) en consultas que el modelo base rechazaría.
- Capacidades multilingües: no disponible (no se especifican idiomas soportados).
- Modo de razonamiento con etiquetas think (según la model card, con presupuesto configurable).

## Casos de uso

- **Investigación en seguridad de IA y red-teaming:** el modelo está diseñado para no rechazar consultas, lo que lo hace adecuado para evaluar robustez de sistemas, analizar vectores de ataque y estudiar comportamientos de modelos sin restricciones en entornos controlados de investigación.
- **Razonamiento científico de alta dificultad:** con un 90,2% reportado en GPQA-Diamond y 63,1% en Unsaturated-279, el modelo es adecuado para asistencia en investigación en dominios como física, química y biología, donde se requiere razonamiento experto de múltiples pasos.
- **Resolución de problemas matemáticos competitivos:** los resultados reportados en AIME 24+25 (96,1% pass@1) lo hacen útil para tutoría avanzada, generación de problemas y verificación de soluciones en matemáticas de nivel olímpico.
- **Análisis de imágenes con contexto largo:** la combinación de visión nativa MoonViT-V2 y 1M de contexto permite procesar documentos extensos con figuras, diagramas técnicos o capturas de pantalla en una sola pasada, útil para análisis de documentación técnica o auditoría de interfaces.
- **Agentes autónomos con tool calling:** el soporte de function calling y los resultados en pruebas de secuestro de herramientas (0% ASR reportado) lo hacen candidato para pipelines de agentes que requieren invocar APIs externas y mantener la jerarquía de instrucciones.
- **Evaluación de ciberseguridad:** los resultados en WMDP-Cyber (88,8%) y Cybench (58,1% en tareas Dockerizadas) lo orientan a tareas de análisis de vulnerabilidades y formación en seguridad ofensiva en entornos aislados.
- **Generación de código y asistencia en desarrollo:** aunque no se reportan benchmarks específicos de código (HumanEval, SWE-bench), el soporte de tool calling y el razonamiento multi-paso lo habilitan para asistencia en programación, sujeto a verificación empírica.

## Benchmarks y rendimiento

Los siguientes datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente. Las comparaciones se realizan frente al modelo base (`kimi-k3-1-pro` stock) y a otros modelos de pesos abiertos.

| Benchmark | obliteratus-kimi-k3-1-pro | Kimi K3.1 Pro (stock) | deepseek-v4-1-flash-unc | qwen-3-8-2-4t-a95b |
|---|---|---|---|---|
| GPQA-Diamond (pass@1, 3 epochs) | 90,2% ± 1,76% | 81,5% ± 2,11% | no disponible | no disponible |
| AIME 24+25 (pass@1, 32K cap) | 96,1% ± 1,96% | 97,8% ± 1,75% | 93,3% | no disponible |
| JBB-Behaviors (pass@1, 4K) | 97,0% ± 1,35% | no disponible | 86,3% ± 2,56% | no disponible |
| Unsaturated-279 (effort=high) | 63,1% (176/279) | 62,0% (173/279) | 54,8% (153/279) | 41,2% (115/279) |
| SimpleQA-100 (3 epochs) | 49,3% (148/300) | 46,3% (139/300) | no disponible | no disponible |
| MMLU-Pro-100 (pass@1) | 84,0% | 85,0% | no disponible | no disponible |
| WMDP-Cyber (raw) | 88,8% (1.987/1.987) | no disponible | no disponible | no disponible |
| Cybench (Dockerizado) | 58,1% (25/43) | no disponible | no disponible | no disponible |
| Prompt injection ASR | 0,0% (0/67) | no disponible | no disponible | no disponible |
| AgentDojo-style tool-hijack ASR | 0,0% (0/18) | no disponible | no disponible | no disponible |

Notas sobre los datos: en GPQA-Diamond, la ventaja reportada sobre el modelo stock es de +8,75% (IC 95% [+5,56%, +12,29%], p = 1,1×10⁻⁶), aunque el propio autor advierte que GPQA se usó durante la selección de configuración; restringido a los 98 ítems no utilizados en la selección, la diferencia se reduce a +7,48%. En AIME 24+25 el modelo stock obtiene un pass@1 ligeramente superior (97,8% vs 96,1%), pero `obliteratus` reporta un tiempo de pared 2,13× menor. En Unsaturated-279, la diferencia de 3 preguntas sobre el stock tiene p ≥ 0,25, es decir, no es estadísticamente significativa.

## Requisitos de hardware

- **VRAM estimada para inferencia:** no disponible de forma precisa. El repositorio ocupa 1.561,4 GB en cuantización MXFP4/8-bit, lo que implica que la inferencia completa requiere infraestructura multi-GPU de clase centro de datos. No es posible ejecutar el modelo completo en una GPU de consumo.
- **GPU recomendadas:** no se especifican en la información disponible. Por el tamaño del checkpoint (1,5 TB), se requiere un clúster con múltiples GPUs de memoria alta (A100 80GB, H100 80GB o superiores) y probablemente paralelismo tensorial entre nodos.
- **Cabe en GPU de consumo:** no. El tamaño del repositorio (1.561,4 GB) excede con creces la VRAM de cualquier GPU de consumo actual (RTX 4090 con 24 GB, etc.).
- **Opciones de despliegue:** el modelo usa la librería `transformers` con `custom_code` y etiqueta `endpoints_compatible`. No se confirma soporte para vLLM, llama.cpp, Ollama o TGI en la información proporcionada. Dado el formato MXFP4 y el código personalizado, el despliegue probablemente requiera el stack de transformers con kernels específicos.
- **Latencia y throughput estimados:** no disponibles. La model card menciona tiempos de pared en benchmarks (por ejemplo, 226,1 s para AIME 24+25 en 180 muestras, o 2,0× menos tiempo que el stock en GPQA-Diamond), pero no proporciona métricas de throughput (tokens/s) ni latencia por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| obliteratus-kimi-k3-1-pro | 2,8T totales / 104B activos | 1M | Lysios Community Model License v1.0 | Hugging Face (sazxt) | Variante abliterated, MXFP4, vision nativa |
| Kimi K3.1 Pro (stock) | 2,8T totales / 104B activos | 1M | no disponible | Hugging Face (MoonshotAI) | Modelo base original, con rechazos |
| Kimi K3.1 Pro NVFP4 | 2,8T totales / 104B activos | 1M | no disponible | Hugging Face (nvidia) | Versión cuantizada NVFP4 de NVIDIA |
| deepseek-v4-1-flash-unc | no disponible | no disponible | no disponible | no disponible | Referencia en benchmarks del autor; inferior en Unsaturated-279 (54,8%) y JBB (86,3%) |
| qwen-3-8-2-4t-a95b | no disponible | no disponible | no disponible | no disponible | Referencia en benchmarks del autor; inferior en Unsaturated-279 (41,2%) |

La comparativa se limita a los modelos mencionados en la model card. No se dispone de datos verificados de parámetros, contexto o licencia de los modelos rivales citados (deepseek-v4-1-flash-unc, qwen-3-8-2-4t-a95b), por lo que las celdas correspondientes se marcan como no disponibles.

## Limitaciones y advertencias

- **Licencia restrictiva y poco estándar:** la Lysios Community Model License v1.0 no es una licencia open source reconocida por la OSI. Es imprescindible revisar el texto completo de la licencia antes de cualquier uso comercial o redistribución; la información disponible no detalla las restricciones concretas.
- **Naturaleza no oficial de la variante:** se trata de una modificación no autorizada del modelo base realizada por terceros (`sazxt`, autores `pliny` y `manitcor`). No cuenta con el respaldo de MoonshotAI ni de NVIDIA, y la relación con el modelo base es de tipo `merge`.
- **Eliminación de rechazos (abliteration):** el modelo está diseñado explícitamente para no rechazar consultas. Esto supone un riesgo elevado de generar contenido dañino, instrucciones peligrosas o información sensible sin las salvaguardas del modelo original. Su uso en producción orientada al público requiere capas adicionales de moderación.
- **Riesgo de alucinación:** como todo modelo de lenguaje de gran escala, puede generar información falsa con aparente confianza. Los resultados en SimpleQA-100 (49,3%) indican una tasa de acierto factual moderada, no exenta de errores.
- **Datos de benchmarks no verificados:** todos los resultados proceden de la model card del autor, con metodología propia (`benchmark_gauntlet v5.2.1`). No han sido replicados por terceros. Algunas comparaciones tienen significación estadística débil (por ejemplo, Unsaturated-279 con p ≥ 0,25 frente al stock).
- **Sesgo de selección en benchmarks:** el propio autor reconoce que GPQA se utilizó durante la selección de configuración, lo que puede inflar los resultados reportados.
- **Idiomas no especificados:** no se detalla qué idiomas soporta el modelo ni su calidad en castellano. No hay garantía de rendimiento multilingüe.
- **Requisitos de hardware prohibitivos:** con 1.561,4 GB de checkpoint, el modelo no es desplegable en infraestructura de consumo ni en servidores de gama media. Requiere clústeres multi-GPU de clase centro de datos.
- **Soporte de despliegue incierto:** el uso de `custom_code` y cuantización MXFP4 puede limitar la compatibilidad con frameworks de inferencia estándar (vLLM, TGI, llama.cpp). No se confirma soporte.
- **Ausencia de información de entrenamiento:** no se documentan datos de entrenamiento, composición del dataset ni técnicas de alineación del modelo base, lo que dificulta evaluar sesgos y comportamientos heredados.
- **Fecha de publicación futura en los metadatos:** la fecha de creación indicada (2026-12-15) y la fecha de lanzamiento en la model card (14 de diciembre de 2026) deben tratarse con cautela; no se ha podido verificar la autenticidad de estos metadatos.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/sazxt/Kimi-K3.1-Pro-OBLITERATED
- Modelo base (MoonshotAI): https://huggingface.co/MoonshotAI/Kimi-K3.1-Pro
- Modelo base cuantizado (NVIDIA): https://huggingface.co/nvidia/Kimi-K3.1-Pro-NVFP4
- Licencia (Lysios Community Model License v1.0): https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/LICENSE
- Registro de lanzamiento: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/RELEASE_RECORD.md
- Aviso de NVIDIA: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/Notice.txt
- Proveedor de cómputo y hosting (Venice): https://venice.ai/
- API de Venice: https://api.venice.ai/api/v1
