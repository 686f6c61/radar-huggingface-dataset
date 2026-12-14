# RoosterCogburn77/nodehome-ministral-3-8b-web-grounding-r3

## Resumen

Nodehome-ministral-3-8b-web-grounding-r3 es un ajuste fino (fine-tune) del modelo Mistral Ministral-3-8B-Instruct-2512-BF16, desarrollado por el usuario RoosterCogburn77 en el contexto de una competición denominada "halo-competition". El modelo está especializado en "web grounding" estricto: es decir, en fundamentar las respuestas en evidencia extraída de la web, con integración de la herramienta Firecrawl para la obtención de contenido web. El checkpoint publicado es una fusión de la ronda 2 del ajuste.

El modelo parte de una arquitectura Mistral 3 con aproximadamente 8.918 millones de parámetros y se distribuye en formato safetensors con un tamaño de repositorio de 17,9 GB, lo que corresponde a pesos en BF16. La licencia es Apache 2.0 y el único idioma declarado es el inglés. El autor reporta un resultado de "OOD strict pass" del 66,13% (123 de 186), métrica que procede del JSON de certificación del propio autor y no de benchmarks estándar publicados.

La relevancia de este modelo es acotada pero específica: se trata de un experimento de ajuste orientado a una tarea concreta (grounding sobre evidencia web) dentro de una competición, con muy poca tracción en el Hub (0 descargas, 0 likes en el momento de la consulta). Resulta útil como referencia para quienes investigan técnicas de atribución y verificación de fuentes en modelos pequeños, pero no debe considerarse un modelo de propósito general validado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral 3), fine-tune de Ministral-3-8B-Instruct-2512-BF16 |
| Parámetros totales | 8.918.026.240 (~8,9 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors BF16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base Mistral Ministral-3-8B-Instruct-2512-BF16, un transformer decoder-only de aproximadamente 8,9 mil millones de parámetros. El ajuste fino se realizó sobre el dataset RoosterCogburn77/web-evidence-grounding-v2, orientado a la tarea de fundamentar respuestas en evidencia web, y el autor etiqueta el resultado como "merged checkpoint" de la ronda 2, lo que sugiere una fusión de pesos tras el entrenamiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación declarada es el "strict web-evidence grounding": el modelo está entrenado para ceñirse a la evidencia recuperada de la web, presumiblemente mediante integración con Firecrawl (según los tags). El autor indica que todas las métricas reportadas provienen del JSON de certificación y no de prosa no respaldada, lo que refleja una práctica de reporte deliberadamente conservadora. No se detallan innovaciones arquitectónicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y respuesta a instrucciones, heredadas del modelo base Ministral-3-8B-Instruct.
- Grounding estricto sobre evidencia web: el modelo está ajustado para fundamentar sus respuestas en contenido recuperado de la web.
- Integración con Firecrawl para la obtención de contenido web (según los tags del modelo).
- Razonamiento multi-paso orientado a la verificación de fuentes y atribución de evidencia.
- Capacidades multilingües: limitadas al inglés según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.
- Modo de razonamiento explícito (thinking mode): no disponible.

## Casos de uso

- Verificación de afirmaciones con fuentes web: el modelo puede recibir evidencia recuperada por Firecrawl y generar respuestas ceñidas a esa evidencia, útil en pipelines de fact-checking automatizado.
- Asistentes de investigación documental: dado su ajuste en grounding, puede emplearse para resumir y citar contenido web recuperado, reduciendo afirmaciones sin respaldo.
- Generación de respuestas con atribución en atención al cliente: integrado en un sistema RAG, el modelo puede responder consultas fundamentando cada afirmación en los documentos recuperados.
- Evaluación de pipelines de recuperación: al estar entrenado para ceñirse a la evidencia, sirve como componente de un sistema que mide la calidad del retrieval mediante la tasa de respuestas estrictamente fundamentadas.
- Experimentación académica en atribución: útil como baseline para investigar técnicas de grounding en modelos de ~9B parámetros.
- Prototipos de agentes web: combinado con Firecrawl, puede usarse en flujos donde el agente navega, extrae evidencia y responde con base en ella, siempre que el caso de uso sea en inglés.
- Componente de sistemas de verificación en competiciones o benchmarks de grounding: el propio modelo se desarrolló para una competición ("halo-competition"), por lo que encaja en entornos de evaluación comparativa de esta tarea.

## Benchmarks y rendimiento

El autor reporta una única métrica en la model card, procedente de su JSON de certificación:

| Métrica | Resultado |
|---|---|
| OOD strict pass | 66,13% (123/186) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. No se dispone de comparaciones con modelos similares en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 9 GB; en 4 bits, alrededor de 5 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 con margen ajustado, y en GPUs de 16 GB si se cuantiza a 8 bits o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (previa conversión a GGUF), dado que los pesos están en safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| nodehome-ministral-3-8b-web-grounding-r3 | ~8,9B | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Fine-tune especializado en grounding web |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | ~8,9B | no disponible | no disponible en la información | Hugging Face (modelo base) | Modelo generalista de referencia |
| Alternativas de ~8-9B para RAG/grounding | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo experimental con muy poca validación externa: 0 descargas y 0 likes en el Hub, sin benchmarks estándar publicados.
- La única métrica reportada (66,13% OOD strict pass) procede del JSON de certificación del propio autor y no ha sido verificada de forma independiente.
- Idioma limitado al inglés; no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinación: aunque el ajuste busca ceñirse a la evidencia, no se documentan mecanismos de abstención ni tasas de error en dominios fuera de distribución.
- Longitud de contexto no documentada; no se puede garantizar el manejo de evidencia web extensa.
- Licencia Apache 2.0 permite uso comercial, pero la falta de validación y de documentación desaconseja su uso en producción sin evaluación previa.
- Dependencia de la herramienta Firecrawl para el flujo de grounding, lo que introduce una dependencia externa en el pipeline.
- No se documentan sesgos conocidos ni composición del dataset de entrenamiento más allá de su nombre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RoosterCogburn77/nodehome-ministral-3-8b-web-grounding-r3
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/RoosterCogburn77/web-evidence-grounding-v2
- Firecrawl (herramienta referenciada en los tags): https://firecrawl.dev
