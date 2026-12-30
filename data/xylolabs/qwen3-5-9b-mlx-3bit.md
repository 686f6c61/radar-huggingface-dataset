# Xylolabs/Qwen3.5-9B-MLX-3bit

## Resumen

Xylolabs/Qwen3.5-9B-MLX-3bit es una cuantizacion de 3 bits en formato MLX de Qwen/Qwen3.5-9B, publicada por Xylolabs para ejecucion sobre Apple Silicon mediante `mlx-lm`. El modelo base es un transformer hibrido de 9.000 millones de parametros de Qwen, con arquitectura Gated DeltaNet combinada con atencion con compuertas y FFN, y una longitud de contexto nativa de 262.144 tokens.

El objetivo de esta variante es reducir el peso en disco a unos 4,98 GB para inferencia en equipos con memoria unificada limitada, sacrificando fidelidad numerica respecto al modelo en BF16: el KL sobre WikiText-2 sube a 0,062546 y la coincidencia top-1 baja a 88,667 % (frente a 0,000573 KL y 99,05 % top-1 en la variante MLX de 8 bits). Se distribuye bajo licencia Apache 2.0.

La relevancia practica de esta publicacion es que permite ejecutar en local, en portatiles y equipos de sobremesa con Apple Silicon y poca memoria unificada, un modelo de la generacion Qwen3.5 con soporte de decodificacion especulativa MTP y contexto de cientos de miles de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Gated Attention + FFN, con MTP entrenado en varios pasos |
| Parametros totales | 9B (modelo base Qwen/Qwen3.5-9B) |
| Parametros activos | No disponible (el modelo base describe MoE disperso en su arquitectura hibrida, pero la model card no desglosa parametros activos) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | 3 bits con cuantizacion afin de grupo de tamano 64 (OBS/GPTQ); mapa de precision mixta: 3-bit y 4-bit en atencion y capas sensibles, 6-bit en embeddings y LM head, RMSNorm en BF16 |
| Idiomas soportados | 201 idiomas y dialectos segun la model card del modelo base; no se especifica lista detallada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (tamano de repo 5,0 GB; pesos aproximadamente 4,98 GB) |

Otros datos de configuracion del modelo base: dimension oculta 4096, 32 capas, layout `8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN))`, embedding de 248.320 tokens, FFN con dimension intermedia 12.288, 32 cabezas lineales para V y 16 para QK en Gated DeltaNet (dimension 128), 16 cabezas Q y 4 KV en Gated Attention (dimension 256).

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B combina bloques de Gated DeltaNet, un mecanismo de atencion lineal, con bloques de Gated Attention en una proporcion de 3 bloques DeltaNet por cada bloque Gated Attention dentro de cada uno de los 8 grupos del layout. El modelo es de tipo causal con codificador de vision (fusion temprana multimodal durante el preentrenamiento) y se ha entrenado con preentrenamiento multimodal mas postentrenamiento con aprendizaje por refuerzo escalado a entornos con millones de agentes. Incluye MTP (multi-token prediction) entrenado en varios pasos, lo que habilita decodificacion especulativa en servidores compatibles como `oMLX >= 0.8.6rc1`.

La cuantizacion de Xylolabs no es uniforme: aplica OBS/GPTQ con tamano de grupo 64 para decidir precision por capa. Las proyecciones MLP (`gate/up/down_proj`) quedan en 3 bits afines, la atencion y las capas tempranas y tardias sensibles usan una mezcla de 3 y 4 bits, los embeddings y el LM head se mantienen en 6 bits y los RMSNorm en BF16. La model card indica que los pesos de 3 bits se reconstruyeron con OBS/GPTQ el 6 de diciembre de 2026.

