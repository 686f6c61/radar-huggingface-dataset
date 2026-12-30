# Xylolabs/Qwen3.5-4B-MLX-6bit

## Resumen

Qwen3.5-4B-MLX-6bit es una cuantizacion en 6 bits con formato affine de MLX del modelo Qwen/Qwen3.5-4B, publicada por Xylolabs para ejecucion en Apple Silicon mediante la libreria mlx-lm. El modelo base pertenece a la familia Qwen3.5 de Alibaba y combina una arquitectura hibrida de Gated Delta Networks (atencion lineal) con atencion con compuerta, ademas de un codificador de vision entrenado con fusion temprana. Cuenta con 4.000 millones de parametros y una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.010.000.

La contribucion de esta ficha respecto al modelo original es la cuantizacion: los pesos de atencion, recurrencia y MLP se almacenan en 6 bits affine con grupo de 64 usando OBS/GPTQ, mientras que los embeddings y la cabeza LM se mantienen en 8 bits y las RMSNorm en BF16. Con 3,718 GB de peso en disco, la cuantizacion conserva un 97,22 % de coincidencia top-1 en WikiText-2 frente al BF16 de referencia (KL 0,002671), lo que la sitúa como una opcion practica para portatiles y equipos Mac con memoria unificada limitada.

Es relevante ahora porque permite ejecutar un modelo con contexto de un cuarto de millon de tokens, capacidades multilingues amplias (201 idiomas y dialectos segun el autor del modelo base) y decodificacion especulativa MTP en hardware de consumo Apple, sin necesidad de GPUs dedicadas ni de infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) + Gated Attention + FFN, con MTP entrenado; modelo base causal con codificador de vision |
| Parametros totales | 4B (modelo base Qwen3.5-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | 6-bit affine, grupo de 64 (OBS/GPTQ) en atencion, recurrencia y MLP; 8-bit affine, grupo de 64 en embeddings y LM head; BF16 en RMSNorm |
| Idiomas soportados | 201 idiomas y dialectos (segun el modelo base); el repositorio no declara lista propia |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx-lm); repo de 3,7 GB |

## Arquitectura y entrenamiento

El bloque de lenguaje tiene una dimension oculta de 2560, 32 capas y un vocabulario de 248.320 tokens (acolchado) con pesos atados entre embedding y LM head. El layout se organiza en 8 bloques de 4 capas: tres pares Gated DeltaNet -> FFN seguidos de un par Gated Attention -> FFN. Las Gated DeltaNet usan 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; las Gated Attention usan 16 cabezas para Q y 4 para KV con dimension de cabeza 256 y RoPE de dimension 64. El FFN tiene dimension intermedia de 9216. El modelo esta entrenado con multi-step MTP, lo que habilita decodificacion especulativa.

Segun el modelo base, el entrenamiento combina preentrenamiento y postentrenamiento con fusion temprana de tokens multimodales, aprendizaje por refuerzo escalado sobre entornos con millones de agentes y una infraestructura de RL asincrona. La cuantizacion de Xylolabs aplica tecnicas OBS/GPTQ capa a capa para minimizar el error de reconstruccion, con un mapa de precision mixto que reserva 8 bits para las capas mas sensibles (embeddings y cabeza de salida).

## Capacidades

- Generacion de texto conversacional en modo causal.
- Razonamiento y comprension visual en el modelo base (codificador de vision con fusion temprana).
- Soporte de longitud de contexto muy larga: 262.144 tokens nativos y hasta 1.010.000 extensibles.
- Cobertura multilingue amplia segun el modelo base (201 idiomas y dialectos).
- Capacidades de codigo, agentes y razonamiento multimodal declaradas por el autor del modelo base.
- Decodificacion especulativa MTP soportada en oMLX >= 0.8.6rc1 con `mtp_enabled = true`.
- Soporte de tool calling y function calling: no detallado de forma explicita en la informacion disponible; el modelo base declara rendimiento en benchmarks de agentes.

## Casos de uso

