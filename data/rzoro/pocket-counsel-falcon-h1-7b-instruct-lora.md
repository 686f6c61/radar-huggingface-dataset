# Rzoro/pocket-counsel-falcon-h1-7b-instruct-lora

## Resumen

Pocket Counsel es un adaptador LoRA de investigación que convierte el modelo base tiiuae/Falcon-H1-7B-Instruct en un agente de recuperación aumentada (RAG agéntico) especializado en citar estatutos del Código de los Estados Unidos. Lo desarrolla Rzoro (Mandar Narendra Parab) como artefacto del estudio "Pocket Counsel: How Small Can a Statute-Citing Agent Be?", cuyo objetivo es medir hasta qué tamaño puede reducirse un agente capaz de buscar secciones legales, leerlas y responder con citas verificables o abstenerse.

El adaptador no es un modelo jurídico autónomo: espera un entorno de agente concreto con un system prompt específico, cuatro herramientas (`search`, `read_section`, `answer_with_citations`, `abstain`), una tabla de secciones y un índice de búsqueda. Se entrenó exclusivamente sobre trayectorias doradas programáticas (sin salidas de modelos propietarios) y se publica en tres semillas independientes (`s0`, `s1`, `s2`) que comparten datos, receta e hiperparámetros.

Es relevante porque demuestra que un modelo de 7B parámetros con un adaptador LoRA de rango 16 puede alcanzar una puntuación media de 0,900 en tareas de citación de estatutos con verificación determinista, incluyendo una tasa de abstención correcta de 0,99. El repositorio ocupa 0,6 GB y la licencia es la del modelo base (Falcon-LLM License).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer híbrido Falcon-H1 (modelo base tiiuae/Falcon-H1-7B-Instruct) |
| Parametros totales | 7B en el modelo base; adaptador LoRA de rango 16 sobre proyecciones de atención y MLP |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible en la información proporcionada (el adaptador se distribuye en safetensors) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Falcon-LLM License (con Acceptable Use Policy de TII) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Falcon-H1-7B-Instruct, un modelo híbrido de la familia Falcon-H1 de TII. La información disponible no detalla la composición interna del transformer base (proporción de capas de atención y de estado), por lo que ese dato queda como no disponible. El adaptador LoRA tiene rango 16 y alpha 32, y se aplica sobre las proyecciones de atención y MLP; los módulos exactos figuran en cada `adapter_config.json`.

El entrenamiento usó únicamente trayectorias doradas generadas de forma programática sobre el dataset Rzoro/legal-rag-suite, sin destilación de modelos propietarios. La tasa de aprendizaje (1e-04) se seleccionó por modelo sobre el conjunto de desarrollo y el entrenamiento se detuvo por early stopping sobre la pérdida de validación; la mejor época fue la 1 en las tres semillas. Los datos cubren los títulos 15, 18 y 29 del US Code (release point OLRC 119-136). No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Ejecución de un bucle agéntico de recuperación sobre estatutos: buscar en el índice, leer secciones y responder.
- Generación de respuestas con citas explícitas a las secciones leídas.
- Abstención cuando la información disponible no permite responder (herramienta `abstain`).
- Uso de tool calling restringido a cuatro herramientas del entorno del estudio.
- Razonamiento multi-hop sobre secciones legales (tarea T3 con puntuación 1,00).
- Manejo de excepciones normativas (tarea T4), aunque con rendimiento notablemente inferior (0,67).
- Cumplimiento de formato y enrutamiento de herramientas (tarea T1, 0,89).
- Solo inglés; no se declaran capacidades multilingües, de visión ni de audio.

## Casos de uso