Los datos concretos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se detallan en la informacion disponible mas alla de la mencion general a preentrenamiento, postentrenamiento y RL escalado.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`).
- Razonamiento, matematicas y generacion de codigo, segun los benchmarks declarados para la familia Qwen3.5.
- Comprension visual: el modelo base es multimodal con codificador de vision y fusion temprana, aunque esta variante cuantizada no documenta explicitamente el soporte de entradas de imagen en MLX.
- Soporte de agentes y razonamiento multi-paso, con generalizacion obtenida mediante RL en entornos multiagente.
- Cobertura multilingue amplia: 201 idiomas y dialectos declarados.
- Etiquetas think para modos de razonamiento, heredadas de la familia Qwen3.5 (la model card mostrada no lo detalla).
- Decodificacion especulativa mediante MTP, activable con `mtp_enabled = true` en `oMLX >= 0.8.6rc1`.
- Contexto extremadamente largo: 262.144 tokens nativos y extension hasta 1.010.000 tokens.

## Casos de uso

- Atencion al cliente automatizada: gestion de conversaciones multi-turno con historial muy extenso gracias a la ventana de 262.144 tokens nativos, sin necesidad de resumir el historial.
- Asistente de codigo local en portatil Apple Silicon: ejecucion con `mlx_lm.generate` sobre pesos de 4,98 GB para autocompletado, explicacion de codigo y generacion de tests sin salir del equipo.
- Analisis de documentos largos: procesamiento de contratos, informes o expedientes completos que caben en el contexto extendido hasta 1.010.000 tokens.
- Agentes multi-paso en entornos de desarrollo: uso del modelo como planificador o ejecutor de subtareas con contexto persistente, aprovechando la formacion del modelo base en entornos de agentes.
- Traduccion y asistentes multilingues: despliegue en entornos con usuarios de hasta 201 idiomas y dialectos, con requisitos de memoria muy bajos.
- Prototipado de aplicaciones de IA en local sin GPU dedicada: iteracion de prompts y evaluacion cualitativa en Mac con memoria unificada limitada, dado el bajo peso del modelo.
- Inferencia con baja latencia en servidores Apple: habilitacion de decodificacion especulativa MTP en oMLX para acelerar la generacion frente a la decodificacion autoregresiva estandar.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al modelo Qwen3.5-9B en BF16 (evaluacion con `step=1024`), no resultados de tareas tipo MMLU o HumanEval para esta variante concreta.

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 9,805 | 0,000573 | 99,05 | 0,000343 | 98,65 |
| Xylolabs MLX 6-bit | 7,566 | 0,003068 | 97,27 | 0,002201 | 97,57 |
| Xylolabs MLX 4-bit | 5,990 | 0,024386 | 92,22 | 0,027930 | 92,30 |
| Xylolabs MLX 3-bit | 4,98 | 0,062546 | 88,667 | 0,082314 | 87,720 |

La model card referencia graficas propias de KL y de coincidencia top-1 frente a tamano, y un archivo `BENCHMARKS.md` del repositorio. Los resultados de benchmarks de la familia Qwen3.5-9B en BF16 se muestran en la model card del modelo base, pero la informacion recuperada no incluye la tabla numerica completa. No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta variante cuantizada.

## Requisitos de hardware

- Memoria: los pesos ocupan aproximadamente 4,98 GB en disco; la model card indica que la variante de 3 bits esta pensada para uso por debajo de 4,5 bits por peso en entornos con memoria limitada. La VRAM o memoria unificada necesaria para inferencia es superior al peso de los pesos por la cache KV y los buffers de activacion; no se proporciona una cifra oficial.
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4, especialmente configuraciones Pro/Max/Ultra) por el formato MLX; los pesos MLX no son compatibles con GPUs NVIDIA.
- Encaje en hardware de consumo: si, el objetivo declarado es ejecutarlo en equipos Apple Silicon con memoria unificada limitada.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), oMLX version 0.8.6rc1 o superior con `mtp_enabled = true` para decodificacion especulativa MTP. Las referencias de la model card base a vLLM, SGLang o KTransformers aplican al modelo en formato Transformers, no a esta copia MLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3.5-9B-MLX-3bit | 9B | 262.144 (ext. 1.010.000) | MLX 3-bit, 4,98 GB | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3.5-9B-MLX-4bit | 9B | 262.144 (ext. 1.010.000) | MLX 4-bit, 5,990 GB | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3.5-9B-MLX-6bit | 9B | 262.144 (ext. 1.010.000) | MLX 6-bit, 7,566 GB | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3.5-9B-MLX-8bit | 9B | 262.144 (ext. 1.010.000) | MLX 8-bit, 9,805 GB | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3.5-9B | 9B | 262.144 (ext. 1.010.000) | BF16 (Transformers) | Apache 2.0 | Hugging Face, Transformers, vLLM, SGLang |

Frente a la variante de 4 bits del mismo autor, la de 3 bits reduce el tamano un 16,8 % (de 5,990 a 4,98 GB) a cambio de empeorar la fidelidad top-1 en WikiText-2 de 92,22 % a 88,667 % y en held-out de 92,30 % a 87,720 %.

## Limitaciones y advertencias

- Perdida de precision relevante: la cuantizacion a 3 bits degrada la coincidencia top-1 por debajo del 89 % frente al BF16; no se recomienda para tareas sensibles a exactitud numerica o de razonamiento fino.
- La propia model card etiqueta esta variante como "for memory-limited use" y la situa por debajo de 4,5 bits por peso, es decir, como opcion de compromiso.
- Compatibilidad restringida: los pesos estan en formato MLX y requieren Apple Silicon con `mlx-lm` u oMLX; no se pueden cargar directamente en vLLM, TGI, llama.cpp ni GPUs NVIDIA.
- Riesgo de alucinacion: heredado del modelo base mas el introducido por la cuantizacion, sin evaluacion especifica de tasas de alucinacion publicada para esta variante.
- Sesgos: la model card no documenta evaluaciones de sesgo ni de seguridad para esta cuantizacion.
- Soporte de vision no verificado en la variante MLX: la model card base menciona codificador de vision, pero la card de esta cuantizacion no detalla como se cuantiza ni se ejecuta dicha parte.
- El recuento de parametros de la ficha de Hugging Face figura como no verificado; los datos de tamano proceden de la model card.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumple las condiciones de redistribucion, pero conviene revisar los terminos del modelo base Qwen3.5-9B.
- Los numeros de contexto extendido (hasta 1.010.000 tokens) son declaraciones del modelo base y no se han validado en esta cuantizacion de 3 bits.
- Sin datos publicados de latencia, throughput ni consumo de memoria unificada en esta variante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-mlx-3bit/
- Libreria ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio XylolabsInc/tensix-bfp-gptq (recursos de marca referenciados en la card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
