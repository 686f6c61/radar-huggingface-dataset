# Xylolabs/gpt-oss-20b-MLX-3bit

## Resumen

`gpt-oss-20b-MLX-3bit` es una cuantizacion en formato MLX de 3 bits del modelo `openai/gpt-oss-20b`, publicada por Xylolabs el 12 de diciembre de 2026. Se trata de una conversion orientada a Apple Silicon que reduce el peso en disco a unos 9,981 GB, por debajo de los 16 GB de memoria que exige la version original en MXFP4, manteniendo la arquitectura Mixture-of-Experts (MoE) de 21B parametros totales y 3,6B parametros activos del modelo base.

El modelo base, desarrollado por OpenAI, es un transformer MoE de codigo abierto bajo licencia Apache 2.0, entrenado con el formato de respuesta "harmony" y con capacidad de razonamiento configurable, tool calling, ejecucion de codigo Python y salidas estructuradas. La cuantizacion de Xylolabs aplica una precision escalonada: los expertos MoE se comprimen a 3 bits, las proyecciones de atencion y `lm_head` a 6 bits, y embeddings y routers a 8 bits.

Su relevancia practica radica en que permite ejecutar localmente en portatiles y equipos Mac de gama alta un modelo de razonamiento con agentes, con una penalizacion de calidad medida en KL divergencia de 0,096789 sobre WikiText-2 y un 77,58% de acuerdo top-1 respecto a la referencia en precision nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) del modelo base `openai/gpt-oss-20b` |
| Parametros totales | 21B (segun la model card del modelo base) |
| Parametros activos | 3,6B (MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 3 bits (expertos MoE, affine gs=64, OBS/GPTQ), 6 bits (atencion, `lm_head`, gs=64, OBS/GPTQ), 8 bits (embeddings, router, gs=64), BF16 (RMSNorm, attention sinks, biases) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, libreria `mlx` |
| Tamano del repositorio | 10,0 GB (9,981 GB segun la tabla del autor) |
| Modelo base | openai/gpt-oss-20b (commit 6cee5e81ee83) |
| Descargas | 908 |
| Fecha de creacion | 2026-12-12 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/gpt-oss-20b`: un transformer con capas de mezcla de expertos y 3,6B de parametros activos sobre 21B totales. OpenAI lo post-entrena con cuantizacion MXFP4 de los pesos MoE, lo que permite que el modelo base quepa en 16 GB de memoria; esta ficha de Xylolabs sustituye esa cuantizacion nativa por una reconstruccion en 3 bits con tecnicas OBS/GPTQ sobre MLX, manteniendo en 6 bits las proyecciones de atencion y el `lm_head` y en 8 bits los embeddings y los routers para preservar la calidad en las capas mas sensibles.

El modelo base fue entrenado con el formato de respuesta "harmony" de OpenAI y requiere usarlo para un funcionamiento correcto. Incluye un modo de razonamiento configurable en tres niveles (low, medium, high) con acceso a la cadena de pensamiento completa, orientada a depuracion y no pensada para mostrarse al usuario final. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset. La cuantizacion de Xylolabs no ha sido reentrenada: es una conversion post-hoc de los pesos originales.

## Capacidades

- Generacion de texto conversacional y razonamiento con esfuerzo configurable (low, medium, high).
- Cadena de pensamiento completa accesible, con etiquetas think para depuracion.
- Tool calling y function calling nativos.
- Capacidades agenticas: navegacion web y ejecucion de codigo Python.
- Structured Outputs para salidas con esquema definido.
- Ajuste fino adicional sobre los pesos cuantizados (el modelo base es fine-tunable).
- Capacidad multilingue: no detallada en la informacion proporcionada.

## Casos de uso

- Asistentes locales en Mac con Apple Silicon: gracias a los 9,981 GB del paquete de pesos, el modelo cabe en un Mac con 16 GB de memoria unificada y se ejecuta con `mlx_lm.generate`, permitiendo asistentes de uso personal sin conexion a la nube.
- Agentes autonomos con ejecucion de codigo: el modelo base soporta tool calling y ejecucion de Python, de modo que puede integrarse en bucles agenticos locales para tareas de analisis de datos y automatizacion.
- Desarrollo asistido con salidas estructuradas: Structured Outputs permite generar JSON validado contra un esquema en pipelines de extraccion de informacion y clasificacion.
- Prototipado rapido de aplicaciones conversacionales en entornos con memoria limitada: la penalizacion de calidad medida (KL de 0,096789 en WikiText-2 y 77,58% de top-1) es aceptable para prototipos donde prima el espacio en disco sobre la fidelidad maxima.
- Depuracion de razonamiento: el acceso a la cadena de pensamiento completa mediante etiquetas think permite inspeccionar los pasos intermedios durante el desarrollo.
- Generacion de texto offline en Investigacion: al ser Apache 2.0, puede usarse en experimentos academicos sin restricciones de copyleft.
- Evaluacion comparativa de cuantizaciones: la tabla de precisiones por grupo de capas del autor permite estudiar el impacto de cuantizar expertos a 3 bits frente a variantes de 4, 6 y 8 bits.

## Benchmarks y rendimiento

La model card del autor publica metricas de fidelidad frente a la referencia (expertos en MXFP4 nativo y capas no-expert en BF16) en `mlx-lm`, sobre WikiText-2 (80x512), chat (37x512), held-out (40x512) y una comprobacion de 7 preguntas con decodificacion greedy:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Check |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Xylolabs MLX 3-bit | 9,981 | 0,096789 | 77,58% | 0,173936 | 74,75% | 0,102711 | 80,40% | 7/7 |
| Xylolabs MLX 4-bit | 11,468 | 0,090175 | 78,58% | 0,140215 | 77,64% | 0,098732 | 82,03% | 7/7 |
| Xylolabs MLX 6-bit | 11,772 | 0,063642 | 83,55% | 0,086693 | 84,29% | 0,065725 | 86,83% | 7/7 |
| Xylolabs MLX 8-bit | 12,076 | 0,050752 | 86,03% | 0,070100 | 85,93% | 0,051645 | 88,58% | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para esta cuantizacion.

## Requisitos de hardware

- Memoria estimada: 9,981 GB de pesos, por lo que se recomienda al menos 16 GB de memoria unificada en Apple Silicon para dejar margen al contexto y a la cache KV.
- Plataforma: exclusivamente Apple Silicon mediante `mlx` y `mlx-lm`; no es directamente ejecutable en GPU NVIDIA/AMD sin reconversion.
- Equipos compatibles: Macs con chip M-series y 16 GB o mas de memoria unificada; no aplica a GPUs consumer dedicadas como RTX 4090 por el formato MLX.
- Despliegue: `mlx_lm.generate --model Xylolabs/gpt-oss-20b-MLX-3bit --prompt "Hello"`, o integracion en `mlx-lm`; vLLM, llama.cpp, Ollama y TGI no son compatibles con este formato sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-MLX-3bit | 21B totales / 3,6B activos | no disponible | 9,981 GB | Apache 2.0 | MLX (Apple Silicon) |
| Xylolabs/gpt-oss-20b-MLX-4bit | 21B totales / 3,6B activos | no disponible | 11,468 GB | Apache 2.0 | MLX (Apple Silicon) |
| Xylolabs/gpt-oss-20b-MLX-8bit | 21B totales / 3,6B activos | no disponible | 12,076 GB | Apache 2.0 | MLX (Apple Silicon) |
| openai/gpt-oss-20b (MXFP4 original) | 21B totales / 3,6B activos | no disponible | dentro de 16 GB de memoria | Apache 2.0 | Multiple |

La variante de 3 bits es la mas compacta del catalogo de Xylolabs, con una perdida de fidelidad notablemente mayor que la de 4 bits en chat (KL 0,173936 frente a 0,140215), pero con aproximadamente 1,5 GB menos de huella.

## Limitaciones y advertencias

- Mayores perdidas de fidelidad que las variantes de 4, 6 y 8 bits: la KL en chat sube a 0,173936 y el top-1 baja al 74,75%, por lo que no es recomendable para tareas que exijan maxima precision.
- Dependencia obligatoria del formato "harmony": el modelo base "no funcionara correctamente" fuera de ese formato, segun su model card.
- Solo compatible con MLX en Apple Silicon; no puede desplegarse en infraestructura CUDA A100/H100 sin conversion previa.
- Riesgo de alucinacion inherente a los modelos de lenguaje: no hay datos especificos de mitigacion para esta cuantizacion.
- La cadena de pensamiento no debe mostrarse al usuario final, segun la documentacion de OpenAI.
- No se dispone de informacion sobre idiomas soportados ni sobre sesgos del modelo en la informacion proporcionada.
- La longitud de contexto no esta disponible en la informacion proporcionada.
- Licencia Apache 2.0 permisiva, sin restricciones de copyleft; los derechos y avisos del modelo base deben conservarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-3bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Variante 8 bits: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gpt-oss-20b-mlx-3bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio gpt-oss de OpenAI: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Paper: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Pagina gpt-oss: https://gpt-oss.com
- Cookbook: https://cookbook.openai.com/topic/gpt-oss
