# Rzoro/pocket-counsel-gemma-3-1b-it-lora

## Resumen

Pocket Counsel es un adaptador LoRA que convierte a google/gemma-3-1b-it en un agente de recuperacion (RAG) agentico especializado en el Codigo de los Estados Unidos (US Code). Lo desarrolla Rzoro como artefacto de investigacion asociado al estudio "Pocket Counsel: How Small Can a Statute-Citing Agent Be?", cuyo objetivo es medir hasta que punto un modelo de tan solo 1.000 millones de parametros puede ejecutar un bucle de busqueda-lectura-respuesta con citas verificables sobre un corpus legal.

El adaptador no responde de memoria: esta entrenado para usar cuatro herramientas (`search`, `read_section`, `answer_with_citations`, `abstain`), leer las secciones recuperadas y citar exactamente las secciones consultadas, o abstenerse cuando no hay base suficiente. Es relevante porque explora el limite inferior de tamano para agentes con tool calling fiable y porque publica una evaluacion determinista (sin juez LLM) con intervalos de confianza por tipo de tarea.

El repositorio contiene tres adaptadores (semillas 0, 1 y 2) con la misma receta de entrenamiento. El modelo base es un transformer denso de 1.000 millones de parametros con ventana de contexto de 128.000 tokens (segun la especificacion publica de Gemma 3 1B); el adaptador no modifica la arquitectura, solo anade pesos LoRA de rango 16 sobre las proyecciones de atencion y MLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso decoder-only (google/gemma-3-1b-it) |
| Parametros totales | 1.000 millones en el modelo base; el adaptador LoRA anade un subconjunto no cuantificado en la model card (rango 16, alpha 32) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; el entorno del estudio opera sobre fragmentos de secciones del US Code (longitud efectiva no disponible) |
| Tipos de cuantizacion | no disponible en la model card; el adaptador se distribuye en safetensors (pesos LoRA sin cuantizar) |
| Idiomas soportados | ingles unicamente |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA en subcarpetas `s0/`, `s1/`, `s2/`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-3-1b-it en la revision `dcc83ea841ab6100d6b47a070329e1ba4cf78752`. La configuracion LoRA es rango 16 y alpha 32 sobre las proyecciones de atencion y MLP (los modulos exactos figuran en cada `adapter_config.json`). Se entrenaron tres semillas independientes (0, 1 y 2) con la misma receta y tasa de aprendizaje 1e-4; la mejor epoca fue la 1 para las semillas 0 y 1, y la 2 para la semilla 2. La tasa se selecciono por modelo sobre el conjunto de desarrollo y el entrenamiento se detuvo de forma temprana segun la perdida de validacion.

Los datos de entrenamiento son exclusivamente trayectorias doradas generadas de forma programatica (sin salidas de modelos propietarios), publicadas en el dataset Rzoro/legal-rag-suite. El corpus de evaluacion cubre los titulos 15, 18 y 29 del US Code (release point 119-136 de la OLRC). La innovacion principal no esta en la arquitectura sino en el diseno del entorno: un bucle agentico con cuatro herramientas y una metrica de exito determinista (`success_recovered`) que verifica si el agente recupera la seccion correcta y cita solo secciones que ha leido.

## Capacidades

- Generacion de texto en ingles con soporte de tool calling sobre cuatro herramientas fijas: `search`, `read_section`, `answer_with_citations` y `abstain`.
- Razonamiento agentico multi-paso: encadena busquedas, lecturas de secciones y respuesta final dentro de un mismo episodio.
- Citacion verificable: las respuestas incluyen referencias a las secciones del US Code efectivamente leidas; la metrica de soporte de cita alcanza 0.99.
- Abstención calibrada: el modelo puede declinar responder cuando la evidencia recuperada es insuficiente (tarea T5 con 0.84 de exito).
- Enrutamiento y formato: sigue el protocolo del entorno (tarea T1 con 0.85).
- Razonamiento single-hop y multi-hop sobre el corpus legal (T2 0.89, T3 0.93).
- No soporta vision, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Prototipado de asistentes legales con citas: el adaptador permite construir un agente que busca en el US Code, lee secciones y responde citando la fuente, util como base para demos de RAG legal verificable.
- Investigacion sobre agentes de tamano reducido: sirve para estudiar el limite inferior de parametros necesario para tool calling fiable y abstencion calibrada en dominios especializados.
- Evaluacion de pipelines RAG agenticos: el repositorio incluye `scripts/eval_lora.py`, lo que permite reproducir la evaluacion determinista y comparar variantes del entorno.
- Clasificacion y enrutamiento de consultas legales: el modelo aprende a decidir entre buscar, leer o abstenerse, patron reutilizable en sistemas de triaje documental.
- Generacion de respuestas con trazabilidad: en entornos de compliance interno, el requisito de citar solo secciones leidas reduce el riesgo de citas inventadas frente a un LLM sin herramientas.
- Base para fine-tuning sobre otros codigos: la receta LoRA (rango 16, alpha 32, datos programaticos) es transferible a corpus normativos distintos con un entorno de herramientas equivalente.
- Docencia y experimentacion: al caber en una GPU de consumo, permite a estudiantes reproducir un agente legal completo sin infraestructura grande.

