# Xylolabs/Raon-1-mini-MLX-8bit

## Resumen

Raon-1-mini-MLX-8bit es una cuantización en 8 bits del modelo KRAFTON/Raon-1-mini, publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería MLX. Se trata de una versión de pesos convertidos (no de un modelo entrenado desde cero) cuyo objetivo es permitir la inferencia del modelo original de KRAFTON en hardware de Apple con memoria unificada, manteniendo una fidelidad numérica alta respecto a los pesos de referencia.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 28.779.029.222 parámetros totales, orientado a generación de texto y conversación, con soporte para coreano e inglés. La cuantización a 8 bits reduce el peso del repositorio a 30,6 GB, lo que lo hace viable en equipos Mac Studio con 48 GB o más de memoria unificada, y permite explotar una ventana de contexto de hasta 256K tokens según la tabla de hardware de la model card.

Su relevancia es acotada pero práctica: cubre el nicho de despliegue local del modelo Raon-1-mini en ecosistema Apple, con métricas de divergencia KL y acuerdo top-1 publicadas frente a los pesos MXFP8 de referencia, y con una licencia Apache 2.0 que facilita su uso comercial. Incluye un modo de razonamiento (thinking) activado por defecto, desactivable mediante configuración de la plantilla de chat.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según tag del repositorio |
| Parámetros totales | 28.779.029.222 |
| Parámetros activos | no disponible |
| Longitud de contexto | 256K (según tabla de hardware de la model card) |
| Tipos de cuantización | 8 bits (este repositorio); 4 bits disponible en Xylolabs/Raon-1-mini-MLX-4bit; referencia MXFP8 y NVFP4 en el modelo base |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer con mezcla de expertos (MoE), tal como indica el tag `moe` del repositorio. No se dispone en la información proporcionada de detalles sobre el número de expertos, la proporción de parámetros activos, el número de capas, la dimensión oculta ni la composición del dataset de entrenamiento. Tampoco se documenta si el modelo base empleó RLHF, DPO u otras técnicas de alineación.

La contribución de esta ficha no es el entrenamiento, sino la conversión de pesos: Xylolabs ha transformado los pesos de KRAFTON/Raon-1-mini a MLX en 8 bits, manteniendo el código del modelo (`raon_mlx_model.py`) de KRAFTON con sus avisos en `NOTICE`. La model card reporta métricas de fidelidad de la cuantización frente a los pesos MXFP8 de referencia desquantizados a BF16: divergencia KL de 0,009532 en WikiText-2 con 95,42% de acuerdo top-1, 0,004958 en chat con 96,55% y 0,003637 en held-out con 96,47%. El modelo incorpora un modo de razonamiento activado por defecto (etiquetas think), desactivable con `enable_thinking: false` en la configuración de la plantilla de chat.

## Capacidades

