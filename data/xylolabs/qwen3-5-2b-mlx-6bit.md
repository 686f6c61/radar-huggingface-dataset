# Xylolabs/Qwen3.5-2B-MLX-6bit

## Resumen

Qwen3.5-2B-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo Qwen/Qwen3.5-2B, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria mlx-lm. El modelo base lo desarrolla el equipo Qwen de Alibaba y es un modelo de lenguaje causal de 2B parametros con un codificador de vision integrado, disenado para prototipado, ajuste fino especifico de tarea y desarrollo. Esta version concreta reduce el peso a 1.530 GB (6,48 bits por peso) aplicando una cuantizacion afin por grupos con reconstruccion por bloques y OBS de dos pasadas.

La relevancia de esta ficha esta en que ofrece una alternativa ligera y ejecutable localmente en equipos con chip de Apple, manteniendo una divergencia KL baja respecto al modelo original en BF16 (0,0034 en WikiText-2) y un 95,65% de coincidencia top-1. Frente a la cuantizacion de 4 bits del mismo autor, el salto de calidad es notable, a costa de unos 450 MB adicionales de peso.

El modelo hereda del original una arquitectura hibrida con Gated DeltaNet y atencion con puertas, contexto nativo de 262.144 tokens, soporte para 201 idiomas y licencia Apache 2.0, lo que lo hace apto para uso comercial. No obstante, al tratarse de una cuantizacion, conviene validar el comportamiento en tareas sensibles antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido (Gated DeltaNet + Gated Attention) con codificador de vision |
| Parametros totales | 1.881.825.088 (~2B) |
| Parametros activos | no disponible (no es MoE en esta variante) |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | 6 bits afines por grupo (group size 64); embeddings y LM head en 8 bits; RMSNorms en BF16 |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura hibrida: 24 capas organizadas en 6 bloques de la forma 3 x (Gated DeltaNet -> FFN) + 1 x (Gated Attention -> FFN). La Gated DeltaNet usa 16 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; la Gated Attention usa 8 cabezas para Q y 2 para KV con dimension 256 y RoPE de 64 dimensiones. La dimension oculta es 2048, la del FFN intermedio 6144, y el vocabulario de 248.320 tokens esta atado a la salida del LM. Incluye entrenamiento con multi-token prediction (MTP).

El entrenamiento del modelo base combina pre-entrenamiento y post-entrenamiento, con fusion temprana de tokens multimodales (texto e imagen) y escalado de RL sobre entornos multiagente. La model card del modelo base menciona paridad con Qwen3 en razonamiento, codigo, agentes y comprension visual, y una eficiencia de entrenamiento multimodal cercana al 100% respecto a texto puro.

La cuantizacion de Xylolabs aplica OBS de dos pasadas con Hessiano completo y reconstruccion por bloques. Las proyecciones de atencion, GDN y MLP se cuantizan a 6 bits con group size 64; embeddings y LM head (atados) a 8 bits; y las RMSNorm se mantienen en BF16. El resultado son 1.530 GB de pesos con 6,48 bits por peso efectivos.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento, codigo y matematicas, heredados del modelo base.
- Comprension visual: el modelo base incluye codificador de vision con fusion temprana de tokens multimodales.
- Soporte de tool calling y function calling (el modelo base esta orientado a agentes).
- Razonamiento multi-paso y flujos de agente.
- Capacidades multilingues amplias (201 idiomas y dialectos).
- Modo de razonamiento con etiquetas think (heredado del modelo base Qwen3.5).
- Multi-token prediction (MTP) entrenado en el modelo base, util para decodificacion especulativa.

## Casos de uso

- Prototipado local en Mac: ejecutar el modelo con `mlx_lm.generate` para validar prompts y flujos conversacionales sin depender de la nube, gracias a los 1,530 GB de pesos y a la integracion con mlx-lm.
- Asistente de codigo en el editor: el modelo soporta generacion de codigo y tool calling, por lo que puede integrarse en extensiones de IDE que invoquen herramientas locales (formateadores, linters) mediante function calling.
- Resumen de documentos largos: con 262.144 tokens de contexto nativo, permite procesar contratos, informes o transcripciones extensas en una sola pasada, aunque en la practica el contexto efectivo puede degradarse con la cuantizacion.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto amplio y soporte multilingue para desplegar en entornos con recursos limitados.
- Clasificacion y extraccion de informacion: usar el modelo como base para fine-tuning especifico de tarea (la model card del base lo recomienda explicitamente) en dominios como tickets, correos o formularios.
- Evaluacion de pipelines de agentes: al soportar razonamiento multi-paso y tool calling, sirve como modelo ligero para probar orquestadores de agentes antes de escalar a modelos mayores.
- Procesamiento de imagenes y texto combinados: al heredar el codificador de vision del base, puede emplearse en tareas de descripcion de imagenes o respuesta a preguntas visuales, siempre que la cuantizacion MLX preserve el modulo de vision (no confirmado en la informacion disponible).

