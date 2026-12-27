# Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit

## Resumen

Llama-3.1-8B-Instruct-MLX-3bit es una version cuantizada a 3 bits del modelo Meta Llama 3.1 8B Instruct, publicada por Xylolabs en formato MLX para su ejecucion en silicio de Apple. El proceso de cuantizacion emplea OBS/GPTQ con `group_size=64`, lo que da lugar a un esquema mixto de precision (capas de embedding y cabeza de salida en 8 bits, `v_proj` en 6 bits y el resto de proyecciones en 3 bits) con un total de 4,20 bits efectivos por peso y un peso en disco de 4,221 GB.

El modelo resuelve el problema de ejecutar un LLM de 8.000 millones de parametros y 128.000 tokens de contexto en equipos con memoria unificada limitada, como portatiles Mac con 8 o 16 GB de RAM. Frente a la cuantizacion a 4 bits del mismo autor (4,643 GB), sacrifica 2,5 puntos porcentuales de acuerdo top-1 con la referencia BF16 en WikiText-2 (86,02 % frente a 88,53 %) a cambio de unos 420 MB menos de huella.

Su relevancia es acotada: es una conversor de un modelo de terceros, no un modelo nuevo, y esta pensado exclusivamente para el ecosistema ml-explore/mlx-lm. Conviene usarlo solo cuando la memoria es la restriccion critica y no es posible cargar la variante de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con atencion de consulta agrupada (GQA) |
| Parametros totales | 8B (modelo base Llama 3.1 8B Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128k tokens (segun el modelo base) |
| Tipos de cuantizacion | 3-bit affine con group_size 64; esquema mixto con embeddings y lm_head en 8-bit, v_proj en 6-bit y el resto de proyecciones en 3-bit; 4,20 bits efectivos por peso |
| Idiomas soportados | ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes (segun el modelo base) |
| Licencia | Llama 3.1 Community License (licencia comercial personalizada) |
| Formato de pesos | safetensors (formato MLX, un unico `model.safetensors`, repo de 4,2 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer autorregresivo con atencion de consulta agrupada (GQA) y 32 capas. Segun la model card original de Meta, el modelo fue entrenado sobre mas de 15 billones (15T+) de tokens de una mezcla nueva de datos publicos en linea, con fecha de corte de conocimiento en diciembre de 2023. El ajuste de instrucciones combina SFT (supervised fine-tuning) y RLHF (reinforcement learning with human feedback).

La aportacion de Xylolabs es exclusivamente de cuantizacion, no de entrenamiento. Aplica OBS/GPTQ con `group_size=64` sobre los pesos convertidos a MLX, y deja las capas de normalizacion en float16. El esquema de precision por modulo es el siguiente: `embed_tokens` y `lm_head` en 8-bit affine (g64); `self_attn.v_proj` en 6-bit affine (g64) en las 32 capas; y `self_attn.{q,k,o}_proj` junto con `mlp.{gate,up,down}_proj` en 3-bit affine (g64) en las 32 capas. El autor eligio `v_proj` para la precision intermedia de 6 bits, un detalle del esquema de sensibilidad del quantizador.

No se documenta ningun tipo de decodificacion especulativa, atencion lineal ni otras innovaciones de inferencia; las unicas optimizaciones disponibles vienen de la libreria MLX y de mlx-lm.

## Capacidades

- Generacion de texto en modo conversacional e instruction-following, heredados del ajuste SFT + RLHF del modelo base.
- Razonamiento, generacion de codigo y matematicas en el nivel propio de Llama 3.1 8B Instruct.
- Capacidad multilingue limitada a los ocho idiomas soportados por el modelo base: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Ventana de contexto de 128.000 tokens, util para documentos largos y conversaciones multi-turno extensas.
- Soporte de tool calling y function calling heredado del modelo base (Llama 3.1 introduce plantillas de herramientas en su formato de chat), aunque la model card de la cuantizacion no lo verifica explicitamente.
- Capacidades de agente y razonamiento multi-paso no verificadas en esta cuantizacion concreta.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode); es un modelo exclusivamente de texto.
- Ejecucion nativa en Apple Silicon mediante la libreria MLX.

## Casos de uso

- Asistentes conversacionales en portatiles Mac con memoria unificada de 8 o 16 GB: el modelo pesa 4,221 GB y deja margen para el contexto y el resto del sistema, algo imposible con la referencia BF16.
- Procesamiento de documentos largos en local: los 128.000 tokens de contexto permiten resumir o extraer informacion de contratos y manuales sin enviar datos a la nube, siempre que la memoria permita cargar el KV cache.
- Generacion de codigo assistida en un IDE local: con `mlx-lm` se puede exponer el modelo como endpoint de completado en la misma maquina de desarrollo, evitando costes de API y fuga de codigo propietario.
- Prototipado rapido de pipelines de agentes en Apple Silicon: permite iterar sobre plantillas de chat y tool calling antes de migrar a un modelo mayor o a un despliegue en servidor.
- Clasificacion y extraccion de informacion en lotes sobre corpus moderados: es la variante adecuada si el volumen de memoria es la restriccion del entorno y la perdida de calidad top-1 (86,02 % frente a la referencia BF16) es aceptable.
- Traduccion y redaccion multilingue en ocho idiomas en un flujo offline: util en entornos sin conexion donde no se puede recurrir a servicios gestionados.
- Evita este modelo para tareas que exijan fidelidad alta a la referencia BF16: el autor recomienda explicitamente comparar con la variante de 4 bits (6/7 respuestas correctas frente a 5/7) cuando haya memoria suficiente.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos frente a la referencia `meta-llama/Llama-3.1-8B-Instruct` BF16 con `bos=128000` y `step=256`:

| Cualizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,532 | 0,000373 | 99,15 | 0,000483 | 98,59 | 6/7 |
| Xylolabs MLX 6-bit | 6,525 | 0,002071 | 98,00 | 0,002190 | 97,57 | 6/7 |
| Xylolabs MLX 4-bit | 4,643 | 0,049026 | 88,53 | 0,046646 | 89,28 | 6/7 |
| Xylolabs MLX 3-bit | 4,221 | 0,098257 | 86,02 | 0,103999 | 84,87 | 5/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) especificos de esta cuantizacion en la informacion disponible. Los datos de KL y acuerdo top-1 frente al BF16 del autor son las unicas metricas centrales disponibles.

