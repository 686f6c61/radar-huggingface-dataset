# tismaxxing/Qwen3.8-9B-Repo-Max

## Resumen

Qwen3.8-9B-Repo-Max es un ajuste fino (fine-tune) del modelo empero-ai/Qwen3.8-9B-Distill, que a su vez deriva de Qwen/Qwen3.5-9B, publicado por el usuario tismaxxing en formato GGUF. Su propósito es muy concreto: responder preguntas sobre 41 repositorios de GitHub que el autor cubre en su contenido, indicando qué hace cada uno, cuáles son sus limitaciones, cómo arrancarlo o qué repositorio encaja mejor con una tarea determinada. Además, incorpora un proyector de visión (mmproj en BF16) que permite el procesamiento de imágenes junto con texto.

El modelo tiene 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) y se distribuye como archivos GGUF cuantizados para su uso con llama.cpp, lo que facilita la inferencia local en hardware de consumo. La model card indica que responde de forma directa sin paso de razonamiento (sin etiquetas think). Su relevancia radica en que ejemplifica un caso de ajuste fino muy especializado sobre un modelo base pequeño, orientado a una tarea de recuperación y explicación de conocimiento sobre repositorios, con resultados declarados por el autor del 97% de acierto en su propio conjunto de 164 preguntas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen3.5-9B, con proyector de visión) |
| Parámetros totales | 9.197.093.888 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (GGUF); proyector de visión en BF16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de detalles técnicos sobre la arquitectura interna del modelo base Qwen3.5-9B en la información proporcionada, más allá de que se trata de un modelo de aproximadamente 9,2 mil millones de parámetros con capacidad de visión (pipeline image-text-to-text) y que el ajuste fino se realizó sobre empero-ai/Qwen3.8-9B-Distill. El proceso de entrenamiento y conversión a GGUF se llevó a cabo con Unsloth, según indica la model card.

El ajuste fino se realizó sobre contenido de 41 repositorios de GitHub concretos (listados en la model card), además de una "ficha corta" sobre 84 repositorios famosos como Ollama o VS Code. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. La model card indica que el modelo responde sin paso de razonamiento (sin etiquetas think), lo que sugiere que el ajuste eliminó o desactivó el modo de pensamiento del modelo base.

## Capacidades

- Generación de texto y respuesta a preguntas sobre repositorios de GitHub: qué hace un repo, cuáles son sus limitaciones, cómo iniciarlo y qué repo encaja con una tarea.
- Procesamiento de imágenes junto con texto (pipeline image-text-to-text), mediante el proyector de visión mmproj en BF16.
- Respuesta directa sin paso de razonamiento intermedio (sin etiquetas think).
- Capacidad de recomendar repositorios ante preguntas del tipo "¿qué repo de GitHub debería usar para...?".
- Conocimiento sobre 41 repositorios concretos y una ficha breve sobre 84 repositorios famosos.
- Soporte de conversación multi-turno (etiqueta conversational).
- No se indica soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Consulta sobre repositorios concretos: un desarrollador pregunta qué hace un repositorio de la lista (por ejemplo, trufflesecurity/trufflehog o firecrawl/firecrawl) y el modelo responde con una descripción breve y honesta, gracias a que fue ajustado específicamente sobre esos 41 repos.
- Selección de herramienta para una tarea: ante una pregunta del tipo "¿qué repo de GitHub debería usar para...?", el modelo recomienda uno de los repositorios que conoce, siempre que la pregunta nombre el repo o sea específica (el autor advierte que las preguntas vagas fallan aproximadamente la mitad de las veces).
- Asistencia en la puesta en marcha de proyectos: el modelo puede explicar cómo arrancar un repositorio concreto de su lista, útil como primer paso de documentación o onboarding.
- Análisis de capturas de pantalla o diagramas de repositorios: gracias al proyector de visión, puede procesar imágenes junto con texto, por ejemplo capturas de la página de un repo o diagramas de arquitectura.
- Integración en flujos locales de consulta con llama.cpp: al distribuirse en GGUF, puede ejecutarse con `llama-cli` o `llama-mtmd-cli` en un equipo personal, sirviendo como asistente local especializado en los repositorios cubiertos.
- Evaluación de riesgos y licencias de repositorios: el modelo puede señalar advertencias sobre un repo, aunque el autor advierte que puede equivocarse en la licencia, por lo que debe verificarse en la página del repositorio.
- Filtrado previo en un pipeline de búsqueda de herramientas: puede usarse como primer filtro para descartar o preseleccionar repositorios antes de una revisión humana, dado su conocimiento acotado a 41 proyectos.

## Benchmarks y rendimiento

El autor publica una evaluación propia con 164 preguntas sobre los repositorios, ejecutada en su PC con todos los modelos en cuantización Q4_K_M y sin paso de pensamiento. Los resultados son los siguientes:

