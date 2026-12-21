# Xylolabs/Qwen3-4B-MLX-4bit

## Resumen

Xylolabs/Qwen3-4B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen/Qwen3-4B, publicada por Xylolabs para su ejecucion en Apple silicon mediante la libreria `mlx-lm`. El modelo base es un transformer denso de 4.000 millones de parametros desarrollado por Alibaba Qwen, orientado a generacion de texto conversacional con modo de razonamiento activado por defecto (etiquetas think) y desactivacion opcional mediante configuracion de plantilla de chat.

El artefacto ocupa 2,3 GB en disco y esta pensado para entornos con memoria unificada de Apple silicon, donde la cuantizacion a 4 bits reduce la huella de memoria respecto al checkpoint BF16 manteniendo una fidelidad medida de 89,18% de top-1 en WikiText-2 y 92,04% en el conjunto de chat frente a la referencia BF16. La model card documenta una ventana de contexto de 32K para este fichero.

Su relevancia practica radica en que permite ejecutar un modelo de 4B con modo razonamiento en portatiles y equipos de escritorio Apple sin GPU dedicada, dentro de un ecosistema (MLX) optimizado para el silicio de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B); inferencia con MLX |
| Parametros totales | 4B (modelo base Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K (segun la model card del cuantizado) |
| Tipos de cuantizacion | 4 bits (MLX); la familia Xylolabs ofrece tambien 3, 6 y 8 bits |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (misma que Qwen/Qwen3-4B) |
| Formato de pesos | safetensors (MLX), 2,32 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento de Qwen/Qwen3-4B a 4 bits en el formato nativo de MLX, una libreria de Apple para ejecutar modelos de aprendizaje automatico sobre silicio Apple (M1 en adelante). La model card no detalla el metodo exacto de cuantizacion aplicado, aunque los tags del repositorio incluyen `mlx`, `quantized` y `4-bit`, y el repositorio de Xylolabs referenciado en la cabecera apunta a una herramienta de cuantizacion denominada tensix-bfp-gptq.

La model card documenta una revision el 2026-12-01 en la que se sustituyeron los pesos de 4 bits por una build de 2,32 GB, reduciendo la divergencia KL en held-out de 0,1330 a 0,0679. No se proporcionan detalles sobre los datos de entrenamiento del modelo base, el numero de tokens vistos, ni sobre si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card de Qwen/Qwen3-4B, no incluida en la informacion disponible.

El modelo base Qwen3-4B activa por defecto un modo de razonamiento (etiquetas think) que puede desactivarse pasando `{"enable_thinking": false}` en la configuracion de la plantilla de chat de `mlx_lm.generate`.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat.
- Modo de razonamiento activado por defecto (etiquetas think) y desactivable para respuestas directas.
- Razonamiento de varios pasos y resolucion de problemas, segun las capacidades del modelo base Qwen3-4B.
- Generacion de codigo y matematicas, heredadas del modelo base.
- Soporte de tool calling / function calling segun el modelo base (no documentado explicitamente en la model card del cuantizado).
- Capacidades multilingues segun el modelo base (idiomas concretos no disponibles en la informacion proporcionada).
- Ejecucion local en Apple silicon mediante `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`).

## Casos de uso

