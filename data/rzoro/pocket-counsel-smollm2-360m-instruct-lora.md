# Rzoro/pocket-counsel-smollm2-360m-instruct-lora

## Resumen

Pocket Counsel LoRA es un conjunto de adaptadores LoRA (PEFT) que ajustan el modelo base SmolLM2-360M-Instruct de HuggingFaceTB para convertirlo en un agente de recuperación aumentada (RAG agéntico) especializado en citar estatutos del Código de los Estados Unidos. Lo desarrolla Rzoro (Mandar Narendra Parab) como artefacto de investigación del estudio "Pocket Counsel: How Small Can a Statute-Citing Agent Be?", cuyo objetivo es medir hasta qué punto un modelo de lenguaje de tamaño muy reducido puede ejecutar un bucle agéntico de búsqueda, lectura de secciones y respuesta con citas verificables, o abstenerse cuando no encuentra evidencia.

El modelo base SmolLM2-360M-Instruct es un transformer decoder-only de 360 millones de parámetros, y los adaptadores añaden un ajuste fino de bajo rango (rank 16, alpha 32) sobre las proyecciones de atención y MLP. El repositorio contiene tres adaptadores, uno por semilla de entrenamiento (s0, s1, s2), que comparten datos, receta e hiperparámetros y solo difieren en la semilla aleatoria, lo que permite estimar la varianza del entrenamiento.

La relevancia del trabajo es doble: por un lado, demuestra que un modelo de 360M puede alcanzar una puntuación media de 0,717 en tareas de citación de estatutos con verificación determinista (sin juez LLM), lo que abarata enormemente el despliegue de agentes legales de recuperación; por otro, expone con claridad los límites: las preguntas parafraseadas y las excepciones normativas (T4, 0,26) siguen siendo un punto débil incluso para este tamaño. Es un artefacto de investigación, no una herramienta de asesoramiento legal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2) con adaptadores LoRA (PEFT) |
| Parámetros totales | 360M en el modelo base; adaptadores LoRA de rank 16 sobre proyecciones de atención y MLP |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los adaptadores se distribuyen en safetensors; la cuantización depende del despliegue del base) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA PEFT); el base en safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parámetros. Los adaptadores tienen rank 16 y alpha 32, y se aplican sobre las proyecciones de atención y MLP (los módulos exactos están en cada `adapter_config.json`). El repositorio incluye tres adaptadores (s0, s1, s2) entrenados con la misma receta y tasa de aprendizaje 5e-04, variando solo la semilla; la mejor época fue 1, 4 y 3 respectivamente. Se debe cargar el modelo base en la revisión `a10cc1512eabd3dde888204e902eca88bddb4951`.

El entrenamiento se realizó únicamente sobre trayectorias doradas generadas programáticamente (sin salidas de modelos propietarios), a partir del dataset `Rzoro/legal-rag-suite`. La tasa de aprendizaje se eligió por modelo en el conjunto de desarrollo y el entrenamiento se detuvo temprano por pérdida de validación. El adaptador espera el entorno agéntico del estudio: un system prompt concreto, cuatro herramientas (`search`, `read_section`, `answer_with_citations`, `abstain`), la tabla de secciones y el índice de búsqueda. El entorno y el script de evaluación (`scripts/eval_lora.py`) están en el repositorio de código.

## Capacidades

