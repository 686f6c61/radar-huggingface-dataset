# Xylolabs/Qwen3.5-4B-MLX-3bit

## Resumen

Xylolabs/Qwen3.5-4B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo base Qwen/Qwen3.5-4B, publicada por Xylolabs para su ejecucion en Apple Silicon. El objetivo es ofrecer una variante de muy bajo peso (2,389 GB de pesos segun la tabla de precisiones del autor) que permita servir un modelo de 4.000 millones de parametros en equipos con memoria unificada limitada, usando cuantizacion afin con tamanos de grupo de 64 y GPTQ/OBS.

El modelo base pertenece a la familia Qwen3.5 de Alibaba Qwen y combina atencion lineal Gated DeltaNet con atencion completa (Gated Attention) en un layout hibrido de 32 capas, con 256.000 tokens de contexto nativo extensible hasta 1.010.000 tokens. El checkpoint derivado conserva la licencia Apache 2.0 y se distribuye en safetensors para la libreria mlx de Apple, con soporte de decodificacion especulativa mediante MTP en oMLX igual o superior a 0.8.6rc1.

Su relevancia actual reside en el compromiso entre reduccion de memoria y degradacion de calidad: el autor publica metricas de KL y de acuerdo top-1 frente al modelo BF16 que permiten cuantificar exactamente la perdida al bajar a 3 bits, con una caida de top-1 de 98,19 % en 8 bits a 85,25 % en 3 bits sobre el conjunto held-out.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) y Gated Attention, con FFN; modelo causal con vision encoder segun la model card del modelo base |
| Parametros totales | 4B (segun la model card del modelo base; el recuento de parametros del repo esta sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | MLX 3 bits, afin, grupo 64, con precision mixta: 4/3 bits en atencion y capas sensibles, 3 bits en proyecciones MLP, 6 bits en embeddings y LM head, BF16 en RMSNorms |
| Idiomas soportados | 201 idiomas y dialectos segun el modelo base; no disponibles en los metadatos de esta variante |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); tamano del repo 2,4 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer causal de 32 capas con dimension oculta 2560, embeddings de 248.320 tokens (con padding, ligados a la salida LM) y dimension intermedia 9216 en el FFN. El layout repite 8 bloques de la forma 3 x (Gated DeltaNet -> FFN) seguida de 1 x (Gated Attention -> FFN). La Gated DeltaNet usa 32 cabezas lineales para V y 16 para QK con dimension de cabeza 128; la Gated Attention usa 16 cabezas de Q y 4 de KV con dimension 256 y RoPE de dimension 64. Ademas, se entrena con MTP (multi-token prediction) en varios pasos, lo que habilita decodificacion especulativa.

En el post-entrenamiento, la model card del base menciona RL a escala de millones de entornos de agentes y entrenamiento multimodal con fusion temprana de tokens (paridad con Qwen3 y superior a Qwen3-VL en razonamiento, codigo, agentes y comprension visual). No se detalla la composicion del dataset ni el numero de tokens de entrenamiento. Esta variante de Xylolabs no reentrena: aplica cuantizacion GPTQ/OBS por grupos de 64 con asignacion de precision por capas, dejando las RMSNorms en BF16 y los embeddings y el LM head en 6 bits para limitar la degradacion.

## Capacidades

- Generacion de texto y conversacion multiturno (pipeline text-generation, etiqueta conversational en el repo).
- Razonamiento, codigo, matematicas y capacidades de agente segun las mejoras declaradas del modelo base Qwen3.5.
- Vision: el modelo base es un LM causal con vision encoder y entrenamiento multimodal de fusion temprana; la cuantizacion MLX conserva los modulos del base, aunque la model card de esta variante no documenta pruebas de vision.
- Decodificacion especulativa con MTP en oMLX 0.8.6rc1 o superior.
- Contexto largo de hasta 262.144 tokens nativos.
- Cobertura linguistica de 201 idiomas y dialectos en el modelo base.
- Integracion con tool calling y agentes: no documentado de forma explicita en la model card de esta variante; se hereda del modelo base.

## Casos de uso

