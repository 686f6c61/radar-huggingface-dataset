# Xylolabs/Qwen3.5-27B-MLX-3bit

## Resumen

Qwen3.5-27B-MLX-3bit es una cuantizacion en 3 bits del modelo Qwen3.5-27B de Alibaba Qwen, empaquetada para la libreria MLX de Apple (Apple Silicon). La produce Xylolabs, un tercero que aplica su propia tecnica de cuantizacion (Full-Hessian Block-OBS de dos pasadas combinada con GPTQ intra-bloque) sobre los pesos originales en BF16. El objetivo es reducir un modelo de 27.000 millones de parametros a unos 11,5 GB en disco, de modo que pueda ejecutarse en Macs con memoria unificada moderada.

El modelo base Qwen3.5-27B es un transformer hibrido que combina capas de atencion lineal Gated DeltaNet con capas de atencion con compuerta, y que en su version original incluye un codificador de vision (fusion temprana vision-lenguaje). Esta cuantizacion, sin embargo, es solo de texto: conserva unicamente los tensores del modelo de lenguaje (1.847 tensores), por lo que pierde la torre de vision del modelo original. El contexto, los idiomas y el resto de capacidades heredadas del modelo base no se detallan en la informacion disponible.

La relevancia de esta ficha es doble: por un lado, documenta una alternativa de despliegue local en hardware Apple para un modelo de tamano medio-grande; por otro, sirve como ejemplo de cuantizacion agresiva (por debajo de 4,5 bits por peso) con metricas de divergencia KL publicadas frente a la referencia BF16, algo poco habitual en cuantizaciones de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) + Gated Attention, con FFN por capa; en el modelo base, codificador de vision (no incluido en esta cuantizacion) |
| Parametros totales | 26.895.993.856 (~26,9B; el autor lo denomina 27B) |
| Parametros activos | no disponible (no se indica que sea MoE en esta variante) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (mapa de precision mixta: 3-bit affine grupo 64/128, 4-bit affine grupo 128 en embeddings y lm_head, 8-bit affine grupo 64 en in_proj_a/in_proj_b; normas y parametros de GatedDeltaNet en BF16/FP32) |
| Idiomas soportados | no disponible (el modelo base declara 201 idiomas y dialectos, pero la cuantizacion no lo especifica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx; repositorio de 11,5 GB) |

## Arquitectura y entrenamiento

El modelo base sigue un diseno hibrido: 64 capas organizadas en 16 bloques de la forma 3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN). La dimension oculta es 5120, el embedding de tokens es de 248.320 entradas (con padding) y las cabezas de atencion lineal Gated DeltaNet son 48 para V y 16 para QK, con dimension de cabeza 128. El modelo original se entreno en dos etapas (preentrenamiento y postentrenamiento) con fusion temprana de tokens multimodales y aprendizaje por refuerzo escalado en entornos multiagente. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion exacta del dataset.

Esta variante concreta no reentrena el modelo: aplica una cuantizacion post-entrenamiento con Full-Hessian Block-OBS de dos pasadas mas reconstruccion por bloques y GPTQ intra-bloque. El resultado es un mapa de precision heterogeneo que preserva a 8 bits las proyecciones mas sensibles (in_proj_a e in_proj_b de la atencion lineal) y a 4 bits los embeddings y la cabeza de salida, mientras que el grueso de proyecciones de atencion y MLP queda a 3 bits. Las normas y los parametros internos de GatedDeltaNet (A_log, dt_bias, conv1d) se mantienen en BF16/FP32. El autor publica metricas de divergencia KL frente a la referencia BF16 exacta en PyTorch, lo que permite evaluar la perdida de fidelidad de forma cuantitativa.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento y codigo heredados del modelo base Qwen3.5 (el autor no detalla capacidades especificas de esta cuantizacion).
- Capacidades multilingues del modelo base (201 idiomas y dialectos segun la model card de Qwen), aunque no verificadas en esta cuantizacion.
- No incluye vision: la cuantizacion es solo de texto y omite los 333 tensores de la torre de vision que si acompanan a otras variantes como mlx-community/Qwen3.5-27B-6bit.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta variante.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.
- Ejecucion nativa en Apple Silicon mediante mlx-lm.

## Casos de uso

