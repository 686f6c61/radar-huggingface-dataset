# Xylolabs/Qwen3.5-9B-Base-MLX-4bit

## Resumen

Xylolabs/Qwen3.5-9B-Base-MLX-4bit es una cuantizacion en 4 bits, en formato MLX, del modelo base Qwen/Qwen3.5-9B-Base. La publica el usuario Xylolabs, no el autor original del modelo, y esta orientada a ejecutar el modelo sobre Apple silicon mediante la libreria MLX y mlx-lm. Soluciona el problema de desplegar un modelo de 9B parametros en memoria unificada de Mac, reduciendo el peso del repositorio a 5,3 GB frente a los 9,8 GB de la version de 8 bits del mismo autor.

El modelo conserva la licencia Apache-2.0 del original y se distribuye como repositorio MLX con pesos en safetensors, con pipeline declarado image-text-to-text y tipo base-model, aunque la propia model card indica que se ejecutan como pesos de modelo de texto con mlx-lm. La cuantizacion en 4 bits mantiene una concordancia top-1 del 91,32% en WikiText-2 y del 91,36% en un conjunto held-out frente a la referencia en BF16, con una divergencia KL de 0,0248 y 0,0305 respectivamente.

Es relevante porque las cuantizaciones MLX de 4 bits permiten inferencia local en Mac con contexto declarado de 32K, y porque el autor ha publicado ademas una version de 8 bits, una version GGUF Q4_K_M y un drafter MTP para decodificacion especulativa, lo que facilita comparar precision y memoria dentro de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-9B-Base, sin arquitectura detallada en la model card) |
| Parametros totales | 9B segun el nombre del modelo base; recuento de parametros no verificado |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la tabla de seleccion de fichero por memoria de la model card) |
| Tipos de cuantizacion | 4 bits (MLX); el autor publica tambien 8 bits MLX y GGUF Q4_K_M como ficheros separados |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio MLX); drafter MTP en model-mtp.safetensors (290 MB) |
| Tamano del repositorio | 5,3 GB |
| Libreria | mlx / mlx-lm |
| Pipeline | image-text-to-text (declarado en los metadatos) |
| Modelo base | Qwen/Qwen3.5-9B-Base (relacion: quantized) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base: solo indica que se trata de Qwen/Qwen3.5-9B-Base y que los pesos estan cuantizados a 4 bits en formato MLX. No hay informacion disponible sobre atencion lineal, atencion completa, SSM, numero de capas, dimensiones de atencion ni sobre el proceso de entrenamiento del original (tokens, composicion del dataset, RLHF o DPO).

Lo que si documenta el autor es el procedimiento de cuantizacion y evaluacion: compara su version de 4 bits contra la referencia BF16 midiendo divergencia KL y concordancia top-1 en WikiText-2 y en un conjunto held-out. Ademas, el 20 de diciembre de 2026 se anadio un drafter MTP en 8 bits (`model-mtp.safetensors`, 290 MB, 29 tensores `language_model.mtp.*`) destinado a decodificacion especulativa con oMLX >= 0.8.6rc1 mediante la opcion `mtp_enabled = true`. La model card remite a los ficheros `BENCHMARKS.md` y `accuracy-by-size.csv` para el detalle completo.

## Capacidades

- Generacion de texto autoregresiva en modo base-model, sin ajuste instructivo declarado.
- Ejecucion nativa sobre Apple silicon con MLX y mlx-lm.
- Contexto declarado de 32K tokens en la guia de memoria del autor.
- Decodificacion especulativa opcional mediante el drafter MTP incluido en el repositorio.
- Metadatos de conversacional y image-text-to-text declarados en la etiqueta de pipeline, aunque la model card solo describe uso como modelo de texto con mlx-lm.
- No hay informacion disponible sobre tool calling, function calling, soporte de agentes, capacidades multilingues concretas ni modo thinking.

## Casos de uso

