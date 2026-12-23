# Xylolabs/Qwen3-VL-4B-Instruct-NVFP4

## Resumen

`Xylolabs/Qwen3-VL-4B-Instruct-NVFP4` es una cuantizacion NVFP4 del modelo multimodal Qwen3-VL-4B-Instruct de Qwen (Alibaba), publicada por Xylolabs. Emplea el esquema W4A16 con pesos empaquetados en FP4 y activaciones en BF16, gestionado mediante la libreria `compressed-tensors`, y cuantiza las 36 capas del decodificador con OBS/GPTQ. Los pesos de vision (`model.visual.*`), embeddings, normas y `lm_head` se mantienen en BF16.

El modelo resuelve la necesidad de desplegar un vision-language de 4B en hardware con memoria limitada sin perder demasiada fidelidad respecto al BF16. El repositorio ocupa 3,7 GB en un unico shard, y segun el autor la perdida media de KL frente a BF16 es de 0,03268 con un 93,03 % de acuerdo top-1 sobre ventanas de 512 tokens. Es relevante porque reduce el coste de inferencia multimodal en GPUs NVIDIA con soporte FP4 (Blackwell) y porque el autor publica versiones hermanas en GGUF, MLX (8/6/4/3 bits) y Tenstorrent Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Qwen3-VL), 36 capas de decodificador; cuantizacion NVFP4 W4A16 con `compressed-tensors` |
| Parametros totales | 4B (segun el nombre del modelo base; no se detalla el desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens (valor usado en el comando de vLLM del autor) |
| Tipos de cuantizacion | NVFP4 (W4A16, `nvfp4-pack-quantized`); pesos de vision, embeddings, normas y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-VL-4B-Instruct) |
| Formato de pesos | safetensors (1 shard, 3,653 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-4B-Instruct, un transformer decoder-only multimodal con torre de vision y 36 capas de decodificador. Esta version no entrena desde cero: aplica cuantizacion post-entrenamiento NVFP4 con OBS/GPTQ sobre todas las capas del decodificador, manteniendo en BF16 los pesos visuales, embeddings, normas y la cabeza de salida. El esquema es W4A16: pesos en FP4 empaquetados y activaciones en BF16, compatible con el backend `compressed-tensors` de vLLM.

La model card no detalla datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO). Si documenta el procedimiento de evaluacion de la cuantizacion: divergencia KL y acuerdo top-1 frente a BF16 sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas held-out de 512 tokens, usando las escalas de peso que aplica vLLM. Una actualizacion del 23 de diciembre de 2026 reemplazo los pesos para que las capas que vLLM fusiona compartan una unica escala, corrigiendo una perdida de precision en versiones anteriores.

## Capacidades

- Generacion de texto e inferencia multimodal image-text-to-text (entrada de imagen y texto, salida de texto).
- Razonamiento y comprension de imagenes y documentos visuales, segun las capacidades del modelo base Qwen3-VL.
- Conversacion multi-turno con plantilla de chat (pipeline `conversational`).
- Soporte de contexto largo hasta 32768 tokens en la configuracion recomendada de vLLM.
- Capacidades de codigo, matematicas y tool calling: no documentadas en la ficha de esta cuantizacion; dependen del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas, fotos de producto o documentos junto al texto del usuario y responder en conversaciones multi-turno con hasta 32768 tokens de contexto.
- Extraccion de informacion de documentos: procesar facturas, formularios o tickets escaneados y devolver campos estructurados, aprovechando la torre de vision en BF16 que conserva la calidad original.
- Moderacion de contenido visual: clasificar imagenes y texto asociado en pipelines de plataformas, con un coste de memoria reducido al estar los pesos del decodificador en FP4.
- Asistentes de accesibilidad: describir imagenes o leer texto en pantalla en aplicaciones de escritorio o moviles con GPU NVIDIA Blackwell de gama consumo.
- Automatizacion de QA sobre capturas de interfaz: analizar pantallas de aplicaciones para generar informes de errores o pasos de reproduccion en pipelines de testing.
- Despliegue en DGX Spark o estaciones de trabajo con poca VRAM: el autor valida el arranque en vLLM 0.35.0rc1 sobre una NVIDIA DGX Spark, lo que lo hace adecuado para prototipos locales de vision-lenguaje.
- Clasificacion y etiquetado de imagenes a escala: procesar lotes de imagenes con un modelo de 4B cuantizado para reducir el coste por inferencia frente al BF16.

