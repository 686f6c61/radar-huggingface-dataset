# Xylolabs/Qwen3.5-4B-Base-MLX-3bit

## Resumen

Qwen3.5-4B-Base-MLX-3bit es una cuantizacion a 3 bits del modelo base Qwen3.5-4B-Base de Alibaba Qwen, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en hardware Apple Silicon. El modelo original es un transformer causal hibrido de 4B parametros que combina capas de atencion lineal Gated DeltaNet con capas de atencion completa, disenado para inferencia de alto rendimiento. Esta version reduce el peso del repositorio a 1,9 GB (1,833 GB de pesos) frente a los aproximadamente 8 GB del modelo en BF16, lo que permite ejecutarlo en equipos con memoria unificada limitada.

La cuantizacion emplea una tecnica propia de Xylolabs descrita como "Full-Hessian Block-OBS + Intra-Block GPTQ", con un mapa de precision mixta: la mayoria de proyecciones de atencion y MLP quedan en 3 bits, mientras que las proyecciones de atencion lineal `in_proj_a` e `in_proj_b` se mantienen en 8 bits y los embeddings en 4 bits. El resultado es una perdida de fidelidad medible pero contenida: un KL de 0,111 frente a la referencia BF16 en WikiText-2 y un 82,93% de acuerdo top-1, con 6 de 7 comprobaciones de respuesta superadas en decodificacion greedy.