## Requisitos de hardware

- VRAM: no disponible de forma oficial; el peso en disco es de 4,221 GB, por lo que se necesita al menos esa cifra de memoria unificada o VRAM mas el KV cache.
- Entorno objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) con MLX. No hay soporte documentado para GPU NVIDIA o AMD.
- Cabe en Mac consumer: con 8 GB de RAM unificada queda poco margen para contexto largo; con 16 GB o mas es una opcion razonable para uso interactivo.
- Despliegue: `mlx-lm` (`mlx_lm.generate`). No aplica vLLM, llama.cpp, Ollama ni TGI, dado el formato MLX. El autor incluye una "Model Zoo run guide" en modelzoo.xylolabs.com.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX 3-bit (este) | 4,221 GB | 128k | Llama 3.1 Community | 86,02 % top-1 W2; 5/7 respuestas | HF, MLX |
| Xylolabs MLX 4-bit | 4,643 GB | 128k | Llama 3.1 Community | 88,53 % top-1 W2; 6/7 respuestas | HF, MLX |
| Xylolabs MLX 6-bit | 6,525 GB | 128k | Llama 3.1 Community | 98,00 % top-1 W2; 6/7 respuestas | HF, MLX |
| meta-llama/Llama-3.1-8B-Instruct (BF16) | ~16 GB | 128k | Llama 3.1 Community | Referencia | HF, multiplataforma |

La eleccion practica esta clara: esta cuantizacion solo tiene sentido si el margen de memoria es tan justo que la variante de 4 bits no cabe. Frente a la 4-bit, sacrifica 2,51 puntos de acuerdo top-1 en WikiText-2 y una respuesta correcta (5/7 frente a 6/7) para ahorrar aproximadamente 420 MB.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada de forma apreciable la fidelidad: 86,02 % de acuerdo top-1 en WikiText-2 y 84,87 % en el conjunto held-out, frente a 99,15 % y 98,59 % en la variante de 8 bits.
- El propio autor la etiqueta como "below 4.5 bits per weight: for memory-limited use" y recomienda la 4-bit cuando la memoria lo permita.
- Riesgo de alucinacion y deriva lingueistica mayor que en el modelo BF16, especialmente en contextos largos; no se han publicado evaluaciones de seguridad especificas para esta cuantizacion.
- Sesgos heredados del dataset de preentrenamiento de Meta (mas de 15T de tokens de fuentes publicas en linea); no hay analisis de sesgos especifico de esta version.
- Licencia: Llama 3.1 Community License, con politica de uso aceptable (USE_POLICY.md). Requiere cumplir las condiciones de la licencia para uso comercial, incluida la clausula de atribucion "Built with Llama".
- Restriccion compatible con mlx-lm unicamente: no es ejecutable directamente en runtimes CUDA, GGUF o Inferencia con vLLM.
- El repo tiene 833 descargas y 0 likes, y una ventana de actualizacion reciente; no hay comunidad amplia que haya validado el comportamiento en produccion.
- El alcance del recuento de parametros aparece como no verificado en la ficha de Hugging Face.
- Limites idiomaticos: el modelo base puede degradar fuera de los ocho idiomas oficialmente soportados.
- El KV cache de la ventana de 128k tokens no esta incluido en el tamano de 4,221 GB y puede dominar el consumo de memoria en contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit
- Model card y guia de ejecucion: https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-mlx-3bit/
- Repositorio de la libreria MLX: https://github.com/ml-explore/mlx-lm
- Repositorio del quantizador del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3.1 Community: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Politica de uso aceptable: USE_POLICY.md (dentro del repo)
- Repositorio de Llama 3: https://github.com/meta-llama/llama3
