# WangHX2026/HumanTalk

## Resumen

HumanTalk es un modelo de lenguaje de 12B parámetros especializado en la reescritura y pulido de texto en chino, desarrollado por WangHX2026 (el repositorio de referencia apunta a la organización zjunlp). Su función es convertir texto generado por IA o traducciones automáticas rígidas en chino natural, manteniendo intactos el significado, las cifras, la terminología técnica, los bloques de código y la estructura Markdown. Parte del modelo base google/gemma-4-12B-it y se ha afinado mediante LoRA y DPO sobre el conjunto de datos zjunlp/HumanTalk-data.

El modelo resuelve un problema concreto: el "tono IA" del chino, caracterizado por frases largas apiladas, falta de conectores y expresiones demasiado comprimidas en documentación técnica. Está pensado para ejecutarse en local, con versiones cuantizadas en GGUF (Q4_K_M, Q6_K, Q8_0 y bf16) que permiten su uso en equipos con 16 GB de memoria, como un MacBook. Es relevante por su enfoque en preservación de contenido (números, términos, código) y por ofrecer pesos y datos abiertos bajo licencia Apache 2.0.

La arquitectura es la del modelo base Gemma 4 (transformer multimodal image-text-to-text, según los tags), con 11.959.730.176 parámetros totales. El modelo se distribuye en formato safetensors y GGUF, y es compatible con transformers, vLLM, llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4, multimodal image-text-to-text) |
| Parametros totales | 11.959.730.176 (≈12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0, bf16 (GGUF); safetensors en bf16 |
| Idiomas soportados | Chino (zh) según model card; resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

HumanTalk se construye sobre google/gemma-4-12B-it, un transformer multimodal de aproximadamente 12B parámetros. El ajuste se realiza mediante LoRA sobre el modelo base, seguido de una fase de optimización con DPO (Direct Preference Optimization), según indican los tags del repositorio. El conjunto de datos de entrenamiento es zjunlp/HumanTalk-data, orientado a tareas de pulido y reescritura de texto en chino. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

La innovación principal no es arquitectónica sino de objetivo: el modelo se entrena bajo la restricción explícita de preservar el significado original, las cifras, la terminología profesional, los bloques de código y la estructura Markdown, modificando únicamente lo necesario para mejorar la legibilidad. El repositorio incluye además un CLI (`humantalk`) y una integración como Skill para Claude Code y Codex, con soporte de servicio local compatible con la API de OpenAI.

## Capacidades

- Reescritura y pulido de texto en chino: transforma texto con "tono IA", traducciones literales o frases largas en chino natural y legible.
- Preservación de contenido: mantiene cifras, términos técnicos, bloques de código y estructura Markdown durante la reescritura.
- Generación de texto conversacional (pipeline text-generation).
- Procesamiento de imagen y texto (image-text-to-text, heredado del modelo base).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; se ofrece integración como Skill en agentes (Claude Code, Codex) para tareas de pulido.
- Capacidades multilingües: limitadas al chino según la model card; otros idiomas no disponibles.
- Capacidad especial: modo de pulido con interfaz de navegador local, entrada desde `.docx`, PDF, `.txt` y `.md`, y división de textos largos en fragmentos.

## Casos de uso

- Pulido de artículos académicos: el modelo reescribe borradores de papers en chino para eliminar construcciones rígidas y mejorar la cohesión, preservando citas, cifras y terminología, lo que lo hace adecuado para investigadores y estudiantes de posgrado.
- Documentación técnica: convierte documentación generada automáticamente o traducida en texto claro y con conectores adecuados, manteniendo bloques de código y Markdown intactos; encaja en flujos de escritura técnica.
- Traducción y localización: post-edición de traducciones automáticas al chino para eliminar calcos y frases literales, sin alterar el significado ni los términos del dominio.
- Redacción de producto y marketing: suaviza y naturaliza textos de producto y copys generados por IA, mejorando la legibilidad sin cambiar la propuesta de valor.
- Blogs y divulgación: reescribe entradas de blog académicas para hacerlas más legibles y fluidas, conservando datos y referencias.
- Integración en agentes de código: al instalarse como Skill en Claude Code o Codex, permite que un agente pula automáticamente la documentación o los mensajes de commit en chino dentro de un flujo de desarrollo.
- Procesamiento local de documentos sensibles: al ejecutarse en local (sin subir el texto a servicios en línea), es apto para manuscritos confidenciales o documentación interna.

## Benchmarks y rendimiento

La model card reporta una evaluación de legibilidad con 100 textos de prueba no vistos, juzgada a ciegas por Claude Sonnet 5.5 en tres dimensiones (carga de lectura, organización de la información y coherencia gramatical), con puntuaciones relativas de −2 a +2. HumanTalk, con un prompt breve, supera en legibilidad a Claude Opus 5.5, GPT-6.1 Sol y DeepSeek Flash usando el mismo prompt; frente al prompt nature-polishing de Yuan1z0825/nature-skills, sigue por delante de Claude Opus 5.5 y DeepSeek Flash y ligeramente por delante de GPT-6.1 Sol. No se proporcionan cifras numéricas concretas de estos resultados en la información disponible, por lo que no se reproducen valores.

| Benchmark | Resultado |
|---|---|
| MMLU | No disponible |
| HumanEval | No disponible |
| GSM8K | No disponible |
| Evaluación de legibilidad (100 textos, juicio ciego) | Ventaja cualitativa frente a Claude Opus 5.5, GPT-6.1 Sol y DeepSeek Flash; cifras no disponibles |

## Requisitos de hardware

- VRAM estimada: la versión GGUF Q4_K_M ocupa 7,4 GB, por lo que la inferencia cabe en equipos con 16 GB de memoria (el modelo se cita como ejecutable en un MacBook de 16 GB). Las versiones Q6_K, Q8_0 y bf16 requieren más memoria, no cuantificada en la información disponible.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090); el enfoque del proyecto es la ejecución local en hardware de consumo.
- Cabe en GPU de consumo: sí, al menos con la cuantización Q4_K_M; modelos concretos no disponibles.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama, y servicio local compatible con la API de OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HumanTalk | ≈12B | No disponible | Pulido de chino | Apache 2.0 | Pesos abiertos (HF, GGUF) |
| Claude Opus 5.5 | No disponible | No disponible | Propósito general (referencia en la evaluación) | Propietaria | API |
| GPT-6.1 Sol | No disponible | No disponible | Propósito general (referencia en la evaluación) | Propietaria | API |
| DeepSeek Flash | No disponible | No disponible | Propósito general (referencia en la evaluación) | No disponible | No disponible |

