# Xylolabs/Qwen3.8-27B-MLX-4bit

## Resumen

Xylolabs/Qwen3.8-27B-MLX-4bit es una cuantizacion en 4 bits, en formato MLX, del modelo Qwen/Qwen3.8-27B, realizada por Xylolabs para su uso con `mlx-lm` y `oMLX` en hardware de Apple Silicon. El repositorio contiene pesos en safetensors con una libreria `mlx` y un pipeline declarado de `image-text-to-text`, aunque la model card indica que se trata de pesos "text-only" del modelo base, sin la torre de vision. El tamano del repositorio es de 15,7 GB, coherente con los 15,633 GB del fichero de pesos de 4 bits.

El modelo resuelve el problema de ejecutar un modelo de 27B parametros en equipos con memoria unificada limitada (Mac con 24-32 GB de RAM), manteniendo una divergencia KL media de 0,024419 frente a los pesos BF16 en WikiText-2. Es relevante porque incluye un drafter MTP de 8 bits (`model-mtp.safetensors`, 500 MB) que habilita decodificacion especulativa en `oMLX >= 0.8.6rc1`, ademas de modo de pensamiento activado por defecto con las etiquetas think.

La licencia es Apache 2.0 y el modelo base es Qwen/Qwen3.8-27B. No se proporcionan datos sobre numero de parametros activos, longitud de contexto efectiva ni idiomas soportados en la informacion disponible; la ficha los marca como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun tag `qwen3_5`); no disponible el detalle interno |
| Parametros totales | 27B en el modelo base (Qwen/Qwen3.8-27B); no disponible el recuento exacto del checkpoint cuantizado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el autor publica tambien 8-bit, 6-bit, 3-bit y GGUF Q4_K_M como referencias comparables |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors; drafter MTP en `model-mtp.safetensors` |

## Arquitectura y entrenamiento

El checkpoint es una conversion y cuantizacion a 4 bits en formato MLX de los pesos de Qwen/Qwen3.8-27B, realizado por Xylolabs. La model card no documenta la arquitectura interna del modelo base (atencion, capas, tipo de normalizacion, mecanismos de atencion lineal o hibrida) ni el regimen de entrenamiento (tokens, composicion del dataset, RLHF, DPO). Los tags del repositorio incluyen `qwen3_5`, lo que vincula el modelo base a la generacion Qwen3.5.

La innovacion destacable en este repositorio es la cuantizacion calibrada con metricas de fidelidad frente a BF16, y la inclusion de un drafter MTP de 8 bits (29 tensores `language_model.mtp.*`, derivados del commit `37561816e6`) para decodificacion especulativa en `oMLX`. El modelo tiene modo de pensamiento activado por defecto y puede desactivarse con `--chat-template-config '{"enable_thinking": false}'`.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Modo de razonamiento ("responses" con etiquetas think) activado por defecto; desactivable via configuracion de plantilla de chat.
- Decodificacion especulativa con drafter MTP de 8 bits en `oMLX >= 0.8.6rc1`.
- Inferencia en Apple Silicon mediante `mlx-lm` (version 0.32.2 en el quickstart) y `oMLX`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no documentado en la model card.
- Vision: el tag de pipeline indica `image-text-to-text`, pero la card aclara que los pesos son "text-only" del modelo base; no se confirma soporte multimodal en este repositorio.

## Casos de uso

- Interaccion conversacional local en Mac: usar `mlx_lm.chat` con el checkpoint 4-bit para conversaciones multi-turno en equipos de 24-32 GB de memoria unificada, evitando los 29 GB del checkpoint 8-bit.
- Razonamiento con modo "thinking" en entornos sin GPU dedicada: usar `mlx_lm.generate` con el modo de pensamiento activado por defecto para tareas que requieren razonamiento paso a paso.
- Aceleracion con decodificacion especulativa en `oMLX`: habilitar `mtp_enabled = true` para reducir la latencia de generacion aprovechando el drafter MTP de 8 bits.
- Evaluacion comparativa de cuantizaciones: utilizar las metricas proporcionadas (KL y top-1 frente a BF16) para elegir entre 3, 4, 6 y 8 bits en funcion del presupuesto de memoria.
- Prototipado de agentes de codigo: la model card incluye un "Quickstart with agents" pensado para que un agente de codigo ejecute el modelo en `mlx-lm`.
- Baseline local para investigacion: usar los 15,6 GB del checkpoint 4-bit como referencia reproducible frente a BF16 en tareas de evaluacion de WikiText-2, chat y held-out.
- Comparativa de formatos MLX frente a GGUF: emplear la referencia Q4_K_M (16,56 GB) frente al MLX 4-bit (15,63 GB) para decidir el formato de despliegue.

