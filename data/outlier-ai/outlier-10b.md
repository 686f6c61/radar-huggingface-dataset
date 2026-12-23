# Outlier-Ai/Outlier-10B

## Resumen

Outlier-10B es un checkpoint de investigación publicado por Outlier-Ai, un modelo de lenguaje basado en una arquitectura de mezcla de expertos (MoE) con cuantización ternaria, construido como adaptador sobre Qwen/Qwen2.5-7B-Instruct. El modelo se distribuye con licencia Apache 2.0 y está orientado a inferencia local y en dispositivos periféricos (edge), con etiquetas que destacan eficiencia energética, dispersión y compatibilidad con Apple Silicon.

Según la propia model card, se trata de un artefacto de investigación de una línea anterior de modelos Outlier y ya ha sido reemplazado por la gama v1.8 (Nano 4B, Lite 9B, Quick 26B, Core 27B y Vision 3.8 27B). El autor indica explícitamente que no se envía en la aplicación Outlier y que las cifras mencionadas provienen de experimentos internos, no de pruebas de publicación. El repositorio ocupa 60,9 GB y declara soporte para 15 idiomas.

A pesar de su carácter histórico, resulta relevante como referencia técnica para estudiar adaptadores MoE ternarios sobre modelos densos de 7B y para reproducir experimentos de cuantización extrema en entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con cuantización ternaria, como adaptador sobre Qwen2.5-7B-Instruct |
| Parametros totales | 10B (según el nombre del modelo; no se detalla desglose en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-7B-Instruct, no confirmada en la ficha) |
| Tipos de cuantizacion | Ternaria (ternary); variantes adicionales no disponibles |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 60,9 GB; no se especifica safetensors, GGUF u otro) |

## Arquitectura y entrenamiento

El modelo se describe como una mezcla de expertos (MoE) con cuantización ternaria, implementada como adaptador sobre el modelo denso Qwen/Qwen2.5-7B-Instruct (relación `adapter` en los metadatos). La combinación de pesos ternarios y dispersión (sparse) apunta a un diseño orientado a reducir el coste computacional y energético en inferencia local, con etiquetas que mencionan "overlay" y "outlier", lo que sugiere capas o módulos superpuestos sobre el modelo base.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se emplearon técnicas de RLHF, DPO u otras etapas de alineamiento. Tampoco se detallan innovaciones concretas como decodificación especulativa o atención lineal. La model card advierte que el checkpoint puede contener adaptadores, overlays o variantes de cuantización experimentales que no llegaron al producto final, y que cualquier afirmación técnica de revisiones anteriores debe considerarse provisional.

## Capacidades

- Generación de texto conversacional en modo chat, con ejemplos en la model card de razonamiento matemático paso a paso, acertijos lógicos y problemas de palabras.
- Razonamiento aritmético y resolución de problemas verbales (widget math, trenes que se cruzan, rejillas lógicas).
- Capacidades multilingües declaradas para 15 idiomas: inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Ejecución local y en dispositivos periféricos, con etiquetas específicas para Apple Silicon y Mac.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- Reproducción de investigación sobre MoE ternarios: el checkpoint permite estudiar cómo un adaptador disperso y cuantizado a tres niveles se comporta sobre un modelo denso de 7B, comparando perplejidad y calidad de generación frente al base.
- Evaluación de eficiencia energética en inferencia local: las etiquetas "energy-efficient" y "on-device" lo hacen adecuado para medir consumo y latencia en Mac con Apple Silicon frente a alternativas en punto flotante.
- Razonamiento matemático básico en entornos sin conexión: los ejemplos de la model card (problemas de palabras y lógica) muestran su uso como asistente de razonamiento paso a paso en aplicaciones de escritorio.
- Prototipado multilingüe: al declarar 15 idiomas, sirve para probar pipelines de chat en español, francés, alemán o japonés antes de migrar a un modelo de producción.
- Estudio de adaptadores sobre Qwen2.5-7B-Instruct: útil para investigadores que quieran analizar cómo se comporta un overlay MoE ternario sobre un base Instruct concreto.
- Referencia histórica de la línea Outlier: permite comparar la evolución de la familia (Nano 4B, Lite 9B, Quick 26B, Core 27B) frente a este checkpoint previo a la v1.8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la etiqueta "mmlu-verified" y advierte que las cifras de experimentos internos no corresponden a pruebas de publicación, pero no se incluyen valores numéricos de MMLU, HumanEval, GSM8K ni de otros conjuntos.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 60,9 GB, pero no se especifica el tamaño de los pesos en inferencia ni el formato de los mismos.
- GPU recomendadas: no disponible. Las etiquetas apuntan a Apple Silicon y Mac como entorno objetivo, sin detallar modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: la librería declarada es `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-10B | 10B (MoE ternario sobre Qwen2.5-7B) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (checkpoint de investigación) |
| Qwen2.5-7B-Instruct | 7B denso | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Outlier Lite 9B (MLX 4bit) | 9B | no disponible | no disponible | no disponible en esta ficha | Hugging Face (modelo en envío) |
| Outlier Nano 4B (MLX 4bit) | 4B | no disponible | no disponible | no disponible en esta ficha | Hugging Face (modelo en envío) |

La comparación se limita a parámetros y disponibilidad porque la información proporcionada no incluye datos de contexto, benchmarks ni licencia de los modelos alternativos.

## Limitaciones y advertencias

- Checkpoint de investigación y obsoleto: el autor indica que está superado por la gama v1.8 y que no se recomienda como descarga de producción.
- Cifras no verificadas: la model card advierte que los números provienen de experimentos internos y no de pruebas de publicación.
- Posibles componentes experimentales: puede contener adaptadores, overlays o variantes de cuantización que no pasaron al producto final.
- Riesgo de alucinación: no se documentan evaluaciones de fiabilidad ni tasas de alucinación.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica; el soporte multilingüe se declara por etiquetas, sin evaluación por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado de investigación y la falta de benchmarks desaconsejan su uso en producción sin validación propia.
- Formato de pesos no especificado, lo que dificulta planificar el despliegue sin inspeccionar el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-10B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 3.8 27B: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Sitio del autor: https://outlier.host/
