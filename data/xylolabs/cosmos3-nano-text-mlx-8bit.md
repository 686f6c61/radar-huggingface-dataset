# Xylolabs/Cosmos3-Nano-Text-MLX-8bit

## Resumen

Cosmos3-Nano-Text-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo nvidia/Cosmos3-Nano, publicada por Xylolabs para su ejecución en Apple Silicon. El modelo base pertenece a la familia Cosmos3 de NVIDIA y, según la etiqueta `qwen3` del repositorio, emplea una arquitectura derivada de Qwen3, con un total de 8.190.735.360 parámetros. Esta versión concreta no es un modelo nuevo: es un artefacto de inferencia optimizado que preserva el comportamiento del original en BF16 con una divergencia KL muy baja.

La relevancia de esta ficha radica en que permite ejecutar un modelo de aproximadamente 8,2 mil millones de parámetros en equipos Mac con memoria unificada, algo imposible con los pesos en BF16 (unos 16 GB solo de pesos). La cuantización de 8 bits reduce el repositorio a 8,7 GB y permite contextos de hasta 32K tokens en configuraciones de 24 GB o más de memoria unificada, lo que la convierte en una opción práctica para desarrollo local, prototipado y despliegue en estaciones de trabajo Apple.

El autor declara una calibración de cuantización basada en OBS con información de Hessiana y una evaluación de fidelidad frente a la referencia BF16 sobre WikiText-2 y prosa reservada, con una concordancia top-1 superior al 98 %. La licencia es "other", heredada del modelo base, y debe verificarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (según etiqueta del repositorio); detalles exactos de capas no disponibles |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32K tokens según hardware; 8K en equipos de 16 GB de memoria unificada |
| Tipos de cuantizacion | 8 bits afín con grupo de 64 (g=64), normas, escalas y sesgos en BF16; existe variante de 4 bits publicada por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | other (heredada de nvidia/Cosmos3-Nano) |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base es nvidia/Cosmos3-Nano, del que esta publicación es una cuantización, no un reentrenamiento. La etiqueta `qwen3` sugiere una arquitectura transformer de la familia Qwen3, pero la model card no detalla el número de capas, dimensión oculta, cabezas de atención ni si emplea atención lineal u otras variantes. Tampoco se especifican los datos de entrenamiento del modelo original: número de tokens, composición del dataset, ni si hubo fases de RLHF o DPO.

La innovación técnica de esta publicación reside en el proceso de cuantización: cuantización afín de 8 bits con tamaño de grupo 64, manteniendo normas, escalas y sesgos en BF16, y calibración con OBS (Optimal Brain Surgeon) basada en Hessiana, según se indica en la actualización del 4 de diciembre de 2026. El autor reporta una divergencia KL media de 0,001394 y una concordancia top-1 del 98,08 % en WikiText-2 frente a la referencia BF16, y de 0,001197 y 98,31 % en prosa reservada. La variante de 4 bits del mismo autor baja a 0,0233 de KL y 92,75 % de top-1 en WikiText-2.

## Capacidades

- Generación de texto conversacional y de propósito general, según el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento y respuesta a instrucciones: capacidades heredadas del modelo base, aunque no se detallan en la model card.
- Generación de código y matemáticas: no confirmado explícitamente en la información disponible; depende del modelo base.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada para esta variante de texto.

## Casos de uso

