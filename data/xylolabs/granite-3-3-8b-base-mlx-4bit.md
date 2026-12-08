# Xylolabs/granite-3.3-8b-base-MLX-4bit

## Resumen

Xylolabs/granite-3.3-8b-base-MLX-4bit es una cuantizacion a 4 bits del modelo base ibm-granite/granite-3.3-8b-base de IBM, realizada por Xylolabs para el ecosistema MLX de Apple Silicon. El modelo original es un transformer decoder-only de 8.170.835.968 parametros (aproximadamente 8,17 mil millones) entrenado por IBM Research, y esta version cuantizada reduce el peso del repositorio a 6,0 GB manteniendo la licencia Apache 2.0 del original.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8B parametros en equipos Apple Silicon con memoria unificada de 16 GB, algo inviable con los pesos en BF16. La cuantizacion emplea una estrategia mixta de 4/6/8 bits con calibracion Hessian OBS (Optimal Brain Surgeon) y grupo afin de tamano 64, con normas, escalas y sesgos mantenidos en BF16.

Al tratarse de un modelo *base* (no instruction-tuned), no incorpora alineamiento por RLHF ni formato de chat, por lo que su uso esta orientado a fine-tuning posterior o a generacion de texto sin instrucciones. La model card reporta metricas de fidelidad frente a la referencia BF16 (KL divergence y top-1 agreement) en WikiText-2 y prosa reservada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base de IBM Granite 3.3) |
| Parametros totales | 8.170.835.968 (8,17B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | MLX 4-bit mixto (4/6/8 bits, affine g=64, normas/escalas/sesgos en BF16); existe variante 8-bit del mismo autor |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de IBM perteneciente a la familia Granite 3.3, con 8,17 mil millones de parametros. La informacion proporcionada no detalla la composicion del dataset de preentrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; al ser un modelo *base*, lo habitual es que no incluya alineamiento por preferencias, pero este extremo no se confirma en la documentacion disponible.

La innovacion tecnica de esta version concreta reside en el proceso de cuantizacion: Xylolabs aplica calibracion Hessian OBS con asignacion mixta de bits (4, 6 y 8) y grupos afin de tamano 64, manteniendo normas, escalas y sesgos en BF16. La model card reporta la fidelidad frente a la referencia BF16 mediante KL divergence media y top-1 token agreement sobre WikiText-2 y un conjunto de prosa reservada.

## Capacidades

- Generacion de texto autoregresiva sin instrucciones (modelo base, no chat).
- Punto de partida para fine-tuning supervisado y ajuste de instrucciones.
- Razonamiento y codigo heredados del modelo IBM Granite 3.3 original (sin evaluacion especifica en la informacion disponible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta soporte de tool calling, function calling ni modo agente en esta variante.
- No se documenta vision, audio ni modo thinking.
- Inferencia optimizada para Apple Silicon mediante la libreria MLX.

## Casos de uso

- Prototipado local en Mac: ejecutar un modelo de 8B en un MacBook Air o Mac mini de 16 GB de memoria unificada usando `mlx_lm.generate`, sin GPU dedicada.
- Fine-tuning de dominio: partir de los pesos cuantizados o del modelo base para ajustar tareas especificas (clasificacion, extraccion, resumen) en entornos Apple.
- Generacion de texto en lote sobre corpus: usar la ventana de 32K tokens para tareas de continuacion y procesamiento de documentos largos en local.
- Evaluacion de cuantizacion: comparar la variante 4-bit con la 8-bit del mismo autor usando las metricas KL y top-1 reportadas para decidir el equilibrio calidad/memoria.
- Desarrollo offline y privacidad: desplegar generacion de texto en equipos sin conexion, ya que los pesos caben en 6 GB y no requieren servicios en la nube.
- Base para investigacion en eficiencia: estudiar el efecto de la calibracion Hessian OBS y la asignacion mixta de bits sobre la fidelidad del modelo.
- Integracion en pipelines MLX: incorporar el modelo en aplicaciones macOS nativas mediante la libreria mlx y `mlx_lm`.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad frente a la referencia BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Se reproduce lo disponible:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 5,99 GB | 0,023402 | 92,66% | 0,019255 | 92,45% |
| Xylolabs MLX 8-bit | 8,68 GB | 0,000957 | 98,05% | 0,001078 | 97,97% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 6,0 GB; la model card indica que la variante 4-bit cabe con contexto de 32K en equipos de 16 GB de memoria unificada.
- Equipos compatibles segun la model card: MacBook Air, Mac mini y MacBook Pro desde 16 GB; Mac Studio y Mac Studio Ultra hasta 256 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato es MLX para Apple Silicon, no CUDA.
- Cabe en GPU consumer: no en el sentido CUDA; en Apple Silicon consumer (M-series) si, desde 16 GB.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`); no se documenta vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-3.3-8b-base-MLX-4bit | 8,17B | 32K | 4-bit mixto (MLX) | Apache 2.0 | Hugging Face, 61 descargas |
| Xylolabs/granite-3.3-8b-base-MLX-8bit | 8,17B | 32K | 8-bit (MLX) | Apache 2.0 | Hugging Face |
| ibm-granite/granite-3.3-8b-base (original) | 8,17B | no disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de otros autores; la comparativa se limita a parametros, contexto, cuantizacion y licencia.

## Limitaciones y advertencias

- Es un modelo *base*: no sigue instrucciones ni mantiene formato de chat; requiere prompt engineering o fine-tuning para tareas conversacionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documenta mitigacion especifica en esta variante.
- La cuantizacion a 4 bits introduce degradacion medible: top-1 agreement del 92,66% en WikiText-2 frente al 98,05% de la variante 8-bit.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue sin evaluacion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base de IBM.
- Formato exclusivo MLX: no es directamente usable en CUDA, vLLM ni llama.cpp sin conversion.
- Repositorio con muy baja adopcion (61 descargas, 0 likes) y fechas de creacion/actualizacion de diciembre de 2026; conviene validar la integridad de los pesos antes de usarlo en produccion.
- No se documentan sesgos conocidos en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-base-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-base
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/granite-3.3-8b-base-MLX-8bit
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/granite-3.3-8b-base-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio Xylolabs referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
