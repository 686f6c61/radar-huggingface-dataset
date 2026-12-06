# Rzoro/pocket-counsel-falcon-h1-1.5b-instruct-lora

## Resumen

Pocket Counsel es un conjunto de adaptadores LoRA que ajustan el modelo base tiiuae/Falcon-H1-1.5B-Instruct para ejecutar un bucle de recuperación aumentada (RAG) de tipo agéntico sobre el Código de los Estados Unidos. Lo desarrolla el autor independiente Rzoro (Mandar Narendra Parab) como artefacto de investigación del estudio "Pocket Counsel: How Small Can a Statute-Citing Agent Be?", cuyo objetivo es medir hasta qué punto un modelo de 1.500 millones de parámetros puede citar estatutos de forma fiable sin alucinar.

El adaptador convierte al modelo en un agente que dispone de cuatro herramientas (`search`, `read_section`, `answer_with_citations`, `abstain`) y que debe buscar secciones, leerlas y responder citando exactamente las secciones leídas, o abstenerse cuando no encuentra respaldo. El interés radica en que demuestra que un modelo pequeño, con un ajuste fino específico y un entorno de herramientas bien definido, puede alcanzar una tasa de éxito del 0,829 en tareas de citación legal deterministas, con un 0,99 de soporte de cita.

Se distribuyen tres adaptadores (semillas 0, 1 y 2) con idéntica receta e hiperparámetros, diferenciándose solo en la semilla aleatoria. El repositorio ocupa 0,2 GB y está pensado exclusivamente para investigación, no como asesoramiento jurídico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer híbrido Falcon-H1 (base: tiiuae/Falcon-H1-1.5B-Instruct) |
| Parametros totales | 1.500 millones (modelo base); adaptadores LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | inglés (en) |
| Licencia | Falcon-LLM License (con Acceptable Use Policy de TII) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre las proyecciones de atención y MLP del modelo base Falcon-H1-1.5B-Instruct (los módulos exactos figuran en cada `adapter_config.json`). El modelo base es un transformer híbrido de la familia Falcon-H1 de TII, con 1.500 millones de parámetros. El ajuste se realizó sobre trayectorias doradas generadas de forma programática, sin usar salidas de modelos propietarios, a partir del dataset Rzoro/legal-rag-suite.

La tasa de aprendizaje se fijó en 2e-04 para las tres semillas, seleccionada por modelo sobre el conjunto de desarrollo, con parada temprana según la pérdida de validación; la mejor época fue la 1 en los tres casos. Los adaptadores se entrenaron contra la revisión `80ebc50d7799` del modelo base. La innovación principal no está en la arquitectura sino en el protocolo: un entorno agéntico cerrado con cuatro herramientas y una tabla de secciones más un índice de búsqueda, que obliga al modelo a fundamentar cada respuesta en secciones efectivamente leídas.

## Capacidades

- Generación de texto en inglés orientada a dominios legales (Código de los Estados Unidos, títulos 15, 18 y 29).
- Bucle agéntico de recuperación: búsqueda, lectura de secciones y respuesta con citas.
- Uso de herramientas (tool calling) restringido a las cuatro herramientas del entorno del estudio.
- Citación verificable de secciones leídas, con métrica de soporte de cita del 0,99.
- Abstención explícita cuando no hay respaldo documental (tarea T5, 0,91).
- Razonamiento multi-salto dentro del corpus (tarea T3, 0,99).
- Manejo de excepciones normativas (tarea T4, 0,50), capacidad limitada.
- No soporta visión, audio ni otros idiomas distintos del inglés.

## Casos de uso

