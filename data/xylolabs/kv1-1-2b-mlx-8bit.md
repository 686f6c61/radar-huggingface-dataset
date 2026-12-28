# Xylolabs/KV1-1.2B-MLX-8bit

## Resumen

KV1-1.2B-MLX-8bit es una cuantizacion a 8 bits en formato MLX del modelo klein-ml/KV1-1.2B, publicado por Xylolabs. Se deriva, a su vez, de LiquidAI/LFM2.5-1.2B-Instruct, por lo que emplea la arquitectura lfm2 propia de la familia LFM2 de Liquid AI y esta orientado a generacion de texto y conversacion. El checkpoint esta pensado para ejecutarse con `mlx-lm >= 0.32.2` en Apple Silicon y en Linux con CUDA 12.

El modelo resuelve el despliegue de un modelo conversacional de 1.2B parametros en equipos con muy poca memoria: el repositorio ocupa 1.2 GB y, segun la model card, cabe en cualquier Mac con Apple Silicon o en cualquier GPU con 2 GB o mas de memoria a 32K de contexto. La relevancia actual radica en que la cuantizacion a 8 bits conserva casi por completo la fidelidad respecto a BF16 (KL media de 0.001219 en WikiText-2 y 98.020% de acuerdo top-1), mientras reduce el peso a la mitad aproximadamente.

El checkpoint soporta el formato nativo de MLX con pesos safetensors y una cache KV de 2 bits propia del checkpoint; la model card advierte de que el `mlx-lm` estandar usa su propia cache KV en lugar de la del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm2 (familia LiquidAI/LFM2.5-1.2B-Instruct) |
| Parametros totales | 1.2B (segun denominacion del modelo; no disponible el desglose verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (soporte indicado por el autor a 2 GB de memoria) |
| Tipos de cuantizacion | 8 bits (MLX); existe tambien una variante MLX 4-bit y builds GGUF |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LF​M Open License v1.0, Liquid AI, Inc.; uso comercial permitido con ingresos anuales inferiores a 10 M USD) |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx-lm (>= 0.32.2) |
| Tamano del repositorio | 1.2 GB (1.244 GB segun la tabla de precision) |
| Modelo base | klein-ml/KV1-1.2B (relacion: quantized) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura lfm2, heredada de LiquidAI/LFM2.5-1.2B-Instruct, segun indican las etiquetas y la model card. No se detallan en la informacion disponible el numero de capas, la configuracion de atencion ni si hay componentes hibridos (SSM, atencion lineal u otros), por lo que esos datos deben considerarse no disponibles. El checkpoint es una cuantizacion del modelo base klein-ml/KV1-1.2B, no un entrenamiento nuevo: los pesos se han convertido a 8 bits para el runtime MLX.

