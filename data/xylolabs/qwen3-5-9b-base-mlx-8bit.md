# Xylolabs/Qwen3.5-9B-Base-MLX-8bit

## Resumen

Xylolabs/Qwen3.5-9B-Base-MLX-8bit es una cuantizacion a 8 bits en formato MLX del modelo base Qwen/Qwen3.5-9B-Base, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria mlx-lm. Se trata de un modelo multimodal (pipeline image-text-to-text, con pesos de modelo de texto) de aproximadamente 9.800 millones de parametros segun la nomenclatura del modelo base, orientado a tareas de generacion de texto y vision-lenguaje, con una ventana de contexto declarada de 32K tokens en la tabla de recomendaciones de hardware.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local en Mac con una fidelidad muy alta respecto al modelo BF16 de referencia: segun la propia model card, la cuantizacion 8-bit alcanza un 97,85% de acuerdo top-1 en WikiText-2 y un 98,15% en el conjunto held-out, con una divergencia KL inferior a 0,001. Ademas, el repositorio incluye un drafter MTP (multi-token prediction) de 290 MB para decodificacion especulativa en oMLX, lo que reduce la latencia en inferencia autoregresiva.

El modelo se distribuye bajo licencia Apache-2.0, heredada del modelo base de Qwen, y esta pensado para desarrolladores que necesitan ejecutar un modelo de 9B en memoria unificada de Apple Silicon sin renunciar practicamente a precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, modelo base multimodal; pesos de texto en MLX) |
| Parametros totales | ~9B (segun nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit (MLX); el autor publica tambien 4-bit MLX y GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); incluye `model-mtp.safetensors` de 290 MB para decodificacion especulativa |
| Tamano del repo | 9,8 GB |
| Libreria | mlx / mlx-lm |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-9B-Base |

## Arquitectura y entrenamiento

La informacion disponible corresponde a una cuantizacion, no a un entrenamiento desde cero. El modelo subyacente es Qwen/Qwen3.5-9B-Base, un transformer de la familia Qwen3.5 con capacidad multimodal (pipeline image-text-to-text), del que Xylolabs ha generado pesos cuantizados a 8 bits en formato MLX. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion tecnica destacable de esta publicacion es doble. Por un lado, la cuantizacion 8-bit de MLX mantiene una fidelidad muy elevada frente a BF16 (KL de 0,000773 en WikiText-2 y 0,000771 en held-out, con top-1 de 97,85% y 98,15% respectivamente). Por otro, el repositorio incluye un drafter MTP de 290 MB con 29 tensores `language_model.mtp.*` extraidos del commit `68c46c4b34`, que habilita decodificacion especulativa multi-token en oMLX >= 0.8.6rc1 cuando se activa `mtp_enabled = true`. Esta combinacion permite acelerar la generacion en Apple Silicon sin sacrificar precision.

## Capacidades

- Generacion de texto autoregresiva en modelos base (sin fine-tuning instructivo declarado).
- Procesamiento multimodal image-text-to-text segun el pipeline declarado, aunque los pesos distribuidos en este repositorio son de texto.
- Decodificacion especulativa mediante drafter MTP en oMLX, con hasta multiples tokens por paso.
- Ejecucion nativa en Apple Silicon mediante MLX y mlx-lm.
- Compatibilidad con el ecosistema Hugging Face (descarga con `hf download`, carga con `mlx_lm.generate`).
- Ventana de contexto de 32K tokens segun la tabla de recomendaciones de hardware.
- No se declaran capacidades de tool calling, agentes, modo thinking ni audio en la informacion disponible.

## Casos de uso

