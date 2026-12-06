# Rzoro/pocket-counsel-qwen2.5-1.5b-instruct-lora

## Resumen

Pocket Counsel LoRA es un conjunto de adaptadores LoRA de bajo rango que ajustan el modelo base Qwen/Qwen2.5-1.5B-Instruct para ejecutar un bucle de recuperacion agentico sobre el Codigo de los Estados Unidos. Lo desarrolla Rzoro como artefacto de investigacion derivado del estudio "Pocket Counsel: How Small Can a Statute-Citing Agent Be?", cuyo objetivo es medir hasta que punto un modelo pequeno puede citar estatutos de forma fiable y abstenerse cuando no encuentra respaldo.

El modelo no es un LLM autonomo, sino un adaptador PEFT que debe cargarse sobre el checkpoint concreto del modelo base (revision 989aa7980e4c). El adaptador ensena al modelo a usar cuatro herramientas (search, read_section, answer_with_citations y abstain) y a producir respuestas con citas a las secciones efectivamente leidas, o a abstenerse. Se publican tres adaptadores, uno por semilla de entrenamiento, con identica receta y tasa de aprendizaje.

Es relevante porque demuestra que un modelo de 1.500 millones de parametros, con contexto de 32.768 tokens en el base, puede alcanzar una puntuacion media de 0,785 en tareas de recuperacion legal con citas verificables mediante comprobaciones deterministas, sin juez LLM. El entrenamiento se limita a los titulos 15, 18 y 29 del US Code (release point 119-136) y solo en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptadores LoRA sobre proyecciones de atencion y MLP |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct); el adaptador LoRA anade un subconjunto de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la model card; el modelo base admite cuantizacion estandar (GGUF, AWQ, GPTQ) fuera del adaptador |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); requiere cargar el base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. Los adaptadores LoRA usan rango 16 y alpha 32 sobre las proyecciones de atencion y MLP (los modulos exactos figuran en cada adapter_config.json). Se publican tres carpetas (s0, s1, s2) que comparten datos, receta y tasa de aprendizaje de 1e-04, diferenciandose solo en la semilla aleatoria. La mejor epoca fue la 1 en los tres casos.

El entrenamiento se realizo exclusivamente sobre trayectorias doradas generadas de forma programatica, sin usar salidas de modelos propietarios. El dataset es Rzoro/legal-rag-suite, construido sobre los titulos 15, 18 y 29 del US Code (release point 119-136 de la OLRC). La tasa de aprendizaje se selecciono por modelo en el conjunto de desarrollo y el entrenamiento se detuvo de forma temprana segun la perdida de validacion. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Razonamiento agentico multi-paso sobre un corpus legal: busqueda, lectura de secciones y respuesta con citas.
- Uso de cuatro herramientas especificas: search, read_section, answer_with_citations y abstain.
- Generacion de respuestas con citas verificables a las secciones efectivamente leidas.
- Abstenccion explicita cuando no hay respaldo suficiente en el corpus (tarea T5).
- Resolucion de preguntas de un solo salto (T2) y multi-salto (T3) dentro del US Code.
- Manejo de excepciones legales (T4), aunque con rendimiento notablemente inferior.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Asistente de investigacion legal interna: el adaptador permite construir un agente que busca y lee secciones del US Code y responde con citas trazables, adecuado para prototipos de soporte a equipos juridicos que necesitan verificar la fuente de cada afirmacion.
- Evaluacion de pipelines RAG agenticos: sirve como banco de pruebas controlado para medir recuperacion, citacion y abstenccion con comprobaciones deterministas, sin depender de un juez LLM.
- Filtrado y triaje de consultas legales: el modelo puede decidir cuando abstenerse ante preguntas fuera del corpus (titulos 15, 18 y 29), lo que resulta util en sistemas de derivacion a revision humana.
- Educacion y formacion juridica: permite generar explicaciones con referencias a secciones concretas del US Code para materiales de estudio, siempre con supervision.
- Investigacion sobre modelos pequenos: su tamano de 1.500 millones y su receta reproducible (tres semillas documentadas) lo hacen idoneo para estudios de escalado y de robustez en tareas de citacion.
- Despliegue en hardware modesto: al partir de un base de 1.500 millones, puede ejecutarse en GPU de consumo para demos internas de agentes legales con tool calling.
- Benchmarking de abstenccion: util para comparar estrategias de calibracion y umbrales de abstenccion en dominios regulados.

## Benchmarks y rendimiento

Resultados de la prueba principal (media sobre las tres semillas), metrica success_recovered con comprobaciones deterministas:

| Metrica | Valor | Intervalo 95% |
|---|---|---|
| Puntuacion global (media T2-T5) | 0,785 | [0,740, 0,830] |
| T1 (formato y enrutamiento) | 0,88 | no disponible |
| T2 (un solo salto) | 0,89 | no disponible |
| T3 (multi-salto) | 1,00 | no disponible |
| T4 (excepciones) | 0,45 | no disponible |
| T5 (abstenccion) | 0,81 | no disponible |
| Soporte de citas | 1,00 | no disponible |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1.500 millones en fp16 ocupa aproximadamente 3 GB; en cuantizacion de 8 bits alrededor de 1,6 GB y en 4 bits cerca de 1 GB, mas el overhead del adaptador LoRA y del contexto.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput y contextos largos.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 y en 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers con peft (metodo documentado en la model card), vLLM o TGI fusionando el adaptador en el base, y llama.cpp/Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket Counsel LoRA (Qwen2.5-1.5B) | 1.500 M (base) + LoRA | 32.768 | Agente legal con citas sobre US Code | Apache 2.0 | Hugging Face (adaptador) |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 | Instruct generalista | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7.000 M | 32.768 | Instruct generalista | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1.200 M | 128.000 | Instruct generalista | Llama 3.2 Community License | Hugging Face |

Los datos de rendimiento de los modelos alternativos en las tareas T1-T5 no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion, no asesoramiento legal; no debe usarse para decisiones juridicas reales.
- Entrenado y evaluado solo sobre los titulos 15, 18 y 29 del US Code (release point 119-136), por lo que generaliza mal fuera de ese corpus.
- Solo ingles.
- Los items de evaluacion se construyen a partir de plantillas, lo que puede inflar el rendimiento respecto a preguntas reales parafraseadas.
- Las excepciones (T4) y las preguntas parafraseadas siguen siendo dificiles en todos los tamanos evaluados.
- Requiere el entorno del estudio (system prompt, cuatro herramientas, tabla de secciones e indice de busqueda); sin el, el adaptador no funciona como se documenta.
- Riesgo de alucinacion en citas si se usa fuera del entorno previsto, aunque la metrica de soporte de citas es 1,00 en el conjunto de prueba.
- No se documentan sesgos especificos; al derivar de Qwen2.5, hereda los sesgos del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre respuestas legales recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rzoro/pocket-counsel-qwen2.5-1.5b-instruct-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Rzoro/legal-rag-suite
- Repositorio de codigo y evaluacion: https://github.com/m-np/pocket-counsel-release
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper: Mandar Narendra Parab, "Pocket Counsel: How Small Can a Statute-Citing Agent Be?" (enlace arXiv pendiente de publicacion)
