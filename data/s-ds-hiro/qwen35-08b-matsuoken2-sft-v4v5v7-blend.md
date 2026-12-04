# s-ds-hiro/qwen35-08b-matsuoken2-sft-v4v5v7-blend

## Resumen

El modelo `qwen35-08b-matsuoken2-sft-v4v5v7-blend` es un derivado de `Qwen/Qwen3.5-0.8B` creado por el usuario s-ds-hiro en el marco del curso LLM 2 de 2026 del laboratorio Matsuo (Universidad de Tokio). No es un modelo entrenado desde cero ni un ajuste fino convencional: es el resultado de una fusión de pesos (Model Soup lineal) de tres modelos derivados propios, todos ellos ajustados sobre el mismo modelo base Qwen3.5-0.8B.

La fusión combina tres checkpoints con pesos [0.45, 0.35, 0.2] mediante la fórmula `base + sum(w_i * (theta_i - base))` calculada en float32 y devuelta a F16. La arquitectura, el vocabulario y la plantilla de chat son idénticos a los del modelo base Qwen3.5-0.8B, de modo que el resultado es un modelo de 852.985.920 parámetros (aproximadamente 0,85 mil millones) con pipeline `image-text-to-text`, es decir, un modelo multimodal de entrada imagen-texto.

Su relevancia es limitada pero concreta: documenta una técnica de fusión de pesos reproducible sobre modelos pequeños, con validación cuantitativa (composite_score de 0,7764 sobre 237 ejemplos de validación) y con un pipeline de datos orientado a QA sobre Wikipedia japonesa. El modelo tiene 8 descargas y 0 likes en el momento de la consulta, por lo que debe considerarse un artefacto de investigación docente más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) heredada de Qwen3.5-0.8B; sin cambios estructurales |
| Parametros totales | 852.985.920 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en F16) |
| Idiomas soportados | no disponible (los datos de entrenamiento son mayoritariamente japoneses) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3.5-0.8B, un transformer multimodal de entrada imagen-texto con aproximadamente 0,85 mil millones de parámetros. El autor declara explícitamente que no se modificó la arquitectura, el vocabulario ni la plantilla de chat. La operación realizada es una media lineal de pesos tipo Model Soup: se parte del checkpoint base y se suma la diferencia ponderada de cada modelo derivado respecto al base, con pesos 0,45 para `sft-v4v5-blend` (a su vez un TIES merge con densidad 0,5 de `sft-v4` y `sft-v5`), 0,35 para `sft-v7` y 0,20 para `sft-v6`. El cálculo se hizo en float32 por bloques de 4.000.000 de elementos y se revirtió a F16.

El entrenamiento de los modelos componentes se basa en ajuste supervisado (SFT) sobre tareas de question answering con contexto recuperado de Wikipedia japonesa. Los datasets empleados son `cl-nagoya/auto-wiki-qa`, JEMHopQA, JSQuAD/JGLUE, NIILC QA y JaQuAD, todos ellos convertidos mecánicamente a un formato de QA con contexto de chunks recuperados del corpus `bumbuboon/llm-course-final-2026` (derivado de Wikipedia japonesa). El autor afirma que la selección y el formateo de datos fueron puramente mecánicos, sin intervención humana ni de modelos no autorizados. No se documenta RLHF, DPO ni número total de tokens de entrenamiento.

## Capacidades

- Generación de texto y respuesta a preguntas extractivas y de razonamiento multi-salto sobre contexto documental, especialmente en japonés.
- Procesamiento de entrada imagen-texto (`image-text-to-text`), heredado del pipeline del modelo base.
- Generación de salida en formato JSON: la validación reporta un 100,0 % de cumplimiento de formato JSON en el conjunto de validación.
- Respuesta condicionada a contexto recuperado (estilo RAG), ya que los datos de entrenamiento se construyeron con chunks de Wikipedia como contexto.
- Capacidades multimodales y de tool calling del modelo base: no disponibles de forma explícita en la información proporcionada; deben asumirse las del Qwen3.5-0.8B original, sin verificación independiente.
- Capacidades multilingües: no disponibles; el sesgo de los datos de ajuste es claramente japonés.

## Casos de uso