- Generación de texto en inglés orientada a un bucle agéntico de recuperación sobre el Código de EE. UU.
- Uso de herramientas (tool calling) con cuatro herramientas específicas: `search`, `read_section`, `answer_with_citations` y `abstain`.
- Razonamiento multi-paso: encadena búsquedas y lecturas de secciones antes de responder (tareas T3 multi-hop con 0,92 de éxito).
- Citación verificable: responde con referencias a las secciones que ha leído, con un soporte de cita de 0,98.
- Abstención: puede declinar responder cuando no encuentra evidencia (T5 con 0,85).
- Routing y formato: sigue el formato del entorno agéntico (T1 con 0,86).
- Capacidad multilingüe: limitada al inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Agente de consulta normativa interna: el modelo puede integrarse en un pipeline que busque en un corpus de estatutos o políticas y devuelva respuestas con citas a las secciones leídas, adecuado por su bajo coste de inferencia (360M) y su capacidad de abstención.
- Asistente de investigación jurídica exploratoria: para localizar secciones relevantes del US Code (Títulos 15, 18 y 29) y resumir su contenido con referencias, como primer paso antes de la revisión humana.
- Verificación de citas en documentos: dado un texto con referencias legales, el agente puede buscar y leer las secciones citadas para comprobar su existencia y contenido, gracias a la herramienta `read_section`.
- Prototipado de RAG agéntico de bajo coste: sirve como banco de pruebas para evaluar entornos de herramientas, índices de búsqueda y prompts sin incurrir en el coste de modelos grandes.
- Filtrado y triaje de consultas: el modo de abstención (T5, 0,85) permite descartar consultas fuera de dominio o sin evidencia suficiente antes de escalarlas a un sistema mayor.
- Educación y demostraciones: útil para ilustrar bucles agénticos con tool calling y citación determinista en cursos o talleres, dado que el repositorio incluye el script de evaluación.
- Despliegue en entornos con recursos limitados: al ser un adaptador sobre un modelo de 360M, puede ejecutarse en CPU o GPU de gama baja para tareas de recuperación y citación, siempre que se reproduzca el entorno del estudio.

## Benchmarks y rendimiento

Resultados de la prueba principal (media sobre las tres semillas), métrica `success_recovered` con comprobaciones deterministas y sin juez LLM; intervalo de confianza al 95 % por bootstrap de clúster sobre unidades de split.

| Métrica | Valor |
|---|---|
| Puntuación media (T2–T5) [IC 95 %] | 0,717 [0,656, 0,767] |
| T1 (formato y routing) | 0,86 |
| T2 (single-hop) | 0,83 |
| T3 (multi-hop) | 0,92 |
| T4 (excepciones) | 0,26 |
| T5 (abstención) | 0,85 |
| Soporte de cita | 0,98 |

No se han publicado en la información disponible resultados comparativos con otros modelos en benchmarks estándar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 360M en fp16 ocupa aproximadamente 0,7 GB de pesos; con overhead de activaciones y KV cache, cabe holgadamente en 2–4 GB de VRAM. Los adaptadores LoRA añaden una fracción mínima (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también A100/H100 para despliegues por lotes, aunque están sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con al menos 4 GB de VRAM; también es viable en CPU para inferencia interactiva.
- Opciones de despliegue: transformers + peft (el método documentado en la model card), con posibilidad de fusionar el adaptador y servir con vLLM o TGI; llama.cpp/Ollama requerirían convertir el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket Counsel LoRA (SmolLM2-360M) | 360M + LoRA | no disponible | Agente RAG legal con citas (US Code) | Apache 2.0 | Hugging Face (adaptadores) |
| SmolLM2-360M-Instruct (base) | 360M | no disponible | Instrucciones generales | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | no disponible | Instrucciones generales | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5B | 32K (según model card pública) | Instrucciones generales, multilingüe | Apache 2.0 | Hugging Face |

La comparación con alternativas especializadas en agentes legales de citación no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: no es asesoramiento legal y no debe usarse para ningún asunto jurídico real.
- Corpus limitado: entrenado y evaluado solo con los Títulos 15, 18 y 29 del US Code (release point 119-136 de OLRC); no generaliza a otros ordenamientos ni a otros títulos.
- Solo inglés.
- Ítems construidos a partir de plantillas; las preguntas parafraseadas y las excepciones normativas (T4, 0,26) siguen siendo difíciles.
- Dependencia del entorno: requiere el system prompt, las cuatro herramientas, la tabla de secciones y el índice de búsqueda del estudio; fuera de ese entorno el comportamiento no está garantizado.
- Riesgo de alucinación: aunque el soporte de cita es alto (0,98), el modelo puede citar secciones incorrectas o incompletas; la verificación determinista del estudio no sustituye la revisión humana.
- Sesgos: no documentados en la información disponible; al entrenarse solo con estatutos federales de EE. UU., hereda las limitaciones y sesgos del corpus normativo.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado de SmolLM2 se deben respetar los términos del modelo base.
- No hay datos publicados de latencia, throughput ni comportamiento con cuantizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rzoro/pocket-counsel-smollm2-360m-instruct-lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Rzoro/legal-rag-suite
- Repositorio de código y evaluación: https://github.com/m-np/pocket-counsel-release
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper: Mandar Narendra Parab, "Pocket Counsel: How Small Can a Statute-Citing Agent Be?" (enlace arXiv pendiente de añadir según la model card)