- Investigación sobre agentes RAG de talla pequeña: el adaptador sirve como referencia reproducible para estudiar el equilibrio entre tamaño de modelo y fiabilidad de citación en dominios regulados.
- Evaluación de abstención: permite medir la capacidad de un modelo de 1,5B para rechazar preguntas sin respaldo, útil en el diseño de sistemas que priorizan no alucinar.
- Prototipado de asistentes de consulta normativa: con el entorno de herramientas del repositorio, se puede montar un demo que busque y cite secciones del US Code para validar flujos antes de escalar a modelos mayores.
- Benchmark de pipelines de citación: la métrica determinista `success_recovered` y el script `scripts/eval_lora.py` permiten comparar recetas de ajuste sin jueces LLM.
- Estudio de variabilidad por semilla: los tres adaptadores permiten analizar la estabilidad del entrenamiento LoRA en tareas de tool use con presupuesto reducido.
- Docencia y experimentación con PEFT: ejemplo completo de carga con `PeftModel.from_pretrained`, subcarpeta por semilla y revisión fija del modelo base.

## Benchmarks y rendimiento

Resultados del test principal, media sobre las tres semillas, métrica `success_recovered` con comprobaciones deterministas (sin juez LLM):

| Metrica | Valor [IC 95%] |
|---|---|
| Score global (media T2-T5) | 0,829 [0,783, 0,871] |
| T1 formato y enrutamiento | 0,89 |
| T2 un solo salto | 0,91 |
| T3 multi-salto | 0,99 |
| T4 excepciones | 0,50 |
| T5 abstención | 0,91 |
| Soporte de cita | 0,99 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en benchmarks estándar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un modelo de 1,5B en FP16 requiere en torno a 3 GB de pesos, más overhead de activaciones y del índice de búsqueda. Los adaptadores LoRA añaden una fracción mínima.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16; tarjetas consumer como RTX 3060, RTX 4060 o superiores son suficientes. Para mayor throughput, A100 o H100.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de tarjetas con 8 GB o más.
- Opciones de despliegue: carga mediante `transformers` + `peft` (flujo documentado en la model card). El resto de opciones (vLLM, llama.cpp, Ollama, TGI) no se detallan en la información disponible; al ser un adaptador PEFT, requeriría fusión previa con el modelo base para muchos runners.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket Counsel (este) | 1,5B + LoRA r16 | no disponible | Agente RAG legal con citas | Falcon-LLM License | Hugging Face (adaptadores) |
| tiiuae/Falcon-H1-1.5B-Instruct | 1,5B | no disponible | Instrucción general | Falcon-LLM License | Hugging Face |
| Modelos legales de 1-3B con RAG | no disponible | no disponible | RAG legal genérico | variable | no disponible |

No se dispone de datos de benchmarks comparables frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: no debe usarse como asesoramiento jurídico bajo ninguna circunstancia.
- Corpus limitado a tres títulos del US Code (15, 18 y 29, release point 119-136); fuera de ese ámbito no hay garantía de funcionamiento.
- Solo inglés.
- Los ítems de evaluación se construyeron a partir de plantillas, lo que puede inflar el rendimiento respecto a preguntas reales parafraseadas.
- Las tareas de excepciones (T4, 0,50) y las preguntas parafraseadas siguen siendo difíciles para todos los tamaños evaluados.
- Requiere el entorno del estudio (system prompt, cuatro herramientas, tabla de secciones e índice de búsqueda); sin él, el adaptador no opera según lo previsto.
- Riesgo de alucinación inherente al modelo base; la métrica de soporte de cita mitiga pero no elimina el problema.
- Licencia Falcon-LLM con Acceptable Use Policy de TII: el uso comercial está sujeto a los términos de dicha licencia y su sección 5.
- El adaptador debe cargarse contra la revisión exacta `80ebc50d7799` del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Rzoro/pocket-counsel-falcon-h1-1.5b-instruct-lora
- Modelo base: https://huggingface.co/tiiuae/Falcon-H1-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/Rzoro/legal-rag-suite
- Repositorio de código y evaluación: https://github.com/m-np/pocket-counsel-release
- Licencia Falcon: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Paper: Mandar Narendra Parab, "Pocket Counsel: How Small Can a Statute-Citing Agent Be?" (enlace arXiv pendiente de añadir según la model card)
