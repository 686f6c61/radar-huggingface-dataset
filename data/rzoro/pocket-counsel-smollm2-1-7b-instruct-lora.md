# Rzoro/pocket-counsel-smollm2-1.7b-instruct-lora

## Resumen

Pocket Counsel es un conjunto de adaptadores LoRA que especializan el modelo base SmolLM2-1.7B-Instruct de Hugging Face para ejecutar un bucle de recuperacion agentica sobre el Codigo de los Estados Unidos (US Code). El autor, Rzoro (Mandar Narendra Parab), los publica como artefacto de investigacion del estudio "Pocket Counsel: How Small Can a Statute-Citing Agent Be?", cuyo objetivo es medir hasta que punto un modelo de 1.7 mil millones de parametros puede citar estatutos de forma fiable frente a alternativas de mayor tamano.

El adaptador no es un modelo de chat juridico general: esta entrenado para operar dentro de un entorno de agente concreto con cuatro herramientas (`search`, `read_section`, `answer_with_citations`, `abstain`), un prompt de sistema especifico, una tabla de secciones y un indice de busqueda. La innovacion relevante es la combinacion de un modelo pequeno con un bucle de recuperacion estructurado y capacidad de abstencion, lo que permite obtener respuestas con citas verificables y, cuando no hay evidencia suficiente, declinar responder.

Se distribuyen tres adaptadores, uno por semilla de entrenamiento (s0, s1, s2), con la misma receta e hiperparametros. El modelo base es SmolLM2-1.7B-Instruct, un transformer denso de 1.7B parametros con contexto de 8.192 tokens, y los adaptadores se publican bajo licencia Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso SmolLM2-1.7B-Instruct |
| Parametros totales | 1.7B (modelo base) mas adaptadores LoRA (rank 16, alpha 32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en el modelo base (no especificado para el adaptador) |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; el modelo base admite cuantizacion estandar, pero el autor no la documenta) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA en formato PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM2-1.7B-Instruct, un transformer decoder-only denso de 1.7B parametros. El entrenamiento usa LoRA con rango 16 y alpha 32 sobre las proyecciones de atencion y MLP (los modulos exactos figuran en cada `adapter_config.json`). Se entrenaron tres semillas (0, 1 y 2) con tasa de aprendizaje 5e-04, seleccionada por modelo sobre el conjunto de desarrollo, y parada temprana por perdida de validacion. La mejor epoca fue la 1 para s0 y s1, y la 3 para s2.

Los datos de entrenamiento son exclusivamente trayectorias doradas generadas de forma programatica (sin salidas de modelos propietarios), a partir del dataset `Rzoro/legal-rag-suite`. El adaptador aprende a emitir llamadas a las cuatro herramientas del entorno y a producir respuestas con citas a las secciones leidas, o a abstenerse. El corpus de entrenamiento y evaluacion cubre los titulos 15, 18 y 29 del US Code (release point 119-136 de la OLRC).

## Capacidades

- Generacion de texto en ingles orientada a un bucle de agente con multiples pasos.
- Uso de herramientas (tool calling) restringido a cuatro funciones: `search`, `read_section`, `answer_with_citations` y `abstain`.
- Recuperacion agentica (agentic RAG): busqueda en el US Code, lectura de secciones y sintesis con citas.
- Respuestas con soporte de citas a las secciones efectivamente leidas (metrica de citation support de 0.98 en el conjunto de prueba principal).
- Abstenerse cuando la evidencia es insuficiente (tarea T5, con puntuacion de 0.82).
- Razonamiento multi-hop sobre secciones (tarea T3, 0.98) y manejo de preguntas de un solo salto (T2, 0.89).
- Formato y enrutamiento de llamadas a herramientas (T1, 0.87).
- No dispone de vision, audio ni modo de razonamiento extendido mas alla del bucle de herramientas.

## Casos de uso