| Modelo | Preguntas acertadas | Enlaces exactos de GitHub |
|---|---|---|
| Repo Max | 159 de 164 (97%) | 41 de 41 |
| Qwen3.5 9B | 108 de 164 (66%) | 4 de 41 |
| Qwen3.8 9B Distill (modelo base) | 107 de 164 (65%) | 3 de 41 |
| Qwen3 8B | 96 de 164 (59%) | 2 de 41 |
| DeepSeek R1 0528 Qwen3 8B | 87 de 164 (53%) | 1 de 41 |
| Mistral 7B v0.3 | 85 de 164 (52%) | 1 de 41 |
| Llama 3.1 8B | 84 de 164 (51%) | 1 de 41 |

El propio autor advierte que esta prueba está sesgada a favor de Repo Max, porque fue entrenado con esos repositorios y los demás modelos no, y que no mide la inteligencia general del modelo. También señala que ejecutar todos los modelos sin paso de pensamiento perjudica a modelos diseñados para razonar primero, como DeepSeek R1. En preguntas generales sobre IA local (por ejemplo, cuánta memoria necesita un modelo), Repo Max obtuvo 114 de 188 frente a 125 del modelo base, es decir, es algo peor en conocimiento general.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona una cifra concreta. Con 9,2 mil millones de parámetros en Q4_K_M, el archivo del modelo ocupa del orden de 5-6 GB, más el proyector de visión en BF16; el tamaño total del repositorio es de 13,5 GB.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no se indica explícitamente, pero el formato GGUF Q4_K_M y el uso documentado con llama.cpp sugieren que puede ejecutarse en GPU de consumo con suficiente VRAM; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp, con los comandos documentados `llama-cli -hf tismaxxing/Qwen3.8-9B-Repo-Max --jinja` (solo texto) y `llama-mtmd-cli -hf tismaxxing/Qwen3.8-9B-Repo-Max --jinja` (con imágenes). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la prueba del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-9B-Repo-Max | 9,2 B | no disponible | 159/164 (97%) | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.5 9B | no disponible | no disponible | 108/164 (66%) | no disponible en la información | Hugging Face |
| Qwen3.8 9B Distill | no disponible | no disponible | 107/164 (65%) | no disponible en la información | Hugging Face |
| Qwen3 8B | no disponible | no disponible | 96/164 (59%) | no disponible en la información | Hugging Face |
| Mistral 7B v0.3 | no disponible | no disponible | 85/164 (52%) | no disponible en la información | Hugging Face |
| Llama 3.1 8B | no disponible | no disponible | 84/164 (51%) | no disponible en la información | Hugging Face |

La comparación debe interpretarse con cautela: la prueba del autor está sesgada a favor de Repo Max por construcción, y los modelos comparados se ejecutaron sin paso de pensamiento, lo que penaliza a los modelos de razonamiento.

## Limitaciones y advertencias

- Sesgo de conocimiento: el modelo conoce mejor los 41 repositorios con los que fue entrenado y una ficha breve sobre 84 repositorios famosos; para cualquier otro repositorio puede inventar enlaces o descripciones, por lo que conviene abrir el enlace antes de confiar en él.
- Preguntas vagas: el autor advierte que las preguntas poco específicas obtuvieron respuestas incorrectas aproximadamente la mitad de las veces; conviene nombrar el repositorio o preguntar "¿qué repo de GitHub debería usar para...?".
- Regresión en conocimiento general: en preguntas generales sobre IA local obtuvo 114 de 188 frente a 125 del modelo base, es decir, es algo peor que su punto de partida en ese dominio.
- Riesgo de error en licencias: el modelo puede equivocarse al indicar la licencia de un repositorio; debe verificarse en la página del repositorio.
- Conocimiento desactualizado: la información del modelo corresponde al 22 de diciembre de 2026; los repositorios cambian con el tiempo.
- Sin datos en vivo: no dispone de números actuales como estrellas o releases de los repositorios.
- Riesgo de alucinación en comandos: el autor recomienda leer cualquier comando antes de ejecutarlo.
- Idioma: solo inglés.
- Licencia: Apache-2.0, igual que los modelos en los que se basa; no se indican restricciones adicionales para uso comercial.
- Caveat de producción: el modelo es un ajuste fino muy especializado con 9 descargas y 0 likes en el momento de la consulta, sin documentación sobre contexto, arquitectura ni evaluación externa; no se recomienda como modelo generalista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tismaxxing/Qwen3.8-9B-Repo-Max
- Modelo base (distill): https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Unsloth (entrenamiento y conversión a GGUF): https://github.com/unslothai/unsloth
- Repositorios de ejemplo citados en la model card: https://github.com/NousResearch/hermes-agent, https://github.com/anomalyco/opencode, https://github.com/trufflesecurity/trufflehog, https://github.com/cline/cline, https://github.com/firecrawl/firecrawl, https://github.com/remotion-dev/remotion
