# Xylolabs/Qwen3.5-0.8B-MLX-6bit

## Resumen

Xylolabs/Qwen3.5-0.8B-MLX-6bit es una cuantizacion en 6 bits, en formato MLX, del modelo multimodal Qwen/Qwen3.5-0.8B. La publica Xylolabs y esta pensada para ejecucion local en hardware Apple Silicon mediante la libreria mlx-lm (y oMLX en versiones recientes). El pipeline declarado es image-text-to-text: el modelo acepta texto e imagenes como entrada y genera texto, por lo que sirve para tareas de vision-lenguaje ademas de generacion de texto convencional.

La relevancia de esta ficha radica en que el peso total del repositorio es de 0,84 GB, lo que permite desplegar un modelo multimodal de 0.8B de parametros en equipos de consumo con memoria unificada, manteniendo una fidelidad alta frente a la referencia BF16 (KL de 0,0044 en WikiText-2 y 96,00 % de acuerdo top-1). La torre de vision se preserva en BF16, de modo que la cuantizacion afecta principalmente al modelo de lenguaje.

El modelo base lo desarrolla Qwen (Alibaba) y se distribuye bajo licencia Apache 2.0. Los datos de arquitectura interna, numero de tokens de entrenamiento e idiomas soportados no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | No disponible (el modelo base se denomina 0.8B; la model card advierte que el recuento de parametros no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits (MLX, cuantizacion OBS/GPTQ); la torre de vision se mantiene en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX); incluye drafter MTP opcional en safetensors (24 MB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion realizada por Xylolabs sobre los pesos de Qwen/Qwen3.5-0.8B (revision `2fc06364`). La cuantizacion emplea un esquema OBS/GPTQ a 6 bits para el modelo de lenguaje y conserva la torre de vision en BF16, lo que explica que el tamano final sea de 0,84 GB. El repositorio incluye tambien un drafter MTP (multi-token prediction) de 8 bits en `model-mtp.safetensors` (24 MB, 29 tensores `language_model.mtp.*`), destinado a decodificacion especulativa en oMLX >= 0.8.6rc1 cuando se activa `mtp_enabled = true`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones de atencion del modelo base. La model card remite a la model card upstream de Qwen/Qwen3.5-0.8B para esos detalles, que no estan incluidos en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`).
- Procesamiento de imagenes y texto (pipeline `image-text-to-text`), con torre de vision en BF16.
- Razonamiento y codigo: no confirmado explicitamente en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa mediante drafter MTP opcional en oMLX >= 0.8.6rc1.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: el modelo acepta imagen y texto y puede ejecutarse con `mlx_lm.generate` en Apple Silicon, lo que permite describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados sin salir del equipo.
- Clasificacion y etiquetado de imagenes en lotes: con 0,84 GB de pesos cabe en memoria unificada de 8 GB o menos, por lo que se puede procesar un flujo continuo de imagenes en un portatil Apple.
- Prototipado rapido de aplicaciones de vision-lenguaje: al ser un modelo de 0.8B con licencia Apache 2.0, es adecuado para validar pipelines de VQA o captioning antes de pasar a modelos mayores.
- Generacion de texto en el borde (edge): tareas de resumen, reescritura o respuesta conversacional en dispositivos con memoria limitada, aprovechando la cuantizacion de 6 bits con fidelidad cercana a BF16.
- Integracion en herramientas de desarrollo local: mediante mlx-lm u oMLX se puede exponer un servidor local (`omlx serve`) para que editores o scripts consulten el modelo sin conexion a internet.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica metricas de KL y top-1 frente a la referencia BF16 y compara variantes de 4 y 8 bits, por lo que sirve como caso de estudio reproducible para investigar el equilibrio tamano-fidelidad en MLX.
- Decodificacion especulativa en produccion local: con el drafter MTP de 8 bits y oMLX >= 0.8.6rc1 se puede reducir la latencia en generaciones largas.

## Benchmarks y rendimiento

Las metricas publicadas en la model card comparan la cuantizacion frente a la referencia BF16 del modelo base:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 0,84 GB | 0,004391 | 96,00 % | 0,005776 | 95,62 % | 0,005256 | 95,62 % | 6/7 |
| Xylolabs MLX 4-bit | 0,65 GB | 0,063234 | 84,86 % | 0,082466 | 84,34 % | 0,076741 | 84,17 % | 6/7 |
| Xylolabs MLX 8-bit | 1,02 GB | 0,001132 | 97,99 % | 0,001239 | 98,09 % | 0,001217 | 97,89 % | 6/7 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 0,84 GB de pesos en 6 bits; con overhead de runtime MLX se recomienda al menos 2-4 GB de memoria unificada libre.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4); la libreria MLX no esta pensada para GPU NVIDIA.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 8 GB o superior; el modelo es de 0.8B y 0,84 GB.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), oMLX >= 0.8.6rc1 (`omlx serve`) con soporte de MTP especulativo. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | Licencia | Notas |
|---|---:|---|---|---|
| Xylolabs/Qwen3.5-0.8B-MLX-6bit | 0,84 GB | 6 bits, torre de vision BF16 | Apache 2.0 | Objeto de esta ficha |
| Xylolabs/Qwen3.5-0.8B-MLX-4bit | 0,65 GB | 4 bits | Apache 2.0 | Peor fidelidad: KL 0,063 en WikiText-2 |
| Xylolabs/Qwen3.5-0.8B-MLX-8bit | 1,02 GB | 8 bits | Apache 2.0 | Mejor fidelidad: KL 0,0011 en WikiText-2 |
| Qwen/Qwen3.5-0.8B (BF16) | No disponible | Sin cuantizar | Apache 2.0 | Modelo base de referencia |

No se dispone de comparativas con modelos de otros proveedores (Llama, Gemma, Phi, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; el modelo es de 0.8B de parametros y la model card no reporta evaluaciones de factibilidad.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles; no se puede confirmar cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card remite a la licencia upstream de Qwen/Qwen3.5-0.8B; conviene verificar terminos del modelo base.
- El recuento de parametros no esta verificado segun la propia ficha de Hugging Face; no se debe inferir el tamano real del modelo base a partir de esa etiqueta.
- La ejecucion esta limitada a MLX (Apple Silicon); no se documenta compatibilidad con CUDA, vLLM ni llama.cpp.
- La decodificacion especulativa MTP solo esta soportada en oMLX >= 0.8.6rc1; en versiones anteriores el drafter no se utilizara.
- El answer check es 6/7 en las tres cuantizaciones, por lo que existe al menos un caso de evaluacion que falla frente a la referencia BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-0.8b-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