- Asistente conversacional local en portatil Apple: con 2,3 GB de pesos y 32K de contexto, el modelo cabe en la memoria unificada de cualquier Mac con chip de la serie M y permite conversaciones multi-turno sin conexion a la nube.
- Generacion de codigo en el editor: el modelo puede integrarse en flujos locales de autocompletado o explicacion de codigo ejecutandose via `mlx-lm`, aprovechando el modo razonamiento para tareas de depuracion.
- Prototipado de agentes en local: el modo de razonamiento y el soporte de tool calling del modelo base permiten construir agentes de varios pasos en un entorno de desarrollo sin coste de API.
- Analisis de documentos largos: la ventana de 32K permite resumir o extraer informacion de documentos de decenas de miles de tokens en un equipo de escritorio.
- Evaluacion de cuantizaciones: el repositorio publica metricas de divergencia KL y top-1 frente a BF16, lo que lo convierte en un caso de estudio util para investigadores que comparan tecnicas de cuantizacion en MLX.
- Educacion y experimentacion: al ser un modelo de 4B con licencia Apache 2.0 y ejecutable en hardware de consumo, es adecuado para cursos y talleres sobre inferencia local y cuantizacion.
- Chatbot de soporte interno sin datos fuera del dispositivo: el despliegue local con MLX evita enviar datos a servicios externos, util en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad frente a la referencia BF16 del modelo base, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Se reproducen a continuacion los datos publicados:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,32 GB | 0,060429 | 89,18% | 0,047676 | 92,04% | 0,067858 | 88,93% |
| Xylolabs MLX 8-bit | 4,274 GB | 0,001937 | 97,88% | 0,001214 | 98,56% | 0,001736 | 97,89% |
| Xylolabs MLX 6-bit | 3,366 GB | 0,004043 | 97,16% | no disponible | no disponible | 0,003486 | 97,42% |
| Xylolabs MLX 3-bit | 2,039 GB | 0,157093 | 84,89% | no disponible | no disponible | 0,138248 | 85,34% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 2,32 GB de pesos en disco; en ejecucion hay que sumar la cache KV para el contexto. Con 32K de contexto la huella total depende del lote y de la implementacion de MLX, pero queda muy por debajo de los 8 GB en la mayoria de configuraciones.
- GPU recomendadas: unicamente Apple silicon con memoria unificada (la model card lista configuraciones de 128 GB, 256 GB y 512 GB, aunque el modelo cabe en equipos mucho mas modestos).
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple M; no esta pensado para GPU NVIDIA o AMD, ya que usa el formato MLX.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`). No se documentan opciones para vLLM, llama.cpp, Ollama o TGI, que no son compatibles con pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-MLX-4bit | 4B | 32K | MLX safetensors, 4-bit, 2,32 GB | Apache 2.0 | Cuantizacion MLX para Apple silicon; top-1 89,18% en WikiText-2 |
| Xylolabs/Qwen3-4B-MLX-8bit | 4B | no disponible en la informacion | MLX safetensors, 8-bit, 4,27 GB | Apache 2.0 | Misma familia; top-1 97,88% en WikiText-2 |
| Xylolabs/Qwen3-4B-MLX-3bit | 4B | no disponible en la informacion | MLX safetensors, 3-bit, 2,04 GB | Apache 2.0 | Misma familia; top-1 84,89% en WikiText-2 |
| Qwen/Qwen3-4B (base) | 4B | no disponible en la informacion | safetensors (BF16) | Apache 2.0 | Modelo original sin cuantizar; referencia de fidelidad |

No se dispone de datos de comparativas frente a cuantizaciones GGUF (llama.cpp) del mismo modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce degradacion medible: 89,18% de top-1 en WikiText-2 frente al 97,88% de la version de 8 bits, y divergencia KL de 0,0679 en held-out.
- El modelo solo es ejecutable con MLX en Apple silicon; no es portable a CUDA ni a CPU x86 sin reconversion.
- Riesgo de alucinacion inherente a un modelo de 4B, especialmente en tareas de conocimiento factual y razonamiento complejo.
- La model card no documenta sesgos conocidos ni composicion del dataset de entrenamiento; la evaluacion de sesgos debe consultarse en la model card de Qwen/Qwen3-4B.
- Idiomas soportados no disponibles en la informacion proporcionada; conviene verificar el rendimiento en castellano antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero la model card remite a la licencia de Qwen/Qwen3-4B y a un fichero `NOTICE` con los cambios aplicados; revisar ambos antes de distribuir.
- El modo de razonamiento esta activado por defecto, lo que incrementa la latencia y el consumo de tokens; desactivarlo con `enable_thinking: false` si no se necesita.
- La model card indica que el recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Cuantizacion 8-bit de la misma familia: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-8bit
- Cuantizacion 6-bit de la misma familia: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-6bit
- Cuantizacion 3-bit de la misma familia: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-3bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
