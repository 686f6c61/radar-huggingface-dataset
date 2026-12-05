# Xylolabs/Qwen3.5-4B-MLX-6bit

## Resumen

Qwen3.5-4B-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo Qwen3.5-4B, desarrollado originalmente por el equipo Qwen de Alibaba y cuantizado por Xylolabs para su ejecucion eficiente en Apple Silicon. El modelo base es un transformer hibrido que combina Gated DeltaNet (atencion lineal) con atencion con puerta (gated attention) y una arquitectura de mezcla de expertos dispersa, disenado para ofrecer inferencia de alto rendimiento con baja latencia. Esta version cuantizada reduce el peso de 4.470 GB (8 bits) a 3.577 GB manteniendo una divergencia KL de solo 0.002671 frente al modelo en BF16, lo que la hace especialmente atractiva para equipos que trabajan en Mac con memoria unificada limitada.

La relevancia de esta ficha radica en que combina un modelo de lenguaje de 4.205 millones de parametros con capacidades multimodales (vision integrada), un contexto nativo de 262.144 tokens extensible hasta 1.010.000, y soporte para 201 idiomas. La cuantizacion de Xylolabs utiliza una tecnica de reconstruccion por bloques con OBS de doble pasada (Full-Hessian 2-pass OBS), lo que permite mantener una alta fidelidad respecto al modelo original incluso a 6 bits, con un 97,22% de acuerdo top-1 en WikiText-2.

