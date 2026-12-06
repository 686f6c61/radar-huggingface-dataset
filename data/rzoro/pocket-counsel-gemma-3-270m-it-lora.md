# Rzoro/pocket-counsel-gemma-3-270m-it-lora

## Resumen

Pocket Counsel es un conjunto de adaptadores LoRA (PEFT) que especializan el modelo base google/gemma-3-270m-it para ejecutar un bucle de recuperacion agentica sobre el codigo legal de Estados Unidos (US Code). El autor es Rzoro y el trabajo se enmarca en el estudio "Pocket Counsel: How Small Can a Statute-Citing Agent Be?", de Mandar Narendra Parab. El adaptador ensena al modelo a buscar en el US Code, leer secciones concretas y responder con citas a las secciones consultadas, o bien abstenerse cuando no puede fundamentar la respuesta.

El modelo base es Gemma 3 de 270 millones de parametros en su variante instruction-tuned, un transformer denso de Google. El adaptador anade un rango LoRA de 16 sobre las proyecciones de atencion y MLP, con el objetivo de demostrar que un agente capaz de citar estatutos puede funcionar con un modelo de menos de 300 millones de parametros si se le entrena con trayectorias doradas programaticas y un entorno de herramientas bien definido.

Es relevante ahora porque aborda el problema de la fiabilidad en sistemas RAG legales: el modelo no solo genera texto, sino que ejecuta un ciclo search-read-answer con cuatro herramientas (`search`, `read_section`, `answer_with_citations`, `abstain`) y se evalua con comprobaciones deterministas, sin juez LLM. Se publican tres adaptadores (semillas 0, 1 y 2) para reproducibilidad. Es un artefacto de investigacion, no un producto de asesoramiento legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Gemma 3 |
| Parametros totales | 270M (modelo base); adaptadores LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3 270M) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-3-270m-it (revision `ac82b4e82054`), un transformer denso instruction-tuned. Los LoRA tienen rango 16, alpha 32, y se aplican sobre las proyecciones de atencion y MLP; los modulos exactos figuran en cada `adapter_config.json`. Se publican tres adaptadores (semillas 0, 1 y 2) que comparten datos, receta y tasa de aprendizaje, diferenciandose solo en la semilla aleatoria. La tasa de aprendizaje fue de 1e-04 y la mejor epoca vario entre 1 y 2 segun la semilla.

El entrenamiento se realizo exclusivamente sobre trayectorias doradas programaticas (sin salidas de modelos propietarios), usando el dataset Rzoro/legal-rag-suite. El corpus de entrenamiento y prueba son los titulos 15, 18 y 29 del US Code (release point 119-136 de la OLRC). La parada temprana se baso en la perdida de validacion. La innovacion tecnica principal no esta en la arquitectura, sino en el diseno del entorno agentico: cuatro herramientas, una tabla de secciones y un indice de busqueda que el adaptador espera encontrar en tiempo de inferencia.

## Capacidades

- Generacion de texto orientada a dominio legal estadounidense.
- Bucle de recuperacion agentica multi-paso: busqueda, lectura de secciones y respuesta con citas.
- Uso de herramientas (tool calling) limitado a las cuatro herramientas del entorno: `search`, `read_section`, `answer_with_citations`, `abstain`.
- Razonamiento de un solo salto (single-hop) y multi-salto (multi-hop) sobre el corpus.
- Capacidad de abstenerse cuando no puede fundamentar una respuesta (abstention).
- Formato y enrutamiento (format and routing) para decidir que herramienta invocar.
- Soporte de citas a secciones leidas (citation support).
- Capacidades multilingues: solo ingles.
- No dispone de vision ni audio en este adaptador (aunque el modelo base Gemma 3 podria tener vision; no se documenta aqui).

## Casos de uso

