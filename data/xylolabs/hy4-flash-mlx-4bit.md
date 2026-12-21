# Xylolabs/Hy4-flash-MLX-4bit

## Resumen

Hy4-flash-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo multimodal tencent/Hy4-flash, publicada por Xylolabs para su ejecución en Apple silicon. El modelo base es un Mixture of Experts (MoE) de 220.000 millones de parámetros totales con 12.000 millones activos por token, capaz de procesar entradas de texto e imagen (pipeline image-text-to-text) y de mantener conversaciones multi-turno. Esta versión concreta aplica cuantización de 4 bits y transforma los pesos al formato nativo de MLX, con un tamaño de repositorio de 163,5 GB (160,18 GB según la tabla de precisión del autor).

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran escala en estaciones de trabajo Mac con memoria unificada alta (a partir de 256 GB en el caso de la configuración 4-bit), algo que en el ecosistema CUDA requeriría hardware de centro de datos. El modelo soporta razonamiento configurable con tres niveles de esfuerzo (`no_think`, `high`, `max`), decodificación especulativa mediante el drafter DFly2 y una ventana de contexto declarada de hasta 1M de tokens en las configuraciones de hardware compatibles.

La licencia es la Tencent Hy License v1.0, que no es de código abierto estándar y debe revisarse antes de cualquier uso comercial. El modelo está orientado a un público técnico con hardware Apple y conocimientos de MLX, no a despliegues genéricos en servidores Linux con GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal (image-text-to-text) |
| Parámetros totales | 220B (modelo base tencent/Hy4-flash) |
| Parámetros activos | 12B |
| Longitud de contexto | Hasta 1M tokens (según tabla de hardware del autor, en configuraciones de 256 GB y 512 GB de memoria unificada) |
| Tipos de cuantización | 4-bit (MLX); el repositorio solo publica la variante 4-bit |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Tencent Hy License v1.0 (`tencent-hy-license`, categoría "other") |
| Formato de pesos | MLX (safetensors), librería `mlx` |
| Tamaño del repositorio | 163,5 GB (160,18 GB en la tabla de precisión) |
| Modelo base | tencent/Hy4-flash |
| Librería de inferencia | mlx-lm (versión recomendada 0.32.2) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash emplea una arquitectura Mixture of Experts con 220B parámetros totales y 12B activos por token, lo que reduce el coste computacional por inferencia respecto a un modelo denso del mismo tamaño. La conversión de Xylolabs mantiene la arquitectura MoE y aplica cuantización a 4 bits de los pesos, transformándolos al formato MLX para su ejecución en Apple silicon. El pipeline declarado es image-text-to-text, lo que confirma capacidad multimodal de entrada (texto e imagen) y salida textual.

La model card menciona dos componentes técnicos destacables: por un lado, un mecanismo de "Engram" cuyos ficheros se leen de forma aleatoria durante la generación, lo que obliga a mantener el repositorio en un SSD local para evitar latencias; por otro, la decodificación especulativa mediante el drafter DFly2, que el comando de chat utiliza por defecto y que adapta código Apache-2.0 (licencia en `hy4_mlx/LICENSE.transformers`). El razonamiento es configurable con tres niveles de esfuerzo: `no_think`, `high` y `max`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base, ya que la model card de esta conversión no los detalla.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Procesamiento multimodal de texto e imagen (pipeline image-text-to-text).
- Razonamiento con esfuerzo configurable en tres niveles: `no_think`, `high` y `max`.
- Decodificación especulativa mediante el drafter DFly2 para acelerar la generación.
- Ventana de contexto declarada de hasta 1M de tokens en configuraciones de hardware de 256 GB o más.
- Ejecución nativa en Apple silicon mediante MLX y `mlx-lm`.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes o multi-step reasoning; estos extremos figuran como no disponibles.

## Casos de uso

- Asistente conversacional local en Mac de alta gama: con 256 GB de memoria unificada se puede ejecutar el modelo 4-bit con contexto de hasta 1M tokens, adecuado para conversaciones multi-turno con historial extenso sin salir del equipo.
- Análisis de documentos e imágenes en local: al ser image-text-to-text, permite describir, resumir o extraer información de imágenes junto con texto en un flujo conversacional, útil en entornos con requisitos de privacidad donde no se quiere enviar datos a la nube.
- Investigación sobre cuantización y MoE en Apple silicon: el repositorio publica métricas de divergencia KL frente a BF16 (WikiText-2, Chat y held-out), lo que lo convierte en una referencia para estudiar el impacto de la cuantización 4-bit en modelos MoE de gran escala.
- Prototipado de aplicaciones multilingües inglés-chino: el soporte declarado de en y zh permite construir demos de traducción, resumen o chat bilingüe en local.
- Evaluación de decodificación especulativa: al incluir el drafter DFly2 por defecto, sirve para medir ganancias de latencia en generación con MLX en hardware Apple.
- Desarrollo de pipelines offline con contexto largo: la ventana de 1M tokens en configuraciones de 256 GB permite tareas de resumen o pregunta-respuesta sobre corpus extensos sin fragmentación agresiva.
- Benchmarking de hardware Apple para IA: la tabla de compatibilidad por memoria unificada (36 GB a 512 GB) permite planificar qué estación de trabajo Mac es necesaria para cada variante de contexto.