## Benchmarks y rendimiento

Resultados de divergencia KL y coincidencia top-1 frente a Qwen/Qwen3.5-2B en BF16 (step=1024), publicados por Xylolabs:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 2,000 | 0,000400 | 98,77 | 0,000457 | 98,88 | 0,000563 | 98,22 | 5/7 |
| MLX 6-bit | 1,530 | 0,003406 | 95,65 | 0,003778 | 96,65 | 0,004244 | 95,57 | 6/7 |
| MLX 4-bit | 1,079 | 0,044418 | 87,91 | 0,044917 | 88,22 | 0,056776 | 86,12 | 6/7 |
| MLX 3-bit | 0,824 | 0,202989 | 75,69 | 0,234034 | 75,14 | 0,286883 | 69,39 | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta. La model card del modelo base menciona resultados comparativos con Qwen3 y Qwen3-VL, pero los datos numericos no aparecen completos en el extracto proporcionado.

## Requisitos de hardware

- VRAM/RAM unificada estimada para inferencia: aproximadamente 1,6-2,0 GB para los pesos en 6 bits, mas overhead de KV cache y runtime; con contexto de 262.144 tokens la KV cache puede crecer de forma significativa.
- GPU recomendadas: no aplica de forma nativa; el formato MLX esta pensado para Apple Silicon (series M1, M2, M3, M4 y posteriores). El modelo base en formato Transformers puede ejecutarse en A100, H100 o RTX 4090, pero esta cuantizacion MLX no.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 8 GB o mas de memoria unificada; en GPUs NVIDIA no es directamente compatible sin conversion.
- Opciones de despliegue: mlx-lm (libreria oficial para ejecutar modelos MLX); el modelo base soporta vLLM, SGLang, KTransformers y Hugging Face Transformers, pero esta version cuantizada no.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3.5-2B-MLX-6bit | ~2B | 262.144 | Apache 2.0 | MLX safetensors | Cuantizacion 6 bits, 1,530 GB, KL 0,0034 |
| Xylolabs/Qwen3.5-2B-MLX-4bit | ~2B | 262.144 | Apache 2.0 | MLX safetensors | 1,079 GB, KL 0,0444, top-1 87,91% |
| Xylolabs/Qwen3.5-2B-MLX-8bit | ~2B | 262.144 | Apache 2.0 | MLX safetensors | 2,000 GB, KL 0,0004, top-1 98,77% |
| Qwen/Qwen3.5-2B (BF16) | ~2B | 262.144 | Apache 2.0 | safetensors Transformers | Referencia sin cuantizar; compatible con vLLM, SGLang, KTransformers |

La comparativa con modelos de otros fabricantes del mismo tamano (por ejemplo, variantes de 2B de Llama o Gemma) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: la coincidencia top-1 cae al 95,65% en WikiText-2 y al 96,65% en chat respecto al BF16, con divergencia KL no nula.
- El "answer check" de 6/7 sugiere que algunas respuestas pueden diferir del modelo original; conviene validar en tareas criticas.
- El contexto nativo de 262.144 tokens es teorico; en la practica la calidad puede degradarse con contextos muy largos y el consumo de memoria de la KV cache crece de forma proporcional.
- Riesgo de alucinacion inherente a los modelos de 2B, especialmente en dominios especializados.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; el modelo base puede reflejar sesgos de sus datos de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias explicitas sobre el comportamiento en produccion.
- Compatibilidad limitada a Apple Silicon y mlx-lm; no es portable directamente a CUDA sin conversion.
- No se dispone de informacion sobre el rendimiento del modulo de vision tras la cuantizacion; la precision map solo menciona proyecciones de atencion, GDN y MLP, por lo que el tratamiento del codificador visual es incierto.
- El modelo esta pensado por el autor del base para prototipado y fine-tuning, no como modelo de produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-3bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
