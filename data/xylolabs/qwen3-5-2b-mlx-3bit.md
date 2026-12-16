# Xylolabs/Qwen3.5-2B-MLX-3bit

## Resumen

Qwen3.5-2B-MLX-3bit es una cuantizacion en formato MLX affine de 3 bits del modelo Qwen/Qwen3.5-2B, publicada por Xylolabs para ejecucion en Apple Silicon con memoria limitada. El repositorio ocupa 0,824 GB con una media de 3,49 bits por peso (bpw) y se ha generado mediante cuantizacion OBS/GPTQ sobre el checkpoint BF16 del modelo base (commit fijado `15852e8c1636`). El modelo base Qwen3.5-2B es un modelo causal de 2.000 millones de parametros con arquitectura hibrida que combina Gated DeltaNet (atencion lineal) y atencion con puerta (Gated Attention), con una ventana de contexto nativa de 262.144 tokens.

La relevancia de esta variante radica en que permite ejecutar un modelo de 2B con contexto muy largo en equipos Apple Silicon con poca memoria unificada (MacBook Air, Mac mini), donde las versiones de 8, 6 o 4 bits no caben o dejan poco margen. El precio es una degradacion notable de fidelidad respecto al BF16: la divergencia KL en WikiText-2 sube a 0,202989 y el acuerdo top-1 baja al 75,69 %, frente a 0,044418 y 87,91 % en la variante de 4 bits. Es, por tanto, una opcion de compromiso para prototipado y tareas de baja exigencia, no para produccion con requisitos de calidad estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) + Gated Attention, con FFN; 24 capas en layout 6 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 2B (según el modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 3-bit affine, group size 64, OBS/GPTQ, con mapa de precision mixta (atencion y capas sensibles 4/3-bit, MLP 3-bit, embeddings y LM head 6-bit, RMSNorms en BF16) |
| Idiomas soportados | no disponible en esta ficha; el modelo base declara cobertura de 201 idiomas y dialectos |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX affine), `model.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura hibrida: capas de Gated DeltaNet (atencion lineal con 16 cabezas para V y 16 para QK, dimension de cabeza 128) intercaladas con capas de Gated Attention (8 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64). La dimension oculta es 2048, la dimension intermedia del FFN es 6144, el vocabulario es de 248.320 tokens (con padding) y la salida del LM esta atada a los embeddings. El modelo incorpora MTP (multi-token prediction) entrenado con multiples pasos y un codificador de vision, segun la model card del modelo base.

El entrenamiento del modelo base incluye preentrenamiento y postentrenamiento, con fusion temprana de tokens multimodales y RL escalado en entornos multiagente. Esta variante concreta no ha sido reentrenada: es una cuantizacion post-entrenamiento con OBS/GPTQ aplicada sobre los pesos BF16, con asignacion de precision por grupos de capas (atencion y capas tempranas/tardias sensibles en 4/3-bit, proyecciones MLP en 3-bit, embeddings y LM head en 6-bit). El autor publica evaluaciones de divergencia KL y acuerdo top-1 frente al BF16 en tres conjuntos (WikiText-2, chat y held-out), pero no detalla la composicion del dataset de calibracion.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento, codigo y matematicas heredados del modelo base Qwen3.5-2B.
- Capacidades de vision: el modelo base incluye codificador de vision y fusion temprana multimodal, aunque esta cuantizacion MLX de 3 bits no documenta el soporte de vision en la model card.
- Soporte de tool calling y function calling: no documentado en esta ficha; el modelo base lo declara dentro de sus capacidades de agentes.
- Razonamiento multi-paso y uso en agentes: heredado del modelo base, con RL escalado en entornos multiagente.
- Capacidades multilingues: el modelo base declara 201 idiomas y dialectos; esta variante no especifica idiomas propios.
- Contexto largo de 262.144 tokens, util para documentos extensos y conversaciones largas.
- Modo de razonamiento con etiquetas think: no documentado en esta ficha.

## Casos de uso

- Prototipado local en Apple Silicon: ejecutar un modelo de 2B con contexto de 262.144 tokens en un Mac con 8-16 GB de memoria unificada mediante `mlx-lm`, donde las variantes de 4, 6 u 8 bits no caben o compiten con el sistema operativo.
- Resumen y analisis de documentos largos: aprovechar la ventana de contexto nativa para procesar informes, contratos o articulos extensos en local, aceptando la perdida de fidelidad de la cuantizacion de 3 bits para tareas de extraccion aproximada.
- Asistente de codigo offline: generar fragmentos de codigo y explicaciones en entornos sin conexion en portatiles Apple, integrado en editores o scripts mediante `mlx_lm.generate`.
- Chatbot de baja exigencia en dispositivos: conversaciones multi-turno en aplicaciones locales de escritorio o demos, con la ventaja de no enviar datos a la nube y el caveat de la calidad reducida.
- Evaluacion y comparacion de cuantizaciones: servir como punto de referencia para medir el impacto de 3 bits frente a 4/6/8 bits en tareas concretas del usuario, usando las metricas KL y top-1 publicadas.
- Educacion e investigacion: experimentos de cuantizacion OBS/GPTQ en MLX, estudio de arquitecturas hibridas Gated DeltaNet + Gated Attention en modelos pequenos.
- Fine-tuning ligero y adaptacion de tareas: el modelo base esta orientado a prototipado y fine-tuning especifico; esta variante sirve para inferencia, no para entrenamiento posterior sin des-cuantizar.

## Benchmarks y rendimiento

Metricas publicadas por el autor frente al modelo base Qwen/Qwen3.5-2B en BF16 (step=1024). KL menor es mejor; top-1 es porcentaje de acuerdo.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 2,000 | 0,000400 | 98,77 | 0,000457 | 98,88 | 0,000563 | 98,22 | 5/7 |
| Xylolabs MLX 6-bit | 1,530 | 0,003406 | 95,65 | 0,003778 | 96,65 | 0,004244 | 95,57 | 6/7 |
| Xylolabs MLX 4-bit | 1,079 | 0,044418 | 87,91 | 0,044917 | 88,22 | 0,056776 | 86,12 | 6/7 |
| Xylolabs MLX 3-bit | 0,824 | 0,202989 | 75,69 | 0,234034 | 75,14 | 0,286883 | 69,39 | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card del modelo base menciona una seccion de benchmarks de lenguaje, pero el contenido esta truncado en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 0,824 GB de pesos, mas overhead de runtime MLX (KV cache y buffers). Con contexto de 262.144 tokens la KV cache puede crecer de forma significativa; para contextos largos se recomienda al menos 8-16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es ejecutable en GPU NVIDIA o AMD mediante MLX.
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon; es precisamente el objetivo del repositorio (configuraciones con memoria limitada).
- Opciones de despliegue: `mlx-lm` (libreria oficial del repo), con `mlx_lm.generate` como comando de referencia. No es compatible directamente con vLLM, llama.cpp, Ollama o TGI en formato MLX; para esos entornos habria que usar el modelo base Qwen/Qwen3.5-2B en formato Transformers o GGUF.
- Latencia y throughput estimados: no disponible; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-MLX-3bit | 2B | 262.144 | 3-bit MLX, 0,824 GB | Apache-2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen3.5-2B-MLX-4bit | 2B | 262.144 | 4-bit MLX, 1,079 GB | Apache-2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen3.5-2B-MLX-6bit | 2B | 262.144 | 6-bit MLX, 1,530 GB | Apache-2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen3.5-2B-MLX-8bit | 2B | 262.144 | 8-bit MLX, 2,000 GB | Apache-2.0 | Hugging Face (MLX) |
| Qwen/Qwen3.5-2B | 2B | 262.144 | BF16, formato Transformers | Apache-2.0 | Hugging Face (Transformers, vLLM, SGLang, KTransformers) |

No se dispone de datos de benchmarks estandar para comparar el rendimiento en tareas como MMLU o HumanEval con alternativas de otros fabricantes (por ejemplo, modelos de 2B de Llama, Gemma o Phi), por lo que esa comparacion no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad significativa: la cuantizacion de 3 bits degrada el acuerdo top-1 hasta el 75,69 % en WikiText-2 y el 69,39 % en held-out, con KL de 0,202989 y 0,286883 respectivamente. El propio autor la etiqueta como "below 4.5 bits per weight: for memory-limited use".
- Riesgo de alucinacion elevado en comparacion con 4/6/8 bits o BF16, especialmente en tareas de razonamiento y codigo donde pequenos errores de token se propagan.
- Sesgos: no se documentan sesgos especificos de esta cuantizacion; el modelo base puede heredar sesgos de sus datos de entrenamiento, no detallados en la informacion disponible.
- Limitaciones de idioma: la model card de esta variante no especifica idiomas; la cobertura de 201 idiomas corresponde al modelo base y no esta verificada tras la cuantizacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y esta cuantizacion deben cumplir las condiciones de atribucion de la licencia.
- Compatibilidad: los pesos MLX solo funcionan en Apple Silicon con `mlx-lm`; no son directamente utilizables en ecosistemas CUDA (vLLM, TGI, llama.cpp).
- Contexto largo: aunque la ventana nativa es de 262.144 tokens, la KV cache en contextos muy largos puede consumir memoria adicional no reflejada en el tamano de 0,824 GB del repositorio.
- El modelo base esta orientado por sus autores a prototipado, fine-tuning especifico e investigacion, no a despliegues de produccion de alta exigencia.
- El recuento de parametros de la ficha de Hugging Face aparece sin verificar; el dato de 2B procede de la model card del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-4bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
- Repositorio de Xylolabs (assets y herramienta de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, no enlazado en la informacion proporcionada): no disponible