- Investigacion sobre agentes legales de bajo coste: permite estudiar como se comporta un agente de 270M parametros en tareas de citacion de estatutos, sirviendo como linea base para comparar con modelos mayores.
- Evaluacion de fiabilidad RAG: el bucle search-read-answer con abstencion permite medir tasas de alucinacion y de abstención correcta en un dominio acotado.
- Prototipado de asistentes de consulta normativa: en un entorno controlado con el indice del US Code, el adaptador puede responder preguntas sobre los titulos 15, 18 y 29 con citas verificables.
- Docencia y experimentacion con PEFT: los tres adaptadores con semillas distintas permiten reproducir el efecto de la semilla en el rendimiento de un agente pequeno.
- Generacion de trayectorias de entrenamiento: el entorno y el script de evaluacion (`scripts/eval_lora.py`) permiten generar datos para entrenar modelos mayores.
- Pruebas de integracion de tool calling en pipelines de agentes: el adaptador sirve para validar el bucle de herramientas en un entorno de desarrollo antes de escalar a modelos mayores.
- Analisis de errores en tareas de excepciones legales: la tarea T4 (excepciones) es especialmente dificil y util para estudiar los limites de modelos pequenos.

## Benchmarks y rendimiento

Resultados en el test principal, media sobre las tres semillas. Metrica primaria: `success_recovered`, con comprobaciones deterministas (sin juez LLM). La puntuacion global es la media de las tareas T2 a T5; el intervalo es un bootstrap por clusters al 95%.

| Score [IC 95%] | T1 | T2 | T3 | T4 | T5 | Soporte de citas |
|---|---|---|---|---|---|---|
| 0.640 [0.548, 0.721] | 0.91 | 0.74 | 0.83 | 0.23 | 0.75 | 0.96 |

T1: formato y enrutamiento; T2: single-hop; T3: multi-hop; T4: excepciones; T5: abstencion.

No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 270M parametros ocupa aproximadamente 0,5 GB en fp16; con los adaptadores LoRA el consumo adicional es minimo. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. Tambien puede ejecutarse en CPU para pruebas.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en iGPU con suficiente memoria.
- Opciones de despliegue: transformers + peft (metodo documentado), y potencialmente llama.cpp u Ollama si se fusionan los adaptadores con el modelo base y se convierten a GGUF (no documentado por el autor). vLLM y TGI no estan documentados para este adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket Counsel (este) | 270M + LoRA r16 | no disponible | Agente RAG legal con citas | Gemma Terms | Hugging Face |
| google/gemma-3-270m-it | 270M | no disponible | Modelo base instruction-tuned | Gemma Terms | Hugging Face |
| Modelos legales especializados de mayor tamano | no disponible | no disponible | RAG legal | variable | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion, no asesoramiento legal. No debe usarse para ninguna cuestion legal real.
- Entrenado y evaluado solo sobre los titulos 15, 18 y 29 del US Code (release point 119-136); no generaliza a otros corpus ni jurisdicciones.
- Solo ingles.
- Los items de evaluacion se construyeron a partir de plantillas, lo que puede inflar el rendimiento respecto a preguntas reales parafraseadas.
- Las tareas de excepciones (T4) y las preguntas parafraseadas siguen siendo dificiles para todos los tamanos; el score de T4 es 0.23.
- Requiere el entorno exacto del estudio (system prompt, cuatro herramientas, tabla de secciones e indice de busqueda); sin el, el adaptador no funciona como se espera.
- Riesgo de alucinacion en citas si el indice o la tabla de secciones no coinciden con los usados en entrenamiento.
- Licencia Gemma Terms of Use con Gemma Prohibited Use Policy; el uso comercial esta sujeto a dichos terminos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente por parte de la comunidad.
- El paper asociado aun no tiene enlace de arXiv en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Rzoro/pocket-counsel-gemma-3-270m-it-lora
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset: https://huggingface.co/datasets/Rzoro/legal-rag-suite
- Repositorio de codigo y evaluacion: https://github.com/m-np/pocket-counsel-release
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
