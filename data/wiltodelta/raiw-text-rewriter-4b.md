# wiltodelta/raiw-text-rewriter-4b

## Resumen

RAIW Factual Text Rewriter 4B (también referenciado como `qwen35-4b-v6-dpo`) es un modelo de reescritura de prosa factual desarrollado por el usuario wiltodelta, construido mediante fine-tuning supervisado y DPO sobre Qwen3.5-4B. Su propósito es reescribir textos generados por IA para eliminar marcas de agua estadísticas y estilísticas detectables por clasificadores como GPTZero, preservando la veracidad factual y la fidelidad de las cifras exactas. Se distribuye con licencia Apache-2.0 y pesos en bf16, además de builds cuantizados en GGUF y MLX.

El modelo se entrenó sobre un dataset depurado de 9 idiomas y 35 dominios (versión `v6`), el mismo empleado en la variante de 9B del mismo autor, con un pipeline de DPO offline estratificado para inglés y multilingüe orientado exclusivamente a preservar hechos. Con 4.205.751.296 parámetros, está pensado para equipos con 8 GB de memoria, inferencia local rápida y servicios de bajo coste.

Su relevancia actual radica en la creciente demanda de herramientas que permitan normalizar textos generados por IA antes de su publicación, y en su enfoque en la preservación de datos verificables (números, entidades, afirmaciones), que es el punto débil habitual de los parafraseadores genéricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (original), GGUF Q4_K_M (2,6 GiB), GGUF Q8_0 (4,2 GiB), MLX 4-bit (2,22 GiB) |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 8,4 GB), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer decoder-only de la familia Qwen3.5, y se ajusta mediante un pipeline de dos etapas: fine-tuning supervisado sobre un dataset de reescritura factual depurado (versión `v6`, 9 idiomas y 35 dominios) y una etapa posterior de DPO offline. El DPO se describe como "fact-only" y estratificado para inglés además de multilingüe, es decir, las preferencias se construyen priorizando la conservación de hechos y cifras frente a cambios estilísticos.

La innovación principal no reside en la arquitectura, sino en el objetivo de entrenamiento: transferencia de estilo factual orientada a eliminar marcas de agua de IA manteniendo la exactitud numérica y semántica. El autor reporta una tasa de preservación de números exactos del 97,4% y una validación con un juez LLM estricto del 90,4%, lo que sugiere que el DPO está calibrado para penalizar reescrituras que alteren datos verificables.

## Capacidades