- Evaluación de agentes RAG legales a pequeña escala: sirve como referencia reproducible para medir si un modelo de 7B con LoRA basta para tareas de citación de estatutos, usando el script `scripts/eval_lora.py` del repositorio de código.
- Investigación sobre abstención fiable: la tasa de 0,99 en T5 lo hace útil para estudiar cómo un agente pequeño decide no responder cuando no tiene evidencia suficiente.
- Prototipado de asistentes de consulta normativa: con el entorno del estudio (índice y tabla de secciones), permite construir demos que responden citando secciones concretas del US Code.
- Análisis de robustez ante preguntas parafraseadas: el propio autor señala que las paráfrasis siguen siendo difíciles, por lo que el adaptador es un banco de pruebas para mejorar esa debilidad.
- Estudio de sensibilidad a semillas: al publicar tres semillas con idéntica receta, permite medir la varianza de resultados en entrenamiento de agentes con LoRA.
- Comparación de tamaños de modelo en tareas de citación: el adaptador forma parte de un barrido de tamaños del estudio, útil para decidir el punto de equilibrio entre coste de inferencia y precisión de citas.
- Base para experimentos de destilación o currículo: al entrenarse solo con trayectorias programáticas, sirve de punto de partida limpio para estudiar datos sintéticos frente a datos generados por modelos.

## Benchmarks y rendimiento

Resultados de la prueba principal del estudio, media sobre las tres semillas. Métrica primaria `success_recovered`, evaluada con comprobaciones deterministas (sin juez LLM); intervalo de confianza del 95 % por bootstrap agrupado.

| Métrica | Valor [IC 95 %] |
|---|---|
| Puntuación media (T2-T5) | 0,900 [0,849, 0,939] |

| Tarea | Descripción | Puntuación |
|---|---|---|
| T1 | Formato y enrutamiento | 0,89 |
| T2 | Single-hop | 0,94 |
| T3 | Multi-hop | 1,00 |
| T4 | Excepciones | 0,67 |
| T5 | Abstención | 0,99 |
| Citation support | Soporte de citas | 1,00 |

No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni benchmarks estándar.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un modelo base de 7B, la inferencia en FP16 requiere del orden de 14-16 GB y en cuantización de 4 bits alrededor de 4-6 GB, aunque estas cifras no las confirma la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; depende de la cuantización elegida para el modelo base de 7B.
- Opciones de despliegue: carga mediante `transformers` + `peft` (ejemplo oficial con `PeftModel.from_pretrained`); el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. El estudio del que procede el adaptador incluye un barrido de tamaños, pero los resultados de los demás tamaños no se detallan en la model card. Como referencia estructural, el adaptador se apoya en Falcon-H1-7B-Instruct y comparte licencia con el modelo base.

| Aspecto | Pocket Counsel LoRA (7B) | Falcon-H1-7B-Instruct | Alternativas de la misma categoría |
|---|---|---|---|
| Parámetros | 7B + LoRA r=16 | 7B | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Rendimiento en citación de estatutos | 0,900 (media T2-T5) | no disponible | no disponible |
| Licencia | Falcon-LLM License | Falcon-LLM License | no disponible |
| Disponibilidad | Hugging Face (repo de 0,6 GB) | Hugging Face | no disponible |

## Limitaciones y advertencias

- Artefacto de investigación, no asesoramiento legal: el propio autor advierte de que no debe usarse para ningún asunto jurídico real.
- Corpus limitado: solo los títulos 15, 18 y 29 del US Code (release point OLRC 119-136); no cubre el resto de la legislación estadounidense ni otras jurisdicciones.
- Solo inglés.
- Ítems construidos a partir de plantillas, lo que puede inflar el rendimiento respecto a preguntas reales.
- Las excepciones (T4, 0,67) y las preguntas parafraseadas siguen siendo difíciles en todos los tamaños evaluados.
- Dependencia estricta del entorno: sin el system prompt, las cuatro herramientas, la tabla de secciones y el índice de búsqueda del estudio, el adaptador no funciona como se espera.
- Licencia Falcon-LLM con Acceptable Use Policy: el uso comercial está sujeto a los términos de TII y a su política de uso aceptable.
- Riesgo de alucinación no cuantificado en la información disponible; la métrica de soporte de citas (1,00) se midió solo sobre los ítems del conjunto de prueba del estudio.
- No se han publicado datos de sesgos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rzoro/pocket-counsel-falcon-h1-7b-instruct-lora
- Modelo base: https://huggingface.co/tiiuae/Falcon-H1-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Rzoro/legal-rag-suite
- Repositorio de código y evaluación: https://github.com/m-np/pocket-counsel-release
- Licencia Falcon-LLM y política de uso aceptable: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Paper: Mandar Narendra Parab, "Pocket Counsel: How Small Can a Statute-Citing Agent Be?" (enlace arXiv pendiente de añadir según la model card)
