# Xylolabs/Surogate3.7-35B-A3B-MLX-4bit

## Resumen

Surogate3.7-35B-A3B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo surogate/Surogate3.7-35B-A3B, publicada por Xylolabs para su ejecucion en Apple Silicon mediante ml-explore/mlx-lm. El modelo base es un transformer de tipo MoE (tag `qwen3_5_moe`) con 35B de parametros totales y 3B activos por token, y la cuantizacion emplea una mezcla de precisiones 4/6/8 bits con cuantizacion affine de grupo 64 y normas, escalas y sesgos en BF16.

La ficha resulta relevante porque demuestra que un MoE de 35B puede caber en un MacBook Pro con 36 GB de memoria unificada manteniendo una fidelidad alta respecto al BF16: 0,026673 de KL media en WikiText-2 y 93,07 % de acuerdo top-1, con un tamano de pesos de 21,39 GB. La licencia Apache 2.0 y el pipeline image-text-to-text lo situan en el espacio de modelos multimodales conversacionales, aunque la model card no detalla las capacidades de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_5_moe`) |
| Parametros totales | 35B (segun la denominacion del modelo) |
| Parametros activos | 3B (segun la denominacion del modelo) |
| Longitud de contexto | 32K (contexto maximo indicado en la tabla de hardware) |
| Tipos de cuantizacion | 4 bits MLX con mezcla 4/6/8 bits, affine g=64, normas/escalas/sesgos en BF16 (existe variante 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de mezcla de expertos (MoE) identificada en los tags como `qwen3_5_moe`, con 35B de parametros totales de los que se activan aproximadamente 3B por token. La cuantizacion de Xylolabs aplica precisiones mixtas (4, 6 y 8 bits) con cuantizacion affine en grupos de 64, manteniendo normas, escalas y sesgos en BF16 para reducir la degradacion. El resultado son 21,39 GB de pesos frente a los 36,83 GB de la variante de 8 bits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO ni innovaciones tecnicas del modelo base. La model card de esta cuantizacion solo documenta el proceso de cuantizacion y sus metricas de fidelidad.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), aunque no se detallan las tareas de vision concretas.
- Razonamiento y generacion de codigo: no documentado explicitamente en la model card.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan declarados).
- Modo de razonamiento con etiquetas think: no disponible.
- Ejecucion local en Apple Silicon mediante MLX.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.generate` en equipos con 36 GB o mas de memoria unificada, ofreciendo un asistente de chat privado sin conexion a la nube.
- Analisis de documentos e imagenes en escritorio: al declarar el pipeline image-text-to-text, puede usarse para describir o extraer informacion de imagenes junto con texto en flujos de trabajo locales.
- Prototipado de aplicaciones con contexto largo: la ventana de 32K permite procesar documentos extensos o conversaciones multi-turno en un portatil con 48 GB.
- Investigacion sobre cuantizacion: el modelo sirve como referencia para estudiar el impacto de cuantizaciones mixtas 4/6/8 bits en modelos MoE, con metricas KL y top-1 publicadas.
- Despliegue en estaciones de trabajo Mac Studio: con 128 GB o 256 GB se puede servir el modelo con contexto de 32K para equipos de desarrollo que requieran inferencia local.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de variantes 4 bits y 8 bits permite medir el compromiso entre tamano (21,39 GB frente a 36,83 GB) y fidelidad (93,07 % frente a 95,15 % top-1).

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a la referencia BF16 (divergencia KL media y acuerdo top-1):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 21,39 GB | 0,026673 | 93,07 % | 0,041799 | 92,94 % |
| Xylolabs MLX 8-bit | 36,83 GB | 0,012688 | 95,15 % | 0,014562 | 95,72 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 21,39 GB de pesos; la model card indica que cabe en un MacBook Pro con 36 GB de memoria unificada con contexto de 32K.
- GPU compatibles: Apple Silicon (MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra) mediante MLX. No hay soporte documentado para GPU NVIDIA en esta cuantizacion.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 36 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx_lm.generate` (ml-explore/mlx-lm) y la guia del Model Zoo de Xylolabs. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Surogate3.7-35B-A3B-MLX-4bit | 35B totales / 3B activos | 32K | Apache 2.0 | Hugging Face (MLX) |
| Surogate3.7-35B-A3B-MLX-8bit | 35B totales / 3B activos | 32K | Apache 2.0 | Hugging Face (MLX) |
| Surogate3.7-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento en tareas para comparar con modelos de otros autores.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce degradacion medible: 0,026673 de KL en WikiText-2 y 93,07 % de acuerdo top-1 frente al BF16, inferior a la variante de 8 bits (95,15 %).
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos del modelo base.
- Los idiomas soportados no estan declarados, por lo que el rendimiento multilingue es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento no estan documentados en esta ficha.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPU NVIDIA o entornos CUDA.
- El contexto maximo documentado es de 32K; no hay informacion sobre extensiones de contexto.
- El pipeline image-text-to-text sugiere capacidades de vision, pero no se detallan tareas, resoluciones ni calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Variante 8 bits: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-8bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/surogate3.7-35b-a3b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