- Inferencia local en Mac de desarrollo: ejecutar un modelo de 9B en un Mac con 128 GB o mas de memoria unificada usando `mlx_lm.generate`, aprovechando la fidelidad 8-bit (97,85% top-1 frente a BF16) para prototipado sin depender de la nube.
- Generacion de texto de larga duracion: con 32K tokens de contexto, el modelo puede mantener coherencia en documentos extensos, resumenes de informes o generacion de articulos tecnicos en local.
- Decodificacion especulativa en produccion local: activar `mtp_enabled = true` en oMLX para reducir la latencia en escenarios interactivos donde la velocidad de generacion es critica.
- Evaluacion comparativa de cuantizaciones: usar este checkpoint junto a las variantes 4-bit MLX y GGUF Q4_K_M del mismo autor para medir el compromiso entre tamano (9,8 GB frente a 5,3-5,8 GB) y calidad (KL y top-1) en tareas propias.
- Fine-tuning o adaptacion posterior: al ser un modelo base con licencia Apache-2.0, puede servir como punto de partida para LoRA o SFT en tareas especificas antes de cuantizar a 8-bit para despliegue.
- Procesamiento multimodal en local: aprovechar el pipeline image-text-to-text declarado para tareas de descripcion de imagenes o VQA en entornos Apple Silicon, siempre que se confirme la disponibilidad de los pesos de vision en el repositorio.
- Integracion en pipelines de investigacion: cargar los safetensors MLX desde scripts Python con mlx-lm para experimentos reproducibles con pesos de referencia BF16 y cuantizados lado a lado.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion frente a BF16, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K, etc.):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 9,80 GB | 0,000773 | 97,85% | 0,000771 | 98,15% |
| Xylolabs MLX 4-bit | 5,328 GB | 0,024769 | 91,324% | 0,030472 | 91,363% |
| Xylolabs Q4_K_M (GGUF) | 5,780 GB | 0,024531 | 92,309% | 0,027924 | 92,255% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 9,8 GB; la model card recomienda Apple Silicon con 128 GB, 256 GB o 512 GB de memoria unificada para ejecutar la variante 8-bit con contexto de 32K.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada; no se declaran requisitos para GPU NVIDIA/AMD en la informacion disponible.
- Cabe en consumer GPU: si, en Mac con memoria unificada suficiente; no se especifica compatibilidad con GPU de consumo NVIDIA en esta publicacion.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), oMLX >= 0.8.6rc1 con drafter MTP (`omlx serve --model-dir`), descarga via `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint MLX concreto (aunque el autor publica una variante GGUF Q4_K_M para llama.cpp).
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa MTP esta pensada para reducir latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia | Fidelidad vs BF16 |
|---|---|---|---:|---:|---|---|
| Xylolabs/Qwen3.5-9B-Base-MLX-8bit | ~9B | 32K | MLX safetensors | 9,80 GB | Apache-2.0 | KL 0,000773 / top-1 97,85% (WikiText-2) |
| Xylolabs/Qwen3.5-9B-Base-MLX-4bit | ~9B | 32K | MLX safetensors | 5,33 GB | Apache-2.0 | KL 0,024769 / top-1 91,32% |
| Xylolabs/Qwen3.5-9B-Base-GGUF (Q4_K_M) | ~9B | 32K | GGUF | 5,78 GB | Apache-2.0 | KL 0,024531 / top-1 92,31% |
| Qwen/Qwen3.5-9B-Base (BF16) | ~9B | 32K | safetensors | no disponible | Apache-2.0 | referencia |

La comparativa se limita a las variantes del mismo autor y al modelo base de referencia; no se dispone de datos de modelos competidores de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no instructivo: no esta alineado para seguir instrucciones ni para conversacion, por lo que su uso directo en atencion al cliente o asistentes requiere fine-tuning previo.
- El repositorio esta etiquetado como image-text-to-text, pero los pesos descritos en la model card son de texto; conviene verificar si las capas de vision estan incluidas antes de asumir capacidades multimodales.
- La cuantizacion 8-bit introduce una divergencia minima pero no nula respecto a BF16 (KL ~0,00077); en tareas sensibles a precision puede ser preferible el modelo base.
- El recuento de parametros (~9B) procede de la nomenclatura del modelo base y no ha sido verificado; el tamano real de pesos es 9,8 GB.
- La ejecucion esta restringida al ecosistema MLX/Apple Silicon; para GPU NVIDIA o entornos Linux conviene usar la variante GGUF del mismo autor.
- No se declaran idiomas soportados ni evaluaciones multilingues en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las obligaciones de atribucion y el archivo NOTICE del repositorio.
- No hay datos de benchmarks de tareas estandar, por lo que no se puede validar el rendimiento en codigo, matematicas o razonamiento sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Variante 4-bit MLX: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-4bit
- Variante GGUF Q4_K_M: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-GGUF
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
