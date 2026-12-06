# Rzoro/pocket-counsel-qwen2.5-0.5b-instruct-lora

## Resumen

Pocket Counsel es un adaptador LoRA de investigación que convierte Qwen2.5-0.5B-Instruct en un agente de recuperación aumentada (agentic RAG) especializado en citar secciones del Código de Estados Unidos. Lo desarrolla Rzoro (Mandar Narendra Parab) como artefacto del estudio "Pocket Counsel: How Small Can a Statute-Citing Agent Be?", cuyo objetivo es medir hasta qué tamaño puede reducirse un agente capaz de buscar, leer y citar estatutos de forma fiable. El adaptador entrena al modelo base para ejecutar un bucle de herramientas de cuatro acciones: buscar, leer sección, responder con citas o abstenerse.

El modelo es relevante porque demuestra que un transformer de 0,5 mil millones de parámetros, con un adaptador LoRA de rango 16, puede alcanzar una puntuación media de 0,743 en tareas de citación legal deterministas (sin juez LLM), con un soporte de cita del 0,99. Esto lo convierte en un caso de estudio sobre agentes pequeños y eficientes frente a alternativas mucho mayores.

No es un modelo de propósito general: depende de un entorno de agente concreto (system prompt, tabla de secciones e índice de búsqueda) y solo se evaluó sobre tres títulos del US Code (15, 18 y 29), en inglés. Es un artefacto de investigación, no un producto ni asesoramiento legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0,5 mil millones (modelo base) + adaptador LoRA (rango 16, alpha 32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; cuantización aplicable al modelo base) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parámetros. El LoRA tiene rango 16 y alpha 32, y se aplica sobre las proyecciones de atención y MLP (los módulos exactos figuran en cada `adapter_config.json`). Se publican tres adaptadores, uno por semilla (s0, s1, s2), que comparten datos, receta y tasa de aprendizaje (2e-04) y solo difieren en la semilla aleatoria; el mejor epoch fue el 1 en los tres casos.

El entrenamiento usó únicamente trayectorias doradas generadas programáticamente (sin salidas de modelos propietarios), sobre el dataset `Rzoro/legal-rag-suite`. La tasa de aprendizaje se eligió por modelo en el conjunto de desarrollo y el entrenamiento se detuvo temprano según la pérdida de validación. El adaptador espera el entorno de agente del estudio: su system prompt, sus cuatro herramientas (`search`, `read_section`, `answer_with_citations`, `abstain`), la tabla de secciones y el índice de búsqueda. El modelo base debe cargarse en la revisión `7ae557604adf67be50417f59c2c2f167def9a775`.

## Capacidades

- Bucle de agente con tool calling sobre cuatro herramientas: búsqueda, lectura de sección, respuesta con citas y abstención.
- Recuperación multi-hop: encadena varias búsquedas y lecturas antes de responder (T3 con 0,98).
- Citación verificable: responde citando las secciones que ha leído, con soporte de cita de 0,99.
- Abstención calibrada: puede declinar responder cuando no encuentra base suficiente (T5 con 0,88).
- Enrutamiento y formato: sigue el formato del entorno y decide qué herramienta usar (T1 con 0,86).
- Solo inglés y solo sobre el corpus del US Code Titles 15, 18 y 29.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking) más allá de lo que aporta el modelo base.

## Casos de uso

- Investigación sobre agentes pequeños: permite reproducir el barrido de tamaños del estudio y comparar la eficiencia de un agente de 0,5B frente a modelos mayores en tareas de citación.
- Evaluación de pipelines RAG legales: sirve como referencia para medir recuperación multi-hop y abstención con métricas deterministas, sin juez LLM.
- Prototipado de asistentes de consulta normativa: integrado en el entorno del estudio, responde preguntas sobre secciones concretas del US Code citando la fuente.
- Docencia y divulgación: ilustra cómo un LoRA de rango 16 sobre un modelo pequeño puede especializarse en un flujo de herramientas acotado.
- Pruebas de robustez y calibración: los resultados por tipo de tarea (especialmente T4, excepciones, con 0,28) sirven para estudiar dónde falla un agente pequeño.
- Base para experimentos de destilación o ampliación de corpus: el adaptador y su receta permiten partir de un punto entrenado y extenderlo a otros títulos o dominios.
- Validación de entornos de agente: útil para comprobar la integración de las cuatro herramientas y el formato de citas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados del test principal, media sobre las tres semillas. Métrica primaria `success_recovered`, verificada de forma determinista. Intervalo del 95 % por bootstrap agrupado.

| Metrica | Valor [IC 95%] |
|---|---|
| Score medio (T2-T5) | 0,743 [0,700, 0,786] |
| T1 (formato y enrutamiento) | 0,86 |
| T2 (single-hop) | 0,83 |
| T3 (multi-hop) | 0,98 |
| T4 (excepciones) | 0,28 |
| T5 (abstención) | 0,88 |
| Soporte de cita | 0,99 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB; en cuantización de 4 bits, por debajo de 0,5 GB. El adaptador LoRA añade una fracción mínima. Cifras orientativas, no publicadas por el autor.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090) es suficiente; también CPU para pruebas puntuales.
- Cabe en GPU consumer: sí, con holgura, incluso en fp16.
- Despliegue: carga vía `transformers` + `peft` (ejemplo en la model card). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador; al ser un LoRA, requeriría fusión con el modelo base o soporte de adaptadores en el servidor.
- Latencia y throughput: no disponibles. El coste dominante en producción sería el bucle de herramientas y las llamadas al índice de búsqueda, no la inferencia del modelo.

## Comparativa con modelos similares

No se dispone de comparaciones numéricas publicadas con otros modelos en la información proporcionada. Como referencia cualitativa de la misma categoría (modelos pequeños instruct):

| Modelo | Parametros | Contexto | Especializacion | Licencia |
|---|---|---|---|---|
| Pocket Counsel (este) | 0,5B + LoRA | heredado del base | agente RAG legal (US Code) | Apache 2.0 |
| Qwen2.5-0.5B-Instruct | 0,5B | no disponible | instruct general | Apache 2.0 |
| Alternativas de 1-3B instruct | 1-3B | no disponible | general | variable |

No disponible para rendimiento comparado, ya que el autor no publica tablas frente a otros modelos.

## Limitaciones y advertencias

- Artefacto de investigación: no es asesoramiento legal y no debe usarse para decisiones jurídicas reales.
- Corpus muy acotado: solo tres títulos del US Code (15, 18 y 29), en inglés y con ítems construidos a partir de plantillas.
- Dependencia del entorno: sin el system prompt, las cuatro herramientas, la tabla de secciones y el índice de búsqueda del estudio, el adaptador no funciona como se espera.
- Punto débil claro en excepciones (T4, 0,28) y en preguntas parafraseadas, difíciles para todos los tamaños según el autor.
- Riesgo de alucinación: aunque el soporte de cita es alto (0,99), el modelo puede fallar en la selección de la sección correcta o en el razonamiento sobre excepciones.
- Solo inglés; sin soporte multilingüe documentado.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial, pero el carácter de investigación y la falta de validación fuera del corpus desaconsejan producción.
- Sin datos publicados de sesgos, latencia o throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rzoro/pocket-counsel-qwen2.5-0.5b-instruct-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Rzoro/legal-rag-suite
- Repositorio de código y evaluación: https://github.com/m-np/pocket-counsel-release
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper: Mandar Narendra Parab, "Pocket Counsel: How Small Can a Statute-Citing Agent Be?" (enlace arXiv pendiente de publicar según el autor).