## Benchmarks y rendimiento

Metricas de fidelidad frente a BF16 publicadas por el autor (cada valor promedia WikiText-2, chat y held-out):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 15,633 GB | 0,024419 | 92,245% | 0,033275 | 93,908% | 0,044713 | 92,137% |
| Xylolabs MLX 8-bit | 29,080142 GB | 0,000384 | 99,186% | 0,001776 | 99,294% | 0,000244 | 99,078% |
| Xylolabs MLX 6-bit | 22,356806 GB | 0,001938 | 97,304% | 0,005080 | 97,804% | 0,003460 | 97,755% |
| Xylolabs GGUF Q4_K_M (referencia) | 16,564259 GB | 0,007451 | 96,123% | 0,014151 | 96,510% | 0,018714 | 95,804% |
| Xylolabs MLX 3-bit | 13,901351 GB | 0,071032 | 88,755% | 0,134871 | 88,892% | 0,124342 | 88,147% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el fichero de pesos ocupa 15,633 GB; conviene anadir memoria para KV cache, buffer y sistema operativo. El checkpoint 8-bit (29,08 GB) y el 6-bit (22,36 GB) requieren configuraciones con mas memoria.
- Hardware objetivo: Apple Silicon con memoria unificada (Mac con 24-32 GB o superior, segun experimentos del usuario); no es compatible con GPU CUDA al emplear la libreria `mlx`.
- Cabida en GPU de consumo: no aplica GPU discreta; el formato MLX esta pensado para Apple Silicon.
- Opciones de despliegue: `mlx-lm` (0.32.2 en el quickstart) y `oMLX` (>= 0.8.6rc1 para el drafter MTP). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en este repositorio; para eso el autor remite a su version GGUF.
- Latencia y throughput: no disponibles. La card indica que el MTP de 8 bits habilita decodificacion especulativa, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-MLX-4bit | 27B (base) | no disponible | 15,633 GB | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3.8-27B-MLX-6bit | 27B (base) | no disponible | 22,356806 GB | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3.8-27B-MLX-8bit | 27B (base) | no disponible | 29,080142 GB | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3.8-27B-GGUF (Q4_K_M) | 27B (base) | no disponible | 16,564259 GB | Apache 2.0 | GGUF |
| Xylolabs/Qwen3.8-27B-MLX-3bit | 27B (base) | no disponible | 13,901351 GB | Apache 2.0 | MLX safetensors |

Comparado con las cuantizaciones del mismo autor, el MLX 4-bit ofrece un 92,2% de top-1 medio a 15,6 GB, frente al 96,1% del GGUF Q4_K_M (un 5,9% mas grande) y al 97,3% del MLX 6-bit (un 43% mas grande). El 3-bit reduce el tamano a 13,9 GB pero baja al 88,8% de top-1. No se dispone de datos frente a modelos de otros autores.

## Limitaciones y advertencias

- El modelo es solo texto segun la model card ("Text-only MLX weights"), pese al tag de pipeline `image-text-to-text`; no debe asumirse vision en este repositorio.
- Al ser una cuantizacion 4-bit, existe perdida medible de fidelidad frente a BF16: KL de 0,024 a 0,045 y top-1 del 92-94% segun dominio.
- El modo de pensamiento esta activado por defecto y aumenta la latencia de las respuestas; debe desactivarse explicitamente si no se necesita.
- Requiere libreria `mlx` y, por tanto, hardware Apple Silicon; no hay soporte documentado para CUDA ni para parsers de inferencia tipo vLLM.
- El drafter MTP solo funciona en `oMLX >= 0.8.6rc1`; versiones anteriores no lo aprovechan.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar `NOTICE` por la atribucion de la conversion y cuantizacion.
- Los recuentos de parametros del repositorio estan sin verificar segun la informacion proporcionada; no se debe inferir VRAM a partir de ellos.

## Enlaces

- Repositorio: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit
- MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit
- MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit
- GGUF (Q4_K_M): https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.8-27b-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
