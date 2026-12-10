# zjunlp/HumanTalk

## Resumen

HumanTalk es un modelo de lenguaje de 12B parámetros desarrollado por el grupo zjunlp (Universidad de Zhejiang) cuyo propósito es específico: convertir texto chino con "sabor a IA" (traducciones literales, frases largas apiladas, documentación técnica excesivamente comprimida) en chino natural y legible, preservando el significado, las cifras, la terminología, los bloques de código y la estructura Markdown. No es un modelo de propósito general, sino un especialista en pulido y reescritura de texto en chino.

El modelo parte de `google/gemma-4-12B-it` y se afina mediante LoRA y DPO sobre el dataset propio `zjunlp/HumanTalk-data`. Con 11.959.730.176 parámetros reales, está pensado para ejecutarse en local: la model card indica que funciona en un MacBook con 16 GB de memoria usando la cuantización Q4_K_M (7,4 GB), y ofrece versiones GGUF en Q4_K_M, Q6_K, Q8_0 y bf16.

Su relevancia actual radica en que ataca un problema muy concreto —la calidad del chino generado por IA— con un modelo pequeño, licencia Apache 2.0, pesos y datos abiertos, y despliegue offline. La model card reporta que, en una evaluación ciego con 100 borradores no vistos, supera en legibilidad a Claude Opus 5.5, GPT-6.1 Sol y DeepSeek Flash usando un prompt muy breve.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de gemma4_unified; fine-tuning LoRA + DPO sobre google/gemma-4-12B-it) |
| Parámetros totales | 11.959.730.176 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M, Q6_K, Q8_0, bf16 (GGUF); safetensors en bf16 |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre `google/gemma-4-12B-it`, un transformer multimodal de la familia Gemma 4 (etiqueta `gemma4_unified`, pipeline `image-text-to-text` en el modelo base). El ajuste se realizó con LoRA seguido de DPO (Direct Preference Optimization), lo que sugiere un pipeline de alineación con pares de preferencia orientados a legibilidad y naturalidad del chino. El dataset de entrenamiento es `zjunlp/HumanTalk-data`, publicado por los mismos autores.

La innovación principal no es arquitectónica sino de objetivo y de disciplina de preservación: el modelo se entrena para reescribir solo lo necesario, manteniendo intactos el significado, los números, los términos técnicos, los bloques de código y la estructura Markdown del original. La model card organiza los escenarios de entrenamiento en cinco categorías: artículos académicos, documentación técnica, traducciones de libros de texto, copy de producto y blogs académicos. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Reescritura y pulido de texto en chino: convierte traducciones rígidas, frases largas y documentación comprimida en prosa natural y legible.
- Preservación estricta de contenido: mantiene cifras, nombres propios, terminología técnica, bloques de código y estructura Markdown.
- Procesamiento de documentos largos: la interfaz admite importación de .docx, PDF, .txt y .md, con fragmentación (chunking) configurable para textos largos.
- Generación de texto conversacional (pipeline `text-generation`).
- Integración como Skill en agentes de código (Claude Code, Codex) según la model card.
- Servicio con API compatible con OpenAI.
- Capacidades multimodales heredadas del modelo base (etiqueta `image-text-to-text`); no se documenta su uso específico en esta ficha.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso ni modo de razonamiento explícito.

## Casos de uso

- Pulido de artículos académicos: el modelo reescribe borradores o traducciones de papers en chino para eliminar calcos del inglés y mejorar la cohesión, manteniendo citas, cifras y terminología intactas.
- Documentación técnica: convierte notas comprimidas o traducciones automáticas de manuales en documentación clara y con conectores explícitos, sin alterar fragmentos de código ni Markdown.
- Localización de libros de texto: mejora traducciones literales de material didáctico preservando la precisión terminológica, un escenario incluido explícitamente en el conjunto de evaluación.
- Copy de producto y marketing: reescribe textos generados por IA para que suenen naturales y no a plantilla, manteniendo nombres de producto y especificaciones.
- Blogs técnicos y divulgación: adapta borradores densos a un registro legible para audiencias no expertas sin perder rigor.
- Flujo editorial con privacidad: al ejecutarse en local (MacBook de 16 GB con Q4_K_M), permite pulir manuscritos confidenciales sin subirlos a servicios en la nube.
- Integración en pipelines de agentes: como Skill de Claude Code o Codex, el agente puede invocar el pulido como paso final de generación de documentación.

## Benchmarks y rendimiento

La model card reporta una evaluación de legibilidad sobre 100 borradores no vistos durante el entrenamiento (25 artículos académicos, 25 documentos técnicos, 15 textos de libro de texto, 15 copy de producto y 20 blogs académicos). El juez fue Claude Sonnet 5.5 en modo ciego, comparando dos reescrituras sin ver el original, con puntuaciones relativas de −2 a +2 en tres dimensiones: carga de lectura, organización de la información y coherencia gramatical.

