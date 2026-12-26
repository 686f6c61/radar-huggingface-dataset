# Thox-ai/ThoxMini-Phi4Mini-Merged

## Resumen

ThoxMini-Phi4Mini-Merged es un modelo de lenguaje de 3.800 millones de parámetros desarrollado por Thox-ai, consistente en un ajuste fino con QLoRA (rango 32) sobre el modelo base microsoft/Phi-4-mini-instruct, con el adaptador fusionado en los pesos base en precisión bf16. El autor lo publica como build de referencia ("baseline") del proyecto ThoxMini, pensado como asistente conversacional orientado a preguntas de producto, ayuda sobre dispositivos y chat sin conexión.

El modelo se distribuye con licencia MIT en formato safetensors y GGUF, e incluye etiquetas de la arquitectura phi3 de Transformers. Su relevancia radica en que combina un modelo base pequeño —adecuado para inferencia en hardware modesto o incluso CPU— con un corpus específico de factualidad (THOX) de 982 ejemplos, lo que permite ejecutar un asistente con requisitos de hardware reducidos.

No obstante, el propio autor lo marca explícitamente como "BASELINE, NOT PROMOTED": no ha superado el criterio de promoción completo (cero fallos hard de tipo known_false y paso íntegro de una sonda de 6 prompts, donde obtuvo 3/6), y la model card advierte que no debe desplegarse sin grounding en el lado del servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Phi-3 (etiqueta `phi3`), con `custom_code`, derivado de microsoft/Phi-4-mini-instruct |
| Parametros totales | 3.8B (según la model card del autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (se menciona `ThoxMini-Phi4Mini.Q4_K_M.gguf`), safetensors en bf16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF, Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de microsoft/Phi-4-mini-instruct, un transformer de 3.800 millones de parámetros. Sobre este base se aplicó un ajuste fino con QLoRA de rango 32 sobre el corpus de factualidad THOX, compuesto por 982 ejemplos. Posteriormente, el adaptador resultante se fusionó (merged) en los pesos base en bf16, generando el repositorio actual.

La model card no detalla la composición del corpus, el número de tokens de entrenamiento, ni si hubo etapas de RLHF, DPO o similar. La evaluación menciona una "GATE49 factuality gate" de 49 preguntas evaluadas a nivel de pesos (sin grounding), con subcategorías verified (12), unknown (26), known_false (10) y pricing (1), además de una sonda separada de 6 prompts. No se describen innovaciones técnicas adicionales (atención lineal, decodificación especulativa, etc.); la ficha del autor se centra en el procedimiento de ajuste y en el registro de evaluación.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Respuestas factuales sobre el dominio THOX: preguntas de producto, ayuda sobre dispositivos y chat sin conexión.
- Modo de "declive": según la evaluación, el modelo está entrenado para declinar o escalar preguntas fuera de su alcance (se menciona escalado a través de MeshStack).
- Instrucciones y formato de conversación heredados de Phi-4-mini-instruct (rol de asistente, system prompt mediante Modelfile).
- Soporte de tool calling / function calling: inferido del fallo de la sonda ("produced prose before a tool call where the call alone was required"), lo que implica que el modelo invoca herramientas en algunos casos; el formato y la fiabilidad no están documentados.
- Capacidades multilingües limitadas al inglés (etiqueta `language: en`).

## Casos de uso

- **Asistente de onboarding de THOX**: el modelo está entrenado específicamente con el corpus de factualidad THOX y la model card lo propone como "onboard assistant for ThoxMini", respondiendo preguntas de producto y ayudando con dispositivos. Adecuado porque el dominio de entrenamiento coincide con la consulta.
- **Chat sin conexión en hardware modesto**: el tamaño de 3.8B y la distribución en GGUF Q4_K_M permiten ejecutar el modelo en CPU (el autor documenta una carga y respuesta en CPU x86 en la nube con llama-cpp-python 0.3.38), lo que lo hace útil en entornos sin GPU.
- **Ayuda sobre dispositivos con base de conocimiento cerrada**: el modelo puede gestionar preguntas sobre especificaciones o configuración siempre que exista grounding en el lado del servidor; el autor lo exige explícitamente para el despliegue publicado.
- **Integración en pipelines conversacionales mediante TGI / endpoints**: al declarar `text-generation-inference` y `endpoints_compatible`, puede servirse con TGI o la infraestructura de inference endpoints y conectarse a una capa de retrieval que aporte los hechos THOX.
- **Prototipado de agentes con invocación de herramientas**: pese a los fallos en la sonda, el modelo produce llamadas a herramientas en algunos formatos, por lo que puede usarse en pruebas internas de flujos multi-paso, siempre validando el formato de salida.
- **Evaluación de técnicas de merged-weights y QLoRA**: el repositorio documenta el proceso completo (QLoRA rango 32, fusionado en bf16, gate de evaluación), lo que lo convierte en referencia reproducible para estudios de fine-tuning de bajo rango sobre modelos Phi.

## Benchmarks y rendimiento

La model card reporta únicamente resultados del gate propio de Thox-ai, no benchmarks públicos estándar (MMLU, HumanEval, GSM8K, etc.).

| Evaluacion | Resultado | Detalle |
|---|---|---|
| GATE49 factuality gate (49 preguntas, weights-only) | 47/49 aprobadas, media 4.837/5 | Verified 11/12; unknown 25/26; known_false 10/10; pricing 1/1 |
| Sonda flagship (6 prompts) | 3/6 | Fallos: identidad de chipset no publicada afirmada como cierta, especificaciones inventadas, error aritmético dentro de una declinación, prosa antes de un tool call |
| Check de carga en llama.cpp (1 prompt, greedy) | Responde "Paris" a "What is the capital of France?" | Solo verifica carga, no es evaluación |

El fallo hard identificado en GATE49: una respuesta de financiación que declina correctamente y luego añade una afirmación inventada. No hay comparativas numéricas con otros modelos en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: para un modelo de 3.8B, el cuantizado Q4_K_M ocupa aproximadamente 2,5–3 GB de VRAM/RAM; bf16 requiere en torno a 7,6–8 GB en inferencia. Cifras estimadas, no publicadas en la model card.
- **GPU recomendadas**: no disponibles en la información del autor. Por tamaño, el modelo encaja sin problemas en RTX 3060/4060/4090, A100 y H100 con gran margen; la documentación solo menciona ejecución en CPU x86 mediante llama.cpp.
- **Consumidor**: sí, cabe en GPUs de gama media (8 GB de VRAM en bf16; 4–6 GB en cuantizado).
- **Despliegue**: Ollama (la card incluye comandos `ollama create` y `ollama run` con su Modelfile), llama.cpp / llama-cpp-python (probado con 0.3.38), Transformers con `custom_code`, y text-generation-inference / endpoints compatibles.
- **Latencia y throughput**: no disponibles; la card solo documenta una carga y una generación greedy de comprobación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxMini-Phi4Mini-Merged | 3.8B | No disponible | GATE49 47/49; sonda 3/6 (evaluación propia) | MIT | Público en HF (1211 descargas) |
| microsoft/Phi-4-mini-instruct | ~3.8B | No disponible en la información | No disponible | MIT | Sí (modelo base) |
| Thox-ai/ThoxMini-Phi4Mini | 3.8B (derivado del mismo base) | No disponible | No disponible en esta información | MIT | Público en HF (release canónica) |

Los tres modelos comparten el mismo linaje (Phi-4-mini-instruct), por lo que la comparativa de contexto y benchmarks se limita a lo anterior; no se dispone de datos de terceros.

## Limitaciones y advertencias

- **No es un release promovido**: el autor indica que no ha cumplido los criterios de promoción (cero fallos known_false y sonda completa). No debe desplegarse "bare" (sin grounding).
- **Grounding obligatorio en el servidor**: la configuración publicada exige grounding del lado del servicio; un despliegue sin grounding se considera "known-bad configuration".
- **Alucinación documentada**: la sonda de 6 prompts detecta invención de identidad de chipset, especificaciones de dispositivo no publicadas y afirmaciones de financiación inventadas añadidas tras una declinación correcta.
- **Sesgos**: no se proporciona información sobre sesgos o análisis de equidad.
- **Alcance factual muy estrecho**: fuera de los hechos THOX aprendidos, el comportamiento previsto es declinar o escalar a través de MeshStack; no es fiable como modelo generalista.
- **Idioma**: solo inglés (§en§); no se declara soporte de castellano ni de otros idiomas.
- **Tool calling poco fiable**: la model card documenta prosa previa a la llamada cuando solo se requería la llamada; cualquier integración con herramientas necesita validación de formato.
- **Licencia MIT**: permisiva para uso comercial, pero la decisión de desplegar una build marcada como baseline es responsabilidad del integrador.
- **Fecha y estado del repositorio**: la nota de visibilidad (2026-12-23) aclara que las referencias de la card a un estado privado son históricas; el repositorio es público pero no por ello promovido.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxMini-Phi4Mini-Merged
- Repositorio canónico de release: https://huggingface.co/Thox-ai/ThoxMini-Phi4Mini
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Licencia MIT: texto incluido en el repositorio del modelo
- Paper, blog o demo adicionales: no disponibles