Es relevante para desarrolladores que quieran evaluar modelos de la familia Qwen3.5 en Macs sin GPU dedicada, o para quienes necesiten un modelo pequeno de proposito general con licencia Apache 2.0 y un equilibrio agresivo entre tamano y calidad. No obstante, al ser una cuantizacion de un modelo base (no instruct), su uso directo en conversacion es limitado y esta pensado para fine-tuning, evaluacion o experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + atencion completa, con FFN; incluye codificador de vision en el modelo original |
| Parametros totales | 4.205.751.296 (4B) |
| Parametros activos | no disponible (no se indica que sea MoE en esta variante) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (mayoria de proyecciones), 8 bits (in_proj_a, in_proj_b), 4 bits (embeddings), BF16/FP32 (normas y parametros de GatedDeltaNet) |
| Idiomas soportados | no disponible en esta ficha (el modelo base declara 201 idiomas y dialectos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B-Base es un transformer causal con una disposicion hibrida de 32 capas: 8 bloques compuestos por 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de atencion completa (Gated Attention), cada una con su FFN. La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128, y una dimension oculta de 2560. El vocabulario es de 248.320 tokens (con padding). El modelo original incluye ademas un codificador de vision, fruto de un entrenamiento multimodal con fusion temprana, aunque esta cuantizacion se centra en el modelo de lenguaje.

El entrenamiento del base combina pre-entrenamiento y post-entrenamiento, con RL a gran escala en entornos multiagente y soporte declarado de 201 idiomas. Los detalles exactos de tokens de entrenamiento, composicion del dataset y tecnicas de alineacion (RLHF/DPO) no se detallan en la informacion disponible. La cuantizacion de Xylolabs aplica un metodo de dos pasadas con Hessiano completo (Block-OBS) mas GPTQ intra-bloque, evaluado contra la referencia PyTorch BF16 con control de auto-KL nulo.

## Capacidades

- Generacion de texto autoregresiva y modelado de lenguaje; al ser un modelo base, no esta alineado para instrucciones ni conversacion directa.
- Razonamiento, codigo y matematicas heredados del modelo base Qwen3.5-4B, aunque degradados por la cuantizacion a 3 bits.
- Capacidades multimodales (vision) presentes en el modelo original, no garantizadas en esta cuantizacion centrada en el modelo de lenguaje.
- Soporte de tool calling y function calling: no confirmado para esta variante; el modelo base Qwen3.5 lo contempla en su ecosistema.
- Razonamiento multi-paso y agentes: herencia del entrenamiento RL del base, sin validacion especifica en esta cuantizacion.
- Capacidades multilingues amplias segun el modelo base (201 idiomas), si bien la ficha de esta cuantizacion no las verifica.
- Etiquetas think: el modelo base Qwen3.5 las emplea; no se confirma su comportamiento en esta variante cuantizada.

## Casos de uso

- Experimentacion en Apple Silicon: ejecutar un modelo de 4B en Macs con memoria unificada limitada usando `mlx_lm.generate`, gracias a los 1,833 GB de pesos.
- Fine-tuning con LoRA: el modelo base admite PEFT y los tokens de control `<|im_start|>`/`<|im_end|>` estan entrenados para ello, lo que facilita adaptaciones sin reentrenar embeddings.
- Evaluacion de tecnicas de cuantizacion: util como referencia para comparar el metodo Full-Hessian Block-OBS + GPTQ de Xylolabs frente a otras cuantizaciones (4, 6 y 8 bits del mismo autor).
- Prototipado de pipelines de generacion de texto en local: ideal para pruebas de concepto sin depender de GPU dedicada ni servicios en la nube.
- Investigacion en eficiencia de inferencia: permite medir latencia y throughput en hardware Apple con un modelo hibrido de atencion lineal.
- Generacion de texto en entornos con restricciones de memoria: escenarios embebidos o portatiles donde 8 GB de pesos no son viables.
- Base para experimentos de in-context learning: al ser un modelo pre-entrenado, sirve para estudiar few-shot sin sesgos de alineacion instruccional.

## Benchmarks y rendimiento

Metricas de fidelidad frente a la referencia PyTorch BF16, medidas en WikiText-2 (80x512) y prosa reservada (40x512):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 1,833 | 0,110838 | 82,93% | 0,118319 | 82,63% | 6/7 |
| Xylolabs MLX 4-bit | 2,367 | 0,033138 | 89,56% | 0,035189 | 89,90% | 7/7 |
| Xylolabs MLX 6-bit | 3,418 | 0,002718 | 96,88% | 0,002808 | 96,92% | 7/7 |
| Xylolabs MLX 8-bit | 4,470 | 0,000744 | 97,96% | 0,000733 | 98,17% | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 1,9 GB para los pesos en 3 bits; con overhead de ejecucion en MLX, se recomienda al menos 4 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el formato MLX; no es compatible directamente con CUDA sin conversion.
- Cabe en GPU consumer: si, en cualquier Mac con 8 GB o mas de memoria unificada; en el ecosistema NVIDIA requeriria conversion a otro formato (GGUF, GPTQ) no incluida en este repositorio.
- Opciones de despliegue: `mlx-lm` (libreria nativa); no se proporcionan pesos GGUF, por lo que llama.cpp u Ollama no lo consumen directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-MLX-3bit | 4B | no disponible | 3 bits mixta | apache-2.0 | MLX safetensors |
| Xylolabs/Qwen3.5-4B-Base-MLX-4bit | 4B | no disponible | 4 bits | apache-2.0 | MLX safetensors |
| Xylolabs/Qwen3.5-4B-Base-MLX-8bit | 4B | no disponible | 8 bits | apache-2.0 | MLX safetensors |
| Qwen/Qwen3.5-4B-Base (original) | 4B | no disponible | BF16 | apache-2.0 | safetensors |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad notable: KL de 0,111 y top-1 del 82,93% implican degradacion apreciable frente a BF16; no apto para tareas que exijan alta fidelidad.
- Modelo base sin alineacion: no responde de forma fiable a instrucciones ni mantiene conversacion; no debe usarse como asistente directo.
- Riesgo de alucinacion: inherente a modelos de lenguaje y acentuado por la cuantizacion agresiva a 3 bits.
- Idiomas: la ficha no verifica el soporte multilingue real tras la cuantizacion, aunque el base declara 201 idiomas.
- Contexto: la longitud de contexto no se especifica en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Dependencia de hardware Apple: el formato MLX limita el despliegue fuera del ecosistema Apple Silicon.
- Capacidades multimodales no garantizadas: la cuantizacion se centra en el modelo de lenguaje y no confirma el codificador de vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Cuantizacion 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-4bit
- Cuantizacion 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-6bit
- Cuantizacion 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-8bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio de la tecnica de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
