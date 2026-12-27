# Xylolabs/Qwen3.5-4B-Base-MLX-8bit

## Resumen

Xylolabs/Qwen3.5-4B-Base-MLX-8bit es una cuantizacion en 8 bits del modelo base Qwen/Qwen3.5-4B-Base, empaquetada en formato MLX (safetensors) para su ejecucion en Apple Silicon mediante la libreria `mlx-lm` y el runtime `oMLX`. El desarrollo de los pesos cuantizados corre a cargo de Xylolabs, mientras que el modelo original pertenece a la familia Qwen 3.5 de Alibaba. El repositorio ocupa 4,61 GB e incluye tambien un drafter MTP (`model-mtp.safetensors`, 140 MB) para decodificacion especulativa.

El modelo resuelve el problema de ejecutar un LLM de clase 4B con calidad casi identica a BF16 en hardware Apple sin GPU dedicada, reduciendo el peso a aproximadamente un cuarto del de la referencia en BF16. La cuantizacion 8-bit reporta una divergencia KL de 0,000775 en WikiText-2 y un 97,77 % de acuerdo top-1 frente al BF16 de referencia, con una ventana de contexto de 32K segun la guia de hardware de la model card.

Es relevante porque Qwen 3.5 integra una arquitectura multimodal (el pipeline declarado es image-text-to-text) y su variante base carece de ajuste conversacional, lo que la convierte en un punto de partida para fine-tuning y despliegues locales en Mac. El repo tiene 335 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen 3.5 (familia base); no se detallan capas, atencion ni configuracion exacta en la informacion disponible |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; la model card no indica un numero) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit MLX (existe version 4-bit: Xylolabs/Qwen3.5-4B-Base-MLX-4bit) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-4B-Base; cambios listados en NOTICE) |
| Formato de pesos | safetensors (MLX), mas `model-mtp.safetensors` para el drafter MTP |
| Tamano del repositorio | 4,61 GB (8-bit) |
| Libreria | mlx / mlx-lm; runtime oMLX |
| Pipeline | image-text-to-text |
| Tipo de modelo | Base (sin ajuste conversacional) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen 3.5-4B (numero de capas, dimensiones, atencion, datos de entrenamiento ni si hubo RLHF/DPO). Lo unico confirmado es que se trata de la variante base de Qwen 3.5, un modelo de 4B con capacidad multimodal declarada a traves del pipeline `image-text-to-text`, y que Xylolabs realiza una cuantizacion post-entrenamiento en 8 bits para MLX.

La innovacion destacable del empaquetado es el drafter MTP (Multi-Token Prediction) incluido como `model-mtp.safetensors` (140 MB, 29 tensores `language_model.mtp.*`), que permite decodificacion especulativa en `oMLX >= 0.8.6rc1` activando `mtp_enabled = true`. Ademas, la model card publica una evaluacion de fidelidad de la cuantizacion frente a BF16 (KL y acuerdo top-1), lo que facilita estimar el coste de precision del proceso.

## Capacidades

- Generacion de texto autoregresiva sobre pesos base (continuacion de prompt, no ajuste conversacional).
- Procesamiento multimodal imagen-texto, segun el pipeline declarado `image-text-to-text` (la model card no detalla el tipo de capacidad visual).
- Ejecucion local en Apple Silicon mediante `mlx-lm`.
- Decodificacion especulativa con el drafter MTP incluido (en oMLX >= 0.8.6rc1).
- Cuantizacion 8-bit que preserva el 97-98 % de acuerdo top-1 con BF16.
- Punto de partida para fine-tuning (es un base model, no un instruct).
- Capacidades multilingues, de tool calling, agentes, razonamiento o thinking mode: no disponibles en la informacion.

## Casos de uso

