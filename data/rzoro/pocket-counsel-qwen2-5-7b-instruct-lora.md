# Rzoro/pocket-counsel-qwen2.5-7b-instruct-lora

## Resumen

Pocket Counsel es un adaptador LoRA que ajusta Qwen2.5-7B-Instruct para ejecutar un bucle de recuperacion agentica sobre el Codigo de los Estados Unidos (US Code). Lo desarrolla Rzoro (Mandar Narendra Parab) como artefacto de investigacion dentro del estudio "Pocket Counsel: How Small Can a Statute-Citing Agent Be?", cuyo objetivo es medir hasta que punto un modelo pequeno puede citar estatutos de forma fiable y abstenerse cuando no dispone de evidencia suficiente.

El adaptador no es un modelo juridico generalista: espera un entorno de agente concreto con un system prompt especifico, cuatro herramientas (`search`, `read_section`, `answer_with_citations`, `abstain`), una tabla de secciones y un indice de busqueda. El modelo base es Qwen2.5-7B-Instruct (7.000 millones de parametros, transformer denso, contexto de 32.768 tokens segun la model card del base), y el adaptador ocupa 0,5 GB en el repositorio.

Su relevancia radica en que demuestra que un modelo de 7B con LoRA puede alcanzar una puntuacion media de 0,833 en tareas de recuperacion y citacion de estatutos, con un 1,00 en soporte de citas y abstencion, aunque con un rendimiento muy debil en preguntas sobre excepciones (0,46). Es un punto de partida util para quien quiera replicar agentes de RAG juridico de bajo coste, no un producto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32) sobre Qwen2.5-7B-Instruct (transformer denso decoder-only) |
| Parametros totales | 7.000 millones (modelo base); adaptador LoRA de 0,5 GB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-7B-Instruct; no se especifica en la model card del adaptador) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen2.5) |
| Idiomas soportados | en (solo ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT) |
| Modulos adaptados | proyecciones de atencion y MLP (detalle en cada `adapter_config.json`) |
| Revision del modelo base | `a09a35458c702b33eeacc393d103063234e8bc28` |
| Semillas incluidas | s0, s1, s2 (una carpeta por semilla) |
| Dataset de entrenamiento | Rzoro/legal-rag-suite |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.000 millones de parametros. El ajuste es un LoRA de rank 16 y alpha 32 sobre las proyecciones de atencion y MLP, con un learning rate de 2e-04 elegido por modelo sobre el conjunto de desarrollo y parada temprana por perdida de validacion. Se entrenaron tres semillas (s0, s1, s2) que comparten datos, receta y learning rate; la mejor epoca varia entre 1 y 3 segun la semilla.

Los datos de entrenamiento son exclusivamente trayectorias doradas generadas de forma programatica, sin salidas de modelos propietarios, lo que evita dependencias de destilacion. El corpus cubre los titulos 15, 18 y 29 del US Code (release point 119-136 de la OLRC). El entrenamiento ensena al modelo a operar un bucle agentico: buscar, leer secciones, responder con citas a las secciones leidas o abstenerse. No se documenta en la model card el uso de RLHF o DPO; el ajuste es supervisado sobre trayectorias.

## Capacidades

- Generacion de texto y razonamiento multi-paso dentro de un bucle agentico de recuperacion.
- Tool calling con cuatro herramientas fijas: `search`, `read_section`, `answer_with_citations` y `abstain`.
- Citacion determinista de secciones del US Code leidas durante la conversacion.
- Abtencion explicita cuando la evidencia recuperada no permite responder (T5 = 0,94).
- Razonamiento multi-hop sobre estatutos (T3 = 1,00 en el conjunto de test principal).
- Routing y formato correctos de las llamadas a herramientas (T1 = 0,88).
- Solo ingles; no se declaran capacidades multilingues, de vision ni de audio.

## Casos de uso

