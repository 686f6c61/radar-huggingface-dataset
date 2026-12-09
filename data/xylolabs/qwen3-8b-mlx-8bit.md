# Xylolabs/Qwen3-8B-MLX-8bit

## Resumen

Xylolabs/Qwen3-8B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen3-8B de Alibaba Qwen, preparada por Xylolabs para su ejecucion eficiente sobre silicio Apple (unified memory) mediante la libreria `mlx-lm`. No es un modelo entrenado desde cero, sino una conversion de pesos y cuantizacion post-entrenamiento del checkpoint original en BF16, con el objetivo de reducir el espacio en disco y memoria a 8,70 GB manteniendo una fidelidad casi indistinguible del modelo de referencia.

El modelo base Qwen3-8B es un transformer denso de aproximadamente 8.190 millones de parametros, con capacidad de razonamiento en modo thinking (activable o desactivable) y ventana de contexto de hasta 40K tokens segun la tabla de hardware de la model card. La cuantizacion de Xylolabs reporta una divergencia KL media de 0,000602 frente a BF16 en WikiText-2 y un acuerdo top-1 del 98,82%, lo que lo convierte en una opcion practica para desplegar Qwen3-8B en equipos Apple sin renunciar de forma perceptible a la calidad.

Su relevancia actual radica en que permite ejecutar un modelo de 8B con modo de razonamiento en portatiles y estaciones Mac con memoria unificada de 36 GB o mas, con licencia Apache 2.0, lo que facilita su uso comercial y su integracion en flujos de desarrollo locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado en MLX |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (esta variante); el autor publica tambien 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx-lm`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B, un transformer denso decoder-only de la familia Qwen3. Esta variante concreta no implica reentrenamiento: Xylolabs ha convertido los pesos originales de Qwen/Qwen3-8B al formato MLX y los ha cuantizado a 8 bits. La model card no detalla la composicion del dataset de entrenamiento original, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponde a la model card oficial de Qwen3-8B, no incluida en la informacion proporcionada.

La innovacion tecnica destacable de esta ficha es la cuantizacion en si: el autor reporta metricas de fidelidad frente a BF16 (KL y acuerdo top-1) en tres conjuntos (WikiText-2, Chat y held-out), lo que permite evaluar objetivamente la perdida de calidad. A 8 bits, la KL media es de 0,000602 y el acuerdo top-1 del 98,82% en WikiText-2, frente a 0,051408 y 89,49% en la variante de 4 bits, evidenciando que 8 bits preserva practicamente el comportamiento del modelo original. El modelo base soporta modo thinking por defecto, desactivable mediante configuracion de plantilla de chat.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada de Qwen3-8B.
- Razonamiento en modo thinking (activado por defecto; desactivable con `enable_thinking: false`).
- Generacion de codigo y matematicas (capacidades propias del modelo base Qwen3-8B; sin datos de benchmark en esta ficha).
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada, aunque es una capacidad habitual de la familia Qwen3.
- Razonamiento multi-paso y uso como agente: no confirmado explicitamente en la informacion proporcionada.
- Capacidades multilingues: no disponible el listado de idiomas.
- Ejecucion local en Apple Silicon mediante `mlx-lm` (version recomendada 0.32.2).

## Casos de uso

- Asistente conversacional local en Mac: con 8,70 GB de pesos y contexto de 40K, se puede ejecutar un chatbot multi-turno en un Mac con 36 GB de memoria unificada usando `mlx_lm.chat`, sin depender de la nube.
- Generacion de codigo en el portatil del desarrollador: el modelo base Qwen3-8B esta orientado a tareas de codigo; la variante 8-bit mantiene el 98,82% de acuerdo top-1 con BF16, lo que permite usarlo como copiloto local con calidad casi identica al original.
- Razonamiento con modo thinking para problemas de matematicas o analisis: se activa por defecto y puede desactivarse para respuestas directas, util en herramientas de resolucion de problemas donde se quiere ver el razonamiento intermedio.
- Procesamiento de documentos largos: la ventana de 40K tokens permite resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada sobre hardware Apple.
- Prototipado e investigacion sin GPU dedicada: investigadores que trabajan en Mac Studio o MacBook con memoria unificada suficiente pueden evaluar Qwen3-8B sin acceso a A100/H100.
- Despliegue en produccion con licencia permisiva: al ser Apache 2.0, se puede integrar en productos comerciales o pipelines internos, siempre que el hardware sea Apple Silicon o se reconviertan los pesos.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye CSV y graficas de KL y top-1 por tamano, util para decidir entre 3, 4, 6 y 8 bits segun el presupuesto de memoria.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,70 GB | 0,000602 | 98,82% | 0,000565 | 99,10% | 0,000502 | 99,06% |
| Xylolabs MLX 6-bit | 6,655 GB | 0,002370 | 97,91% | no disponible | no disponible | 0,001966 | 98,27% |
| Xylolabs MLX 4-bit | 4,717 GB | 0,051408 | 89,49% | 0,035699 | 93,13% | 0,041108 | 91,87% |
| Xylolabs MLX 3-bit | 4,419 GB | 0,115225 | 86,42% | no disponible | no disponible | 0,096281 | 87,94% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: los pesos ocupan 8,70 GB; se recomienda al menos 36 GB de memoria unificada para contexto de 40K segun la tabla del autor.
- Hardware soportado: Mac Studio M5 Max (32 o 40 nucleos de GPU), M5 Ultra (96, 256 o 512 GB), con memoria unificada de 36 a 512 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato MLX esta pensado para Apple Silicon; para CUDA seria necesario reconvertir los pesos.
- Cabe en consumer GPU: no en el formato MLX; en formato GGUF equivalente de 8 bits cabria en GPUs con 12-16 GB de VRAM, pero esa variante no la ofrece este repositorio.
- Despliegue: `mlx-lm` (version 0.32.2 recomendada) con `mlx_lm.generate` y `mlx_lm.chat`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-MLX-8bit | 8,19B | 40K | MLX safetensors 8-bit | Apache 2.0 | Hugging Face (165 descargas) |
| Xylolabs/Qwen3-8B-MLX-4bit | 8,19B | 40K | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-8B-MLX-6bit | 8,19B | 40K | MLX safetensors 6-bit | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8,19B | no disponible en esta ficha | safetensors BF16 | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce una perdida minima pero no nula: KL de 0,000602 y acuerdo top-1 del 98,82% frente a BF16, por lo que no es identico al modelo original.
- Solo es ejecutable en Apple Silicon mediante MLX; no es compatible directamente con CUDA, vLLM, TGI o llama.cpp sin reconversion.
- El listado de idiomas soportados no esta disponible en la informacion proporcionada; no se puede garantizar cobertura multilingue concreta.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 8B; no se documentan mitigaciones especificas en esta ficha.
- Sesgos conocidos del modelo base Qwen3-8B: no documentados en la informacion proporcionada.
- El modo thinking esta activado por defecto y puede incrementar la latencia y el consumo de tokens si no se desactiva explicitamente.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE del autor.
- Repositorio con 0 likes y 165 descargas: ecosistema pequeno, sin garantias de mantenimiento a largo plazo por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-3bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit/blob/main/accuracy-by-size.csv
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit/blob/main/BENCHMARKS.md
