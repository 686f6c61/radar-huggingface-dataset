# Xylolabs/gemma-4-E2B-it-MLX-8bit

## Resumen

`Xylolabs/gemma-4-E2B-it-MLX-8bit` es una cuantización de 8 bits en formato MLX del modelo multimodal `google/gemma-4-E2B-it`, publicada por Xylolabs. El modelo base es un modelo de la familia Gemma 4 de Google con pipeline `image-text-to-text`, es decir, acepta imágenes y texto como entrada y genera texto como salida, orientado a uso conversacional (sufijo `-it`, instruction-tuned).

El paquete está pensado para ejecutarse en Apple Silicon mediante la librería `mlx-lm` sobre el framework MLX de Apple. El repo ocupa 5,0 GB y el fichero de pesos de 8 bits pesa 4,918 GB, con una ventana de contexto declarada de 32K tokens en la tabla de recomendación de hardware del autor. La cuantización a 8 bits se presenta como la variante de mayor fidelidad de la serie publicada por Xylolabs, con métricas de divergencia KL frente a la referencia BF16.

Su relevancia práctica es que permite desplegar localmente un modelo multimodal de la familia Gemma 4 en equipos Apple con memoria unificada, manteniendo una degradación muy baja respecto al modelo original (KL de 0,0087 en WikiText-2 y 97,3 % de acuerdo top-1 en el conjunto held-out). La licencia declarada en el repo es Apache 2.0, aunque la model card remite a la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma 4; detalles de arquitectura no incluidos en la informacion proporcionada) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens (segun la tabla de recomendacion de hardware de la model card) |
| Tipos de cuantizacion | 8-bit (esta variante); la serie incluye tambien 4-bit y 3-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (la model card indica que se mantiene la licencia de google/gemma-4-E2B-it) |
| Formato de pesos | safetensors (formato MLX, libreria mlx-lm) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base `google/gemma-4-E2B-it` en los datos proporcionados: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, cabezas de atencion o dimensiones. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

Lo que si documenta el autor es el proceso de cuantizacion: se trata de una conversion a 8 bits del checkpoint original en BF16, ejecutable con `mlx-lm`. La model card incluye una evaluacion cuantitativa de la fidelidad de la cuantizacion frente a la referencia BF16, con metricas de divergencia KL y acuerdo top-1 en tres conjuntos (WikiText-2, chat y held-out), lo que permite medir la perdida introducida por la cuantizacion. El pipeline declarado es `image-text-to-text`, lo que confirma que el modelo conserva capacidad de procesamiento de imagenes tras la cuantizacion.

## Capacidades

- Generacion de texto conversacional en modo instruction-tuned (variante `-it`).
- Procesamiento multimodal de entrada: imagen y texto (`image-text-to-text`), con generacion de texto como salida.
- Razonamiento y respuesta a instrucciones, segun el formato de chat del modelo base.
- Capacidad de mantener conversaciones multi-turno dentro de una ventana de 32K tokens.
- Ejecucion local en Apple Silicon mediante MLX y `mlx-lm`, con comandos de generacion y de chat interactivo.
- Soporte de tool calling, function calling, modo thinking o agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: usar `mlx_lm.chat` para mantener sesiones interactivas con 32K tokens de contexto, adecuado para desarrolladores que quieren un asistente privado sin enviar datos a la nube.
- Descripcion y analisis de imagenes en local: el pipeline `image-text-to-text` permite pasar capturas, diagramas o fotos junto con una pregunta en texto para obtener descripciones o extraccion de informacion, sin depender de APIs externas.
- Prototipado rapido de aplicaciones multimodales en Apple Silicon: al ser un fichero de 4,9 GB ejecutable con `mlx-lm`, sirve para validar flujos de vision-lenguaje antes de mover el modelo a infraestructura de produccion.
- Evaluacion comparativa de cuantizaciones: la model card publica metricas KL y top-1 frente a BF16 y frente a las variantes de 4 y 3 bits, lo que permite elegir el compromiso entre memoria y fidelidad en un pipeline concreto.
- Generacion de texto asistida por contexto largo: con 32K tokens de ventana, el modelo puede resumir documentos extensos o mantener contexto de conversaciones largas en aplicaciones de escritorio.
- Educacion y experimentacion: util como modelo de referencia para estudiar el efecto de la cuantizacion de 8 bits en modelos multimodales, gracias a las metricas de divergencia publicadas y al CSV completo de comparacion.

