# Xylolabs/Ornith-1.5-9B-MLX-4bit

## Resumen

Ornith-1.5-9B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo ornith-ai/Ornith-1.5-9B, publicada por Xylolabs para su ejecución nativa en Apple Silicon. El modelo base emplea la arquitectura qwen3_5 (según los tags del repositorio) y cuenta con 8.953.803.264 parámetros totales, lo que lo sitúa en la categoría de modelos densos de ~9B. Su propósito es hacer viable la inferencia local de un modelo de esta escala en equipos Mac con memoria unificada, reduciendo el peso de 9,51 GB (8 bits) a 5,14 GB (4 bits mixto).

La relevancia de esta ficha reside en la técnica de cuantización aplicada: no es una cuantización afín uniforme, sino un esquema mixto 4/6/8 bits con calibración OBS (Optimal Brain Surgeon) basada en la matriz hessiana, que preserva normas, escalas y sesgos en BF16. El autor publica métricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite evaluar la pérdida de calidad de forma cuantitativa antes de desplegar.

El modelo se distribuye bajo licencia MIT, lo que facilita su uso comercial, y se acompaña de una versión de 8 bits del mismo autor. La información pública disponible se limita a la model card de la cuantización; no se detallan los datos de entrenamiento ni los benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer denso, según tags del repo) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | 32K (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit mixto (4/6/8 bits) con calibración OBS, grupo afín g=64; disponible también 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), librería mlx |
| Tamano del repo | 5,2 GB (pesos 4-bit: 5,14 GB) |
| Modelo base | ornith-ai/Ornith-1.5-9B (commit 489cb979) |
| Fecha de publicacion | 2026-12-03 |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B emplea la arquitectura etiquetada como qwen3_5, un transformer denso de aproximadamente 8,95B parámetros. La model card de esta cuantización no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO; esa información correspondería a la model card del modelo base, no incluida en la información disponible.

La innovación técnica destacable de esta publicación es el proceso de cuantización. Xylolabs aplica un esquema afín mixto con grupo de tamaño 64, donde los pesos se asignan a 4, 6 u 8 bits según su sensibilidad, determinada mediante calibración OBS con información de la matriz hessiana. Las normas, escalas y sesgos se mantienen en BF16 para preservar la estabilidad numérica. El autor reporta la divergencia KL media y el acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que constituye una validación cuantitativa del proceso de compresión.

## Capacidades

- Generación de texto conversacional y de propósito general, según el pipeline text-generation y la etiqueta conversational.
- Ejecución nativa en Apple Silicon mediante la librería MLX, con soporte de `mlx_lm.generate`.
- Ventana de contexto de 32K tokens según la tabla de hardware publicada.
- Cuantización mixta que preserva el 90,69% de acuerdo top-1 con la referencia BF16 en WikiText-2, lo que indica una degradación moderada pero medible.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en MacBook Air o Mac mini de 16 GB: el modelo 4-bit ocupa 5,14 GB y deja margen para el sistema y el contexto de 32K, permitiendo asistentes conversacionales offline sin GPU dedicada.
- Prototipado de aplicaciones de texto en equipos de desarrollo Apple Silicon: usar `mlx_lm.generate` para validar prompts y flujos conversacionales antes de migrar a infraestructura de servidor.
- Procesamiento de documentos largos en local: la ventana de 32K permite resumir o extraer información de contratos, informes o artículos sin enviar datos a la nube, relevante para entornos con requisitos de privacidad.
- Generación de borradores y reescritura de texto en herramientas de escritorio: el modelo cabe en 16 GB de memoria unificada, lo que habilita integraciones en editores o clientes de correo nativos de macOS.
- Evaluación comparativa de cuantizaciones: el par 4-bit/8-bit del mismo autor permite medir el impacto de la compresión en una tarea concreta antes de fijar el despliegue en producción.
- Investigación sobre cuantización OBS: las métricas de KL y top-1 publicadas sirven como referencia reproducible para estudiar la pérdida de calidad en esquemas mixtos 4/6/8 bits.
- Despliegue en estaciones Mac Studio para tareas de generación por lotes: con 64 GB o más de memoria unificada se puede mantener el modelo cargado y procesar colas de peticiones con contexto largo.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuación:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (afín g=64, normas/escalas/sesgos BF16) | 9,51 GB | 0,005070 | 97,54% | 0,001602 | 97,77% |
| MLX 4-bit OBS (mixto 4/6/8 bits, afín g=64, BF16) | 5,14 GB | 0,051593 | 90,69% | 0,045836 | 90,97% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 5,14 GB para los pesos 4-bit; el contexto de 32K requiere memoria adicional para la caché KV.
- Equipos compatibles según la model card: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra con 16, 24, 36, 48, 64, 128 o 256 GB de memoria unificada, todos con contexto de 32K.
- Cabe en equipos consumer Apple Silicon desde 16 GB de memoria unificada.
- No está pensado para GPU NVIDIA; el formato MLX es específico de Apple Silicon. Para CUDA sería necesario recurrir a otra cuantización del modelo base.
- Opciones de despliegue: `mlx_lm` (librería MLX); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/plataforma | Licencia | Notas |
|---|---:|---|---|---|---|
| Ornith-1.5-9B-MLX-4bit (este) | ~8,95B | 32K | MLX 4-bit, Apple Silicon | MIT | KL 0,0516 en WikiText-2 |
| Xylolabs/Ornith-1.5-9B-MLX-8bit | ~8,95B | 32K | MLX 8-bit, Apple Silicon | MIT | KL 0,0051; 9,51 GB |
| ornith-ai/Ornith-1.5-9B (base) | ~8,95B | no disponible | BF16, safetensors | MIT (según repo derivado) | Referencia de calidad |

No se dispone de información sobre otros modelos de la misma categoría (por ejemplo, alternativas densas de ~9B en MLX) en la documentación proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- La cuantización 4-bit introduce una degradación medible: el acuerdo top-1 cae al 90,69% en WikiText-2 frente al 97,54% del 8-bit, con una KL media unas diez veces mayor. Para tareas sensibles a la fidelidad exacta conviene evaluar la variante 8-bit.
- No se documentan sesgos conocidos, comportamiento multilingüe ni tasas de alucinación en la información disponible; deben evaluarse empíricamente antes de producción.
- El artefacto es específico de MLX y Apple Silicon; no es portable a CUDA sin reconvertir los pesos.
- La licencia MIT se hereda del modelo base según los metadatos, pero conviene verificar los términos del repositorio ornith-ai/Ornith-1.5-9B antes de un uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente de las métricas publicadas.
- La fecha de creación (2026-12-03) y la actualización (2026-12-04) indican una publicación muy reciente; la información sobre el modelo base es escasa.
- El contexto de 32K es el máximo indicado en la tabla de hardware; superarlo puede degradar el rendimiento o agotar la memoria en equipos de 16 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio del toolkit de cuantización (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