- Reescritura de prosa factual en 9 idiomas (en, ru, de, fr, es, pt, zh, ja, ko).
- Transferencia de estilo orientada a eliminar marcas de agua detectables por clasificadores de IA (GPTZero y similares).
- Preservación de cifras exactas y entidades verificables durante la reescritura.
- Generación de texto conversacional (tag `conversational`).
- Integración con la herramienta `remove-ai-watermarks` mediante CLI, con backend transformers o MLX.
- Soporte de despliegue en Ollama a través del build GGUF.
- No se documentan capacidades de tool calling, agentes, visión ni audio.
- No se documenta un modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Normalización de borradores generados por IA antes de publicar: el modelo reescribe el texto para reducir la probabilidad de ser marcado como generado por IA, manteniendo las cifras y afirmaciones intactas, lo que encaja en flujos editoriales con revisión humana posterior.
- Preprocesado en pipelines de contenido SEO: integrado vía CLI `remove-ai-watermarks text invisible`, permite limpiar lotes de artículos manteniendo datos de producto, precios y métricas.
- Cumplimiento de políticas editoriales que exigen estilo humano: útil en medios, blogs corporativos o documentación donde se penaliza el texto con huella de IA, con verificación factual automatizada mediante el juez LLM.
- Servicio local en portátiles de 8 GB: el build GGUF Q4_K_M (2,6 GiB) o MLX 4-bit (2,22 GiB) permite reescritura en Apple Silicon y equipos modestos sin GPU dedicada, adecuado para periodistas o investigadores que trabajan con material sensible sin enviarlo a la nube.
- Reescritura multilingüe de documentación técnica: con soporte para 9 idiomas y 35 dominios, se puede aplicar a manuales, informes y notas de prensa en ruso, alemán, francés, español, portugués, chino, japonés y coreano.
- Generación de variantes estilísticas para A/B testing: el modelo produce reformulaciones que preservan los hechos, lo que permite comparar estilos de redacción sin alterar el contenido informativo.
- Investigación sobre detección de IA: sirve como baseline para estudiar la robustez de clasificadores como GPTZero frente a reescrituras controladas que preservan semántica.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| Strict LLM Fact Judge (gpt-4.1-mini) | 1-shot, N=115, 9 idiomas | 104/115 (90,4%) |
| Strict LLM Fact Judge por idioma | RU, DE, ES, PT, KO | 100% |
| Strict LLM Fact Judge por idioma | EN | 90,4% |
| Strict LLM Fact Judge por idioma | FR | 85,7% |
| Strict LLM Fact Judge por idioma | ZH | 75,0% |
| Exact Numbers (`num_exact`) | 1-shot, N=115 | 112/115 (97,4%) |
| GPTZero Model 5.0b | 12 dominios EN (business, law, finance, policy, SWE, RFC, long-MD) | 11/12 (91,7%) humano, 0 flags IA; mediana IA 0,0005, media IA 0,1097 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: bf16 requiere aproximadamente 8,4 GB de pesos; GGUF Q8_0 unos 4,2 GiB; GGUF Q4_K_M unos 2,6 GiB; MLX 4-bit unos 2,22 GiB.
- GPU recomendadas: cualquier GPU con 8 GB o más para bf16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100); para cuantizados, GPUs con 4 GB o más.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070 y superiores con cuantización; en bf16 requiere al menos 8-10 GB de VRAM efectiva.
- Apple Silicon: build MLX 4-bit de 2,22 GiB, pensado para portátiles con memoria unificada.
- Opciones de despliegue: transformers, llama.cpp/Ollama (build GGUF con Modelfile), MLX, y la CLI `remove-ai-watermarks` con backends transformers o MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| wiltodelta/raiw-text-rewriter-4b | 4,2B | no disponible | Apache-2.0 | Reescritura factual y eliminación de marcas de IA | HF, GGUF, MLX |
| wiltodelta/raiw-text-rewriter-9b | no disponible | no disponible | no disponible | Misma tarea, mayor tamaño | HF |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | no disponible | Modelo generalista | HF |

La comparativa con alternativas de la misma categoría (parafraseadores orientados a eliminar marcas de IA) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El uso declarado de eliminación de marcas de agua de IA puede entrar en conflicto con políticas de plataformas, términos de servicio de herramientas de detección y normativas emergentes sobre transparencia de contenido generado; conviene revisar el contexto legal antes de usarlo en producción.
- El rendimiento en chino es notablemente inferior (75,0% en el juez factual) frente al 100% en ruso, alemán, español, portugués y coreano.
- La evaluación se basa en un juez LLM (gpt-4.1-mini) y en GPTZero, no en benchmarks académicos estándar; los resultados pueden no generalizar a otros clasificadores o dominios.
- Riesgo de alucinación y de alteración sutil de matices factuales, especialmente en textos largos o con muchas entidades; se recomienda verificación humana en contenido crítico.
- No se documentan sesgos específicos ni composición detallada del dataset de entrenamiento.
- La longitud de contexto no está publicada, lo que limita la planificación de cargas con documentos largos.
- El modelo está especializado en reescritura; no debe emplearse como modelo generalista de razonamiento, código o agentes.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Build GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-GGUF
- Build MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-mlx-4bit
- Modelo hermano de 9B: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paquete CLI: `remove-ai-watermarks[text]` y `remove-ai-watermarks[text-mlx]` (pip)
