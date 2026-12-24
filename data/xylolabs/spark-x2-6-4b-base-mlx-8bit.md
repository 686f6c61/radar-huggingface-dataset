# Xylolabs/Spark-X2.6-4B-Base-MLX-8bit

## Resumen
Spark-X2.6-4B-Base-MLX-8bit es una cuantización en 8 bits en formato MLX del modelo base Spark-X2.6-4B-Base (familia Spark2.5), publicada por Xylolabs para su ejecución nativa en hardware Apple Silicon. El modelo original tiene 4.000 millones de parámetros en su denominación, con una ventana de contexto de 32.000 tokens segun la tabla de hardware de la model card, y esta pensado como base generativa de texto para ejecución local en chips M de Apple.

La relevancia de esta publicación radica en su compromiso medible de fidelidad frente a la referencia en BF16: la cuantizacion de 8 bits mantiene una divergencia KL media de 0,001580 en WikiText-2 y un 98,32 % de acuerdo top-1, con un tamaño de 4,37 GB. Se publica emparejada con una variante de 4 bits (OBS) de 2,4 GB, lo que permite elegir el equilibrio entre huella de memoria y calidad.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors serializados para la librería MLX y con código personalizado. No dispone de datos publicados sobre idiomas soportados, entrada de datos de entrenamiento ni resultados de benchmarks de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no detallada en la informacion disponible) |
| Parametros totales | Modelo base de 4B (nombre); recuento de parametros sin verificar en la model card |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affine (grupo g=64, normas, escalas y sesgos en BF16); disponible variante 4-bit (OBS) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX); tamano del repo 4,4 GB |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo base Spark-X2.6-4B-Base (tipo de atención, número de capas, dimensiones o composición del dataset de entrenamiento). Lo únicamente documentado es la relación de cuantización: el checkpoint de Xylolabs se deriva del commit `ec7af5e1` del modelo base XHToken/Spark-X2.6-4B-Base.

Técnicamente, la cuantización empleada es una affinity quantization en 8 bits en formato MLX con tamaño de grupo 64, manteniendo en BF16 las normas, escalas y sesgos. La fidelidad se mide con divergencia KL y acuerdo top-1 respecto a la referencia BF16 sobre WikiText-2 y prosa reservada:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,37 GB | 0,001580 | 98,32 % | 0,000673 | 98,87 % |
| Xylolabs MLX 4-bit (OBS) | 2,4 GB | 0,039792 | 89,26 % | 0,029558 | 90,62 % |

No se menciona que el modelo haya recibido RLHF, DPO u otras fases de ajuste; se etiqueta como base y con pipeline `text-generation`.

## Capacidades
- Generación de texto autoregresivo en modo base; la model card no detalla capacidades específicas de razonamiento, código o matemáticas.
- Conversacional: el tag «conversational» aparece en los metadatos de Hugging Face, aunque no se documenta un formato de chat o plantilla de turnos.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Multilingüismo: no disponible; los idiomas no están declarados.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.
- Ejecución optimizada en Apple Silicon mediante MLX y `mlx-lm`.

## Casos de uso
- Inferencia local en portátiles Apple: generación de texto sin dependencia de la nube con 4,37 GB de huella y 32K tokens de contexto en equipos con 16 GB o más de memoria unificada.
- Generación de borradores y resúmenes sobre documentos largos dentro de la ventana de 32K, aprovechando la fidelidad del 8-bit (98,87 % top-1 en prosa reservada) para tareas sensibles a pequeñas derivas.
- Prototipado de aplicaciones de texto antes de decidir entre la variante 8-bit y la 4-bit: el 4-bit ocupa 2,4 GB en un Mac de 16 GB liberando memoria para otras cargas.
- Investigación sobre cuantización: la pareja 8-bit/4-bit con métricas KL publicadas sirve como referencia reproducible para comparar esquemas de compresión.
- Ajuste fino o continued pretraining en MLX partiendo de un punto de partida cuantizado con código personalizado y licencia Apache 2.0.
- Investigación de base models: el modelo original se distribuye como «Base», un formato útil para estudiar comportamientos pre-ajuste en entornos locales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las únicas métricas publicadas son las de fidelidad de la cuantizacion frente a BF16 (ver tabla en la sección de arquitectura y entrenamiento).

## Requisitos de hardware
- VRAM/ memoria unificada para inferencia: 4,37 GB de pesos en 8-bit; con cache KV, la model card indica ejecución en Mac con 16 GB y contexto de 32K.
- GPU recomendadas: no se documentan GPU NVIDIA/AMD; el formato es MLX, específico de Apple Silicon.
- Equipos consumer: compatible con MacBook Air, Mac mini, MacBook Pro y Mac Studio con 16, 24, 36, 48, 64, 128 o 256 GB de memoria unificada, según la tabla de la model card.
- Opciones de despliegue: `mlx-lm` mediante `mlx_lm.generate --model Xylolabs/Spark-X2.6-4B-Base-MLX-8bit`; la model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Calidad cuantizada |
|---|---:|---|---|---|---|
| Spark-X2.6-4B-Base-MLX-8bit | 4B (base) | 32K | Apache 2.0 | MLX safetensors (8-bit) | KL 0,001580 / top-1 98,32 % |
| Spark-X2.6-4B-Base-MLX-4bit | 4B (base) | 32K | Apache 2.0 | MLX safetensors (4-bit, OBS) | KL 0,039792 / top-1 89,26 % |
| XHToken/Spark-X2.6-4B-Base | 4B (base) | 32K | No disponible | BF16 (safetensors) | Referencia de fidelidad |

No se dispone de datos para comparar con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos ni composición de los datos de entrenamiento.
- Riesgo de alucinación: inherente a un modelo base sin ajuste deInstructions documentado; no hay datos sobre mitigaciones.
- Contexto limitado a 32K tokens; las tareas de کیwhad contenido más largo requerirán estrategias de fragmentación.
- Idiomas no declarados, lo que impide garantizar calidad multilingüe.
- Es una cuantización: introduce una ligera deriva respecto a BF16 (KL 0,001580 en WikiText-2), aunque muy inferior a la de la variante 4-bit.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y cumplimiento de sus términos; no se indica ningún requisito adicional.
- El modelo está ligado al formato MLX: no puede ejecutarse tal cual en librerías CUDA o en vLLM/TGI.
- Recuento de parámetros sin verificar en la model card; no debe inferirse tamaño de pesos ni VRAM a partir de la denominación 4B más allá de los 4,37 GB declarados.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-8bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Variante 4-bit: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-4bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-base-mlx-8bit/
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