- QA extractivo sobre documentación técnica en japonés: el modelo se entrenó con chunks de Wikipedia japonesa como contexto, por lo que responde preguntas cuya respuesta está literalmente en el texto proporcionado. Adecuado para pipelines RAG de dominio acotado.
- Extracción estructurada de respuestas en JSON: el 100 % de cumplimiento de formato en validación lo hace utilizable como extractor de campos en flujos que requieran salida parseable, siempre con validación posterior.
- Prototipado docente y experimentación con weight merging: sirve como referencia reproducible de Model Soup sobre modelos pequeños, con receta de pesos, revisiones y fórmula documentadas.
- Clasificación y etiquetado de pares pregunta-respuesta: puede puntuar o reformatear pares QA de corpus japoneses en tareas de curación de datasets.
- Asistente de lectura de documentos cortos con imagen: al heredar el pipeline image-text-to-text del base, puede emplearse en experimentos de VQA de baja exigencia, con verificación manual.
- Baseline de bajo coste en evaluación de modelos: con 0,85 mil millones de parámetros cabe en GPUs de consumo y permite comparar técnicas de fusión frente a checkpoints individuales.
- Filtrado de candidatos en sistemas de búsqueda: generación de respuestas cortas y JSON para reordenar o descartar resultados antes de un modelo mayor.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son de validación interna, no de benchmarks estándar:

| Metrica | Valor | Conjunto |
|---|---|---|
| composite_score | 0,7764 | validacion, n=237 |
| both (acierto en ambos criterios) | 63,3 % | validacion, n=237 |
| Cumplimiento de formato JSON | 100,0 % | validacion, n=237 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, JGLUE) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F16: aproximadamente 1,7 GB solo de pesos, más overhead de activaciones y del codificador visual; en la práctica, entre 2 y 4 GB según longitud de contexto y lote.
- En cuantización de 8 bits o 4 bits (si se generan pesos GGUF/AWQ, no publicados): por debajo de 1 GB de pesos, holgado en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) para F16; A100/H100 no son necesarias y estarían infrautilizadas.
- Cabe en GPU de consumo: sí, con margen amplio.
- Opciones de despliegue: transformers (soporte nativo declarado); vLLM, TGI, llama.cpp u Ollama requerirían conversión o verificación de compatibilidad con la arquitectura Qwen3.5 multimodal, no confirmada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| qwen35-08b-matsuoken2-sft-v4v5v7-blend | 852.985.920 | no disponible | apache-2.0 | Fusion de 3 SFT propios; validacion interna 0,7764 |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | apache-2.0 | Modelo original multimodal; referencia directa |
| s-ds-hiro/qwen35-08b-matsuoken2-sft-v7 | ~0,8 B | no disponible | apache-2.0 | Componente de la fusion (peso 0,35) |
| s-ds-hiro/qwen35-08b-matsuoken2-sft-v6 | ~0,8 B | no disponible | apache-2.0 | Componente de la fusion (peso 0,20) |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de 0,85 mil millones de parámetros: capacidad de razonamiento y conocimiento factual muy limitada en comparación con modelos de 7 B o superiores.
- Sesgo idiomático y de dominio: el ajuste se hizo sobre QA de Wikipedia japonesa; el rendimiento fuera de ese dominio y en otros idiomas no está evaluado.
- Riesgo de alucinación alto en preguntas abiertas o sin contexto recuperado, dado el tamaño y el tipo de datos de entrenamiento.
- La validación se limita a 237 ejemplos y a métricas internas del autor; no hay evaluación independiente ni comparación con benchmarks estándar.
- Procedencia de los datos: los datasets de ajuste son CC BY-SA (4.0 y 3.0), lo que puede imponer obligaciones de atribución y compartir-igual sobre obras derivadas si se redistribuye el modelo entrenado con ellos; la licencia del checkpoint es apache-2.0, pero la combinación merece revisión legal antes de uso comercial.
- No se documentan longitudes de contexto, idiomas soportados ni esquemas de cuantización; cualquier uso en producción requiere evaluación propia.
- El modelo es un artefacto de curso académico con 8 descargas y 0 likes: sin mantenimiento, sin issues resueltos ni garantías de soporte.
- No se ha verificado el soporte de tool calling, agentes o modo thinking más allá de lo que herede del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v4v5v7-blend
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Componente 1 (TIES blend): https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v4v5-blend
- Componente 2: https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v7
- Componente 3: https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v6
- Dataset de chunks: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Dataset de QA: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JGLUE / JSQuAD: https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