- Inferencia local en Mac de sobremesa o portatil: con 5,3 GB de pesos en 4 bits, el modelo cabe en memoria unificada de 16-32 GB y se ejecuta con `mlx_lm.generate`, lo que permite prototipar generacion de texto sin GPU dedicada.
- Investigacion de precision de cuantizacion: el repositorio incluye tablas de KL y top-1 frente a BF16, util para analizar la perdida de calidad a 4 bits (0,0248 de KL en WikiText-2) frente a 8 bits (0,0008 de KL).
- Generacion de texto por lotes en pipelines offline: la API de mlx-lm permite carga de modelo y generacion con prompt directo, adecuada para tareas de continuacion de texto y evaluacion de perplejidad.
- Base para fine-tuning con LoRA en MLX: al ser un modelo base sin ajuste instructivo, sirve de punto de partida para adaptaciones de dominio con mlx-lm, siempre que se disponga de datasets propios.
- Servidor local de inferencia con oMLX: `omlx serve --model-dir ./models` levanta un endpoint sobre los ficheros descargados, con la opcion de activar MTP para reducir latencia en generaciones largas.
- Comparativa de formatos en el mismo hardware: el autor publica GGUF Q4_K_M (5,78 GB, top-1 92,31% en WikiText-2) y MLX 8 bits (9,80 GB, top-1 97,85%), lo que permite decidir formato segun memoria disponible frente a fidelidad.

## Benchmarks y rendimiento

Datos publicados por el autor frente a referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 5,33 GB | 0,024769 | 91,32% | 0,030472 | 91,36% |
| Xylolabs MLX 8-bit | 9,80 GB | 0,000773 | 97,853% | 0,000771 | 98,147% |
| Xylolabs Q4_K_M (GGUF) | 5,78 GB | 0,024531 | 92,309% | 0,027924 | 92,255% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: el autor indica 32K de contexto para Apple silicon con 128 GB, 256 GB y 512 GB de memoria unificada, en los tres casos con el fichero de 4 bits de 5,3 GB.
- GPU recomendadas: no hay recomendaciones de GPU en la model card; el formato MLX esta orientado a Apple silicon. No se indica soporte para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no hay dato directo; si se dispone del formato GGUF Q4_K_M (5,78 GB) se podria ejecutar en GPUs consumer con VRAM suficiente, pero el autor no lo afirma para esta ficha.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`), descarga local con `hf download` y servidor oMLX >= 0.8.6rc1 con MTP opcional. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Precision | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs MLX 4-bit | 5,33 GB | 32K | WikiText-2 top-1 91,32%; KL 0,0248 | Apache-2.0 | Hugging Face, libreria MLX |
| Xylolabs MLX 8-bit | 9,80 GB | no disponible | WikiText-2 top-1 97,853%; KL 0,0008 | Apache-2.0 | Hugging Face, libreria MLX |
| Xylolabs Q4_K_M (GGUF) | 5,78 GB | no disponible | WikiText-2 top-1 92,309%; KL 0,0245 | Apache-2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.5-9B-Base (original) | no disponible (BF16) | no disponible | referencia BF16 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a 4 bits degrada la fidelidad de forma medible: la concordancia top-1 baja al 91,32% en WikiText-2 frente al 97,85% de la version de 8 bits, con una KL de 0,0248.
- Es un modelo base sin ajuste instructivo declarado: no se garantiza seguimiento de instrucciones ni formato de chat, por lo que su uso directo en asistentes requiere fine-tuning o prompts de continuacion.
- Los metadatos declaran pipeline image-text-to-text y caracter conversacional, pero la model card solo documenta uso como modelo de texto con mlx-lm; no hay informacion sobre capacidades de vision.
- No hay datos sobre idiomas soportados ni sobre sesgos.
- No se documenta el proceso de entrenamiento del modelo base, por lo que no se puede evaluar el riesgo de alucinacion mas alla de lo habitual en modelos de 9B.
- La licencia Apache-2.0 permite uso comercial, pero el autor indica que se mantiene la licencia del modelo original y que los cambios se listan en `NOTICE`.
- Al no haber datos de latencia ni throughput, no es posible estimar el rendimiento en produccion sin medirlo en el hardware objetivo.
- El repositorio incluye un drafter MTP de 8 bits que requiere oMLX >= 0.8.6rc1; su correcto funcionamiento no esta verificado fuera de esa version.
- La model card advierte que el recuento de parametros no esta verificado; el tamano de 9B procede del nombre del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Version 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-8bit
- Version GGUF Q4_K_M: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-GGUF
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio de assets: https://github.com/XylolabsInc/tensix-bfp-gptq
