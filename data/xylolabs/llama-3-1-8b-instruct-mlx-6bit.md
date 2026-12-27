# Xylolabs/Llama-3.1-8B-Instruct-MLX-6bit

## Resumen

Llama-3.1-8B-Instruct-MLX-6bit es una cuantizacion en 6 bits con el framework MLX de Apple del modelo instruido meta-llama/Llama-3.1-8B-Instruct (revision `0e9e39f249a1`), publicada por Xylolabs bajo la licencia comunitaria Llama 3.1. El modelo base es un transformer autorregresivo con Grouped-Query Attention (GQA), 8.000 millones de parametros, ventana de contexto de 128.000 tokens y entrenamiento sobre un corpus de mas de 15 billones de tokens con corte de conocimiento en diciembre de 2023.

La variante presentada ocupa 6,525 GB en disco (6,50 bits efectivos por peso) y emplea cuantizacion OBS/GPTQ con `group_size=64`, lo que la hace viable en equipos Apple Silicon para inferencia local de texto y codigo. Frente a una cuantizacion RTN convencional de 4 bits, el formato de 6 bits conserva una concordancia top-1 del 98,00 % en WikiText-2 (97,57 % en un conjunto held-out) respecto al modelo BF16 de referencia, con una divergencia KL de 0,002071.

