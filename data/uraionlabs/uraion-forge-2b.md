# UraionLabs/uraion-forge-2b

## Resumen

Uraion Forge 2B es un modelo de lenguaje compacto de 2.516.756.480 parámetros (aproximadamente 2,5 mil millones) desarrollado por Uraion Labs. Se trata de un ajuste fino supervisado del modelo base openbmb/MiniCPM5-2B, una arquitectura transformer de estilo Llama con Grouped-Query Attention y ventana de contexto RoPE de 131k tokens. El modelo está orientado a ejecución en el borde (edge), razonamiento cuantitativo de alto rendimiento y flujos agénticos de llamada a herramientas multi-turno.

El problema que aborda es el de los fallos típicos de los modelos pequeños de razonamiento: el agotamiento del presupuesto de tokens por bucles de pensamiento ("runaway thinking"), la alucinación de parámetros en llamadas a funciones y la deriva de estado en conversaciones multi-turno. Uraion Labs aplica regularizaciones de post-entrenamiento específicas para mitigar estos comportamientos, con el objetivo declarado de convertirlo en un sub-agente determinista y apto para producción.

Es relevante ahora por su tamaño reducido, que permite desplegarlo en GPUs de consumo y dispositivos Apple Silicon con velocidades superiores a 90 tokens por segundo según el autor, manteniendo capacidades de tool calling y razonamiento en cadena. El modelo se distribuye con licencia Apache 2.0, lo que facilita su uso comercial, y está solo en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama con Grouped-Query Attention (base MiniCPM5-2B) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16k nativos / 131k mediante RoPE |
| Tipos de cuantizacion | BF16, FP16 (safetensors); MLX 4-bit, 8-bit, 16-bit; GGUF de Q2 a F16 |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16/FP16), MLX, GGUF |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM5-2B, un transformer causal de estilo Llama con Grouped-Query Attention y codificación posicional RoPE que permite extender el contexto hasta 131k tokens (frente a los 16k nativos). Sobre esta base, Uraion Labs aplica un ajuste fino supervisado orientado a razonamiento conciso, adherencia a esquemas JSON para llamadas a funciones y gestión de estado multi-turno. La model card menciona regularizaciones de post-entrenamiento dirigidas a tres patologías concretas: el agotamiento del presupuesto de tokens de razonamiento, la alucinación de parámetros en herramientas y la deriva de estado conversacional.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor declara una retención del 100% del conocimiento general preentrenado, una mejora de 16,7 puntos porcentuales en recuperación de aguja en contexto largo (hasta el 75,0%) y una retención del 58,8% en MMLU. Entre las innovaciones destacadas figuran el razonamiento en cadena conciso con etiquetas think asignadas proporcionalmente a la complejidad de la tarea (o su omisión para respuestas directas), la desambiguación activa mediante preguntas de aclaración cuando faltan parámetros críticos, y el soporte nativo de resolución de concurrencia optimista e reintentos idempotentes en flujos de herramientas.

## Capacidades

- Generación de texto conversacional multi-turno con gestión de estado y contexto largo.
- Razonamiento en cadena de pensamiento con etiquetas think de longitud adaptativa y modo directo sin razonamiento interno.
- Llamada a funciones y herramientas (function calling / tool calling) con adherencia a esquemas JSON multi-parámetro.
- Razonamiento agéntico multi-paso, incluida resolución de conflictos de concurrencia optimista y reintentos idempotentes.
- Desambiguación activa: solicita aclaración con una pregunta terminada en "?" en lugar de inventar parámetros ausentes.
- Generación de código, con énfasis en tareas cuantitativas y financieras (por ejemplo, medias móviles exponenciales sobre flujos de series temporales).
- Razonamiento cuantitativo y consulta de métricas estructuradas (por ejemplo, volume_vwap sobre activos).
- Capacidades multilingües limitadas al inglés.
- Ejecución en el borde: CUDA, ROCm, CPU y Apple Silicon mediante MLX y GGUF.

## Casos de uso

