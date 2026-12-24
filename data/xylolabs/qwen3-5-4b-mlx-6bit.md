# Xylolabs/Qwen3.5-4B-MLX-6bit

## Resumen

Xylolabs/Qwen3.5-4B-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo Qwen/Qwen3.5-4B, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria mlx-lm y el runtime oMLX. El modelo base es un modelo de lenguaje causal de 4B parametros de la familia Qwen3.5, con arquitectura hibrida que combina Gated DeltaNet (atencion lineal) y Gated Attention en un esquema de capas intercaladas, y con entrenamiento multimodal de fusion temprana. Esta cuantizacion concreta pesa 3,718 GB (6,80 bits por peso) y se ha generado con tecnicas OBS/GPTQ, superando a la cuantizacion round-to-nearest (RTN) en fidelidad frente al modelo BF16 de referencia.

La relevancia de esta ficha reside en que permite ejecutar un modelo de 4B con ventana de contexto nativa de 262.144 tokens (extensible hasta 1.010.000) en equipos Mac con memoria unificada, manteniendo un 97,22 % de acuerdo top-1 con el modelo original en WikiText-2 y un 97,76 % en el conjunto held-out. Es una opcion practica para desarrolladores que despliegan inferencia local de texto en Apple Silicon sin depender de GPU dedicadas.

La ficha documenta la cuantizacion y las caracteristicas declaradas del modelo base; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) + Gated Attention, patron 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)); modelo base con vision encoder |
| Parametros totales | 4B (modelo base); dimension oculta 2560, 32 capas |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | 6 bits MLX afina (grupo 64) con OBS/GPTQ en proyecciones de atencion, recurrencia y MLP; embeddings y LM head en 8 bits MLX afina (grupo 64); RMSNorms en BF16; disponible tambien 8, 4 y 3 bits en repositorios hermanos |
| Idiomas soportados | 201 idiomas y dialectos (declarado en la model card del modelo base); el repositorio cuantizado no detalla la lista |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), archivo model.safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura causal híbrida con 32 capas organizadas en 8 bloques; cada bloque contiene 3 capas de Gated DeltaNet seguidas de 1 capa de Gated Attention. La Gated DeltaNet usa 32 cabezas lineales para V y 16 para QK con dimension de cabeza 128; la Gated Attention usa 16 cabezas Q y 4 KV con dimension 256 y RoPE de 64. El FFN tiene dimension intermedia 9216. La model card del modelo base indica entrenamiento con fusion temprana multimodal (tokens de imagen y texto), RL a gran escala sobre entornos multiagente y prediccion multi-token (MTP) entrenada en varios pasos, lo que habilita decodificacion especulativa en runtimes compatibles.

La cuantizacion de Xylolabs parte del commit fijado 851bf6e806ef de Qwen/Qwen3.5-4B y aplica cuantizacion afina de 6 bits con group size 64 mediante OBS/GPTQ sobre las proyecciones de atencion, recurrencia y MLP, manteniendo embeddings y LM head en 8 bits y las RMSNorms en BF16. El resultado ocupa 3,718 GB con 6,80 bits por peso. La model card de la cuantizacion cita divergencia KL de 0,002671 en WikiText-2 y 0,002062 en held-out frente al BF16, con un 97,22 % y 97,76 % de acuerdo top-1 respectivamente.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation).
- Razonamiento, codigo y matematicas heredados del modelo base Qwen3.5-4B.
- Comprension visual en el modelo base (fusion temprana multimodal con vision encoder); el repositorio cuantizado declara pipeline text-generation y no detalla si las capas de vision estan cuantizadas o incluidas.
- Contexto extenso de 262.144 tokens nativos, ampliable a 1.010.000, apto para documentos largos y conversaciones persistentes.
- Decodificacion especulativa MTP habilitable en oMLX >= 0.8.6rc1 con mtp_enabled = true.
- Soporte multilingue amplio (201 idiomas y dialectos segun el modelo base).
- Capacidades de agente y tool calling: no detalladas en la informacion proporcionada para la cuantizacion concreta.
- Etiquetas think: la model card del repositorio no las menciona de forma explicita.

## Casos de uso

- Inferencia local en Mac: ejecucion con mlx-lm u oMLX de un modelo de 4B en 6 bits (3,7 GB) en Apple Silicon con memoria unificada, util para desarrollo sin GPU dedicada.
- Analisis de documentos largos: la ventana nativa de 262.144 tokens permite procesar contratos, informes o bases de codigo extensas en un unico pase con coste de memoria moderado.
- Asistente de codigo en escritorio: integracion mediante API local de oMLX o mlx-lm para autocompletado y explicacion de fragmentos con latencia baja derivada de la atencion lineal en las capas Gated DeltaNet.
- Prototipado de agentes conversacionales: el contexto extenso y el soporte multilingue del modelo base lo hacen adecuado para simulate conversaciones de atencion al cliente antes de mover el despliegue a servidor.
- Evaluacion offline de cuantizaciones: el modelo sirve como referencia de 6 bits para comparar fidelidad (KL y acuerdo top-1) frente a las versiones de 8, 4 y 3 bits del mismo autor.
- Asistente personal multilingue: despliegue en ordenador portatil Apple para resumen y redaccion en varios idiomas con ejecucion sin conexion.
- Entrenamiento de evaluadores y pipelines de datos: generacion sintetica de ejemplos de codigo y texto para corregir datasets en un equipo de desarrollo sin GPU de datacenter.

