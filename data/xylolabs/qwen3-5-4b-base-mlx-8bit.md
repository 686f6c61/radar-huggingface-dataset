# Xylolabs/Qwen3.5-4B-Base-MLX-8bit

## Resumen

Qwen3.5-4B-Base-MLX-8bit es una cuantización de 8 bits del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs en formato MLX y empaquetada con `safetensors` para su ejecución con `mlx-lm` sobre Apple Silicon. El modelo resuelve el problema de ejecutar un modelo base de 4.000 millones de parámetros con capacidades de entrada imagen-texto en hardware de Apple con memoria unificada, reduciendo el tamaño del repositorio a 4,6 GB frente a los pesos en BF16 de referencia.

La relevancia de esta versión reside en su compromiso entre precisión y tamaño: según las métricas publicadas por el autor, la cuantización de 8 bits mantiene una divergencia KL de 0,00078 y un 97,77 % de coincidencia top-1 en WikiText-2 respecto al modelo BF16 de referencia, muy superior a la variante de 4 bits del mismo autor (KL de 0,02990 y top-1 del 90,35 %). Incluye además un drafter MTP de 140 MB para decodificación especulativa en oMLX 0.8.6rc1 o superior, y declara una longitud de contexto de 32K en la tabla de recomendaciones de hardware de la model card.

Se distribuye bajo licencia Apache-2.0, la misma que el modelo base, y está orientado a desarrolladores que necesitan inferencia local en macOS con MLX, ya sea mediante `mlx_lm` o mediante el servidor `omlx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No detallada en la model card; el identificador de arquitectura en los tags es `qwen3_5` y el modelo deriva de Qwen/Qwen3.5-4B-Base |
| Parametros totales | 4B (denominación del modelo base); recuento sin verificar según la plataforma |
| Parametros activos | No aplica segun la informacion disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (según la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (esta versión); existe una variante de 4 bits del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (misma que Qwen/Qwen3.5-4B-Base) |
| Formato de pesos | safetensors (MLX), más `model-mtp.safetensors` de 140 MB para el drafter MTP |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna, los datos de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información corresponde al modelo base Qwen/Qwen3.5-4B-Base y no se reproduce aquí. La contribución de esta publicación es la cuantización a 8 bits en el formato de MLX: el repositorio ocupa 4,6 GB y ejecuta los pesos del modelo base mediante `mlx-lm`.

Como innovación técnica destacada, el autor añade el 20 de diciembre de 2026 un drafter MTP (multi-token prediction) de 140 MB con 29 tensores `language_model.mtp.*` procedentes del commit `1001bb4d82`, que habilita decodificación especulativa en oMLX >= 0.8.6rc1 activando `mtp_enabled = true`. Las métricas de fidelidad frente a BF16 se recogen en `accuracy-by-size.csv` y `BENCHMARKS.md` del repositorio.

## Capacidades

- Generación de texto autoregresiva en modo modelo base (sin ajuste de instrucciones; su etiqueta de pipeline es `image-text-to-text`).
- Entrada de imagen junto con texto, según la etiqueta `image-text-to-text` del repositorio, aunque la model card no detalla el soporte multimodal.
- Contexto de 32K tokens según la tabla de hardware publicada.
- Ejecución nativa en Apple Silicon mediante MLX y `mlx-lm`.
- Decodificación especulativa con el drafter MTP incluido (oMLX >= 0.8.6rc1).
- Servidor local con `omlx serve`.
- No se documentan tool calling, function calling, modo thinking ni capacidades de audio en la información disponible.

## Casos de uso

- Inferencia local en Mac: cargar el modelo con `mlx_lm.generate --model Xylolabs/Qwen3.5-4B-Base-MLX-8bit --prompt "A heat pump works by"` para generar texto en equipos Apple Silicon sin depender de servicios externos, aprovechando los 4,6 GB de pesos en memoria unificada.
- Servidor de desarrollo interno: levantar `omlx serve` apuntando a un directorio de modelos y exponer un endpoint local con contexto de 32K para prototipos de aplicaciones que consuman un modelo base.
- Punto de partida para fine-tuning: al ser un modelo base en formato MLX, sirve como base para adaptaciones de dominio o instrucciones sin partir de pesos BF16 completos.
- Investigación de cuantización: usar esta variante de 8 bits como referencia intermedia frente a la de 4 bits del mismo autor (KL de 0,00078 frente a 0,02990) para estudiar el impacto de la precisión en tareas concretas.
- Evaluación de decodificación especulativa: comparar latencia y paridad de salida con y sin el drafter MTP de 140 MB en oMLX 0.8.6rc1 o superior.
- Procesamiento de documentos con imagen y texto: para entradas que combinen imagen y texto, de acuerdo con la etiqueta `image-text-to-text` del repositorio, dentro de los límites de contexto de 32K.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización frente a la referencia BF16 (no son benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4.61 GB | 0.00078 | 97.77% | 0.00078 | 98.19% |
| Xylolabs MLX 4-bit | 2.51 GB | 0.02990 | 90.35% | 0.03332 | 90.46% |

No se han publicado resultados de benchmarks de tareas (MMLU, GSM8K, HumanEval, etc.) en la información disponible. Existen gráficas de divergencia KL y de coincidencia top-1 frente a tamaño en el repositorio (`accuracy-kl-dark.png`, `accuracy-top1-dark.png`).

## Requisitos de hardware

- Memoria: el autor recomienda esta variante de 8 bits para Apple Silicon con memoria unificada de 128 GB, 256 GB y 512 GB, con contexto de 32K.
- Tamaño en disco: 4,6 GB de repositorio; el drafter MTP añade 140 MB.
- GPU: el formato MLX está orientado a Apple Silicon; no se documenta soporte en NVIDIA ni AMD.
- No cabe plantear un cálculo de VRAM para CUDA en esta publicación: la información disponible solo contempla memoria unificada de Apple Silicon y no debe inferirse el tamaño de pesos a partir del recuento de parámetros sin verificar.
- Despliegue: `mlx-lm` (instalación con `pip install mlx-lm` y generación con `mlx_lm.generate`) y `omlx serve --model-dir ./models` para la variante con MTP.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión y formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-MLX-8bit | 4B (base): 4,61 GB | 32K | 8 bits, safetensors (MLX) | Apache-2.0 | Hugging Face, 365 descargas |
| Xylolabs/Qwen3.5-4B-Base-MLX-4bit | 4B (base): 2,51 GB | No disponible en la información | 4 bits, safetensors (MLX) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base | 4B | No disponible en la información | BF16 (referencia indicada) | Apache-2.0 | Hugging Face |

Frente a la variante de 4 bits, la de 8 bits requiere casi el doble de memoria (4,61 GB frente a 2,51 GB) a cambio de reducir la KL de WikiText-2 de 0,02990 a 0,00078 y subir el top-1 del 90,35 % al 97,77 %. Frente al modelo base en BF16, no se han publicado en la información disponible las métricas de tareas de ninguno de los dos.

## Limitaciones y advertencias

- Es un modelo base: no está ajustado para conversación ni instrucciones, por lo que necesitará prompts bien construidos o fine-tuning para tareas concretas.
- El recuento de parámetros no está verificado; el tamaño de pesos (4,61 GB) debe tomarse de los archivos, no del nombre del modelo.
- La cuantización introduce divergencia respecto a BF16 (KL de 0,00078 y top-1 del 97,77 % en WikiText-2), por lo que las salidas no serán idénticas a las de la referencia.
- No se documentan los idiomas soportados; no hay garantía de rendimiento en castellano.
- Riesgo de alucinación intrínseco de un modelo base de 4B sin datos de evaluación publicados en la información disponible.
- Restricción de plataforma: MLX solo se ejecuta en Apple Silicon; no hay pesos GGUF ni soporte CUDA en este repositorio.
- La decodificación especulativa MTP requiere oMLX >= 0.8.6rc1; en versiones anteriores el drafter no se utilizará.
- Aunque la licencia es Apache-2.0, los cambios respecto al modelo base se documentan en `NOTICE`, que debe revisarse antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Variante de 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-4bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas de cuantización del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Métricas de fidelidad: `accuracy-by-size.csv`, `BENCHMARKS.md`, `accuracy-kl-dark.png`, `accuracy-top1-dark.png` (en el repositorio de Hugging Face)