- Ejecucion local de LLM en Apple Silicon: cargar los pesos 8-bit con `mlx-lm` o `oMLX` para inferencia de 32K de contexto en un Mac, aprovechando el formato nativo MLX.
- Fine-tuning base para dominios especializados: al ser un modelo base, es apropiado como punto de partida para ajuste con datasets propios antes de convertirlo en instruct.
- Generacion asistida de texto tecnico: completar prompts sobre temas tecnicos (el propio quickstart propone "A heat pump works by") con buena fidelidad al BF16 original.
- Prototipado de pipelines multimodal: el pipeline `image-text-to-text` permite experimentar con entrada de imagen y texto en local antes de desplegar.
- Inferencia acelerada con MTP: activando `mtp_enabled = true` en oMLX se reduce la latencia de decodificacion mediante especulacion, ideal para aplicaciones interactivas.
- Evaluacion comparativa de cuantizaciones: el repo publica KL y top-1 frente a BF16, util para decidir entre la variante 8-bit (4,61 GB) y la 4-bit (2,51 GB) segun la memoria disponible.
- Servir modelos en entornos air-gapped: weight files de 4,6 GB que se pueden descargar localmente con `hf download` y servir con `omlx serve --model-dir`.

## Benchmarks y rendimiento

Evaluacion de fidelidad frente a la referencia BF16 publicada por el autor:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,61 GB | 0,000775 | 97,77 % | 0,000784 | 98,19 % |
| Xylolabs MLX 4-bit | 2,50768 GB | 0,029900 | 90,35 % | 0,033316 | 90,46 % |

El autor enlaza a `accuracy-by-size.csv` y `BENCHMARKS.md` para el CSV completo y los rivales comparados. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Formato MLX: pensado para Apple Silicon con memoria unificada; la model card recomienda la variante 8-bit para configuraciones de 128 GB, 256 GB y 512 GB de memoria unificada con 32K de contexto.
- Peso en disco: 4,61 GB para los pesos 8-bit; 140 MB adicionales para el drafter MTP.
- VRAM/ memoria estimada en inferencia: no disponible como cifra especifica; el tamano del repo (4,61 GB) es el unico dato objetivo (no se deben inferir cifras exactas de VRAM).
- Opciones de despliegue: `mlx-lm` (`pip install mlx-lm`), `oMLX` (con soporte MTP en >= 0.8.6rc1), descarga via `hf download`.
- GPU CUDA (A100, H100, RTX 4090) y tools como vLLM, llama.cpp, Ollama o TGI: no aplican directamente a pesos MLX; no hay informacion sobre conversion ni disponibilidad para esos backends.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento cuantizado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-MLX-8bit | No disponible (familia 4B) | 32K | KL 0,000775 / top-1 97,77 % frente a BF16 | Apache-2.0 | MLX (Hugging Face) |
| Xylolabs/Qwen3.5-4B-Base-MLX-4bit | No disponible (familia 4B) | No disponible | KL 0,029900 / top-1 90,35 % frente a BF16 | Apache-2.0 | MLX (Hugging Face) |
| Qwen/Qwen3.5-4B-Base | No disponible | No disponible | Referencia BF16 | Apache-2.0 | Hugging Face |

No se dispone de otros modelos comparables en la informacion proporcionada; la comparativa con rivales externos aparece referenciada en `BENCHMARKS.md` del repositorio, sin datos extraidos.

## Limitaciones y advertencias

- Es un modelo base, no ajustado para conversacion ni instrucciones; puede producir continuaciones repetitivas o formatos de texto no deseados.
- La cuantizacion 8-bit introduce perdida de precision (KL 0,000775 en WikiText-2), aunque mucho menor que la variante 4-bit.
- Idiomas soportados no documentados en el repo; no se garantiza un comportamiento multilingue fiable sin verificacion.
- Datos de parametros, arquitectura interna y benchmarks estandar no disponibles; el recuento de parametros del repo no esta verificado.
- Licencia Apache-2.0: uso comercial permitido, con obligacion de mantener el aviso de licencia y los cambios en NOTICE.
- Compatibilidad de plataforma limitada: los pesos son MLX, orientados a Apple Silicon; no sirven tal cual para PyTorch/CUDA sin conversion.
- La decodificacion especulativa MTP requiere `oMLX >= 0.8.6rc1`; en versiones anteriores o en `mlx-lm` no se aprovecha el drafter.
- Riesgo de alucinacion inherente a modelos base: no hay datos especificos del modelo.
- Contexto declarado de 32K solo en la tabla de hardware; no hay confirmacion oficial fuera de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivos de evaluacion del repo: `accuracy-by-size.csv`, `BENCHMARKS.md` (en la raiz del repositorio de Hugging Face)