## Benchmarks y rendimiento

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,610 | 0,001834 | 97,71 | 0,000964 | 98,19 | no disponible |
| Xylolabs MLX 6-bit | 3,718 | 0,002671 | 97,22 | 0,002062 | 97,76 | 6/7 |
| Xylolabs MLX 4-bit | 2,556 | 0,036317 | 89,99 | 0,041188 | 90,05 | no disponible |
| Xylolabs MLX 3-bit | 2,389 | 0,095749 | 85,72 | 0,097673 | 85,25 | 6/7 |

Las metricas se calculan frente a Qwen/Qwen3.5-4B BF16 con step=1024 (KL menor es mejor). No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K para esta cuantizacion; la model card del modelo base incluye una figura de benchmarks de la familia Qwen3.5 sin cifras textuales.

## Requisitos de hardware

- VRAM/memoria: el repo ocupa 3,718 GB; en Apple Silicon la memoria unificada necesaria para inferencia en 6 bits ronda los 4,5-5 GB considerando overhead del runtime y cache KV para contextos moderados.
- GPU recomendadas: Apple Silicon (M1, M2, M3 y M4, con 8 GB de memoria unificada o mas) mediante mlx-lm u oMLX; no es compatible con CUDA/vLLM directamente al estar en formato MLX.
- Consumer GPU: no aplica a tarjetas NVIDIA/AMD; si cabe en Mac con 8 GB o mas de memoria unificada.
- Despliegue: mlx-lm (comando mlx_lm.generate) y oMLX >= 0.8.6rc1 (para MTP especulativo); tambien se puede descargar con hf download y servir con omlx serve.
- Rendimiento: no se publican cifras de latencia ni tokens por segundo en la informacion disponible.
- Precision de memoria adicional: para contexto de 262.144 tokens la cache KV de la Gated Attention (4 cabezas KV, dimension 256) y el estado de DeltaNet consumen memoria adicional no cuantificada en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad frente al BF16 | Licencia | Formato/runtime |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-MLX-6bit (esta ficha) | 4B | 262.144 (extensible a 1.010.000) | KL 0,002671 / top-1 97,22 % | Apache 2.0 | MLX, Apple Silicon |
| Xylolabs/Qwen3.5-4B-MLX-8bit | 4B | 262.144 (extensible a 1.010.000) | KL 0,001834 / top-1 97,71 % | Apache 2.0 | MLX, Apple Silicon |
| Xylolabs/Qwen3.5-4B-MLX-4bit | 4B | 262.144 (extensible a 1.010.000) | KL 0,036317 / top-1 89,99 % | Apache 2.0 | MLX, Apple Silicon |
| Qwen/Qwen3.5-4B (BF16) | 4B | 262.144 (extensible a 1.010.000) | referencia | Apache 2.0 | Transformers, vLLM, SGLang, KTransformers |

Los cuatro repositorios comparten licencia Apache 2.0 y arquitectura; la diferencia principal es el tamano en disco y la fidelidad. Las cuantizaciones de la misma familia son la comparacion mas directa; no hay datos de terceros en la informacion disponible.

## Limitaciones y advertencias

- Artefacto de cuantizacion: los resultados de evaluacion (KL, top-1) miden fidelidad frente al modelo BF16, no calidad absoluta en tareas; el modelo hereda las limitaciones del base.
- La cuantizacion a 6 bits introduce una perdida medible (KL 0,002671 en WikiText-2) que puede afectar tareas sensibles a tokens exactos, como codigo o cifras.
- No es compatible con runtimes CUDA (vLLM, SGLang, Transformers estandar): el formato MLX requiere Apple Silicon y `mlx-lm` u `oMLX`.
- La capacidad multimodal declarada para el modelo base (vision encoder) no se detalla en el repositorio cuantizado; conviene verificar si las capas de vision estan presentes y con que precision.
- Riesgo de alucinacion presente, como en cualquier LLM de 4B; no hay datos publicados de mitigacion especifica en esta cuantizacion.
- Sesgos linguisticos y culturales no evaluados en la model card; el modelo base declara 201 idiomas sin detallar cobertura de evaluacion.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de atribucion y los del modelo base.
- El repositorio tiene 0 likes y 817 descargas en el momento de la consulta; no existe validacion comunitaria amplia del artefacto.
- En entornos conmemoria muy limitada, el autor recomienda la cuantizacion de 3 bits; su precison de evaluacion (top-1 85,25 % en held-out) es apreciablemente menor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantizacion MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-8bit
- Cuantizacion MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit
- Cuantizacion MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio de utilidades de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
