# Rzoro/pocket-counsel-falcon-h1-0.5b-instruct-lora

## Resumen

Pocket Counsel es un adaptador LoRA que convierte el modelo base tiiuae/Falcon-H1-0.5B-Instruct en un agente de recuperacion aumentada (RAG) especializado en citar estatutos del codigo de Estados Unidos. Lo desarrolla Rzoro (Mandar Narendra Parab) como artefacto de investigacion del estudio "Pocket Counsel: How Small Can a Statute-Citing Agent Be?", cuyo objetivo es medir hasta que punto un modelo de muy pocos parametros puede ejecutar un bucle agentico de busqueda, lectura de secciones y respuesta con citas verificables, o abstenerse cuando no encuentra respaldo.

El adaptador no es un modelo de lenguaje juridico generalista: espera un entorno de agente concreto con un system prompt, cuatro herramientas (`search`, `read_section`, `answer_with_citations`, `abstain`), una tabla de secciones y un indice de busqueda. Se publican tres adaptadores, uno por semilla de entrenamiento (s0, s1, s2), que comparten datos, receta e hiperparametros y solo difieren en la semilla aleatoria.

Es relevante ahora porque demuestra que un modelo de 0,5B de parametros, con el andamiaje adecuado, alcanza un 0,777 de exito medio en tareas de citacion de estatutos (T2-T5), con un 0,99 de soporte de citas, lo que abre la puerta a agentes juridicos ligeros desplegables en hardware modesto. La licencia es la del modelo base (Falcon-LLM License) y el uso previsto es exclusivamente de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32) sobre Falcon-H1-0.5B-Instruct (transformer hibrido Mamba-2 y atencion, segun el modelo base) |
| Parametros totales | 0,5B en el modelo base; el adaptador LoRA anade un conjunto reducido de pesos de bajo rango (no disponible el numero exacto de parametros entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Falcon-LLM License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre las proyecciones de atencion y MLP del modelo base Falcon-H1-0.5B-Instruct (los modulos exactos figuran en cada `adapter_config.json`). El modelo base es un transformer hibrido de la familia Falcon-H1 de TII, aunque la informacion proporcionada no detalla su composicion interna. El adaptador se entrena sobre trayectorias doradas generadas de forma programatica, sin usar salidas de modelos propietarios, a partir del dataset Rzoro/legal-rag-suite.

El entrenamiento usa una tasa de aprendizaje de 2e-04 en las tres semillas, con parada temprana segun la perdida de validacion; la mejor epoca varia entre semillas (epoca 3 para s0, epoca 1 para s1 y s2). La tasa se selecciono por modelo sobre el conjunto de desarrollo. El corpus de entrenamiento y evaluacion son los titulos 15, 18 y 29 del US Code (release point 119-136 de OLRC), y los items se construyen a partir de plantillas. La innovacion principal no esta en la arquitectura sino en el diseno del bucle agentico y en la evaluacion determinista sin juez LLM.

## Capacidades

- Ejecucion de un bucle agentico de recuperacion sobre estatutos: buscar en el US Code, leer secciones y responder con citas a las secciones leidas.
- Abtencion explicita cuando no hay respaldo suficiente (tarea T5).
- Soporte de tool calling con cuatro herramientas fijas: `search`, `read_section`, `answer_with_citations` y `abstain`.
- Razonamiento multi-hop sobre secciones (tarea T3, con 0,99 de exito).
- Manejo de excepciones normativas (tarea T4, con 0,41 de exito, el punto mas debil).
- Formato y enrutamiento de respuestas (tarea T1, con 0,87).
- Capacidades multilingues: solo ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de investigacion juridica acotada: dado un titulo del US Code, el agente busca la seccion relevante, la lee y devuelve una respuesta con citas verificables, lo que permite auditar cada afirmacion contra el texto legal citado.
- Evaluacion de agentes RAG en entornos controlados: el adaptador sirve como referencia ligera para comparar recetas de entrenamiento y tamanos de modelo en tareas de citacion, gracias a su evaluacion determinista sin juez LLM.
- Prototipado de agentes juridicos en hardware modesto: al partir de un modelo de 0,5B, permite iterar sobre el bucle agentico en una GPU de consumo antes de escalar a modelos mayores.
- Filtrado y triaje de consultas legales: el agente puede decidir abstenerse cuando la pregunta queda fuera de los titulos cubiertos, lo que resulta util como primera capa de un sistema de atencion legal.
- Generacion de respuestas con trazabilidad documental: el formato `answer_with_citations` obliga a enlazar cada afirmacion con la seccion leida, adecuado para sistemas que requieren procedencia de la informacion.
- Docencia e investigacion sobre RAG agentico: el codigo de evaluacion (`scripts/eval_lora.py`) y el dataset permiten reproducir el estudio y estudiar el comportamiento de modelos pequenos en tareas de recuperacion multi-hop.
- Benchmark interno de citation support: con un 0,99 de soporte de citas, el adaptador puede usarse como linea base para medir la calidad de citacion de sistemas mas grandes.

## Benchmarks y rendimiento

Resultados del test principal, media sobre las tres semillas, metrica `success_recovered` (comprobaciones deterministas, sin juez LLM). El intervalo es un bootstrap clusterizado al 95 % sobre unidades de split.

| Metrica | Valor |
|---|---|
| Score medio T2-T5 [IC 95 %] | 0,777 [0,727, 0,824] |
| T1 (formato y enrutamiento) | 0,87 |
| T2 (single-hop) | 0,85 |
| T3 (multi-hop) | 0,99 |
| T4 (excepciones) | 0,41 |
| T5 (abtencion) | 0,86 |
| Soporte de citas | 0,99 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en benchmarks estandar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo base de 0,5B, cabe holgadamente en GPUs de consumo; en FP16 requiere aproximadamente 1 GB solo para pesos, mas overhead de activaciones y del adaptador LoRA.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo.
- Opciones de despliegue: el adaptador se carga con `transformers` + `peft`; el modelo base puede servirse con vLLM, TGI o llama.cpp/Ollama tras fusionar el adaptador o exportar a GGUF (no documentado en la informacion proporcionada).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada. Como referencia estructural, se compara con el modelo base y con la familia de modelos pequenos de proposito general.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pocket Counsel LoRA (este) | 0,5B base + LoRA | no disponible | Agente RAG juridico con citas | Falcon-LLM License | Hugging Face (PEFT) |
| tiiuae/Falcon-H1-0.5B-Instruct | 0,5B | no disponible | Modelo instructivo generalista | Falcon-LLM License | Hugging Face |
| Alternativas de 0,5B-1B generalistas | 0,5B-1B | no disponible | Proposito general | variable | Hugging Face |

No se han publicado en la informacion disponible comparaciones directas de rendimiento con modelos alternativos.

## Limitaciones y advertencias

- Artefacto de investigacion: no es asesoramiento legal y no debe usarse para ninguna cuestion juridica real.
- Un solo corpus: los titulos 15, 18 y 29 del US Code (release point 119-136); fuera de ese ambito el agente carece de base documental.
- Solo ingles.
- Items construidos a partir de plantillas, lo que puede no reflejar la variabilidad de consultas reales.
- Las preguntas parafraseadas y las excepciones normativas (T4, 0,41) siguen siendo dificiles para todos los tamanos evaluados.
- Requiere el entorno de agente del estudio (system prompt, cuatro herramientas, tabla de secciones e indice de busqueda); no funciona como modelo de chat generico.
- Licencia Falcon-LLM con Acceptable Use Policy: el uso comercial esta sujeto a los terminos de TII y a su politica de uso aceptable.
- Riesgo de alucinacion: aunque el soporte de citas es alto (0,99) en el entorno evaluado, fuera de el el modelo puede generar respuestas sin respaldo.
- Sesgos: no documentados en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rzoro/pocket-counsel-falcon-h1-0.5b-instruct-lora
- Modelo base: https://huggingface.co/tiiuae/Falcon-H1-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Rzoro/legal-rag-suite
- Repositorio de codigo y evaluacion: https://github.com/m-np/pocket-counsel-release
- Licencia Falcon-LLM y politica de uso aceptable: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Paper: Mandar Narendra Parab, "Pocket Counsel: How Small Can a Statute-Citing Agent Be?" (enlace arXiv pendiente de publicacion segun la model card)