- Desarrollo local en Mac: ejecutar el modelo con `mlx_lm.generate` en un MacBook Pro de 24 GB o más para prototipar asistentes conversacionales sin depender de la nube, aprovechando que los pesos de 8,7 GB caben holgadamente en memoria unificada.
- Procesamiento de documentos largos: con contexto de hasta 32K tokens en equipos de 24 GB o más, el modelo puede resumir o extraer información de informes, contratos o artículos extensos en una sola pasada.
- Generación de texto en pipelines de contenido: redacción asistida, reescritura y generación de borradores en herramientas de escritorio para macOS, con inferencia local y sin coste por token.
- Evaluación comparativa de cuantizaciones: servir como referencia de 8 bits frente a la variante de 4 bits del mismo autor para medir el impacto de la cuantización en tareas concretas, usando las métricas de KL y top-1 publicadas como punto de partida.
- Asistentes integrados en aplicaciones nativas de Apple Silicon: al usar la librería MLX, el modelo se integra en apps Swift/Python que aprovechan los frameworks de Apple para inferencia en el dispositivo.
- Investigación sobre fidelidad de cuantización: el repositorio incluye BENCHMARKS.md y gráficas de KL y top-1, útiles para estudiar el compromiso entre tamaño y precisión en cuantización de 8 bits con calibración OBS.
- Filtrado y clasificación de texto por lotes: con 8,2 mil millones de parámetros y 8 bits, se puede desplegar en un Mac Studio para tareas de etiquetado o moderación con latencia aceptable en local.

## Benchmarks y rendimiento

Datos de fidelidad de cuantización publicados por el autor frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Prosa reservada KL | Prosa reservada top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (afín g=64) | 8,70 GB | 0,001394 | 98,08 % | 0,001197 | 98,31 % |
| MLX 4-bit (OBS) | 4,72 GB | 0,023283 | 92,75 % | 0,019598 | 93,70 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores miden fidelidad respecto al modelo base, no capacidad absoluta.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,7 GB de pesos en 8 bits; con overhead de inferencia y caché KV, se recomienda un mínimo de 16 GB de memoria unificada para contexto de 8K.
- Equipos compatibles según el autor: MacBook Air o Mac mini de 16 GB (contexto 8K); MacBook Pro o Mac mini de 24, 36, 48 y 64 GB (contexto 32K); Mac Studio de 128 GB y Mac Studio Ultra de 256 GB (contexto 32K).
- GPU dedicadas: el formato MLX está pensado para Apple Silicon; no se documenta soporte para A100, H100 o RTX 4090 en esta publicación.
- Cabe en GPU de consumo: sí, en el sentido de que cabe en Apple Silicon de gama consumer con 16 GB o más; para GPUs NVIDIA/AMD habría que recurrir a otras cuantizaciones del modelo base.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`), y por extensión el ecosistema MLX para Apple Silicon. No se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Cosmos3-Nano-Text-MLX-8bit | 8,19 B | hasta 32K | MLX safetensors, Apple Silicon | other | KL 0,0014 y top-1 98,08 % frente a BF16 |
| Xylolabs/Cosmos3-Nano-Text-MLX-4bit | 8,19 B | hasta 32K (no confirmado) | MLX safetensors, Apple Silicon | other | 4,72 GB; KL 0,0233 y top-1 92,75 % |
| nvidia/Cosmos3-Nano (BF16) | 8,19 B | no disponible | safetensors, multiplataforma | other | Referencia de precisión; requiere aproximadamente el doble de memoria |

No se dispone de datos de benchmarks de tareas para comparar con modelos de otros autores de tamaño similar; la comparación se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Licencia "other": las condiciones exactas dependen de nvidia/Cosmos3-Nano y deben revisarse antes de cualquier uso comercial; la model card no las detalla.
- Idiomas no declarados: no hay garantía documentada de calidad multilingüe; el rendimiento en castellano no está verificado.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones de veracidad para esta variante.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Pérdida de precisión por cuantización: aunque pequeña (KL 0,0014), existe degradación frente a BF16, especialmente en tareas sensibles a tokens de baja probabilidad.
- Plataforma restringida: el formato MLX solo se ejecuta de forma nativa en Apple Silicon; no es portable a GPUs NVIDIA sin reconversión.
- Contexto limitado a 8K en equipos de 16 GB de memoria unificada, frente a 32K en configuraciones superiores.
- Sin datos sobre tool calling, agentes o modo de razonamiento: no debe asumirse su disponibilidad en producción sin validación previa.
- Repositorio con pocas descargas (56) y sin likes: menor madurez comunitaria y menor validación independiente que el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Variante de 4 bits del mismo autor: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-4bit
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-8bit/blob/main/BENCHMARKS.md
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
