# UraionLabs/uraion-forge-2b

## Resumen

Uraion Forge 2B es un modelo de lenguaje compacto de 2.516.756.480 parámetros desarrollado por Uraion Labs como un ajuste fino (finetune) del modelo base openbmb/MiniCPM5-2B. Está diseñado específicamente para ejecución en el borde (edge), llamadas a herramientas agénticas multi-turno y razonamiento cuantitativo de alto rendimiento, según declara el autor en su model card. El modelo se distribuye bajo licencia Apache 2.0 y está disponible únicamente en inglés.

La propuesta del modelo es convertir una base de 2B parámetros en un sub-agente determinista de grado producción, atacando los modos de fallo típicos de los modelos pequeños de razonamiento: el agotamiento del presupuesto de tokens (bucles de pensamiento), la alucinación de parámetros en llamadas a funciones y la deriva de estado en conversaciones multi-turno. Para ello aplica regularizaciones de post-entrenamiento orientadas a un razonamiento en cadena (chain-of-thought) conciso y a la clarificación activa cuando faltan parámetros críticos.

La arquitectura subyacente es un transformer estilo Llama con Grouped-Query Attention y ventana de contexto de 16k tokens, extensible hasta 131k mediante RoPE según la model card. El modelo se publica en safetensors (BF16/FP16) y el autor ofrece variantes adicionales en MLX (4/8/16 bits) y GGUF (Q2 a F16) en repositorios separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama (LlamaForCausalLM) con Grouped-Query Attention, base MiniCPM5-2B |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16k tokens nativos; hasta 131k mediante RoPE (según model card) |
| Tipos de cuantizacion | safetensors BF16/FP16 en este repo; MLX 4/8/16 bits y GGUF Q2 a F16 en repos separados |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF y MLX en repositorios alternativos |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM5-2B, un transformer estilo Llama con Grouped-Query Attention y ventana de contexto de 131k mediante RoPE. Uraion Labs aplica sobre esta base un post-entrenamiento con regularizaciones dirigidas a tres objetivos: limitar la longitud del razonamiento interno (etiquetas think) de forma proporcional a la complejidad de la tarea, evitar la invención de parámetros en esquemas JSON de llamadas a herramientas, y mantener la coherencia de estado en flujos multi-turno con reintentos idempotentes y resolución de conflictos de concurrencia.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO. Sí declara que el modelo retiene el 100% del conocimiento general preentrenado y que mejora la recuperación en contexto largo (needle retrieval) hasta el 75,0%, lo que supone +16,7 puntos porcentuales sobre la base. No se especifican innovaciones de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat basado en etiquetas im_start/im_end.
- Razonamiento en cadena (chain-of-thought) con etiquetas think, calibrado para no agotar el presupuesto de tokens; puede omitir el razonamiento interno para respuestas directas.
- Generación de código, con ejemplos en la model card orientados a funciones de cálculo financiero (por ejemplo, media móvil exponencial sobre streams).
- Llamada a funciones y herramientas (function calling / tool use) con emisión de bloques JSON y adherencia a esquemas multi-parámetro.
- Comportamiento agéntico multi-turno: resolución de conflictos de concurrencia, reintentos idempotentes y re-adquisición de bloqueos.
- Clarificación activa: cuando falta un parámetro crítico, el modelo detiene la ejecución y formula una pregunta terminada en "?" en lugar de inventar el valor.
- Capacidades multilingües limitadas al inglés según la metadata del repositorio.

## Casos de uso

