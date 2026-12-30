# Xylolabs/Qwen3-4B-MLX-8bit

## Resumen

Xylolabs/Qwen3-4B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen3-4B, publicado por Xylolabs el 1 de diciembre de 2026. El modelo base, Qwen3-4B, lo desarrolla el equipo Qwen de Alibaba; esta ficha cubre concretamente los pesos cuantizados para su ejecucion con la libreria mlx-lm sobre el framework MLX de Apple.

La variante de 8 bits ocupa 4,3 GB (4,27 GB segun la tabla de precision de la model card) y esta pensada para Apple Silicon, donde MLX aprovecha la memoria unificada. La model card publica metricas de divergencia KL y coincidencia top-1 frente a la referencia BF16, con valores muy bajos (KL de 0,00194 en WikiText-2 y 97,88% de top-1), lo que la convierte en la opcion mas fiel de la familia de cuantizaciones publicadas por el autor.

Es relevante para desarrolladores que quieran ejecutar localmente un modelo conversacional de 4B con razonamiento activado por defecto y una ventana de contexto de 32K en equipos Mac, sin depender de servicios en la nube. Los pesos se distribuyen bajo licencia Apache 2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3-4B; cuantizacion 8-bit en formato MLX |
| Parametros totales | 4B (modelo base Qwen3-4B); no disponible el recuento exacto de la version cuantizada |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card |
| Tipos de cuantizacion | 8-bit (la familia Xylolabs publica tambien 3, 4 y 6 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (misma que Qwen/Qwen3-4B) |
| Formato de pesos | safetensors con cuantizacion MLX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura ni el entrenamiento del modelo base. Por los metadatos disponibles se trata de una cuantizacion del modelo Qwen3-4B: pesos transformer convertidos a 8 bits en el formato de MLX, ejecutables unicamente con mlx-lm sobre MLX. El repositorio pesa 4,3 GB y la model card indica un tamano de 4,27 GB para esta variante.

La model card incluye una tabla de precision que mide la fidelidad frente a la referencia BF16 en tres conjuntos (WikiText-2, Chat y Held-out), con metricas de divergencia KL y coincidencia top-1. Para esta variante de 8 bits: KL de 0,00194 y top-1 de 97,88% en WikiText-2; KL de 0,00121 y top-1 de 98,56% en Chat; KL de 0,00174 y top-1 de 97,89% en Held-out. El autor no detalla el metodo de cuantizacion ni los datos de entrenamiento del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno, con pipeline `text-generation`.
- Modo de razonamiento activado por defecto: la model card indica que el modelo "piensa" por defecto y ofrece la opcion de desactivarlo con `enable_thinking: false` en la configuracion de la plantilla de chat (etiquetas think internas del modelo Qwen3).
- Compatibilidad con `mlx_lm.generate` y `mlx_lm.chat` para inferencia y chat interactivo.
- Ejecucion local en Apple Silicon mediante memoria unificada.
- No se documentan capacidades adicionales de vision, audio, tool calling o function calling en la informacion disponible.

## Casos de uso

- Ejecucion local en Mac: con 4,3 GB de pesos, el modelo cabe holgadamente en un Mac con 16 GB o mas de memoria unificada y permite generar texto sin conexion mediante `mlx_lm.generate`.
- Chat interactivo de escritorio: `mlx_lm.chat` ofrece una interfaz conversacional con razonamiento activado por defecto, adecuada para asistencia personal o prototipos sobre la estacion de trabajo.
- Prototipado de aplicaciones MLX: validar pipelines de generacion en MLX antes de integrar modelos mayores o de pasar a otra cuantizacion de la misma familia (4, 6 o 8 bits).
- Analisis de documentos de hasta 32K tokens: la model card indica una ventana de contexto de 32K, suficiente para resumir articulos tecnicos o informes extensos en local.
- Evaluacion de cuantizaciones: el CSV de precision publicado permite comparar fidelidad (KL, top-1) entre 3, 4, 6 y 8 bits para elegir el equilibrio tamano-calidad en cada proyecto.
- Pruebas de agentes de codificacion locales: la model card esta pensada para lanzar agentes que ejecuten el modelo con instrucciones como las de la seccion Quickstart.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Los unicos datos de rendimiento disponibles son las metricas de fidelidad frente a BF16:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,27 GB | 0,00194 | 97,88% | 0,00121 | 98,56% | 0,00174 | 97,89% |
| Xylolabs MLX 6-bit | 3,37 GB | 0,00404 | 97,16% | - | - | 0,00349 | 97,42% |
| Xylolabs MLX 4-bit | 2,32 GB | 0,06043 | 89,18% | 0,04768 | 92,04% | 0,06786 | 88,93% |
| Xylolabs MLX 3-bit | 2,04 GB | 0,15709 | 84,89% | - | - | 0,13825 | 85,34% |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 4,3 GB para los pesos en 8 bits; la model card lo recomienda para Apple silicon con 128 GB, 256 GB o 512 GB de memoria unificada (no se citan configuraciones menores, aunque el tamano del repositorio es compatible con equipos de 16-32 GB).
- GPU recomendadas: exclusivamente Apple Silicon con soporte MLX; la model card no contempla GPU NVIDIA ni AMD ni CUDA.
- Compatible con GPU de consumo: no en el sentido habitual de GPU dedicada; es un formato MLX para hardware Apple.
- Opciones de despliegue: `mlx-lm` (paquete Python de MLX); no se mencionan vLLM, llama.cpp, Ollama, TGI ni GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-MLX-8bit | 4B (base) | 8-bit MLX | 4,27 GB | Apache 2.0 | Hugging Face, 320 descargas |
| Xylolabs/Qwen3-4B-MLX-4bit | 4B (base) | 4-bit MLX | 2,32 GB | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-4B-MLX-6bit | 4B (base) | 6-bit MLX | 3,37 GB | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-4B-MLX-3bit | 4B (base) | 3-bit MLX | 2,04 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B | 4B | BF16 (referencia) | no disponible | Apache 2.0 | Hugging Face (modelo base) |

La comparativa directa es dentro de la familia de cuantizaciones del propio autor: la 8-bit es la mas fiel (KL minimo) pero casi duplica el tamano de la 4-bit. Frente a la 6-bit, solo gana aproximadamente un 0,7 puntos de top-1 en WikiText-2 y 0,9 GB extra de peso. No se dispone de comparativa con modelos externos.

## Limitaciones y advertencias

- Formato propietario de facto: los pesos estan en MLX y solo se ejecutan con mlx-lm en Apple Silicon; no son portables a CUDA, vLLM ni llama.cpp.
- La model card no detalla idiomas soportados, sesgos, tasas de alucinacion ni comportamiento fuera de ingles, por lo que no se puede evaluar su calidad en castellano con la informacion disponible.
- El modo de pensamiento esta activado por defecto, lo que incrementa la longitud de las respuestas y la latencia si no se desactiva con `enable_thinking: false`.
- Las metricas publicadas son de fidelidad frente a BF16 (KL y top-1), no de calidad de tarea (MMLU, HumanEval, etc.), por lo que no acreditan el rendimiento real en aplicaciones concretas.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base Qwen/Qwen3-4B y conviene revisar la model card del base para condiciones adicionales y la lista de cambios en `NOTICE`.
- El repo tiene 320 descargas y 0 likes; es una cuantizacion de terceros sin el respaldo del equipo Qwen, lo que limita el soporte y la adopcion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-3bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio del autor con assets: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/
