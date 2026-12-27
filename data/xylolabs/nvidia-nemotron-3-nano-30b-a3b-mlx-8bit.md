# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit es una cuantizacion en 8 bits en formato MLX, realizada por Xylolabs, del modelo NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 de NVIDIA Corporation. El modelo base es un modelo de generacion de texto y conversacional de la familia Nemotron 3 Nano, con 30.000 millones de parametros totales y 3.000 millones activos (arquitectura MoE, segun la nomenclatura 30B-A3B) y tipo de arquitectura `nemotron_h` en el ecosistema MLX.

Esta version cuantizada esta pensada para ejecutar el modelo en Apple Silicon mediante la libreria `mlx-lm` y `ml-explore/mlx-lm`, reduciendo el huella de memoria frente a los pesos BF16 de referencia. El repositorio ocupa 33,56 GB en disco y declara una cuantizacion de 8 bits afin (grupo de 64, con normas, escalas y sesgos en BF16), junto con una variante hermana de 4 bits (OBS) de 18,87 GB.

Es relevante para desarrolladores e investigadores que trabajan en Mac con memoria unificada de 48 GB o superior y quieren evaluar un modelo MoE de gran tamano con calidad cercana al modelo BF16 de referencia: el editor reporta una divergencia KL media de 0,016924 y una coincidencia top-1 del 95,45 % en WikiText-2 frente al BF16. La model card no proporciona datos sobre longitud de contexto, idiomas soportados ni benchmarks estandar como MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tipo `nemotron_h` en MLX; nomenclatura 30B-A3B) |
| Parametros totales | 30.000 millones (segun nomenclatura; recuento no verificado en la model card) |
| Parametros activos | 3.000 millones (segun nomenclatura 30B-A3B; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (afin, grupo de 64, normas/scales/biases en BF16); existe variante 4 bits OBS del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Nemotron Open Model License (`other`) |
| Formato de pesos | `safetensors` (formato MLX, libreria `mlx`) |
| Tamano del repositorio | 33,56 GB |
| Modelo base | `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` (relacion: `quantized`) |
| Pipeline | `text-generation` |
| Descargas / likes | 508 descargas, 1 like |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento, no un entrenamiento nuevo: Xylolabs parte de los pesos BF16 publicados por NVIDIA (`nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`, referencia de commit `bf77c317`) y los convierte a 8 bits afin para MLX. Segun la etiqueta `nemotron_h`, la arquitectura en MLX corresponde a la familia Nemotron H, descrita por NVIDIA como hibrida (atencion y capas recurrentes/SSM); no obstante, la model card no detalla el ratio de capas ni la composicion exacta de la arquitectura.

La cuantizacion emplea grupo de tamano 64 y mantiene las normas, escalas y sesgos en BF16. El autor reporta en la model card metricas de fidelidad frente al BF16 de referencia: divergencia KL media de 0,016924 y coincidencia top-1 del 95,45 % en WikiText-2, y 0,008020 de KL con 96,11 % de top-1 en prosa held-out. Para comparacion, su variante de 4 bits OBS obtiene 0,029054 y 93,01 % en WikiText-2 y 0,030982 y 92,62 % en held-out.

No hay informacion disponible en el repositorio sobre los datos de entrenamiento del modelo base, el numero de tokens consumidos, la composicion del dataset ni si se aplico RLHF, DPO u otras tecnicas de alineacion. Tampoco se reportan innovaciones tecnicas del modelo original en la model card de esta cuantizacion.

## Capacidades

- Generacion de texto en modo conversacional y completado de prompt (pipeline `text-generation`).
- Razonamiento general y tareas de lenguaje natural, heredadas del modelo base de NVIDIA (sin detalle de benchmarks en la model card).
- Ejecucion local en Apple Silicon mediante `mlx-lm`, con inferencia batched en macOS.
- Compatibilidad con el flujo `mlx_lm.generate` y con `mlx-lm` para carga directa desde el hub.
- No se documenta en la model card soporte de tool calling, function calling, agentes o modos de razonamiento extendido ("thinking").
- No se documenta soporte multimodal (vision o audio) ni capacidades multilingues detalladas; los idiomas figuran como "no disponibles".
- No se documenta soporte de cuantizacion adicional mas alla del propio formato MLX 8 bits en el que se distribuye.

## Casos de uso

- Prototipado en Mac con Apple Silicon: ejecutar `mlx_lm.generate --model Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit --prompt "Hello"` permite evaluar un modelo MoE de 30B en un MacBook Pro o Mac mini con 48 GB de memoria unificada sin depender de GPUs dedicadas.
- Asistencia conversacional local: el modelo se puede integrar en un chatbot personal mediante `mlx-lm` con el pipeline `text-generation`, aprovechando los pesos 8 bits para reducir el uso de memoria frente al BF16.
- Estudio de cuantizacion y evaluacion de fidelidad: el repositorio publica metricas KL y top-1 respecto al BF16 en WikiText-2 y prosa held-out, por lo que sirve como caso de referencia para comparar tecnicas de cuantizacion (8 bits afin frente a 4 bits OBS) en modelos MoE.
- Generacion de texto offline en estaciones de trabajo Mac Studio con 64, 128 o 256 GB: la model card indica compatibilidad con estas configuraciones, lo que permite usos por lotes sin conexion.
- Integracion en pipelines de evaluacion de MLX: util para desarrolladores que comparan el comportamiento del modelo dentro del ecosistema `ml-explore/mlx-lm` antes de decidir entre 8 bits y 4 bits.
- Base para fine-tuning experimental en Apple Silicon (si se usa la variante no cuantizada del autor NVIDIA), usando esta version 8 bits como referencia de evaluacion post-cuantizacion.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Solo reporta metricas de fidelidad de la cuantizacion respecto al BF16 de referencia:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (afin g=64, BF16 en normas/scales/biases) | 33,56 GB | 0,016924 | 95,45 % | 0,008020 | 96,11 % |
| Xylolabs MLX 4-bit (OBS) | 18,87 GB | 0,029054 | 93,01 % | 0,030982 | 92,62 % |

No se han publicado resultados de benchmarks de tarea (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 33,56 GB; en Apple Silicon se recomienda memoria unificada de 48 GB o mas para acomodar los pesos 8 bits y el estado de inferencia.
- Equipos indicados expresamente en la model card:
  - MacBook Pro / Mac mini con 48 GB.
  - MacBook Pro / Mac Studio con 64 GB.
  - Mac Studio con 128 GB.
  - Mac Studio Ultra con 256 GB.
- GPU dedicadas (NVIDIA, AMD, etc.): no es el objetivo de esta distribucion; el formato MLX y la libreria `mlx-lm` estan orientados a Apple Silicon.
- Opciones de despliegue: `mlx-lm` (repositorio `ml-explore/mlx-lm`) y la guia del Model Zoo del autor (modelzoo.xylolabs.com). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano en disco | Contexto | Licencia | Fidelidad frente al BF16 |
|---|---|---|---|---:|---|---|
| Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit | 30B MoE (3B activos segun nomenclatura) | MLX safetensors, 8 bits | 33,56 GB | No disponible | NVIDIA Nemotron Open Model License | WikiText-2 KL 0,016924 / top-1 95,45 % |
| Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit (OBS) | 30B MoE (3B activos segun nomenclatura) | MLX safetensors, 4 bits | 18,87 GB | No disponible | NVIDIA Nemotron Open Model License | WikiText-2 KL 0,029054 / top-1 93,01 % |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B MoE (3B activos segun nomenclatura) | safetensors BF16 | No disponible | No disponible | NVIDIA Nemotron Open Model License | referencia |
| Otros modelos comparables (Qwen 30B-A3B, Mixtral 8x7B, etc.) | - | - | - | - | - | no disponible en la informacion proporcionada |

La comparativa directa en el mismo autor es entre la cuantizacion 8 bits y la 4 bits OBS: la primera ocupa 14,69 GB mas y reduce la divergencia KL en WikiText-2 de 0,029054 a 0,016924 (mejora de aproximadamente 0,0121 en KL) y sube el top-1 de 93,01 % a 95,45 %.

## Limitaciones y advertencias

- Es una cuantizacion post-entrenamiento: introduce error respecto al BF16, medido en 0,016924 de KL y 95,45 % de top-1 en WikiText-2, lo que implica posibles degradaciones en tareas sensibles.
- La licencia es "other" (NVIDIA Nemotron Open Model License); se deben revisar `LICENSE`, `CODE_LICENSE` y `NOTICE` del repositorio antes de cualquier uso comercial.
- No se documentan idiomas soportados ni longitud de contexto; no se puede asumir comportamiento multilingue ni ventanas largas sin verificarlo contra el modelo base.
- No se publican benchmarks de tarea (MMLU, HumanEval, GSM8K); las cifras de KL y top-1 solo miden fidelidad a la distribucion del BF16, no calidad absoluta.
- El recuento de parametros en el hub aparece sin verificar y la model card advierte de no inferir tamano de pesos ni VRAM a partir de el.
- El estado de inferencia y el contexto pueden consumir memoria adicional por encima de los 33,56 GB del repositorio, lo que reduce el margen en equipos de 48 GB.
- La cuantizacion esta ligada a `mlx-lm` y Apple Silicon; no es directamente portable a servidores con GPUs NVIDIA ni a librerias tipo vLLM/TGI.
- La model card no documenta mitigaciones de sesgo ni riesgos de alucinacion especificos; se debe asumir el riesgo tipico de un LLM de 30B sin guardarrailes documentados.
- No se documenta soporte de tool calling ni de agentes; su uso en pipelines agenticos requeriria validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Variante 4 bits del mismo autor: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo BENCHMARKS.md (relativo al repositorio en Hugging Face): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit/blob/main/BENCHMARKS.md
