# Xylolabs/Muse-Glimmer-30B-MLX-8bit

## Resumen

Muse-Glimmer-30B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo base meta-models/Muse-Glimmer-30B, publicada por Xylolabs para su ejecución nativa en Apple Silicon. El modelo original es un transformer de aproximadamente 27.850 millones de parámetros (27,85B) y esta versión lo empaqueta en safetensors con pesos de 8 bits, pensada para `mlx_lm` y el ecosistema MLX de Apple. Resuelve el problema de ejecutar un modelo de ~30B en hardware de consumo y estaciones de trabajo Mac con memoria unificada, manteniendo una fidelidad muy alta respecto a la referencia BF16.

La relevancia de esta ficha es doble: por un lado documenta una cuantización concreta con métricas de divergencia KL y acuerdo top-1 frente al modelo original, lo que permite evaluar el coste de comprimir a 8 bits; por otro, sirve como referencia para quien quiera desplegar Muse-Glimmer-30B en Mac sin GPU dedicada. La cuantización usa esquema afín de 8 bits con grupo de tamaño 64 y normas, escalas y sesgos en BF16, y se publica junto a una variante de 4 bits calibrada con OBS (Hessian).

La licencia es Apache 2.0, lo que facilita uso comercial, aunque conviene verificar las condiciones del modelo base original. El repo ocupa 29,6 GB y está orientado a generación de texto y conversación. No se dispone de información sobre idiomas soportados ni sobre el entrenamiento del modelo base en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles del modelo base no disponibles) |
| Parametros totales | 27.854.780.928 (~27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits afín, grupo de 64, normas/escalas/sesgos en BF16; existe variante 4 bits OBS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8 bits) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Muse-Glimmer-30B más allá de su naturaleza de modelo de lenguaje para generación de texto. Lo que sí está documentado es el proceso de cuantización: esta versión aplica cuantización afín de 8 bits con tamaño de grupo 64, manteniendo normas, escalas y sesgos en BF16. La variante de 4 bits del mismo autor emplea calibración OBS (Optimal Brain Surgeon, basada en Hessiano), lo que sugiere un pipeline de cuantización cuidado y orientado a preservar la fidelidad.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset, ni sobre si el modelo base usó RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones arquitectónicas específicas (attention lineal, decodificación especulativa, etc.) en la información proporcionada. La evaluación de la cuantización se hizo midiendo divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que constituye el principal dato técnico verificable de esta ficha.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Ejecución nativa en Apple Silicon mediante la librería MLX y `mlx_lm`.
- Cuantización de 8 bits con alta fidelidad: 98,63% de acuerdo top-1 en WikiText-2 y 98,68% en prosa reservada frente a BF16.
- Soporte de contexto de hasta 32K tokens según la tabla de hardware de la model card.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.
- No se documentan modos especiales (thinking, visión, audio) en la model card.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar diálogos multi-turno con hasta 32K tokens de contexto en equipos con 48 GB o más de memoria unificada, sin depender de servicios en la nube.
- Prototipado y evaluación de prompts en desarrollo: al ejecutarse con `mlx_lm.generate`, permite iterar rápidamente sobre prompts y flujos conversacionales en un MacBook Pro o Mac Studio antes de desplegar en producción.
- Generación de texto y redacción asistida offline: útil en entornos con requisitos de privacidad donde los datos no pueden salir del dispositivo, aprovechando la licencia Apache 2.0 para uso comercial.
- Investigación sobre cuantización: sirve como referencia práctica para estudiar el impacto de 8 bits frente a 4 bits comparando las métricas KL y top-1 publicadas por el autor.
- Despliegue en estaciones de trabajo Mac para equipos pequeños: con 64 GB o 128 GB de memoria unificada se puede servir el modelo para uso interno con contexto largo.
- Base para ajuste fino o destilación sobre MLX: al estar en formato MLX y safetensors, encaja en pipelines de experimentación en el ecosistema Apple.
- Evaluación comparativa de modelos de ~30B en hardware de consumo: permite medir latencia y calidad en Mac frente a alternativas en GPU dedicada.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos disponibles:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (afín g=64, BF16 normas/escalas/sesgos) | 29,60 GB | 0,001147 | 98,63% | 0,001155 | 98,68% |
| Xylolabs MLX 4-bit (OBS) | 16,07 GB | 0,019384 | 94,56% | 0,019767 | 94,45% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria unificada estimada: 48 GB como mínimo para la variante de 8 bits con contexto de 32K; el repo pesa 29,6 GB y la model card confirma encaje en 48 GB.
- Equipos recomendados según la model card: MacBook Pro o Mac mini con 48 GB; MacBook Pro o Mac Studio con 64 GB; Mac Studio con 128 GB; Mac Studio Ultra con 256 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables, ya que los pesos están en formato MLX para Apple Silicon; no se documenta compatibilidad con CUDA.
- Cabe en GPU de consumo Apple Silicon: sí, en equipos con memoria unificada de 48 GB o superior.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`), ecosistema MLX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Muse-Glimmer-30B-MLX-8bit | ~27,85B | 32K | MLX safetensors 8-bit | Apache 2.0 | 98,63% top-1 vs BF16 en WikiText-2 |
| Xylolabs/Muse-Glimmer-30B-MLX-4bit | ~27,85B (mismo base) | 32K | MLX safetensors 4-bit (OBS) | Apache 2.0 | 16,07 GB, 94,56% top-1 vs BF16 |
| meta-models/Muse-Glimmer-30B | ~27,85B | no disponible | BF16 (referencia) | no disponible | Modelo base sin cuantizar |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una divergencia pequeña pero no nula: 0,001147 de KL media en WikiText-2 y 1,37% de desacuerdo top-1 frente a BF16, lo que puede acumularse en generaciones largas.
- Solo es ejecutable en Apple Silicon vía MLX; no es portable a CUDA ni a otros runtimes sin conversión.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas del modelo base en la información disponible.
- La licencia del modelo base original no está confirmada; aunque esta cuantización declara Apache 2.0, conviene verificar las condiciones de meta-models/Muse-Glimmer-30B antes de uso comercial.
- El contexto máximo documentado es de 32K, inferior al de algunos modelos actuales; textos más largos requerirán truncado o estrategias de chunking.
- No se publican benchmarks de tareas, por lo que la calidad en razonamiento, código o matemáticas no puede evaluarse a partir de la información disponible.
- El modelo tiene pocas descargas (77) y un solo like en el momento de la consulta, lo que indica adopción limitada y escasa validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Variante 4 bits: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-4bit
- Repositorio del pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-8bit/blob/main/BENCHMARKS.md