- Sub-agente de llamada a herramientas en pipelines de automatización: el modelo emite bloques JSON con llamadas a funciones y gestiona conflictos de concurrencia y reintentos idempotentes, lo que lo hace adecuado como componente determinista dentro de orquestadores de agentes.
- Asistente de operaciones de infraestructura: interpreta instrucciones como despliegues de perfiles de worker en clústeres concretos y las traduce en llamadas estructuradas a APIs, pidiendo aclaración cuando faltan parámetros críticos.
- Generación de código para análisis financiero: produce funciones de cálculo de indicadores sobre flujos de datos (por ejemplo, EMA con suavizado dinámico) gracias a su especialización en razonamiento cuantitativo.
- Consulta de métricas y APIs de datos: traduce preguntas en lenguaje natural sobre métricas (volume_vwap, ventanas temporales) en llamadas de herramienta con parámetros validados.
- Ejecución local en dispositivos de borde: despliegue en portátiles Apple Silicon o GPUs de consumo mediante MLX o GGUF, con velocidades declaradas superiores a 90 tokens por segundo, para asistentes offline o con requisitos de privacidad.
- Atención al cliente técnica automatizada: conversaciones multi-turno con contexto de hasta 131k tokens mediante RoPE, útil para mantener el historial de incidencias y el estado de la sesión.
- Enrutamiento y clasificación de intenciones en sistemas multi-agente: su tamaño reducido y baja latencia permiten usarlo como primer nivel de decisión antes de derivar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Tool reliability (multi-turno) | 90,5% | Métrica declarada por el autor; sin detalle del conjunto de evaluación |
| Recuperación de aguja en contexto largo | 75,0% | Mejora de +16,7 pp sobre el modelo base |
| MMLU / razonamiento de opción múltiple | 58,8% | Retención respecto al conocimiento preentrenado |

No se han publicado resultados detallados de HumanEval, GSM8K ni otras pruebas estándar en la información disponible. Las cifras anteriores proceden de la model card del autor y no incluyen la metodología de evaluación.

## Requisitos de hardware

- VRAM estimada: entre 4 GB y 11 GB de memoria unificada según el formato y la cuantización (BF16/FP16 en safetensors requiere aproximadamente 5 GB para los pesos; GGUF Q2-Q4 reduce la huella por debajo de 2-3 GB).
- GPUs recomendadas: NVIDIA RTX 4090 y superiores para BF16 con contexto largo; A100/H100 para despliegues de alto throughput con vLLM, SGLang o TGI; ROCm en AMD.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 6-8 GB de VRAM en cuantizaciones de 4-8 bits; también en Apple Silicon (M1 a M6) mediante MLX.
- Opciones de despliegue: PyTorch/Transformers, vLLM, SGLang, TGI, llama.cpp, Ollama, LM Studio y MLX.
- Latencia y throughput: el autor declara más de 90 tokens por segundo en chips Apple Silicon M-series con MLX nativo y cifras similares en GPUs NVIDIA RTX modernas con PyTorch. No se proporcionan latencias de primer token ni throughput para vLLM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Uraion Forge 2B | 2,52B | 16k / 131k RoPE | Apache 2.0 | Hugging Face (safetensors, MLX, GGUF) | Especializado en tool calling y razonamiento cuantitativo |
| openbmb/MiniCPM5-2B | ~2B | 131k RoPE | No disponible en la información | Hugging Face | Modelo base del que deriva Forge 2B |
| Alternativas de 2-3B (Qwen, Llama, Gemma) | 2-3B | Variable | Variable | Hugging Face | No se dispone de datos comparativos verificados en la información proporcionada |

No se han publicado comparativas directas con modelos de la misma categoría en la información disponible; los datos de la tabla para el modelo base y las alternativas no están verificados en esta ficha.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües.
- Riesgo de alucinación inherente a los modelos de 2B, especialmente en razonamiento complejo y conocimiento factual; el autor afirma mitigar la alucinación de parámetros, no la factual.
- El contexto nativo es de 16k tokens; la extensión a 131k depende de RoPE y puede degradar la calidad en posiciones lejanas.
- Las métricas de rendimiento (90,5% de fiabilidad en herramientas, 75,0% de recuperación, 58,8% en MMLU) proceden del autor sin metodología pública ni conjuntos de evaluación detallados.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base MiniCPM5-2B, cuya licencia no se detalla en la información disponible.
- El ajuste fino supervisado puede haber reducido capacidades generales no relacionadas con agentes y código; la retención del 100% del conocimiento preentrenado es una afirmación del autor no verificada de forma independiente.
- Modelo con muy poca adopción (103 descargas, 1 like en el momento de la consulta), lo que limita la evidencia comunitaria y el soporte.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UraionLabs/uraion-forge-2b
- Repositorio MLX: https://huggingface.co/uraionlabs/uraion-forge-2b-mlx
- Repositorio GGUF: https://huggingface.co/uraionlabs/uraion-forge-2b-gguf
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Sitio web de Uraion Labs: https://www.uraionlabs.com/
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- PyTorch: https://pytorch.org
- Repositorio de Transformers: https://github.com/huggingface/transformers
