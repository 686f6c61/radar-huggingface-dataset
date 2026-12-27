# Xylolabs/Qwen3-4B-MLX-6bit

## Resumen

Xylolabs/Qwen3-4B-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo Qwen3-4B de Alibaba Qwen, publicada por Xylolabs para ejecucion en Apple Silicon. El modelo base es un transformer causal denso de 4.0B de parametros (3.6B sin embeddings) con 36 capas, GQA (32 cabezas de consulta y 8 de clave/valor) y una ventana de contexto nativa de 32.768 tokens ampliable a 131.072 mediante YaRN. La cuantizacion se realizo con OBS/GPTQ en formato afino de 6 bits con grupo de 64, produciendo un archivo safetensors de 3,366 GB (6,69 bits por peso).

La relevancia de esta ficha radica en que permite ejecutar Qwen3-4B en Macs con memoria unificada razonable, manteniendo una fidelidad muy alta frente al modelo BF16: la divergencia KL en WikiText-2 es 0,004043 y la coincidencia top-1 es 97,16 %, frente al 0,001937 y 97,88 % de la variante de 8 bits.

Qwen3 destaca por su soporte de modo de razonamiento (etiquetas think) conmutables dentro del mismo modelo, soporte de mas de 100 idiomas y dialectos, y capacidad de integracion con herramientas externas. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA (32Q/8KV) |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | MLX affine 6-bit (grupo 64) para atencion y MLP; 8-bit para embeddings y LM head; RMSNorms en BF16 |
| Idiomas soportados | mas de 100 idiomas y dialectos (segun model card del base; el repo no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 3,366 GB, 6,69 bits por peso |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B, un transformer causal denso de 36 capas con Grouped Query Attention (32 cabezas de consulta y 8 de clave/valor) y 4.0B de parametros totales, de los cuales 3.6B corresponden a parametros no de embedding. La cuantizacion de Xylolabs aplica OBS/GPTQ (una forma de GPTQ basada en ablation por observadores) para reducir los pesos a 6 bits en las proyecciones de atencion y MLP, manteniendo embeddings y LM head en 8 bits y las RMSNorms en BF16, lo que preserva la precision en las capas mas sensibles y reduce el impacto de la cuantizacion en la perplejidad.

Los datos de entrenamiento del modelo base no estan detallados en la informacion proporcionada. La model card del base menciona pretraining y post-training, un modo de razonamiento conmutado respecto a un modo sin razonamiento, y un enfoque orientado a seguir instrucciones y uso de herramientas. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el material disponible.

## Capacidades

- Generacion de texto en modo conversacional y modo razonamiento (etiquetas think), conmutables dentro del mismo modelo.
- Razonamiento logico, matematicas y generacion de codigo reforzados en modo razonamiento.
- Seguimiento de instrucciones y alineamiento con preferencias humanas (escritura creativa, role-playing, dialogos multi-turno).
- Integracion con herramientas externas (tool calling) en ambos modos.
- Capacidades de agente y razonamiento multi-paso, segun la model card del modelo base.
- Soporte multilingue de mas de 100 idiomas y dialectos, con traduccion e instrucciones multilingues.
- Ejecucion local en Apple Silicon mediante la libreria MLX.

## Casos de uso

- Asistentes de desarrollo local en macOS: integrado via mlx-lm, permite generar codigo y explicar fragmentos sin salir del portatil, aprovechando la ventana de 32.768 tokens para incluir varios archivos de contexto.
- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso gracias a la ventana de contexto, con la opcion de activar o no el modo de razonamiento segun la complejidad de la consulta.
- Generacion y revision de codigo en un entorno con tool calling: el modelo puede invocar funciones y encadenar pasos para probar y corregir fragmentos.
- Traduccion y redaccion multilingue: mas de 100 idiomas soportados permiten traducir contenido o asistir en escritura en idiomas minoritarios sobre hardware Apple.
- Prototipado de agentes en local: el modelo puede combinarse con herramientas externas para tareas multi-paso en pruebas de concepto, sin necesidad de GPU dedicada.
- Analisis de documentos largos en local: con la extension YaRN a 131.072 tokens se pueden procesar informes extensos, siempre que la memoria del equipo lo permita.
- Educacion y estudio offline: asistente de matematica y logica en modo razonamiento ejecutado en un Mac, sin envio de datos a la nube.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantizacion frente a Qwen/Qwen3-4B BF16 (step=1024), segun la model card del autor:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,274 | 0,001937 | 97,88 | 0,001736 | 97,89 | no disponible |
| Xylolabs MLX 6-bit | 3,366 | 0,004043 | 97,16 | 0,003486 | 97,42 | 6/7 |
| Xylolabs MLX 4-bit | 2,318 | 0,060429 | 89,18 | 0,067858 | 88,93 | no disponible |
| Xylolabs MLX 3-bit | 2,039 | 0,157093 | 84,89 | 0,138248 | 85,34 | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Tamano de pesos: 3,366 GB en 6 bits (6,69 bits por peso); el repo ocupa 3,4 GB.
- RAM/VRAM estimada: alrededor de 3,5 a 4,5 GB para pesos y overhead asociado; el material no cuantifica memoria unificada ni VRAM recomendada.
- Hardware objetivo: Apple Silicon (M1, M2, M3 y superiores) mediante MLX y la libreria mlx-lm.
- No esta disenado para GPU NVIDIA; para ese hardware existen los formatos GGUF o transformers del modelo base.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate --model Xylolabs/Qwen3-4B-MLX-6bit`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Alicacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-MLX-6bit | 4,0B (6-bit) | 32.768 / 131.072 con YaRN | 97,16 % top-1 (WikiText-2), KL 0,004043 | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3-4B-MLX-8bit | 4,0B (8-bit) | 32.768 / 131.072 con YaRN | 97,88 % top-1, KL 0,001937 | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3-4B-MLX-4bit | 4,0B (4-bit) | 32.768 / 131.072 con YaRN | 89,18 % top-1, KL 0,060429 | Apache 2.0 | MLX safetensors |
| Qwen/Qwen3-4B (BF16) | 4,0B | 32.768 / 131.072 con YaRN | referencia (KL 0) | Apache 2.0 | safetensors |

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una degradacion medible frente al BF16 (KL 0,004043 en WikiText-2 y 6/7 en la comprobacion de respuestas), aunque mucho menor que la de 4 bits.
- Restringido a ejecucion en Apple Silicon con MLX; no es directamente utilizable en CUDA sin conversion al formato del modelo base.
- El modelo base puede requerir presencia_penalty de 1,5 para evitar repeticiones infinitas segun la model card de Qwen; ajustar los parametros de muestreo es recomendable.
- Riesgo de alucinacion propio de modelos de 4B de parametros, sin cuantificar en esta informacion.
- El numero de idiomas (100+) procede de la model card del base; no se verifican capacidades especificas por idioma en esta cuantizacion.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones de atribucion y aviso habituales.
- El conteo de parametros del repo no ha sido verificado; los datos de tamano provienen de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen3-4b-mlx-6bit/
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Variantes MLX 8bit, 6bit, 4bit y 3bit en https://huggingface.co/Xylolabs
- Papers referenciados en tags: arxiv:2309.00071 y arxiv:2505.09388