## Benchmarks y rendimiento

La model card publica una tabla de fidelidad de cuantizacion frente a la referencia BF16, con divergencia KL y acuerdo top-1. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,918 | 0,008656 | 96,49 % | 0,010666 | 97,23 % | 0,007009 | 97,31 % | - |
| Xylolabs MLX 4-bit | 3,160 | 0,064860 | 89,93 % | 0,056787 | 92,69 % | 0,062832 | 91,54 % | 6/7 |
| Xylolabs MLX 3-bit | 2,017 | 0,489960 | 73,08 % | 0,423991 | 79,16 % | 0,451081 | 77,40 % | 6/7 |

Lectura de los datos: la variante de 8 bits reduce la divergencia KL en aproximadamente un orden de magnitud respecto a la de 4 bits (0,0087 frente a 0,0649 en WikiText-2) y mantiene un acuerdo top-1 por encima del 96 % en los tres conjuntos, mientras que la de 3 bits cae por debajo del 80 % en chat y held-out.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero de pesos de 8 bits ocupa 4,918 GB; el repo completo ocupa 5,0 GB. La memoria total necesaria para inferencia sera superior por el estado de la cache KV y los buffers de activacion, pero no se proporciona una cifra concreta.
- Hardware objetivo declarado: Apple Silicon con memoria unificada de 128 GB, 256 GB o 512 GB, segun la tabla de la model card.
- Compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) o consumer GPU no Apple: no disponible; el formato es MLX, especifico de Apple Silicon.
- Opciones de despliegue: `mlx-lm` sobre MLX (`mlx_lm.generate` y `mlx_lm.chat`). No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Variantes de menor memoria: existen versiones de 4 bits (3,160 GB) y 3 bits (2,017 GB) del mismo autor, pensadas para equipos con memoria limitada, a costa de una mayor degradacion de calidad.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento (fidelidad vs BF16) | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/gemma-4-E2B-it-MLX-8bit | 4,918 GB | 32K | WikiText-2 KL 0,0087; top-1 96,49 % | apache-2.0 (segun repo) | Hugging Face, MLX |
| Xylolabs/gemma-4-E2B-it-MLX-4bit | 3,160 GB | no disponible | WikiText-2 KL 0,0649; top-1 89,93 % | apache-2.0 (segun repo) | Hugging Face, MLX |
| Xylolabs/gemma-4-E2B-it-MLX-3bit | 2,017 GB | no disponible | WikiText-2 KL 0,4900; top-1 73,08 % | apache-2.0 (segun repo) | Hugging Face, MLX |
| google/gemma-4-E2B-it (base, BF16) | no disponible | no disponible | referencia BF16 | licencia del modelo base | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada. La comparativa se limita a las variantes de cuantizacion del mismo autor y al modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el comportamiento del modelo base, los sesgos del checkpoint original se mantienen.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como modelo generativo de texto, existe riesgo de fabricar informacion, especialmente en tareas de vision o con contexto largo.
- Limitaciones de contexto e idioma: la ventana se declara en 32K tokens en la tabla de hardware; no se especifican los idiomas soportados ni su calidad relativa.
- Restricciones de licencia: el repo declara `apache-2.0`, pero la model card indica que se aplica la misma licencia que `google/gemma-4-E2B-it`; conviene verificar los terminos del modelo base antes de un uso comercial, ya que la familia Gemma suele tener condiciones de uso propias.
- Dependencia de plataforma: los pesos estan en formato MLX y requieren Apple Silicon; no son directamente utilizables en GPUs NVIDIA ni en entornos Linux con CUDA sin reconversion.
- Caveat de cuantizacion: la variante de 8 bits mantiene alta fidelidad (KL 0,0087), pero sigue siendo una aproximacion al BF16; para tareas sensibles conviene validar contra el modelo base.
- El recuento de parametros del repo no esta verificado y no debe usarse para estimar tamano de pesos ni VRAM.
- No se documentan resultados en benchmarks estandar, por lo que no es posible comparar el rendimiento en tareas como MMLU o HumanEval con otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-3bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
- CSV de precision: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit/blob/main/accuracy-by-size.csv
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit/blob/main/BENCHMARKS.md