- Sub-agente de automatización de operaciones: el modelo puede encadenar llamadas a APIs de infraestructura (despliegues, consultas de estado) manteniendo el estado entre turnos y reintentando de forma idempotente ante fallos transitorios.
- Asistente de atención al cliente con herramientas: con 16k tokens de contexto nativo puede gestionar conversaciones multi-turno y consultar sistemas internos mediante function calling, pidiendo aclaración cuando el usuario omite datos necesarios.
- Generación de código en pipelines de CI/CD: su soporte de tool calling y su tamaño de 2B permiten integrarlo en flujos automatizados de revisión o generación de parches con latencia baja en hardware modesto.
- Razonamiento cuantitativo y financiero: los ejemplos de la model card (EMA sobre series temporales, métricas VWAP) indican un enfoque a cálculos numéricos y consultas estructuradas sobre datos de mercado.
- Inferencia en el borde y dispositivos de consumo: al caber en 4-11 GB de memoria unificada, es apto para asistentes locales en portátiles Apple Silicon o GPUs RTX de gama media.
- Despliegue en clústeres de producción: compatible con vLLM, SGLang, TGI y Transformers, lo que permite servirlo como endpoint de alto throughput para tareas de razonamiento acotado.
- Extracción estructurada de datos: su adherencia a esquemas JSON lo hace adecuado para convertir texto libre en objetos validados con parámetros tipados.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los declarados por el autor en la model card:

| Metrica | Resultado | Nota |
|---|---|---|
| Tool reliability | 90,5% | Fiabilidad en flujos de herramientas multi-turno |
| Long-context needle retrieval | 75,0% | +16,7 pp sobre el modelo base |
| MMLU / razonamiento multi-opción | 58,8% | Retención declarada por el autor |

No se han publicado resultados de benchmarks estándar (MMLU completo, HumanEval, GSM8K, etc.) con metodología detallada en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 4 GB y 11 GB de memoria unificada según la model card, dependiendo de la cuantización y del contexto utilizado.
- GPU recomendadas: NVIDIA con CUDA (RTX serie 30/40, A100, H100) y AMD con ROCm; también soporte CPU.
- Cabe en GPU de consumo: sí, en RTX con 8 GB o más en BF16/FP16, y en configuraciones de 4 bits en GPUs con 4-6 GB.
- Apple Silicon: variante MLX nativa con rendimiento declarado de 90-120+ tokens/s en chips M-series.
- Opciones de despliegue: Transformers, vLLM, SGLang, TGI, llama.cpp, Ollama y LM Studio (estas dos últimas mediante los repositorios GGUF).
- Latencia y throughput: más de 90 tokens/s en Apple Silicon M-series vía MLX y en GPUs NVIDIA RTX modernas vía PyTorch, según el autor; no se detallan cifras para A100/H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Uraion Forge 2B | 2,52B | 16k nativo / 131k RoPE | Apache 2.0 | Finetune de MiniCPM5-2B orientado a agentes y tool calling |
| openbmb/MiniCPM5-2B | ~2B | 131k RoPE | no disponible en la información | Modelo base del que deriva Forge 2B |
| Modelos compactos de la familia Qwen2.5 (1.5B/3B) | 1,5B / 3B | 32k | Apache 2.0 en la mayoría de variantes | Alternativa generalista de tamaño similar; no disponible comparación de rendimiento directa |

No se dispone de datos de benchmarks comparativos directos con estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Es un modelo de 2B parámetros: su conocimiento factual y su capacidad de razonamiento complejo son limitados en comparación con modelos de mayor tamaño, con riesgo de alucinación en dominios especializados.
- Los benchmarks declarados (90,5% de fiabilidad en herramientas, 58,8% en MMLU) provienen del propio autor y no se acompañan de metodología reproducible en la información disponible.
- La ventana de contexto de 131k depende de la configuración RoPE y no está verificada de forma independiente; el contexto nativo declarado es de 16k.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones del modelo base MiniCPM5-2B por si imponen restricciones adicionales.
- El modelo está orientado a un nicho concreto (agentes, tool calling, razonamiento cuantitativo); su comportamiento en tareas generales de conversación puede ser menos pulido que el de modelos generalistas del mismo tamaño.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UraionLabs/uraion-forge-2b
- Variante MLX: https://huggingface.co/uraionlabs/uraion-forge-2b-mlx
- Variante GGUF: https://huggingface.co/uraionlabs/uraion-forge-2b-gguf
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Sitio web del autor: https://uraionlabs.com
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