En cuanto a la cuantizacion, la model card reporta metricas de fidelidad frente a BF16 en fragmentos de 512 tokens de WikiText-2, datos de chat y texto reservado: KL media de 0.001219 en WikiText-2 con 98.020% de acuerdo top-1, KL de 0.000999 en chat con 98.618% de acuerdo, y KL de 0.001056 en texto reservado con 98.137% de acuerdo. La variante de 4 bits empeora de forma notable (KL de 0.104739 y 82.402% de acuerdo en WikiText-2), lo que justifica la eleccion de 8 bits cuando la memoria lo permite. El checkpoint incorpora una cache KV de 2 bits propia; el runtime `mlx-lm` estandar no la utiliza y recurre a su propia cache. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni sobre procesos de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun las etiquetas `text-generation` y `conversational`.
- Contexto largo de hasta 32K tokens (segun la model card, con 2 GB o mas de memoria).
- Ejecucion local en Apple Silicon y en Linux con CUDA 12 mediante `mlx-lm`.
- Capacidad de cuantizacion de cache KV a 2 bits (propia del checkpoint, no usada por el `mlx-lm` estandar).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor no declara idiomas soportados.
- Vision, audio, modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatiles Mac: el modelo cabe en 1.2 GB y en cualquier equipo con Apple Silicon, por lo que puede ejecutarse como chatbot offline sin depender de la nube.
- Prototipado rapido de aplicaciones de texto: el quickstart con `mlx_lm.generate` permite obtener respuestas en un solo comando, util para pruebas de prompting y evaluacion de ideas antes de pasar a modelos mayores.
- Generacion de texto en dispositivos con GPU de 2 GB o mas: el checkpoint permite desplegar un modelo de 1.2B en GPUs de gama baja o en entornos CUDA 12 con `mlx-lm[cuda12]`.
- Procesamiento de documentos de hasta 32K tokens: la ventana de contexto permite resumir o extraer informacion de articulos, informes o conversaciones largas en local.
- Integracion en pipelines de evaluacion de cuantizaciones: las metricas KL y top-1 frente a BF16 publicadas permiten usar este checkpoint como referencia de calidad para comparar otras cuantizaciones (4-bit, GGUF).
- Aplicaciones de privacidad estricta: al ejecutarse localmente en MLX, los datos no salen del dispositivo, lo que encaja en entornos sanitarios, legales o internos con requisitos de confidencialidad.
- Uso comercial en pequenas empresas: la licencia LFM Open License v1.0 permite uso comercial con ingresos anuales inferiores a 10 M USD, adecuada para startups y proyectos independientes.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni benchmarks academicos equivalentes. Los unicos datos numericos disponibles son las metricas de fidelidad de la cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1.244 GB | 0.001219 | 98.020% | 0.000999 | 98.618% | 0.001056 | 98.137% |
| Xylolabs MLX 4-bit | 0.659 GB | 0.104739 | 82.402% | 0.067397 | 88.000% | 0.099935 | 82.941% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: el autor indica que cabe en cualquier Mac con Apple Silicon o en cualquier GPU con 2 GB o mas de memoria a 32K de contexto.
- Peso del checkpoint: 1.2 GB en disco (1.244 GB segun la tabla de precision).
- GPU recomendadas: Apple Silicon (serie M) como plataforma nativa; en Linux, GPU con CUDA 12 y 2 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en cualquier GPU con 2 GB o mas de memoria, incluidas GPUs de entrada; en Apple Silicon, en cualquier Mac de la serie M.
- Opciones de despliegue: `mlx-lm >= 0.32.2` (comando `mlx_lm.generate`), con extra `mlx-lm[cuda12]` en Linux con CUDA 12. Existen variantes GGUF de Xylolabs (Xylolabs/KV1-1.2B-GGUF) para otros runtimes, aunque la model card no detalla su compatibilidad.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/KV1-1.2B-MLX-8bit | 1.2B | 32K (indicado por el autor) | 8 bits MLX | lfm1.0 (comercial con ingresos < 10 M USD) | Hugging Face, 325 descargas, 0 likes |
| LiquidAI/LFM2.5-1.2B-Instruct | 1.2B | no disponible | BF16 (modelo original) | lfm1.0 | Hugging Face (modelo base indirecto) |
| klein-ml/KV1-1.2B | 1.2B | no disponible | no disponible | no disponible | Hugging Face (modelo base directo) |
| Xylolabs/KV1-1.2B-MLX-4bit | 1.2B | 32K (indicado por el autor) | 4 bits MLX, 0.659 GB | lfm1.0 | Hugging Face |

No hay datos de rendimiento por tarea que permitan comparar calidad entre estos modelos; la unica comparacion cuantitativa disponible es la tabla de fidelidad frente a BF16 incluida en la seccion de benchmarks. Frente al modelo base LFM2.5-1.2B-Instruct, este checkpoint reduce el peso a la mitad a cambio de una perdida de fidelidad muy baja (98% de acuerdo top-1); frente a la variante de 4 bits, gana en fidelidad (98% frente a 82% de acuerdo top-1) a costa de duplicar el tamano (1.244 GB frente a 0.659 GB).

## Limitaciones y advertencias

- Licencia LFM Open License v1.0: el uso comercial solo se permite si los ingresos anuales son inferiores a 10 M USD; por encima de ese umbral se requiere negociacion con Liquid AI, Inc.
- El modelo es una cuantizacion: la perdida de fidelidad frente a BF16 es pequena pero no nula (KL de 0.001219 en WikiText-2), por lo que tareas muy sensibles a la precision numerica pueden verse afectadas.
- No se declaran idiomas soportados: no se puede asumir buen rendimiento en castellano ni en otros idiomas sin evaluacion previa.
- La cache KV de 2 bits del checkpoint no es utilizada por el `mlx-lm` estandar, que emplea la suya propia; el comportamiento y la memoria efectiva pueden diferir de lo que sugiere la ficha del modelo.
- Requiere `mlx-lm >= 0.32.2` y el runtime MLX; no es directamente compatible con vLLM, TGI u Ollama en su formato nativo, aunque existen builds GGUF separados.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base en la informacion proporcionada.
- El recuento de descargas (325) y de likes (0) es bajo, por lo que la comunidad de soporte y la documentacion de terceros son limitadas.
- Alcance del recuento de parametros sin verificar: no se debe inferir el tamano de pesos ni el consumo de VRAM a partir de la etiqueta del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit
- Modelo base directo: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo origen (LiquidAI): https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-4bit
- Builds GGUF: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/kv1-1.2b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark y comparativas (en la model card): BENCHMARKS.md y accuracy-by-size.csv (rutas relativas al repositorio)
