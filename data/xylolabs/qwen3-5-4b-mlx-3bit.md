# Xylolabs/Qwen3.5-4B-MLX-3bit

## Resumen

Qwen3.5-4B-MLX-3bit es una cuantizacion en formato MLX affine de 3 bits del modelo base Qwen/Qwen3.5-4B, publicada por Xylolabs. El modelo original, desarrollado por el equipo Qwen de Alibaba, es un modelo de lenguaje causal con codificador de vision, disenado para entornos con recursos limitados pero con requisitos de razonamiento, codigo y comprension visual. Esta version cuantizada reduce el peso de 4.205 millones de parametros a 2.248 GB (4.28 bits por peso), lo que la hace viable en equipos Apple Silicon con memoria unificada limitada.

La relevancia de esta ficha radica en que combina tres elementos: una arquitectura hibrida eficiente (Gated Delta Networks combinadas con atencion dispersa tipo Mixture-of-Experts), un contexto nativo de 262.144 tokens extensible hasta 1.010.000, y una tecnica de cuantizacion avanzada (Full-Hessian 2-pass OBS con reconstruccion por bloques) que preserva una fidelidad razonable incluso a 3 bits. El resultado es un modelo que puede ejecutarse en portatiles Mac con 16-24 GB de memoria unificada, manteniendo un 85,72% de coincidencia top-1 en WikiText-2 frente al BF16 original.

El modelo esta pensado para desarrolladores que necesitan desplegar localmente un modelo conversacional con capacidades de agente, tool calling y vision, sin depender de GPUs dedicadas. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido causal con Gated DeltaNet (atencion lineal) y Gated Attention, mas FFN; codificador de vision con fusion temprana |
| Parametros totales | 4.205.751.296 (4B) |
| Parametros activos | No disponible (la model card no confirma si el FFN es MoE disperso en esta variante de 4B) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | MLX affine 3-bit (grupo de 64), con capas mixtas 4-bit/3-bit en atencion y capas sensibles; embeddings y LM head en 6-bit; RMSNorms en BF16 |
| Idiomas soportados | 201 idiomas y dialectos segun la model card del modelo base; no se detalla lista concreta |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repo de 2.3 GB |
| Dimension oculta | 2560 |
| Capas | 32 (layout: 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN))) |
| Cabezas de atencion lineal (Gated DeltaNet) | 32 para V, 16 para QK; dimension de cabeza 128 |
| Cabezas de atencion (Gated Attention) | 16 para Q, 4 para KV; dimension de cabeza 256; RoPE dim 64 |
| Dimension intermedia FFN | 9216 |
| Embedding / LM head | 248.320 (atado) |
| MTP | Entrenado con multi-steps |
| Bits por peso efectivos | 4.28 bpw |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura hibrida que combina Gated Delta Networks (una forma de atencion lineal con estado recurrente) con capas de Gated Attention tradicional. El layout intercala bloques: por cada cuatro sub-bloques, tres usan Gated DeltaNet y uno usa Gated Attention, todos seguidos de un FFN con dimension intermedia de 9216. Esta combinacion busca reducir el coste computacional de la atencion en contextos largos manteniendo la calidad del modelado. El modelo incluye un codificador de vision con fusion temprana de tokens multimodales, lo que le permite procesar imagenes y texto de forma conjunta.

El entrenamiento del modelo base incluye pre-entrenamiento y post-entrenamiento con aprendizaje por refuerzo a gran escala (RL escalado en entornos multi-agente), segun la model card de Qwen. El modelo se entrena con prediccion multi-token (MTP) y soporta un contexto nativo de 262.144 tokens, extensible hasta 1.010.000 mediante tecnicas de extension de contexto. La cuantizacion de Xylolabs aplica Full-Hessian 2-pass OBS (Optimal Brain Surgeon) con reconstruccion por bloques, una tecnica que minimiza la divergencia KL respecto al modelo BF16 original ajustando los pesos de forma consciente de la curvatura de la loss, en lugar de usar redondeo simple (RTN).

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (hasta 262.144 tokens nativos).
- Razonamiento, codigo y matematicas, segun los benchmarks del modelo base Qwen3.5.
- Comprension visual: el modelo base incluye codificador de vision con fusion temprana, por lo que esta variante cuantizada hereda la capacidad multimodal (aunque la cuantizacion se aplica principalmente al language model).
- Tool calling y function calling, soportado por el modelo base y compatible con el ecosistema Transformers/vLLM/SGLang del original.
- Razonamiento multi-paso y uso como agente, con soporte de modo thinking (etiquetas think) heredado del modelo base.
- Capacidades multilingues amplias: 201 idiomas y dialectos segun la model card del modelo base.
- Prediccion multi-token (MTP) entrenada, lo que puede habilitar decodificacion especulativa en implementaciones compatibles.

## Casos de uso

