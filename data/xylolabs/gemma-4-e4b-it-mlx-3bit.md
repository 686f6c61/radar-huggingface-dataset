# Xylolabs/gemma-4-E4B-it-MLX-3bit

## Resumen

`Xylolabs/gemma-4-E4B-it-MLX-3bit` es una cuantizacion de 3 bits en formato MLX del modelo `google/gemma-4-E4B-it`, desarrollado por Google DeepMind. Xylolabs ha aplicado tecnicas OBS/GPTQ para reducir el peso del modelo a 3,715 GB manteniendo una fidelidad razonable respecto a la referencia BF16, lo que facilita su ejecucion en equipos Apple Silicon con memoria unificada limitada.

El modelo base pertenece a la familia Gemma 4, disponible en variantes densas y MoE, con soporte multimodal (texto, imagen y audio en los tamanos E2B, E4B y 12B), ventana de contexto de hasta 128K tokens para los modelos pequenos y mas de 140 idiomas. La cuantizacion de 3 bits de Xylolabs esta pensada para escenarios con restricciones severas de memoria, sacrificando precision (KL de 0,29 en WikiText-2 frente al BF16) a cambio de un tamano de archivo muy reducido.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de ultima generacion en portatiles con Apple Silicon mediante `mlx-lm`, sin necesidad de GPUs dedicadas de gran VRAM, aunque con una degradacion medible en la calidad de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (modelo base E4B) |
| Tipos de cuantizacion | 3-bit (OBS/GPTQ), con precision mixta por capas: 3, 4, 6 y 8 bits |
| Idiomas soportados | Mas de 140 idiomas (modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 3,7 GB) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E4B-it` es un transformer multimodal de Google DeepMind que procesa texto, imagen (con soporte de relacion de aspecto y resolucion variable) y audio (nativo en E2B, E4B y 12B). Incluye modos de razonamiento configurables (etiquetas think), soporte nativo de rol `system` y function calling. La variante E4B dispone de ventana de contexto de 128K tokens.

La cuantizacion de Xylolabs emplea OBS/GPTQ con un mapa de precision por capas: `embed_tokens` (con `lm_head` atado) en 6 bits con group_size=128; `embed_tokens_per_layer` en 3 bits con group_size=128; proyecciones `per_layer_model_projection`, `per_layer_input_gate` y `per_layer_projection` en 8 bits con group_size=64; proyecciones de atencion `q,k,v,o` en 6 bits con group_size=64; `mlp.down_proj` en 4 bits con group_size=128; `mlp.gate` y `mlp.up_proj` en 3 bits con group_size=128; y pesos RMSNorm y `layer_scalar` en BF16. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto, razonamiento y codigo en el modelo base.
- Procesamiento multimodal: texto, imagen y audio (nativo en E4B).
- Modos de razonamiento configurables mediante etiquetas think.
- Soporte nativo de function calling y agentes autonomos.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingues en mas de 140 idiomas.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.
- Cuantizacion de 3 bits con precision mixta para reducir huella de memoria.

## Casos de uso

- Ejecucion local en portatiles Apple Silicon: con 3,715 GB de pesos, el modelo cabe en Mac con 8 GB de memoria unificada, permitiendo inferencia offline sin GPU dedicada mediante `mlx_lm.generate`.
- Prototipado rapido de asistentes conversacionales: el modelo base mantiene soporte de rol `system` y 128K de contexto, adecuado para iterar prompts en local antes de escalar a modelos mayores.
- Procesamiento multimodal en dispositivo: al conservar las capacidades de imagen y audio del E4B, puede usarse para descripcion de imagenes o transcripcion en entornos sin conexion.
- Agentes autonomos en local: el function calling nativo del modelo base permite construir agentes multi-paso ejecutados en el propio dispositivo para tareas de automatizacion personal.
- Evaluacion comparativa de cuantizaciones: la model card publica metricas KL y top-1 frente a BF16, lo que permite usar el modelo como referencia para estudiar el impacto de la cuantizacion de 3 bits.
- Generacion de codigo asistida en local: con el soporte de codigo del modelo base, puede integrarse en editores o scripts de linea de comandos en equipos sin GPU.
- Investigacion sobre tecnicas OBS/GPTQ: los pesos con precision mixta por capas sirven como caso de estudio reproducible para analizar el compromiso entre tamano y calidad.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a la referencia BF16 en `mlx-lm` (WikiText-2 `80x512`, chat en texto plano `38x512` y prosa reservada `40x512`):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 3,715 | 0,290100 | 77,42% | 0,225526 | 83,02% | 0,255459 | 81,05% | 7/7 |
| Xylolabs MLX 4-bit | 5,282 | 0,041469 | 91,37% | 0,026450 | 94,22% | 0,034664 | 93,12% | 7/7 |
| Xylolabs MLX 8-bit | 7,930 | 0,007639 | 96,38% | 0,004035 | 97,72% | 0,007378 | 97,13% | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 3,7 GB para los pesos en 3 bits, mas overhead de ejecucion; el modelo esta pensado para entornos con menos de 4,5 bits por peso en escenarios limitados de memoria.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con memoria unificada; el formato MLX no esta orientado a GPUs NVIDIA.
- Cabe en GPU de consumo: si, en Mac con 8 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-lm` (libreria oficial del formato), con el comando `mlx_lm.generate --model Xylolabs/gemma-4-E4B-it-MLX-3bit --prompt "Hello"`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Fidelidad vs BF16 (WikiText-2 top-1) | Licencia | Plataforma |
|---|---:|---:|---:|---|---|
| Xylolabs MLX 3-bit (este) | 3,715 GB | 128K | 77,42% | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs MLX 4-bit | 5,282 GB | 128K | 91,37% | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs MLX 8-bit | 7,930 GB | 128K | 96,38% | Apache 2.0 | Apple Silicon (MLX) |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 3 bits degrada notablemente la fidelidad: KL de 0,29 en WikiText-2 y top-1 del 77,42% frente al BF16, lo que puede aumentar errores y alucinaciones en produccion.
- El formato MLX solo es compatible con Apple Silicon; no puede desplegarse en GPUs NVIDIA ni en servidores x86 con CUDA.
- Los parametros totales y activos no estan disponibles, por lo que no se puede confirmar si el E4B es denso o MoE ni dimensionar recursos con precision.
- El modelo base puede presentar sesgos propios de los datos de entrenamiento de Google DeepMind; no se detallan en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base `google/gemma-4-E4B-it` por si existieran condiciones adicionales.
- El numero de descargas (269) y likes (0) es bajo, lo que sugiere poca validacion comunitaria.
- No hay datos de latencia ni throughput publicados para estimar rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Google DeepMind: https://deepmind.google/models/gemma/