## Benchmarks y rendimiento

Datos publicados por el autor frente al modelo base en BF16 (ventanas de 512 tokens):

| Metrica | NVFP4 (W4A16) | BF16 |
|---|---:|---:|
| Tamano | 3,65 GB | no disponible |
| WikiText-2 KL | 0,02969 | referencia |
| Chat KL | 0,03583 | referencia |
| Held-out KL | 0,03251 | referencia |
| Mean KL | 0,03268 | referencia |
| Top-1 agreement | 93,03 % | 100 % (referencia) |
| Answers | 6/7 | 6/7 |
| Perplejidad WikiText-2 (vLLM, DGX Spark) | 16,6 | 16,0 |
| Perplejidad held-out (vLLM, DGX Spark) | 13,2 | 12,9 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,7 GB solo para pesos en FP4; con cache KV y overhead de vLLM, el consumo real sera mayor y depende de la longitud de contexto configurada.
- GPU recomendadas: NVIDIA DGX Spark (validada por el autor); GPUs NVIDIA Blackwell con soporte nativo FP4 para maximo rendimiento. En arquitecturas anteriores el backend `compressed-tensors` puede no aprovechar FP4.
- Cabe en GPU de consumo: si, en GPUs NVIDIA con soporte FP4 y al menos 8 GB de VRAM; el modelo base BF16 requiere bastante mas memoria.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors` (comando del autor: `vllm serve Xylolabs/Qwen3-VL-4B-Instruct-NVFP4 --quantization compressed-tensors --max-model-len 32768`). Para llama.cpp/Ollama usar la version GGUF hermana; para Apple Silicon, las versiones MLX; para Tenstorrent, la version Tensix.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor indica que el arranque funciona en vLLM 0.35.0rc1.dev499 sobre una DGX Spark, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-NVFP4 | 4B | 32768 (config. vLLM) | NVFP4 W4A16 | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-VL-4B-Instruct (BF16) | 4B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-4B-Instruct-GGUF | 4B | no disponible | GGUF | Apache 2.0 | Hugging Face, llama.cpp/Ollama |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit | 4B | no disponible | MLX 4 bits | Apache 2.0 | Hugging Face, Apple Silicon |

La version NVFP4 es la opcion orientada a vLLM y GPUs NVIDIA Blackwell; la GGUF cubre CPU y GPUs de consumo con llama.cpp; las MLX cubren Apple Silicon. No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision: Mean KL de 0,03268 y 93,03 % de acuerdo top-1 frente a BF16; en tareas sensibles puede haber degradacion adicional.
- El autor reemplazo los pesos el 23 de diciembre de 2026 porque las versiones anteriores tenian menor precision en vLLM al fusionar capas; conviene verificar que se usa la revision actualizada.
- NVFP4 requiere hardware compatible (Blackwell) y un backend que soporte `compressed-tensors`; en otras GPUs el rendimiento o la precision pueden no ser los esperados.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los del modelo base Qwen3-VL-4B-Instruct.
- Riesgo de alucinacion: no cuantificado en la model card; aplican los riesgos habituales de modelos de 4B en tareas visuales y de texto.
- Idiomas soportados: no disponibles; la ficha no lista los idiomas del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y el NOTICE; el proyecto es independiente y no esta afiliado a Tenstorrent.
- El contexto maximo validado en el comando de vLLM es 32768 tokens; valores superiores no estan documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Version GGUF: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-GGUF
- Version MLX 8 bits: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- Version MLX 6 bits: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit
- Version MLX 4 bits: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Version MLX 3 bits: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit
- Version Tenstorrent Tensix: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix
- Repositorio de cuantizacion (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