## Benchmarks y rendimiento

La model card publica métricas de precisión de la cuantización 4-bit frente al modelo en BF16:

| Métrica | KL | Top-1 |
|---|---:|---:|
| WikiText-2 | 0,256439 | 83,608% |
| Chat | 0,397236 | 83,821% |
| Held-out | 0,184808 | 86,922% |

Tamaño de la variante 4-bit: 160,18 GB. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el fichero 4-bit ocupa 160,18 GB, por lo que se necesita memoria unificada de al menos 256 GB para cargarlo con margen.
- GPU recomendadas: Apple silicon de gama alta; la tabla del autor indica compatibilidad con Mac Studio M5 Ultra (256 GB y 512 GB, esta última con GPU de 80 núcleos) para la variante 4-bit con contexto de 1M.
- Configuraciones no soportadas según la tabla del autor: Mac Studio M5 Max con 36 GB, 48 GB, 64 GB y 128 GB, y Mac Studio M5 Ultra con 96 GB, figuran sin fichero asignado ("none").
- Cabe en GPU consumer: no en el sentido habitual (RTX 4090, etc.); está orientado exclusivamente a Apple silicon con MLX. No se documenta soporte para CUDA en esta conversión.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 recomendada), con el comando `python -m hy4_mlx.chat --model .` para uso interactivo o con `--prompt` para una consulta puntual. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Almacenamiento: el repositorio debe residir en un SSD local, ya que los ficheros "Engram" se leen de forma aleatoria durante la generación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Hy4-flash-MLX-4bit | 220B totales / 12B activos (MoE, 4-bit) | Hasta 1M (en 256 GB+) | Tencent Hy License v1.0 | Hugging Face, MLX |
| tencent/Hy4-flash (base) | 220B totales / 12B activos (MoE) | No disponible en esta ficha | Tencent Hy License v1.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente en la documentación proporcionada para establecer una comparativa detallada con modelos de la misma categoría (MoE multimodal de gran escala) en cuanto a rendimiento o benchmarks.

## Limitaciones y advertencias

- Licencia restrictiva: Tencent Hy License v1.0 no es una licencia de código abierto estándar; es obligatorio revisar sus términos antes de cualquier uso comercial o redistribución.
- Idiomas limitados: solo inglés y chino; no se declara soporte para castellano ni otros idiomas.
- Hardware muy específico: requiere Apple silicon con memoria unificada de al menos 256 GB para la variante 4-bit; no hay soporte documentado para CUDA ni para GPUs consumer convencionales.
- Dependencia de almacenamiento local: los ficheros Engram se leen aleatoriamente durante la generación, por lo que ejecutar desde almacenamiento en red o discos lentos degradará gravemente la latencia.
- Riesgo de alucinación: no se documentan evaluaciones de fiabilidad factual ni de tasas de alucinación en la información disponible.
- Sesgos: no se documentan sesgos conocidos en la model card.
- Contexto: la ventana de 1M tokens solo se declara para configuraciones de 256 GB y 512 GB; en otras configuraciones no se especifica.
- Cuantización 4-bit: implica una pérdida de precisión medible frente a BF16 (KL de hasta 0,397 en el conjunto Chat), relevante para tareas sensibles a la fidelidad.
- Capacidades de agente y tool calling no documentadas: no se puede asumir su funcionamiento en producción sin validación previa.
- Fecha de creación del repositorio (2026-11-19) y actualizaciones recientes (2026-12-20): conviene verificar la versión de `mlx-lm` y los ficheros Engram, ya que la propia model card registra correcciones en las tablas de precisión y hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy4-flash-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/hy4-flash-mlx-4bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets y código de cuantización (XylolabsInc/tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia (fichero LICENSE en el repositorio): https://huggingface.co/Xylolabs/Hy4-flash-MLX-4bit/blob/main/LICENSE