Es relevante en el contexto actual porque permite desplegar un modelo instruido de gama media en Mac sin depender de GPUs de datacenter, manteniendo la fidelidad numerica del original en la mayor parte de las distribuciones de tokens evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con Grouped-Query Attention (GQA), 32 capas |
| Parametros totales | 8B (familia Llama 3.1-8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | 6-bit affine, `group_size=64` (cuantizacion OBS/GPTQ); `norm` en float16 |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (2 shards: `model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors`) |

## Arquitectura y entrenamiento

El modelo base de Meta es un transformer autorregresivo que emplea Grouped-Query Attention en las 32 capas para mejorar la escalabilidad de inferencia. El modelo instruido fue alineado mediante SFT y RLHF sobre el modelo preentrenado original, que se entrenó con un corpus nuevo de datos publicos en linea de mas de 15 billones de tokens y fecha de corte en diciembre de 2023. El lanzamiento original data del 23 de julio de 2024.

Xylolabs aplica sobre esa base una cuantizacion OBS/GPTQ con `group_size=64`, alcanzando 6,50 bits efectivos por peso. Segun el layout declarado en la model card, las matrices `embed_tokens`, `lm_head`, las proyecciones de atencion `q_proj`, `k_proj`, `v_proj`, `o_proj` en las 32 capas y las proyecciones MLP `gate_proj`, `up_proj`, `down_proj` tambien en las 32 capas se cuantizan a 6-bit affine (g64); las normas permanecen en float16. La cuantizacion se midio frente a la referencia BF16 con `bos=128000` y `step=256`, y la model card remite al articulo arXiv:2204.05149 (etiqueta `arxiv:2204.05149` del repositorio).

## Capacidades

- Generacion de texto multilingue conversacional en ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Generacion y finalizacion de codigo en contexto de dialogo instruido.
- Razonamiento de un solo turno y multi-turno con ventana de 128.000 tokens.
- Sigue instrucciones en formato dialogo (es una variante Instruct del modelo base).
- Capacidad de comparacion numérica verificada frente al BF16 de referencia: concordancia top-1 del 98,00 % en WikiText-2 y del 97,57 % en held-out, ademas de un `answer check` de 6/7 en el protocolo propio de Xylolabs.
- No se declaran capacidades de vision, audio, tool calling nativo, modo de razonamiento explicito ni agentes en la informacion disponible.

## Casos de uso

- Asistente de texto local en Apple Silicon: con 6,525 GB de pesos y 6 bits por peso, cabe en MacBooks y Mac Studio con memoria unificada de 16 GB o superior, permitiendo ejecutar un modelo de 8B con `mlx-lm` sin GPU dedicada.
- Generacion de codigo asistida en el editor: el modelo instruido de 8B puede resolver completaciones y explicaciones de fragmentos cortos con contexto moderado; el formato MLX permite integrarlo en herramientas locales tipo MLX-LM sin subir el codigo a la nube.
- Resumen y transformacion de documentos largos: la ventana de 128.000 tokens del modelo base permite procesar libros, actas o informes extensos en una sola pasada, siempre que la memoria unificada del dispositivo lo soporte.
- Prototipado de chatbots de atencion al cliente en varios idiomas: la model card declara soporte para ocho idiomas, lo que permite una primera version multilingue sin models separados.
- Evaluacion academica en entornos donde no se puede usar GPU NVIDIA: MLX es una libreria nativa de Apple y encaja en laboratorios con hardware Mac, donde este formato 6-bit mantiene fidelidad numerica alta respecto al BF16.
- Comparacion de esquemas de cuantizacion: el repositorio publica tablas KL y top-1 frente a BF16 para 8, 6, 4 y 3 bits, por lo que sirve como referencia replicable en estudios de cuantizacion.
- Despliegue en una sola maquina de desarrollo sin conexion: el modelo cabe en disco y memoria sin requerir orquestacion de servidores.

## Benchmarks y rendimiento

La model card solo reporta metricas de fidelidad respecto al modelo base en BF16, sin benchmarks tipo MMLU, HumanEval ni GSM8K. Las metricas disponibles son de la cuantizacion frente a la referencia:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,532 | 0,000373 | 99,15 | 0,000483 | 98,59 | 6/7 |
| Xylolabs MLX 6-bit | 6,525 | 0,002071 | 98,00 | 0,002190 | 97,57 | 6/7 |
| Xylolabs MLX 4-bit | 4,643 | 0,049026 | 88,53 | 0,046646 | 89,28 | 6/7 |
| Xylolabs MLX 3-bit | 4,221 | 0,098257 | 86,02 | 0,103999 | 84,87 | 5/7 |

No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) publicados en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 6,525 GB solo de pesos; contar con al menos 12-16 GB de memoria unificada para margen de KV cache y activaciones.
- Plataforma: Apple Silicon exclusivamente, porque la libreria es MLX; no hay soporte declarado para CUDA ni para GPUs de clase A100, H100 o RTX 4090 en este repo.
- Ejecucion en MacBook Air/Pro y Mac Studio con 16 GB o mas: el modelo cabe siempre que se gestione la longitud de contexto (la ventana de 128k consume memoria significativa del KV cache y puede no caber en 16 GB).
- Opciones de despliegue: `mlx-lm` (comando de ejemplo: `mlx_lm.generate --model Xylolabs/Llama-3.1-8B-Instruct-MLX-6bit --prompt "..."`). No aplica vLLM ni llama.cpp ni Ollama para este formato de pesos.
- Latencia y throughput estimados: no disponibles.
- Se advierte en la model card que el deficit de memoria es la restriccion principal; la version de 3 bits se ofrece explicitamente para uso limitado por memoria (pesos de 4,221 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct-MLX-6bit | 8B | 128.000 | 6-bit (6,50 bpp, 6,525 GB) | Llama 3.1 Community License | Hugging Face, MLX |
| Xylolabs Llama-3.1-8B-Instruct-MLX-4bit | 8B | 128.000 | 4-bit (4,643 GB) | Llama 3.1 Community License | Hugging Face, MLX |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128.000 | BF16 (referencia) | Llama 3.1 Community License | Hugging Face |
| Llama 4-bit RTN (baseline citado en la model card) | 8B | 128.000 | 4-bit RTN | Llama 3.1 Community License | Referenciado en `BENCHMARKS.md`, no detallado |

No se dispone de datos comparativos con modelos alternativos de otros fabricantes (p. ej. Qwen, Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros de la ficha no ha sido verificado por la plataforma y no debe usarse para inferir tamano de pesos ni VRAM.
- La cuantizacion introduce divergencia numerica: 98,00 % de concordancia top-1 en WikiText-2 frente al BF16 (1,9 puntos porcentuales de perdida). En problemas de razonamiento o seguimiento de instrucciones sensible, esta perdida puede amplificarse.
- Riesgo de alucinacion inherido del modelo base Llama 3.1-8B-Instruct; no hay datos especificos de evaluacion de alucinacion en esta ficha.
- Sesgos: no hay documentacion especifica sobre sesgos del modelo cuantizado; la model card original de Meta es de caracter general.
- Restricciones de licencia: Llama 3.1 Community License (incluye la Aceptable Use Policy en `USE_POLICY.md`); su uso comercial esta permitido con condiciones (aviso a Meta y restricciones de uso de outputs, entre otras; consultar el texto completo).
- Solo funciona en Apple Silicon (MLX); no es portable a CUDA ni a servidores x86 sin conversiones adicionales.
- El modelo es de texto unicamente; no hay capacidades multimodales.
- La ventana de 128.000 tokens del modelo base puede exceder la memoria disponible en Macs domesticos; en la practica conviene validar la longitud de contexto real soportada en cada dispositivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-6bit
- Model Zoo run guide (Xylolabs): https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Articulo citado (arXiv:2204.05149): https://arxiv.org/abs/2204.05149
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