- Asistente conversacional local en Mac: con 2.248 GB de pesos, el modelo cabe en equipos Apple Silicon con 16 GB de memoria unificada, permitiendo un chatbot privado sin conexion a internet y con contexto largo para conversaciones multi-turno.
- Generacion de codigo en editor local: el modelo soporta tool calling y contexto de 262.144 tokens, lo que permite integrarlo en asistentes tipo Copilot autoalojados que analizan repositorios completos sin enviar codigo a la nube.
- Analisis de documentos largos: gracias al contexto extensible hasta 1.010.000 tokens, se puede usar para resumir o extraer informacion de contratos, informes o libros completos en una sola pasada.
- Agente autonomo con herramientas: el soporte de function calling y razonamiento multi-paso permite construir agentes que consultan APIs, ejecutan comandos o navegan por bases de datos en entornos de desarrollo.
- Procesamiento multimodal en local: al heredar el codificador de vision del modelo base, puede describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas en flujos de trabajo sin conexion.
- Prototipado rapido en investigacion: la licencia Apache 2.0 y el formato MLX facilitan experimentar con tecnicas de cuantizacion, evaluacion de fidelidad (KL, top-1) y despliegue en hardware de consumo.
- Atencion al cliente automatizada en entornos con requisitos de privacidad: el modelo puede gestionar conversaciones multi-turno con contexto largo y desplegarse on-premise en Macs, evitando el envio de datos a terceros.

## Benchmarks y rendimiento

Los unicos datos de benchmarks publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion frente al modelo BF16 original (KL divergence y top-1 agreement), no benchmarks de tareas como MMLU o HumanEval.

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 8-bit | 4.470 | 0.001834 | 97.71 | 0.000964 | 98.19 | no disponible |
| Xylolabs MLX 6-bit | 3.577 | 0.002671 | 97.22 | 0.002062 | 97.76 | 6/7 |
| Xylolabs MLX 4-bit | 2.416 | 0.036317 | 89.99 | 0.041188 | 90.05 | no disponible |
| Xylolabs MLX 3-bit | 2.248 | 0.095749 | 85.72 | 0.097673 | 85.25 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta variante cuantizada. La model card del modelo base menciona resultados graficos en su blog, pero no se incluyen cifras numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 2.5-3.5 GB para los pesos en 3-bit mas overhead de KV cache; con contexto de 262.144 tokens el KV cache puede crecer varios GB adicionales.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 en configuraciones de 16 GB o mas de memoria unificada) es el objetivo principal del formato MLX. No es compatible directamente con CUDA sin conversion.
- Cabe en GPU de consumo: si, en Macs con 16 GB de memoria unificada o superior. En GPUs NVIDIA consumer (RTX 4090, 24 GB) requeriria conversion a otro formato (GGUF, AWQ, etc.) ya que MLX es especifico de Apple.
- Opciones de despliegue: `mlx-lm` (libreria oficial para MLX), con comandos como `mlx_lm.generate`. Para otros entornos seria necesario convertir los pesos a GGUF (llama.cpp/Ollama) o a formatos compatibles con vLLM/TGI, lo que no se documenta en esta ficha.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3.5-4B-MLX-3bit | 4B | 262.144 (ext. 1.010.000) | MLX 3-bit (4.28 bpw) | Apache 2.0 | Hugging Face, solo MLX |
| Xylolabs/Qwen3.5-4B-MLX-4bit | 4B | 262.144 (ext. 1.010.000) | MLX 4-bit | Apache 2.0 | Hugging Face, solo MLX |
| Qwen/Qwen3.5-4B (BF16) | 4B | 262.144 (ext. 1.010.000) | BF16 | Apache 2.0 | Hugging Face, Transformers/vLLM/SGLang |
| Qwen3-VL-4B (generacion anterior) | 4B | no disponible | BF16 | Apache 2.0 | Hugging Face |

La comparativa principal es con las otras variantes del mismo autor (8-bit, 6-bit, 4-bit) y con el modelo base BF16. La variante 3-bit sacrifica aproximadamente 12 puntos de top-1 agreement frente a la 4-bit (85,72% vs 89,99% en WikiText-2) a cambio de solo 0,168 GB menos de tamano, por lo que su ventaja es marginal en espacio pero relevante en escenarios con memoria muy ajustada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad: 85,72% de top-1 agreement y KL de 0.095749 en WikiText-2, frente a 97,71% y 0.001834 en 8-bit. Esto puede manifestarse en respuestas menos precisas, mayor tasa de error en tareas de razonamiento y codigo, y mayor riesgo de alucinacion.
- El formato MLX es exclusivo de Apple Silicon; no se puede desplegar directamente en GPUs NVIDIA, AMD o TPUs sin conversion previa.
- La model card no detalla los idiomas concretos soportados ni los sesgos conocidos del modelo base; se heredan los del modelo Qwen3.5-4B, no documentados en la informacion disponible.
- Aunque la licencia es Apache 2.0, el uso comercial del modelo base Qwen3.5-4B puede estar sujeto a terminos adicionales del proveedor original; se recomienda revisar la licencia del modelo base antes de desplegar en produccion.
- El contexto largo (262.144 tokens) incrementa el consumo de memoria del KV cache de forma significativa; en equipos con 16 GB de memoria unificada puede ser necesario limitar la longitud efectiva de contexto.
- La variante 3-bit esta etiquetada por el autor como "for memory-limited use", lo que sugiere que no es la opcion recomendada para maxima calidad.
- No hay datos de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta variante cuantizada, por lo que el rendimiento real en tareas especificas no esta validado publicamente.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio de la tecnica de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