| Comparación | Resultado reportado |
|---|---|
| HumanTalk vs. Claude Opus 5.5 (mismo prompt breve) | HumanTalk lidera en legibilidad |
| HumanTalk vs. GPT-6.1 Sol (mismo prompt breve) | HumanTalk lidera en legibilidad |
| HumanTalk vs. DeepSeek Flash (mismo prompt breve) | HumanTalk lidera en legibilidad |
| HumanTalk vs. Claude Opus 5.5 (prompt nature-polishing) | HumanTalk lidera |
| HumanTalk vs. DeepSeek Flash (prompt nature-polishing) | HumanTalk lidera |
| HumanTalk vs. GPT-6.1 Sol (prompt nature-polishing) | HumanTalk lidera por margen pequeño |

No se publican en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni las puntuaciones numéricas concretas de la evaluación de legibilidad; los detalles, intervalos de confianza y recuentos de victorias están en el directorio `eval/` del repositorio.

## Requisitos de hardware

- VRAM/memoria estimada: Q4_K_M ocupa 7,4 GB; Q6_K, Q8_0 y bf16 escalan proporcionalmente (el repo completo pesa 77,9 GB por incluir todos los formatos).
- La model card afirma que funciona en un MacBook con 16 GB de memoria unificada con la cuantización Q4_K_M.
- GPU dedicadas: no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible; por tamaño, un modelo de 12B en bf16 requiere del orden de 24 GB de VRAM, y las cuantizaciones GGUF permiten GPUs de consumo con 8-16 GB.
- Despliegue: transformers, vLLM, llama.cpp y Ollama; servicio con API compatible con OpenAI.
- Instalación: `pip install -e .` y asistente `humantalk install`, que detecta memoria y GPU y recomienda formato; `humantalk doctor` diagnostica el entorno.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HumanTalk | 12B | no disponible | Pulido de chino | Apache 2.0 | Pesos y datos abiertos en HF |
| Claude Opus 5.5 | no disponible | no disponible | Propósito general (referencia en la eval) | Propietaria | Solo API |
| GPT-6.1 Sol | no disponible | no disponible | Propósito general (referencia en la eval) | Propietaria | Solo API |
| DeepSeek Flash | no disponible | no disponible | Propósito general (referencia en la eval) | no disponible | no disponible |

La comparación relevante es frente a modelos propietarios de propósito general usados con prompts de pulido: HumanTalk, siendo un especialista de 12B ejecutable en local, reporta ventaja en legibilidad del chino según la evaluación de los autores. No se dispone de comparación con otros modelos abiertos especializados en pulido de chino.

## Limitaciones y advertencias

- Especialización estrecha: está entrenado solo para chino y para tareas de pulido/reescritura; no debe usarse como modelo generalista.
- Idiomas: solo se declara soporte de chino (zh); el rendimiento en otros idiomas no está documentado.
- Riesgo de alteración semántica: aunque el entrenamiento prioriza preservar significado, cifras y términos, toda reescritura puede introducir cambios sutiles; la model card incluye una revisión de fiabilidad semántica en `eval/`, pero conviene revisar textos críticos.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Alucinación: no se cuantifica; al ser una tarea de reescritura con el original como referencia, el riesgo es menor que en generación libre, pero no es nulo.
- Longitud de contexto: no disponible; los textos largos requieren fragmentación, lo que puede romper la coherencia entre secciones.
- Licencia Apache 2.0 para los pesos del fine-tuning, pero el modelo base es Gemma 4 de Google: conviene verificar que los términos de uso de Gemma no impongan restricciones adicionales al uso comercial del derivado.
- La evaluación la firman los propios autores con un juez LLM (Claude Sonnet 5.5); no es una evaluación humana ni un benchmark estandarizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zjunlp/HumanTalk
- Dataset: https://huggingface.co/datasets/zjunlp/HumanTalk-data
- Repositorio GitHub: https://github.com/zjunlp/HumanTalk
- Guía de uso: https://github.com/zjunlp/HumanTalk/blob/main/docs/USAGE.md
- Evaluación: https://github.com/zjunlp/HumanTalk/blob/main/eval/README.md
- Salidas de evaluación: https://github.com/zjunlp/HumanTalk/blob/main/eval/outputs.jsonl
- AGENTS.md: https://huggingface.co/zjunlp/HumanTalk/blob/main/AGENTS.md
- README en inglés: https://huggingface.co/zjunlp/HumanTalk/blob/main/README_en.md
- Licencia: https://huggingface.co/zjunlp/HumanTalk/blob/main/LICENSE
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Prompts nature-polishing: https://github.com/Yuan1z0825/nature-skills
