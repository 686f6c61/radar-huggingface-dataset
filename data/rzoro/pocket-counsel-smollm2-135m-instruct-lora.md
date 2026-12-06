# Rzoro/pocket-counsel-smollm2-135m-instruct-lora

## Resumen

Pocket Counsel es un adaptador LoRA que convierte el modelo base SmolLM2-135M-Instruct en un agente de recuperacion aumentada (RAG) especializado en citar estatutos del Codigo de los Estados Unidos. Lo desarrolla Rzoro (Mandar Narendra Parab) como artefacto de investigacion del estudio "Pocket Counsel: How Small Can a Statute-Citing Agent Be?", cuyo objetivo es medir hasta que punto un modelo de lenguaje de 135 millones de parametros puede ejecutar un bucle agentico de busqueda, lectura de secciones y respuesta con citas verificables, o abstenerse cuando no encuentra evidencia.

El modelo resuelve un problema concreto: dado un caso o pregunta legal, el agente debe invocar herramientas (`search`, `read_section`), leer fragmentos del US Code y responder citando las secciones exactas que ha consultado, o bien abstenerse. La metrica principal (`success_recovered`) se evalua con comprobaciones deterministas, sin juez LLM, lo que hace los resultados reproducibles.

Es relevante ahora porque demuestra que un modelo de 135M de parametros, con un adaptador de rango 16 y entrenado sobre trayectorias generadas programaticamente, alcanza una puntuacion media de 0.617 en tareas de agente legal con soporte de citas del 0.96. Aun asi, es un artefacto de investigacion, no una herramienta de asesoramiento legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2) con adaptador LoRA (PEFT) |
| Parametros totales | 135M (modelo base) + adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros. Sobre el se aplica un adaptador LoRA de rango 16 y alpha 32 en las proyecciones de atencion y MLP (los modulos exactos figuran en cada `adapter_config.json`). El adaptador no modifica el modelo base: se carga como capa adicional con `PeftModel.from_pretrained`.

El entrenamiento utiliza exclusivamente trayectorias doradas generadas de forma programatica, sin salidas de modelos propietarios, sobre el dataset `Rzoro/legal-rag-suite`. Se entrenaron tres semillas (s0, s1, s2) con la misma receta y tasa de aprendizaje 5e-04; solo cambia la semilla. La tasa se eligio por modelo en el conjunto de desarrollo y el entrenamiento se detuvo de forma temprana segun la perdida de validacion. La innovacion principal no es arquitectonica sino de evaluacion: un bucle agentico con cuatro herramientas y comprobaciones deterministas de exito y de soporte de citas.

## Capacidades

- Generacion de texto en ingles orientada a tareas legales sobre el Codigo de los Estados Unidos (Titulos 15, 18 y 29).
- Razonamiento agentico multi-paso: busqueda, lectura de secciones y respuesta con citas.
- Uso de herramientas (tool calling) mediante cuatro herramientas especificas: `search`, `read_section`, `answer_with_citations`, `abstain`.
- Abstenerse explicitamente cuando no hay evidencia suficiente (tarea T5).
- Manejo de preguntas de un solo salto (T2) y de multiples saltos (T3) sobre el corpus.
- Citas verificables: cada respuesta debe referenciar las secciones efectivamente leidas.
- Capacidad multilingue: no disponible; solo ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre agentes de recuperacion: el adaptador sirve como referencia reproducible para estudiar como escala el rendimiento agentico con el tamano del modelo, con tres semillas y evaluacion determinista.
- Demostracion de RAG con citas en entornos educativos: permite mostrar a estudiantes como un agente busca, lee y cita secciones del US Code en un bucle controlado.
- Prototipado de asistentes legales con abtencion: el modelo puede integrarse en un pipeline que exige abstenerse cuando no hay evidencia, reduciendo respuestas sin fundamento.
- Evaluacion de tecnicas LoRA: al ser un adaptador pequeno sobre un modelo de 135M, es util para comparar recetas de ajuste fino en tareas de tool use.
- Pruebas de infraestructura de agentes: sirve para validar entornos de ejecucion de herramientas, indices de busqueda y tablas de secciones antes de escalar a modelos mayores.
- Benchmarking de citation support: permite medir la tasa de soporte de citas (0.96 en el conjunto de prueba) en pipelines de verificacion automatica.

## Benchmarks y rendimiento

Resultados de la prueba principal, media sobre las tres semillas. La metrica `success_recovered` se calcula con comprobaciones deterministas y el intervalo es un bootstrap agrupado al 95 % sobre unidades de particion.

| Metrica | Valor |
|---|---|
| Score global [IC 95 %] | 0.617 [0.547, 0.680] |
| T1 (formato y enrutamiento) | 0.93 |
| T2 (un solo salto) | 0.73 |
| T3 (multiples saltos) | 0.83 |
| T4 (excepciones) | 0.26 |
| T5 (abtencion) | 0.66 |
| Soporte de citas | 0.96 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa para el modelo base de 135M; el adaptador anade unos pocos megabytes. No se dispone de cifras oficiales de cuantizacion.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es suficiente; tambien cabe en CPU.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: transformers + peft (flujo documentado), y potencialmente llama.cpp u Ollama si se fusiona el adaptador con el modelo base, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket Counsel (este) | 135M + LoRA r16 | no disponible | Agente RAG legal con citas | Apache 2.0 | Hugging Face |
| SmolLM2-135M-Instruct (base) | 135M | no disponible | Chat general | Apache 2.0 | Hugging Face |
| Modelos legales de mayor tamano | no disponible | no disponible | RAG legal | variable | no disponible |

La comparativa con alternativas especificas de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion, no asesoramiento legal; no debe usarse para decisiones juridicas reales.
- Entrenado y evaluado solo sobre tres titulos del US Code (15, 18 y 29, release point 119-136), en ingles y con items construidos a partir de plantillas.
- Las tareas de excepciones (T4) son especialmente dificiles: puntuacion de 0.26.
- Las preguntas parafraseadas siguen siendo dificiles para todos los tamanos evaluados.
- Requiere el entorno del estudio: prompt de sistema, cuatro herramientas, tabla de secciones e indice de busqueda; fuera de ese entorno el comportamiento no esta garantizado.
- Riesgo de alucinacion inherente a un modelo de 135M; el soporte de citas del 0.96 se mide dentro del entorno controlado.
- Licencia Apache 2.0, que permite uso comercial, pero el autor desaconseja explicitamente su uso como asesoramiento legal.
- Solo ingles; no hay soporte multilingue documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Rzoro/pocket-counsel-smollm2-135m-instruct-lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Rzoro/legal-rag-suite
- Repositorio de codigo y evaluacion: https://github.com/m-np/pocket-counsel-release
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper: Mandar Narendra Parab, "Pocket Counsel: How Small Can a Statute-Citing Agent Be?" (enlace arXiv pendiente de publicacion)