- Asistente local en Mac: ejecucion en portatiles Apple Silicon con 3,7 GB de pesos, ideal para prototipado sin conexion y privacidad de datos en local.
- Analisis de documentos extensos: la ventana de 262.144 tokens permite procesar informes, contratos o libros completos en una sola pasada sin recuperacion fragmentada.
- Chatbot multilingue: cobertura declarada de 201 idiomas y dialectos apta para atencion al cliente internacional con matices regionales.
- Agentes de codigo en local: integracion en flujos de trabajo de editores y agentes via mlx-lm u oMLX, aprovechando MTP para reducir latencia.
- Resumen y extraccion sobre corpus largos: combinacion de contexto largo y tamano reducido para tareas de sintesis en equipos de investigacion.
- Generacion especulativa con modelos mayores: uso del MTP propio como borrador en pipelines de decodificacion especulativa en Apple Silicon.
- Evaluacion y benchmarking de cuantizaciones: comparativa entre variantes 3/4/6/8 bits del mismo modelo para elegir el equilibrio memoria/precision.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantizacion frente a BF16 (step=1024):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,610 | 0,001834 | 97,71 | 0,000964 | 98,19 |
| Xylolabs MLX 6-bit | 3,718 | 0,002671 | 97,22 | 0,002062 | 97,76 |
| Xylolabs MLX 4-bit | 2,556 | 0,036317 | 89,99 | 0,041188 | 90,05 |
| Xylolabs MLX 3-bit | 2,389 | 0,095749 | 85,72 | 0,097673 | 85,25 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible para esta cuantizacion especifica. El modelo base incluye una figura de resultados de benchmarks en su model card, pero sin cifras transcritas en el texto proporcionado.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 3,7 GB para los pesos, con overhead adicional de cache KV y activaciones segun longitud de contexto.
- Plataforma objetivo: Apple Silicon (series M1, M2, M3, M4 y superiores) mediante MLX.
- Cabe en Mac de consumo: si, en cualquier equipo con al menos 8 GB de memoria unificada para contextos cortos; 16 GB o mas recomendables para contextos largos.
- No esta pensado para GPU NVIDIA/AMD: el formato de pesos es MLX y no incluye GGUF ni safetensors de transformers.
- Despliegue: `mlx-lm` (mlx_lm.generate) y `oMLX` >= 0.8.6rc1 con soporte MTP. No es compatible directamente con vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; se puede reducir latencia activando MTP speculative decoding.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-4B-MLX-6bit | 4B | 262.144 (extensible a 1.010.000) | MLX safetensors 6-bit | Apache 2.0 | Apple Silicon |
| Qwen/Qwen3.5-4B | 4B | 262.144 (extensible a 1.010.000) | Transformers safetensors BF16 | Apache 2.0 | GPU/CPU |
| Xylolabs Qwen3.5-4B-MLX-8bit | 4B | 262.144 | MLX safetensors 8-bit | Apache 2.0 | Apple Silicon |
| Xylolabs Qwen3.5-4B-MLX-4bit | 4B | 262.144 | MLX safetensors 4-bit | Apache 2.0 | Apple Silicon |

La variante 6-bit ofrece un punto medio: frente a la 8-bit ahorra unos 0,9 GB con perdida inferior a 0,5 puntos de top-1; frente a la 4-bit gana mas de 7 puntos de top-1 a cambio de 1,16 GB adicionales.

## Limitaciones y advertencias

- Exclusiva de Apple Silicon: no puede ejecutarse en GPU NVIDIA ni en CPU de otros fabricantes con mlx-lm.
- La cuantizacion introduce degradacion medible: KL de 0,002671 y top-1 de 97,22 % en WikiText-2, con impacto potencial en tareas sensibles a precision.
- Los sesgos del modelo base no estan documentados en la informacion disponible; se recomienda evaluar antes de uso en produccion.
- Riesgo de alucinacion inherente a modelos de 4B, mayor en contextos muy largos.
- No se publican cifras de benchmarks de tareas (razonamiento, codigo, matematicas) para esta cuantizacion.
- La extension de contexto hasta 1.010.000 tokens no se ha validado en la model card; usar con cautela y verificar calidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B.
- La ausencia de likes y el bajo numero de descargas (1067) indican poca validacion comunitaria; el recuento de parametros aparece sin verificar por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Guia en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit
