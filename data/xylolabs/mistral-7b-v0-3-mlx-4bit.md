# Xylolabs/Mistral-7B-v0.3-MLX-4bit

## Resumen

Xylolabs/Mistral-7B-v0.3-MLX-4bit es una cuantizacion a 4 bits de los pesos del modelo base mistralai/Mistral-7B-v0.3, distribuida por Xylolabs en formato nativo para MLX, el framework de Apple para ejecucion de modelos en silicio Apple. El modelo conserva la arquitectura y la funcionalidad del original, pero reduce el espacio en disco a 4.203 GB, lo que permite ejecutarlo en ordenadores con Apple Silicon dentro de memoria unificada modesta.

La relevancia de esta publicacion es practica: permite desplegar un modelo de 7.000 millones de parametros en portatiles y equipos de escritorio con chip M-series, con una ventana de contexto de hasta 32K tokens, sin depender de GPUs dedicadas. El autor reporta una concordancia Top-1 media del 93,7% frente a los pesos BF16 originales, lo que situa la perdida de fidelidad en un rango bajo para tareas de generacion de texto generalistas.

Se trata de un modelo base, sin ajuste por instrucciones, publicado bajo licencia Apache-2.0 y con 828 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Mistral-7B-v0.3) |
| Parametros totales | 7B en el modelo base (el recuento del repo no esta verificado; no se infiere el tamano de pesos a partir de el) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K tokens en Apple Silicon segun la model card |
| Tipos de cuantizacion | 4-bit (MLX); el autor publica tambien variantes 3-bit, 6-bit y 8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (no GGUF) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Mistral-7B-v0.3: decoder-only, con los mecanismos de atencion y normalizacion del base original. Esta version no ha sido reentrenada: se trata de pesos cuantizados de forma post-entrenamiento, generados por Xylolabs con su metodo Tensix BFP-GPTQ (segun el repositorio referenciado en la model card). La cuantizacion a 4 bits reduce el tamano de los pesos a 4.203 GB y, segun el autor, queda por debajo de 4,5 bits por peso, pensando en entornos con memoria limitada.

No se dispone de datos sobre el corpus de entrenamiento del modelo base en la informacion proporcionada, ni sobre si hubo fases de RLHF o DPO. La model card del cuantizado no detalla el proceso de calibracion, la composicion del conjunto de calibracion ni el metodo exacto de cuantizacion mas alla de la referencia al repositorio de Tensix BFP-GPTQ. Los cambios respecto al modelo original se listan en el archivo NOTICE del repositorio.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas presentes en el modelo base (la lista exacta no esta disponible).
- Modelo base, no ajustado por instrucciones: no sigue instrucciones de forma fiable sin tecnicas de prompting o fine-tuning adicional.
- Razonamiento y generacion de codigo heredados del modelo base Mistral-7B-v0.3.
- Ventana de contexto de hasta 32K tokens en Apple Silicon, segun la model card.
- Ejecucion nativa con la libreria mlx-lm sobre Apple Silicon.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Prototipado local en portatiles Apple Silicon: ejecutar generacion de texto con `mlx_lm.generate` sin GPU dedicada, usando 4.203 GB de pesos y hasta 32K de contexto.
- Asistentes de escritura y autocompletado en aplicaciones de macOS: integrar mlx-lm en una app nativa para generar borradores o continuar texto con latencia baja en memoria unificada.
- Generacion de codigo en entornos de desarrollo locales: usar el modelo como base para autocompletado o explicacion de fragmentos, con la limitacion de que, al ser un modelo base, requiere prompting cuidadoso o fine-tuning.
- Procesamiento por lotes de documentos de hasta 32K tokens: resumen, extraccion de entidades o clasificacion sobre textos largos en equipos sin GPU NVIDIA.
- Investigacion sobre cuantizacion: servir como punto de comparacion reproducible frente a las variantes 3-bit, 6-bit y 8-bit publicadas por el mismo autor, con metricas KL y Top-1 frente a BF16.
- Punto de partida para fine-tuning en MLX: adaptar el modelo base con LoRA o QLoRA en Apple Silicon y desplegarlo en local con el mismo formato de pesos.
- Evaluacion offline en entornos aislados: el modelo no requiere conexion a servicios en la nube y cabe en un portatil con 16 GB de memoria unificada o superior.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a BF16 (divergencia KL y acuerdo Top-1) sobre WikiText-2, conversacion y texto retenido. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 Top-1 | Chat KL | Chat Top-1 | Held-out KL | Held-out Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 3.528 | 0.0576 | 89.6% | 0.0449 | 90.9% | 0.0401 | 90.6% |
| Xylolabs MLX 4-bit | 4.203 | 0.0176 | 93.2% | 0.0129 | 94.8% | 0.0162 | 93.1% |
| Xylolabs MLX 6-bit | 6.070 | 0.0011 | 98.3% | 0.0008 | 98.8% | 0.0009 | 98.4% |
| Xylolabs MLX 8-bit | 7.701 | 0.0005 | 98.7% | 0.0005 | 99.1% | 0.0007 | 98.9% |

Segun la model card, la concordancia Top-1 media del 4-bit frente a BF16 es del 93,7%. La metodologia y los textos empleados se detallan en BENCHMARKS.md del repositorio.

## Requisitos de hardware

- VRAM / memoria unificada: los pesos 4-bit ocupan 4.203 GB; el modelo esta pensado para Apple Silicon, donde los pesos se comparten con la CPU y la GPU a traves de memoria unificada. El requisito total depende del contexto requerido; el autor indica que funciona con hasta 32K tokens en Apple Silicon.
- GPU recomendadas: no aplica GPU NVIDIA o AMD para inferencia directa, ya que el formato es MLX. Los modelos Apple M-series son el objetivo.
- Cabe en consumer: si, en equipos con Apple Silicon y memoria unificada suficiente (el autor no especifica el minimo, pero 4.203 GB de pesos dejan margen en configuraciones de 16 GB o superiores).
- Opciones de despliegue: `mlx_lm` (libreria principal, con `mlx_lm.generate`), y el ejemplo de ejecucion en Model Zoo de Xylolabs. No se indican compatibilidades con vLLM, llama.cpp, Ollama o TGI, dado que el formato es safetensors MLX y no GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La informacion disponible no incluye comparativas con modelos externos. Se pueden comparar las variantes del mismo autor:

| Modelo | Parametros | Contexto | Formato | Licencia | Tamano |
|---|---|---|---|---|---|
| Mistral-7B-v0.3 (BF16) | 7B | hasta 32K | safetensors | Apache-2.0 | ~14.5 GB (estimado, no disponible en la informacion) |
| Xylolabs MLX 4-bit | 7B | hasta 32K en Apple Silicon | safetensors MLX | Apache-2.0 | 4.203 GB |
| Xylolabs MLX 3-bit | 7B | hasta 32K en Apple Silicon | safetensors MLX | Apache-2.0 | 3.528 GB |
| Xylolabs MLX 8-bit | 7B | hasta 32K en Apple Silicon | safetensors MLX | Apache-2.0 | 7.701 GB |

No se dispone de comparacion con cuantizaciones GGUF (llama.cpp, Ollama) ni con otros modelos de 7B en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo base, no esta ajustado por instrucciones y puede producir continuaciones de texto en lugar de respuestas directas; en produccion requerira prompting estructurado o fine-tuning.
- La cuantizacion a 4 bits introduce divergencia respecto a BF16 (KL medio reportado entre 0.0129 y 0.0176 segun conjunto), lo que puede afectar a tareas sensibles.
- El formato MLX esta restringido a Apple Silicon; no es directamente desplegable en servidores con GPU NVIDIA o AMD.
- Riesgo de alucinacion propio de los modelos de lenguaje de 7B; no se han publicado evaluaciones de sesgo en la informacion disponible.
- Idioma: no se documenta la lista de idiomas soportados; el modelo base esta orientado principalmente al ingles.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; los cambios respecto al original se listan en NOTICE.
- La model card no incluye datos sobre latencia, throughput ni requisitos minimos exactos de memoria para contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Variante 3-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-mlx-4bit/
- Repositorio Tensix BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metodologia de benchmarks: BENCHMARKS.md en el repositorio del modelo