- Generación de texto y conversación multi-turno en coreano e inglés.
- Razonamiento con modo thinking activado por defecto; puede desactivarse para respuestas directas.
- Ejecución local en Apple Silicon mediante MLX y `mlx-lm`.
- Soporte de contexto largo de hasta 256K tokens según la tabla de hardware de la model card.
- Compatibilidad con la plantilla de chat del modelo base a través de `--chat-template-config`.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, visión, audio ni otras modalidades.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar diálogos multi-turno en coreano e inglés directamente en un Mac Studio con 48 GB o más de memoria unificada, sin depender de servicios en la nube, gracias a su formato MLX 8-bit de 30,6 GB.
- Procesamiento de documentos largos: con una ventana de hasta 256K tokens, es adecuado para resumir, extraer información o responder preguntas sobre contratos, informes o bases de código extensas en una sola pasada.
- Desarrollo y prototipado en entornos Apple: investigadores que trabajan en macOS pueden validar prompts, plantillas de chat y flujos de razonamiento con `mlx_lm.chat` antes de escalar a infraestructura con GPU, reduciendo el ciclo de iteración.
- Traducción y generación de contenido bilingüe coreano-inglés: el soporte nativo de ambos idiomas permite tareas de localización, redacción técnica o atención al cliente en esos mercados.
- Análisis con razonamiento explícito: el modo thinking por defecto resulta útil para tareas que requieren pasos intermedios verificables, como depuración lógica o explicación de cálculos, y puede desactivarse cuando se prioriza latencia.
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 publicadas permiten a equipos de ingeniería decidir entre las variantes 8-bit (30,6 GB) y 4-bit (19,9 GB) según su presupuesto de memoria y tolerancia a la pérdida de fidelidad.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Lo que sí se publica son métricas de fidelidad de cuantización (divergencia KL y acuerdo top-1) frente a los pesos MXFP8 de referencia desquantizados a BF16:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 30,60 GB | 0,009532 | 95,42% | 0,004958 | 96,55% | 0,003637 | 96,47% |
| MLX 4-bit | 19,90 GB | 0,044341 | 91,51% | 0,014744 | 94,24% | 0,013776 | 93,90% |
| KRAFTON NVFP4 | 17,54 GB | 0,136615 | 84,90% | 0,040017 | 90,41% | 0,050234 | 87,98% |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 30,6 GB para los pesos en 8 bits; se requiere memoria unificada adicional para el contexto (la model card recomienda equipos de 48 GB o más para contexto de 256K).
- Hardware recomendado según la model card: Mac Studio M5 Max con GPU de 40 núcleos y 48, 64 o 128 GB de memoria unificada; Mac Studio M5 Ultra con 96, 256 o 512 GB.
- Alternativa de menor huella: Xylolabs/Raon-1-mini-MLX-4bit (19,9 GB), indicada para Mac Studio M5 Max de 32 núcleos de GPU con 36 GB.
- No cabe en GPU de consumo convencionales (RTX 4090 con 24 GB) en su variante 8-bit; la variante 4-bit tampoco cabe en 24 GB sin offloading.
- Despliegue: `mlx-lm` (versiones indicadas en la model card: mlx 0.32.4, mlx-lm 0.32.2, transformers 5.20.1), con `mlx_lm.generate` y `mlx_lm.chat`; requiere `--trust-remote-code`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-mini-MLX-8bit | 28,78B totales (MoE) | 256K | 8 bits MLX | Apache 2.0 | Hugging Face, 148 descargas |
| Xylolabs/Raon-1-mini-MLX-4bit | 28,78B totales (MoE) | 256K | 4 bits MLX | Apache 2.0 | Hugging Face |
| KRAFTON/Raon-1-mini (base) | 28,78B totales (MoE) | no disponible | MXFP8 / NVFP4 | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de datos de rendimiento en benchmarks de tareas para comparar con modelos de otras familias; la comparación se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Modelo cuantizado: la conversión a 8 bits introduce una pérdida de fidelidad medible (KL de 0,009532 en WikiText-2, 95,42% de acuerdo top-1), aceptable para la mayoría de usos pero no idéntica al modelo original.
- Idiomas limitados: solo coreano e inglés documentados; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad ni de sesgos; como todo modelo generativo, puede producir contenido incorrecto con apariencia plausible.
- Dependencia de Apple Silicon: el formato MLX no es portable a CUDA ni a CPU genérica sin conversión adicional.
- Requiere `--trust-remote-code` para ejecutar el código del modelo, lo que implica ejecutar código del repositorio; conviene revisarlo antes de usarlo en producción.
- El modo thinking está activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva explícitamente.
- No se documentan capacidades de tool calling ni de agentes; no deben asumirse en pipelines que dependan de ellas.
- Licencia Apache 2.0 permite uso comercial, pero se deben conservar los avisos de `NOTICE` correspondientes al código de KRAFTON.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Variante 4-bit: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-4bit
- Licencia: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-8bit/blob/main/LICENSE
- Librería MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