- Prototipado de asistentes juridicos de bajo coste: el adaptador permite montar un agente que busca y cita secciones del US Code con un modelo de 7B, reduciendo el coste frente a modelos frontera en fase de experimentacion.
- Investigacion sobre RAG agentico: sirve como baseline reproducible para estudiar bucles de recuperacion con abtencion, ya que incluye tres semillas y un script de evaluacion publico.
- Evaluacion de fiabilidad en citas: util para medir la tasa de soporte de citas (1,00 en el test) en pipelines donde la trazabilidad de la fuente es critica.
- Docencia y divulgacion: ejemplo didactico de como ajustar un LoRA para forzar un protocolo de herramientas y abtencion en un dominio regulado.
- Generacion de conjuntos de evaluacion: el entorno y las herramientas permiten construir items de test con comprobaciones deterministas, sin juez LLM.
- Comparativa de tamanos de modelo: el estudio asociado permite contrastar el rendimiento de distintos tamanos bajo la misma receta, util para decidir el punto de equilibrio coste/calidad.
- No se recomienda su uso como asesoramiento juridico real; cualquier despliegue en produccion exigiria validacion humana y ampliacion del corpus.

## Benchmarks y rendimiento

Resultados del test principal, media sobre las tres semillas. Metrica primaria `success_recovered`, con comprobaciones deterministas (sin juez LLM). Intervalo de confianza del 95 % por bootstrap agrupado sobre unidades de split.

| Metrica | Puntuacion [IC 95 %] |
|---|---|
| Score medio (T2-T5) | 0,833 [0,777, 0,874] |
| T1 (formato y routing) | 0,88 |
| T2 (single-hop) | 0,94 |
| T3 (multi-hop) | 1,00 |
| T4 (excepciones) | 0,46 |
| T5 (abtencion) | 0,94 |
| Soporte de citas | 1,00 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade 0,5 GB; el modelo base en fp16 requiere aproximadamente 14-15 GB, en 8 bits unos 8 GB y en 4 bits unos 5-6 GB.
- GPU recomendadas: A100 40 GB o H100 para fp16 con contexto largo; RTX 4090 (24 GB) para fp16 o 8 bits; RTX 3090/4080 para cuantizacion 4-8 bits.
- Cabe en GPU de consumo: si, con cuantizacion (RTX 3060 12 GB en 4 bits, RTX 4090 en fp16).
- Opciones de despliegue: transformers + peft (referencia oficial), vLLM con soporte de adaptadores LoRA, TGI, llama.cpp/Ollama fusionando el adaptador en el base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket Counsel (este) | 7B + LoRA | 32.768 (base) | Agente RAG juridico con citas y abtencion | apache-2.0 | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct (base) | 7B | 32.768 | Instruccion generalista | apache-2.0 | Hugging Face |
| Modelos juridicos especializados de 7B | 7B | variable | Ajuste supervisado sobre corpus legal | variable | no disponible en la informacion |

La comparativa con alternativas juridicas concretas no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el modelo base sin adaptar.

## Limitaciones y advertencias

- Corpus limitado a tres titulos del US Code (15, 18 y 29); no cubre el resto del ordenamiento estadounidense ni otras jurisdicciones.
- Solo ingles; no hay soporte multilingue declarado.
- Los items de evaluacion se construyen a partir de plantillas, lo que puede sobreestimar el rendimiento en preguntas reales parafraseadas.
- Las preguntas sobre excepciones (T4) son debiles en todos los tamanos (0,46); no debe confiarse en el modelo para matices normativos.
- Riesgo de alucinacion fuera del entorno previsto: el adaptador espera un system prompt, herramientas, tabla de secciones e indice de busqueda concretos; usarlo fuera de ese entorno degrada la fiabilidad.
- Es un artefacto de investigacion, no asesoramiento juridico; no debe usarse para decisiones legales reales.
- Licencia Apache 2.0 heredada del base, lo que permite uso comercial, pero la responsabilidad sobre el uso recae en el integrador.
- Sin descargas ni validacion externa en el momento de la ficha (0 descargas, 0 likes), por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rzoro/pocket-counsel-qwen2.5-7b-instruct-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Rzoro/legal-rag-suite
- Repositorio de codigo y evaluacion: https://github.com/m-np/pocket-counsel-release
- Script de evaluacion: `scripts/eval_lora.py` dentro del repositorio anterior
- Paper: Mandar Narendra Parab, "Pocket Counsel: How Small Can a Statute-Citing Agent Be?" (enlace arXiv pendiente de publicacion segun la model card)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