- Asistente de consulta normativa interna: el adaptador puede recibir una pregunta sobre legislacion federal estadounidense, buscar en el indice de secciones, leer las secciones relevantes y devolver una respuesta con citas verificables, lo que facilita la revision por parte de un jurista.
- Generacion de resumenes con trazabilidad: en flujos de analisis documental, el modelo cita las secciones concretas que ha consultado, de modo que cada afirmacion puede auditarse contra el texto original del US Code.
- Prototipado de agentes RAG de bajo coste: al ejecutarse sobre un modelo de 1.7B, puede desplegarse en hardware modesto para validar disenos de agentes legales antes de escalar a modelos mayores.
- Filtrado y abstencion en produccion: la capacidad de abstenerse (T5) permite integrarlo como primera capa de triaje que descarta preguntas fuera de alcance o sin evidencia suficiente, derivando al resto a un revisor humano.
- Evaluacion comparativa de tamanos de modelo: sirve como referencia empirica en estudios sobre el minimo tamano viable para agentes que citan estatutos, con tres semillas para medir varianza.
- Educacion y formacion juridica: puede usarse en entornos controlados para mostrar como se localizan y citan secciones del US Code, siempre con supervision y sin valor como asesoramiento legal.
- Investigacion en agentes con herramientas: el entorno y el script de evaluacion (`scripts/eval_lora.py`) permiten reproducir el bucle y comparar recetas de entrenamiento.

## Benchmarks y rendimiento

Resultados del conjunto de prueba principal, media sobre las tres semillas. Metrica primaria `success_recovered`, evaluada con comprobaciones deterministas (sin juez LLM). Intervalo de confianza del 95 % por bootstrap agrupado.

| Metrica | Valor |
|---|---|
| Puntuacion global [IC 95 %] | 0.752 [0.695, 0.804] |
| T1 formato y enrutamiento | 0.87 |
| T2 un solo salto | 0.89 |
| T3 multiples saltos | 0.98 |
| T4 excepciones | 0.33 |
| T5 abstencion | 0.82 |
| Soporte de citas | 0.98 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.7B en fp16 requiere aproximadamente 3,4 GB solo para pesos; en cuantizacion de 8 bits, alrededor de 1,7 GB, y en 4 bits, cerca de 1 GB (estimaciones estandar para 1.7B, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM puede ejecutar el modelo base en fp16; una RTX 3060, RTX 4060 o superior es suficiente. Para mayor throughput, A10, L4 o A100.
- Cabe en GPU consumer: si, en tarjetas con al menos 6 GB de VRAM en fp16 y 4 GB en cuantizacion de 4 bits.
- Opciones de despliegue: transformers con PEFT (metodo documentado por el autor), y el modelo base es compatible con llama.cpp, Ollama, vLLM y TGI, aunque el autor no documenta el despliegue de los adaptadores en estos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket Counsel (SmolLM2-1.7B LoRA) | 1.7B | 8.192 | Agente RAG juridico con herramientas y abstencion | Apache 2.0 | Hugging Face (adaptadores) |
| SmolLM2-1.7B-Instruct | 1.7B | 8.192 | Chat general | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | Chat general, multilingue | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1B | 128.000 | Chat general | Llama 3.2 Community License | Hugging Face |

La comparacion con modelos de proposito general no es directa: Pocket Counsel esta especializado en un entorno de agente concreto y no rinde como chat abierto. No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: no es asesoramiento legal y no debe usarse para decisiones juridicas reales.
- Corpus limitado a tres titulos del US Code (15, 18 y 29, release point 119-136); no cubre el resto de la legislacion federal ni estatal.
- Solo ingles.
- Los items de evaluacion se generaron a partir de plantillas, lo que puede sobreestimar el rendimiento en preguntas reales parafraseadas.
- Las tareas de excepciones (T4) son debiles en todos los tamanos, con una puntuacion de 0.33; el modelo falla con frecuencia ante casos excepcionales.
- Requiere el entorno del estudio (prompt de sistema, cuatro herramientas, tabla de secciones e indice de busqueda); fuera de ese entorno su comportamiento no esta garantizado.
- Riesgo de alucinacion en citas si se usa sin el bucle de recuperacion o con un indice distinto al previsto.
- Dependencia de una revision concreta del modelo base (`31b70e2e869a7173562077fd711b654946d38674`); cargar otra revision puede degradar el comportamiento.
- Licencia Apache 2.0 permite uso comercial, pero el uso como asesoramiento legal queda fuera del alcance previsto por el autor.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/Rzoro/pocket-counsel-smollm2-1.7b-instruct-lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Rzoro/legal-rag-suite
- Repositorio de codigo y evaluacion: https://github.com/m-np/pocket-counsel-release
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper: Mandar Narendra Parab, "Pocket Counsel: How Small Can a Statute-Citing Agent Be?" (enlace arXiv pendiente de publicacion segun la model card)