- Despliegue local en Mac con memoria unificada limitada: con 11,5 GB de pesos, el modelo cabe en equipos de 16-24 GB de memoria unificada, permitiendo inferencia privada sin conexion a servicios en la nube.
- Prototipado de asistentes conversacionales en estaciones de trabajo Apple: la etiqueta conversational y el pipeline text-generation permiten montar un chat multi-turno con mlx_lm.generate o mlx_lm.server sin infraestructura GPU dedicada.
- Generacion de texto y redaccion asistida en local: util para equipos que manejan documentos sensibles y no pueden enviar datos a APIs externas.
- Evaluacion comparativa de cuantizaciones: las metricas de KL y top-1 publicadas permiten usar este modelo como referencia de hasta donde se puede comprimir un modelo de 27B antes de degradar la calidad.
- Investigacion sobre cuantizacion post-entrenamiento: el mapa de precision mixta y la metodologia (OBS + GPTQ) sirven como caso de estudio reproducible para quienes investigan tecnicas de compresion.
- Educacion y experimentacion con modelos grandes en hardware de consumo: permite a estudiantes ejecutar un modelo de casi 27.000 millones de parametros en un portatil Apple sin GPU dedicada.
- Fine-tuning ligero o adaptacion con LoRA sobre la base cuantizada: no confirmado en la informacion disponible; requiere validacion propia antes de usarlo en produccion.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a la referencia BF16 (PyTorch) sobre WikiText-2 (80x512), chat de texto plano (37x512) y prosa reservada (40x512), con decodificacion greedy en mlx-lm. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Prosa KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 11,490 | 0,072723 | 88,45% | 0,059633 | 90,39% | 0,089828 | 88,05% | 7/7 |
| Xylolabs MLX 4-bit | 15,495 | 0,017967 | 93,84% | 0,013345 | 95,18% | 0,019931 | 94,05% | 7/7 |
| Xylolabs MLX 6-bit | 22,498 | 0,003230 | 97,97% | 0,001296 | 98,42% | 0,001827 | 98,24% | 7/7 |
| Xylolabs MLX 8-bit | 28,580 | 0,002319 | 98,41% | 0,000775 | 98,69% | 0,000902 | 98,64% | 7/7 |

La referencia BF16 obtiene 7/7 en el answer check. La cuantizacion de 3 bits conserva ese 7/7 pero baja la concordancia top-1 a aproximadamente el 88-90%, con una KL entre 4 y 40 veces mayor que las variantes de 4 y 8 bits segun el conjunto de evaluacion.

## Requisitos de hardware

- VRAM/memoria estimada: ~11,5 GB solo para pesos; con overhead de ejecucion y cache KV, prever al menos 14-16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 en configuraciones Pro, Max o Ultra) con memoria unificada suficiente. No esta pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en Macs con 16 GB o mas de memoria unificada; en 16 GB el margen es ajustado y conviene limitar la longitud de contexto.
- Opciones de despliegue: mlx-lm (CLI `mlx_lm.generate` y servidor `mlx_lm.server`). No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion de formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-27B-MLX-3bit | ~26,9B | no disponible | 11,5 GB | apache-2.0 | Solo texto, MLX, KL 0,0727 en WikiText-2 |
| Xylolabs Qwen3.5-27B-MLX-4bit | ~26,9B | no disponible | 15,5 GB | apache-2.0 | Solo texto, MLX, KL 0,0180 |
| RepublicOfKorokke/Qwen3.5-27B-mlx-lm-3bit | ~26,9B | no disponible | no disponible | no disponible | Solo texto (1.847 tensores), misma categoria de cuantizacion |
| mlx-community/Qwen3.5-27B-6bit | ~26,9B | no disponible | no disponible | no disponible | Incluye 333 tensores de vision (multimodal) |

## Limitaciones y advertencias

- Perdida de fidelidad notable: la KL de 0,0727 en WikiText-2 y una concordancia top-1 del 88% implican degradacion medible frente a BF16; no recomendable para tareas que exijan maxima precision.
- Solo texto: se han eliminado los tensores de la torre de vision, por lo que no puede procesar imagenes aunque el modelo base sea multimodal.
- Sin datos de benchmarks de tareas: no hay resultados de MMLU, HumanEval o GSM8K para esta cuantizacion, solo metricas de divergencia.
- Idiomas no verificados: aunque el modelo base declara 201 idiomas, la cuantizacion no aporta evaluacion multilingue propia.
- Riesgo de alucinacion: inherente a los modelos de lenguaje y potencialmente amplificado por la cuantizacion agresiva en las capas MLP y de atencion.
- Dependencia de plataforma: formato MLX, exclusivo de Apple Silicon; no portable a CUDA sin conversion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.
- Licencia apache-2.0 permisiva para uso comercial, pero conviene revisar los terminos del modelo base Qwen3.5-27B y las condiciones de la tecnica de cuantizacion del autor.
- Sin informacion sobre sesgos especificos, contexto maximo efectivo tras la cuantizacion ni soporte de tool calling; validar en produccion antes de adoptarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit
- Variante 6-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Cuantizacion alternativa de la comunidad: https://huggingface.co/RepublicOfKorokke/Qwen3.5-27B-mlx-lm-3bit
- Cuantizacion multimodal de la comunidad: https://huggingface.co/mlx-community/Qwen3.5-27B-6bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio de la tecnica de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