Este modelo resulta especialmente interesante para desarrolladores que necesitan desplegar un LLM multimodal con contexto largo en hardware de consumo Apple, sin renunciar a la calidad del modelo original. La licencia Apache 2.0 facilita su uso comercial y su integracion en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet (atencion lineal) y Gated Attention, con mezcla de expertos dispersa (MoE) |
| Parametros totales | 4.205.751.296 (4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativo; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | MLX affine de 6 bits (6.80 bpw) para proyecciones de atencion/recurrencia y MLP; 8 bits para embeddings y LM head; BF16 para RMSNorms |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura hibrida con 32 capas organizadas en 8 bloques de 4 capas cada uno: tres capas de Gated DeltaNet (atencion lineal con 32 cabezas para V y 16 para QK, dimension de cabeza 128) seguidas de una capa de Gated Attention (16 cabezas para Q, 4 para KV, dimension de cabeza 256, RoPE de 64 dimensiones). La dimension oculta es 2560, el FFN tiene dimension intermedia 9216, y el modelo incluye un encoder de vision para entrada multimodal con fusion temprana. El vocabulario esta padded a 248.320 tokens y el LM head esta atado a los embeddings.

El entrenamiento incluye pre-entrenamiento y post-entrenamiento con tecnicas de RL escalado en entornos multi-agente (segun la model card del modelo base), con soporte para multi-step MTP (multi-token prediction). La cuantizacion de Xylolabs aplica OBS de doble pasada con reconstruccion por bloques sobre las proyecciones de atencion y MLP, manteniendo embeddings y LM head en 8 bits y las RMSNorms en BF16 para preservar la estabilidad numerica. El resultado es un modelo de 3.577 GB con 6.80 bits por peso.

## Capacidades

- Generacion de texto y razonamiento multi-step con contexto largo (hasta 262.144 tokens nativos).
- Comprension visual: el modelo base incluye un encoder de vision con fusion temprana, lo que permite procesar imagenes ademas de texto.
- Generacion de codigo y matematicas, con soporte para razonamiento complejo.
- Tool calling y function calling: el modelo base esta disenado para integracion en pipelines de agentes.
- Soporte de agentes y razonamiento multi-step, con entrenamiento RL en entornos multi-agente.
- Capacidades multilingues: 201 idiomas y dialectos segun la model card del modelo base.
- Modo de razonamiento (thinking mode): el modelo base incluye etiquetas think para razonamiento explicito.
- Inferencia eficiente en Apple Silicon gracias al formato MLX cuantizado.

## Casos de uso

- **Atencion al cliente automatizada en Mac**: el modelo puede gestionar conversaciones multi-turno con contexto largo (262.144 tokens) en un Mac Studio o MacBook Pro con memoria unificada, sin necesidad de GPU dedicada, gracias a la cuantizacion MLX de 6 bits que reduce el peso a 3.577 GB.
- **Generacion de codigo en produccion**: con soporte de tool calling y una ventana de contexto extensa, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y correccion de errores en entornos de desarrollo con hardware Apple.
- **Analisis de documentos largos con vision**: al combinar contexto de 262.144 tokens con capacidades visuales, puede procesar documentos escaneados, informes y graficos en una sola pasada, ideal para auditoria y extraccion de datos en Mac.
- **Agentes autonomos en entornos locales**: el modelo soporta razonamiento multi-step y tool calling, lo que permite construir agentes que operen en local sobre Apple Silicon sin depender de la nube, con la privacidad que ello conlleva.
- **Traduccion y atencion multilingue**: con 201 idiomas soportados, puede usarse para traduccion automatica, atencion al cliente en multiples idiomas y localizacion de contenido, desplegado en un Mac mini o Mac Studio.
- **Asistente de investigacion con contexto largo**: investigadores pueden cargar articulos completos, papers y notas en el contexto de 262.144 tokens para obtener resumenes, comparativas y respuestas fundamentadas, ejecutando el modelo localmente en Apple Silicon.
- **Prototipado rapido en MLX**: desarrolladores que trabajan con el ecosistema MLX de Apple pueden usar este modelo como base para experimentos de cuantizacion, evaluacion de latencia y despliegue en produccion con `mlx-lm`.

## Benchmarks y rendimiento

Los datos de benchmarks proporcionados corresponden a la fidelidad de la cuantizacion respecto al modelo BF16, no a benchmarks de tareas (MMLU, HumanEval, etc.), que no se han publicado en la informacion disponible.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 8-bit | 4.470 | 0.001834 | 97.71 | 0.000964 | 98.19 | no disponible |
| **Xylolabs MLX 6-bit** | **3.577** | **0.002671** | **97.22** | **0.002062** | **97.76** | **6/7** |
| Xylolabs MLX 4-bit | 2.416 | 0.036317 | 89.99 | 0.041188 | 90.05 | no disponible |
| Xylolabs MLX 3-bit | 2.248 | 0.095749 | 85.72 | 0.097673 | 85.25 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: al ser un formato MLX para Apple Silicon, utiliza memoria unificada. El modelo cuantizado ocupa 3.577 GB en disco; en memoria, se recomienda al menos 8 GB de memoria unificada para inferencia comoda con contexto moderado, y 16 GB o mas para contextos largos (262.144 tokens).
- **GPU recomendadas**: Apple Silicon exclusivamente (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es compatible con GPU NVIDIA o AMD en su formato actual.
- **Cabe en consumer GPU**: si, en cualquier Mac con chip Apple Silicon y al menos 8 GB de memoria unificada; optimo con 16 GB o mas.
- **Opciones de despliegue**: `mlx-lm` (libreria oficial de Apple), con el comando `mlx_lm.generate`. Tambien puede integrarse en aplicaciones que usen MLX como backend.
- **Latencia y throughput**: no disponibles en la informacion proporcionada. La cuantizacion a 6 bits (6.80 bpw) reduce el uso de memoria en un 20% respecto a 8 bits, lo que previsiblemente mejora el throughput en Apple Silicon, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| **Xylolabs/Qwen3.5-4B-MLX-6bit** | 4B | 262.144 (ext. 1.010.000) | MLX 6-bit | Apache 2.0 | Apple Silicon |
| Xylolabs/Qwen3.5-4B-MLX-8bit | 4B | 262.144 (ext. 1.010.000) | MLX 8-bit | Apache 2.0 | Apple Silicon |
| Xylolabs/Qwen3.5-4B-MLX-4bit | 4B | 262.144 (ext. 1.010.000) | MLX 4-bit | Apache 2.0 | Apple Silicon |
| Qwen/Qwen3.5-4B (BF16) | 4B | 262.144 (ext. 1.010.000) | BF16 | Apache 2.0 | Multiples (Transformers, vLLM, SGLang) |

La comparativa con modelos de otros fabricantes (Llama, Mistral, Gemma) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- **Sesgos conocidos**: no se han documentado sesgos especificos en la informacion disponible; como todo LLM, puede reflejar sesgos presentes en sus datos de entrenamiento.
- **Riesgo de alucinacion**: inherente a los modelos de lenguaje; la cuantizacion a 6 bits introduce una divergencia KL de 0.002671 respecto a BF16, lo que puede aumentar ligeramente el riesgo de respuestas inexactas en comparacion con el modelo original.
- **Limitaciones de contexto o idioma**: aunque el contexto nativo es de 262.144 tokens, el rendimiento en contextos muy largos puede degradarse; la extension a 1.010.000 tokens requiere tecnicas adicionales no especificadas. El soporte de 201 idiomas es una afirmacion del modelo base, no verificada en esta cuantizacion.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, modificacion y distribucion, con la obligacion de incluir el aviso de licencia y la atribucion correspondiente.
- **Caveats para produccion**: este modelo esta disenado exclusivamente para Apple Silicon (MLX); no es compatible con GPU NVIDIA ni con frameworks como vLLM o TGI. La cuantizacion a 6 bits puede no ser adecuada para tareas que requieran maxima precision numerica. El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la ficha, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- [Hugging Face: Xylolabs/Qwen3.5-4B-MLX-6bit](https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-6bit)
- [Modelo base: Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- [Version 8-bit: Xylolabs/Qwen3.5-4B-MLX-8bit](https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-8bit)
- [Version 4-bit: Xylolabs/Qwen3.5-4B-MLX-4bit](https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit)
- [Version 3-bit: Xylolabs/Qwen3.5-4B-MLX-3bit](https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit)
- [Blog de Qwen3.5](https://qwen.ai/blog?id=qwen3.5)
- [Qwen Chat](https://chat.qwen.ai)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