La comparación se limita a los modelos usados como referencia en la evaluación de legibilidad de la model card; no se dispone de una comparativa técnica con alternativas de pulido de texto de tamaño similar.

## Limitaciones y advertencias

- El modelo está orientado al chino; su rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje, aunque el entrenamiento prioriza la preservación del contenido original.
- Sesgos conocidos: no documentados en la información disponible.
- La longitud de contexto no se especifica, lo que limita la planificación de despliegues con documentos muy largos (el CLI ofrece fragmentación de textos largos).
- Aunque la licencia es Apache 2.0, el modelo base (Gemma 4) puede tener condiciones adicionales que conviene revisar antes de un uso comercial.
- La evaluación de calidad se basa en un juez automático (Claude Sonnet 5.5) sobre 100 textos, sin métricas numéricas publicadas en la información disponible.
- El repositorio de Hugging Face indicado (WangHX2026/HumanTalk) tiene muy pocos likes (2) y la model card referencia la organización zjunlp; conviene verificar la procedencia y el mantenimiento antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WangHX2026/HumanTalk
- Modelo de referencia del autor: https://huggingface.co/zjunlp/HumanTalk
- Dataset: https://huggingface.co/datasets/zjunlp/HumanTalk-data
- Repositorio GitHub: https://github.com/zjunlp/HumanTalk
- Guía de uso: https://github.com/zjunlp/HumanTalk/blob/main/docs/USAGE.md
- Evaluación: https://github.com/zjunlp/HumanTalk/blob/main/eval/README.md
- Salidas de evaluación: https://github.com/zjunlp/HumanTalk/blob/main/eval/outputs.jsonl
- AGENTS.md: https://huggingface.co/zjunlp/HumanTalk/blob/main/AGENTS.md
- README en inglés: https://huggingface.co/zjunlp/HumanTalk/blob/main/README_en.md
- Prompt nature-polishing de referencia: https://github.com/Yuan1z0825/nature-skills
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
