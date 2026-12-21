# Xylolabs/phi-4-MLX-4bit

## Resumen

phi-4-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo microsoft/phi-4, publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería mlx-lm. El modelo base phi-4 es un transformer denso de 14.700 millones de parámetros desarrollado por Microsoft Research, orientado a razonamiento, matemáticas y generación de código, con una ventana de contexto nativa de 16.000 tokens.

Esta variante aplica cuantización mixta afín (4-bit/6-bit/8-bit, grupo de 64, normas, escalas y sesgos en BF16) calibrada con el método Hessian OBS, un enfoque de optimización de cuantización que minimiza la divergencia KL respecto a la referencia BF16. El resultado es un repositorio de 8,57 GB que reduce aproximadamente a la mitad el peso del modelo frente a la versión de 8 bits del mismo autor (15,58 GB), con una divergencia KL media de 0,022090 en WikiText-2 y una tasa de acuerdo top-1 del 92,37%.

Su relevancia práctica radica en que permite ejecutar un modelo de 14B con calidad cercana a la referencia en equipos Apple Silicon con 16 GB de memoria unificada, algo inviable con los pesos en BF16. La licencia MIT del modelo base facilita su uso comercial, aunque la cuantización está pensada exclusivamente para el ecosistema MLX de Apple.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia phi3 según tags; base microsoft/phi-4) |
| Parámetros totales | No disponible en la información proporcionada para esta cuantización (el modelo base phi-4 tiene 14.700 millones) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.000 tokens en el modelo base; en la tabla de hardware del autor se indica hasta 32K según memoria disponible y 8K en equipos de 16 GB |
| Tipos de cuantización | 4-bit mixto (4-bit/6-bit/8-bit, affine, grupo g=64, normas/escalas/sesgos en BF16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (librería mlx-lm) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo microsoft/phi-4, un transformer denso de 14.700 millones de parámetros con atención estándar y ventana de contexto de 16.000 tokens. El modelo base fue entrenado por Microsoft Research con un dataset sintético y filtrado intensivo orientado a calidad, seguido de fases de ajuste fino supervisado y preferencia (RLHF/DPO) para alinear el comportamiento conversacional y de razonamiento. Esta ficha no dispone de los detalles exactos del número de tokens de entrenamiento ni de la composición del dataset del modelo base.

La aportación específica de esta variante es el proceso de cuantización: cuantización mixta afín con precisión variable por capa (4, 6 y 8 bits) y grupo de cuantización de tamaño 64, calibrada mediante el método Hessian OBS (optimal brain surgery) para minimizar la pérdida de calidad respecto a la referencia BF16. Las normas, escalas y sesgos se mantienen en BF16. El autor reporta la divergencia KL media y el acuerdo top-1 frente a BF16 tanto en WikiText-2 como en prosa reservada, lo que permite cuantificar la degradación introducida por la cuantización.

## Capacidades

- Generación de texto conversacional y de uso general en inglés (idiomas adicionales no confirmados en la información disponible).
- Razonamiento matemático y resolución de problemas de varios pasos, herencia del entrenamiento de phi-4.
- Generación y comprensión de código, con soporte para tareas de programación.
- Razonamiento de tipo cadena de pensamiento; la model card no menciona etiquetas think explícitas en esta variante.
- Ejecución local en Apple Silicon mediante mlx-lm (`mlx_lm.generate`).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso

- Asistente local en MacBook Air o Mac mini de 16 GB: el modelo cabe con contexto de 8K según la tabla del autor, lo que permite tener un asistente conversacional de 14B completamente offline sin depender de la nube.
- Generación de código en el portátil: con 24 GB o más de memoria unificada se dispone de contexto de 32K, suficiente para pegar módulos completos y pedir refactorizaciones o explicaciones.
- Razonamiento matemático y tutoría: el entrenamiento de phi-4 en matemáticas lo hace adecuado para resolver problemas paso a paso en local, con privacidad de los datos del usuario.
- Prototipado de aplicaciones MLX: al ser una cuantización oficial del ecosistema mlx-lm, sirve como referencia para integrar inferencia en apps macOS/iOS con el backend MLX.
- Evaluación de calidad de cuantización: los datos de KL y top-1 publicados permiten usar este modelo como caso de estudio para comparar técnicas de cuantización (OBS frente a otras) en entornos Apple.
- Procesamiento de documentos largos en local: con 32K de contexto en equipos de 24 GB o más, se pueden resumir o analizar contratos, informes o artículos sin salir del dispositivo.
- Investigación reproducible: la licencia MIT y la disponibilidad del modelo base y de la versión de 8 bits del mismo autor facilitan experimentos comparativos de cuantización.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 8,57 GB | 0,022090 | 92,37% | 0,011095 | 95,12% |
| Xylolabs MLX 8-bit | 15,58 GB | 0,000678 | 97,91% | 0,000487 | 98,37% |

La versión de 4 bits reduce el tamaño a casi la mitad respecto a la de 8 bits a costa de un aumento de la divergencia KL de aproximadamente dos órdenes de magnitud y una caída de entre 3 y 5,5 puntos porcentuales en el acuerdo top-1. No se han publicado resultados de benchmarks de tareas (MMLU, GSM8K, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 8,57 GB; según la tabla del autor, cabe en equipos con 16 GB de memoria unificada (contexto 8K) y en equipos de 24 GB o más (contexto 32K).
- GPU recomendadas: Apple Silicon exclusivamente (MacBook Air, MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra); no es ejecutable en GPU NVIDIA o AMD mediante este formato.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada de 16 GB o superior; no aplica a GPU dedicadas convencionales.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/phi-4-MLX-4bit --prompt "Hello"`); no se documentan otros runtimes (vLLM, llama.cpp, Ollama, TGI) para este formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Tamaño en disco |
|---|---|---|---|---|---|
| Xylolabs/phi-4-MLX-4bit | 14,7B (base) | 16K nativo; 8K-32K según memoria | MLX safetensors 4-bit | MIT | 8,57 GB |
| Xylolabs/phi-4-MLX-8bit | 14,7B (base) | 16K nativo; 32K según memoria | MLX safetensors 8-bit | MIT | 15,58 GB |
| microsoft/phi-4 (BF16) | 14,7B | 16K | Safetensors BF16 | MIT | No disponible |

La comparativa se limita a las variantes del mismo modelo base documentadas por el autor; no se dispone de datos de otras cuantizaciones MLX de phi-4 en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: divergencia KL de 0,022090 en WikiText-2 y acuerdo top-1 del 92,37% frente a BF16, lo que puede afectar a tareas sensibles a la precisión (matemáticas complejas, código delicado).
- Exclusividad de plataforma: el formato MLX solo se ejecuta en Apple Silicon con mlx-lm; no es portable a CUDA, ROCm ni CPU genérica sin reconversión.
- Idiomas soportados no documentados: no se confirma el rendimiento multilingüe de esta cuantización; el modelo base está principalmente orientado al inglés.
- Riesgo de alucinación inherente a los modelos de lenguaje de 14B, agravado por la pérdida de precisión de la cuantización en contextos largos.
- La ventana de contexto efectiva depende de la memoria disponible (8K en equipos de 16 GB), por debajo de los 16K nativos del modelo base.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad en producción sin validación previa.
- Repositorio con muy baja adopción (196 descargas, 0 likes en el momento de la consulta): conviene validar la calidad de los pesos antes de usarlos en producción.
- La licencia MIT del modelo base permite uso comercial, pero deben revisarse las condiciones de los pesos cuantizados y de las dependencias de mlx-lm.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/phi-4-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/phi-4
- Versión de 8 bits del mismo autor: https://huggingface.co/Xylolabs/phi-4-MLX-8bit
- Guía de ejecución del autor: https://modelzoo.xylolabs.com/m/phi-4-mlx-4bit/
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets y benchmark del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