## Benchmarks y rendimiento

Resultados de la evaluacion principal (media sobre las tres semillas, metrica `success_recovered`, comprobaciones deterministas sin juez LLM, intervalo de confianza bootstrap al 95 % sobre unidades de split):

| Metrica | Valor |
|---|---|
| Puntuacion global (media T2-T5) [IC 95 %] | 0.732 [0.687, 0.772] |
| T1: formato y enrutamiento | 0.85 |
| T2: single-hop | 0.89 |
| T3: multi-hop | 0.93 |
| T4: excepciones | 0.26 |
| T5: abstencion | 0.84 |
| Soporte de cita | 0.99 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en benchmarks estandar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16 el modelo base de 1.000 millones de parametros ocupa aproximadamente 2 GB de pesos; con overhead de contexto y activaciones, entre 4 y 6 GB. En cuantizacion de 4 bits (si se aplica al base, no documentada en la model card) cabria en torno a 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 comodo (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, A100, H100). El adaptador LoRA anade un coste marginal minimo.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores en fp16 y en 4-6 GB con cuantizacion del base.
- Opciones de despliegue: transformers + PEFT (ruta oficial documentada), vLLM con soporte LoRA, TGI, llama.cpp/Ollama fusionando el adaptador en el base y convirtiendo a GGUF. El entorno agentico (indice de busqueda, tabla de secciones, prompt de sistema) debe implementarse aparte.
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste dominante en produccion sera el bucle agentico (varias llamadas por consulta), no la inferencia individual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket Counsel LoRA (este) | 1B (base) + LoRA r16 | 128k (base) | Agente RAG legal con citas y abstencion | Gemma Terms | Hugging Face (pesos LoRA) |
| google/gemma-3-1b-it (base) | 1B | 128k | Chat general, sin herramientas especializadas | Gemma Terms | Hugging Face |
| Llama 3.2 1B Instruct | 1B | 128k | Chat general, tool calling limitado | Llama 3.2 Community License | Hugging Face |
| Qwen2.5 1.5B Instruct | 1.5B | 32k | Chat general con tool calling | Apache 2.0 | Hugging Face |

No se dispone de comparaciones de rendimiento publicadas entre este adaptador y los modelos anteriores en las mismas tareas; la model card solo reporta resultados absolutos del propio adaptador.

## Limitaciones y advertencias

- Artefacto de investigacion: no es asesoramiento legal y no debe usarse para decisiones juridicas reales.
- Corpus limitado: solo titulos 15, 18 y 29 del US Code (release point 119-136); fuera de ese ambito el comportamiento no esta evaluado.
- Solo ingles; no hay soporte multilingue.
- Los items de evaluacion se construyen a partir de plantillas, lo que puede sobreestimar el rendimiento en preguntas reales parafraseadas.
- T4 (excepciones) es debil en todos los tamanos (0.26), lo que indica dificultad para manejar reglas con salvedades.
- Requiere el entorno exacto del estudio (prompt de sistema, cuatro herramientas, tabla de secciones e indice de busqueda); usarlo fuera de ese entorno degrada el comportamiento.
- Riesgo de alucinacion en citas si se modifica el protocolo de herramientas; el 0.99 de soporte de cita depende de las comprobaciones deterministas del entorno.
- Licencia Gemma Terms of Use con Prohibited Use Policy: revisar restricciones antes de uso comercial y cumplir los terminos de atribucion.
- Sesgos: no documentados en la model card; hereda los del modelo base, no evaluados en el estudio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rzoro/pocket-counsel-gemma-3-1b-it-lora
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/Rzoro/legal-rag-suite
- Codigo y script de evaluacion: https://github.com/m-np/pocket-counsel-release
- Paper (enlace arXiv pendiente de publicacion segun la model card): no disponible
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