- Inferencia local en Mac con 16-24 GB de memoria unificada: es el caso principal; el modelo ocupa 2,389 GB de pesos y se sirve con mlx-lm en equipos sin GPU dedicada.
- Asistentes de codigo en local: integracion mediante mlx_lm.generate o un servidor MLX para autocompletado y refactorizacion sin salida a la nube, aprovechando el contexto amplio para incluir varios ficheros.
- Procesamiento de documentos largos: resumenes y extraccion sobre documentos de hasta 262.000 tokens, con extension a 1.010.000 tokens si se configura el contexto extendido.
- Prototipado de agentes multietapa: el modelo base esta entrenado con RL sobre entornos de agentes, y la decodificacion MTP reduce la latencia en bucles de varios pasos.
- Despliegue en entornos con restriccion de memoria: cuando 4 bits (2,556 GB) no cabe, la version de 3 bits (2,389 GB) permite ejecutar el modelo con una perdida medida de top-1 de 13 puntos porcentuales frente a BF16.
- Evaluacion comparativa de cuantizacion: la tabla de KL y top-1 del autor sirve para medir el impacto de la cuantizacion antes de decidir entre 8, 6, 4 y 3 bits.
- Generacion multilingue en local: cobertura de 201 idiomas heredada del base, util para traduccion y atencion en idiomas minoritarios en dispositivos Apple.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion publicadas por el autor, frente a Qwen3.5-4B BF16 con `step=1024`:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,610 | 0,001834 | 97,71 | 0,000964 | 98,19 | no disponible |
| Xylolabs MLX 6-bit | 3,718 | 0,002671 | 97,22 | 0,002062 | 97,76 | 6/7 |
| Xylolabs MLX 4-bit | 2,556 | 0,036317 | 89,99 | 0,041188 | 90,05 | no disponible |
| Xylolabs MLX 3-bit | 2,389 | 0,095749 | 85,72 | 0,097673 | 85,25 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible para esta variante. La model card del modelo base enlaza una figura comparativa frente a GPT-OSS-120B y otros modelos, pero la tabla queda truncada en los datos proporcionados.

## Requisitos de hardware

- VRAM o memoria unificada: los pesos ocupan 2,389 GB; con el repo completo (2,4 GB) mas el overhead de MLX y la cache KV, es razonable reservar 4-6 GB para contexto corto y bastante mas si se usa el contexto nativo de 262.144 tokens.
- Plataforma: exclusivamente Apple Silicon; la libreria mlx no funciona en GPU NVIDIA ni AMD.
- Equipos objetivo: Mac con M1 o posterior y memoria unificada de 16 GB o mas; cabe con holgura en 24 GB y superiores.
- Despliegue: `mlx-lm` (`mlx_lm.generate`) para inferencia puntual y `omlx serve` (oMLX 0.8.6rc1 o superior) para servidor local con decodificacion especulativa MTP activada con `mtp_enabled = true`.
- vLLM, llama.cpp, Ollama y TGI no son aplicables: el formato es MLX, no GGUF ni safetensors estandar de Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Descarga: `hf download Xylolabs/Qwen3.5-4B-MLX-3bit --local-dir ./models/Qwen3.5-4B-MLX-3bit`.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano de pesos | Cuantizacion | Contexto | Licencia |
|---|---|---:|---|---|---|
| Qwen3.5-4B-MLX-3bit (este) | 4B | 2,389 GB | MLX 3 bits mixta | 262.144 tokens | Apache 2.0 |
| Qwen3.5-4B-MLX-4bit | 4B | 2,556 GB | MLX 4 bits mixta | 262.144 tokens | Apache 2.0 |
| Qwen3.5-4B-MLX-6bit | 4B | 3,718 GB | MLX 6 bits mixta | 262.144 tokens | Apache 2.0 |
| Qwen3.5-4B-MLX-8bit | 4B | 4,610 GB | MLX 8 bits mixta | 262.144 tokens | Apache 2.0 |

Frente a la version 4 bits, la variante de 3 bits solo ahorra 167 MB pero pierde aproximadamente 4,8 puntos de acuerdo top-1 en held-out (90,05 % a 85,25 %) y multiplica el KL por 2,4. Frente a 6 y 8 bits, la diferencia de calidad es mucho mayor. Alternativas de otros proveedores dentro del ecosistema MLX o de cuantizaciones GGUF del mismo base: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de calidad medible: 85,25 % de acuerdo top-1 en held-out y KL de 0,097673 frente a BF16; el autor la etiqueta explicitamente como variante para uso limitado por memoria.
- La perdida se concentra en atencion y proyecciones MLP, que se cuantizan a 3 bits; tareas sensibles a precision (matematicas de varios pasos, codigo con sintaxis estricta) veran el mayor impacto.
- No hay resultados de benchmarks de tareas publicados para esta variante, solo metricas de fidelidad frente al BF16; no hay datos de MMLU, HumanEval ni GSM8K que la respalden.
- El recuento de parametros del repo esta sin verificar, por lo que no se debe inferir el tamano real de los pesos a partir de ese campo.
- Modelo solo para Apple Silicon: no es desplegable con vLLM, llama.cpp, Ollama ni TGI sin una conversion previa.
- La etiqueta de idiomas del repo esta vacia; el soporte de 201 idiomas proviene de la model card del modelo base y no se ha verificado tras la cuantizacion a 3 bits.
- Las capacidades de vision del base no estan documentadas como validadas en esta variante cuantizada.
- No se documentan sesgos especificos ni tasas de alucinacion; como cualquier modelo generativo, existe riesgo de alucinacion, mayor a 3 bits.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; conviene revisar los terminos del modelo base Qwen3.5-4B, tambien Apache 2.0.
- Las etiquetas think del modelo base pueden aparecer en las salidas; los sistemas de produccion deben gestionarlas si no van a mostrarse al usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
- Repositorio de Xylolabs referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla de benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit/blob/main/BENCHMARKS.md
