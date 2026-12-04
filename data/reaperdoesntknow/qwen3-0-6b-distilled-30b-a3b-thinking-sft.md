# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT

## Resumen

Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT es un modelo de lenguaje causal de 0,6 mil millones de parametros publicado por el usuario reaperdoesntknow bajo el sello de Convergent Intelligence LLC (Research Division). Se construye sobre Qwen/Qwen3-0.6B mediante un pipeline de dos etapas: primero una destilacion de conocimiento desde el profesor Qwen3-30B-A3B-Thinking-2507 (MoE de 30B totales y unos 3B activos) para transferir estructura de razonamiento, y despues un ajuste supervisado (SFT) sobre datos de instrucciones legales. El resultado es un modelo compacto que cabe en menos de 500 MB cuantizado y puede ejecutarse en un telefono.

El interes del modelo es metodologico: invierte el orden habitual (primero ensenar a razonar, luego sobre que razonar) y demuestra que la destilacion desde un profesor con modo "thinking" transfiere trazas de deliberacion mas ricas que un profesor Instruct, algo relevante cuando el estudiante solo dispone de 0,6B de parametros. La ventana de contexto de entrenamiento es de solo 1024 tokens, lo que limita su uso a tareas cortas.

Es un modelo de nicho, orientado a razonamiento STEM (fisica, matematicas, ingenieria, biologia) y a instrucciones legales basicas, con licencia Apache 2.0 y disponibilidad publica en Hugging Face. Su relevancia actual radica en el ecosistema de modelos de borde (edge) y en la exploracion de tecnicas de destilacion eficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (causal LM, RoPE, GQA) |
| Parametros totales | 751.632.384 (0,6B nominal) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible en la model card; el autor indica menos de 500 MB cuantizado |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-0.6B: un transformer causal denso con embeddings rotatorios (RoPE) y atencion con query grouping (GQA). El entrenamiento se divide en dos etapas. En la etapa 1 se destila desde Qwen3-30B-A3B-Thinking-2507 sobre 6.122 muestras de chain-of-thought STEM repartidas en 12 dominios (fisica con 2.254 muestras, algebra lineal con 667, ecuaciones diferenciales con 636, electromagnetismo con 580, matematicas con 576, ingenieria con 574, mecanica clasica con 343, mecanica teorica con 307, calculo avanzado con 268, fisica moderna con 177, fisiologia con 114 y biologia molecular con 71), todas provenientes del usuario 0xZee, con semilla 42 y split 95/5. La funcion de perdida combina una entropia cruzada ponderada por prueba (55 %, con peso 2,5x sobre tokens de derivacion que decae a 1,5x) y una divergencia KL de destilacion (45 %, temperatura T=2.0 escalada por T²). Se entrena 1 epoca con batch efectivo 8, learning rate 1,5e-5 a 1e-6 con decaimiento coseno y precision bf16.

La etapa 2 aplica SFT sobre Alignment-Lab-AI/Lawyer-Instruct con el SFTTrainer de TRL: 1 epoca, batch efectivo 8, learning rate 5e-6 (mas bajo para preservar el backbone), gradient checkpointing y bf16. La tesis del autor es que el razonamiento juridico es estructuralmente isomorfo al matematico (identificacion de premisas, encadenamiento logico, manejo de excepciones), de modo que el modelo reutiliza la estructura aprendida en lugar de memorizar plantillas legales. El formato de entrenamiento usa etiquetas de instruccion y respuesta para la etapa 2 y un formato de problema, prueba y respuesta final para la etapa 1.

## Capacidades

- Generacion de texto y razonamiento encadenado (chain-of-thought) en dominios STEM: fisica, matematicas, algebra lineal, ecuaciones diferenciales, electromagnetismo, mecanica, calculo e ingenieria.
- Razonamiento cientifico basico en biologia (fisiologia y biologia molecular).
- Respuesta a instrucciones legales sencillas en formato instruction/response (diferencias entre delitos, conceptos juridicos generales).
- Generacion de derivaciones paso a paso con formato de prueba y respuesta final.
- Soporte de conversacion de un solo turno o multi-turno muy corto (contexto de 1024 tokens).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso con herramientas.
- Capacidad multilingue limitada al ingles.
- No dispone de vision, audio ni otras modalidades.

## Casos de uso

- Tutoria STEM de refuerzo en dispositivos de borde: el modelo puede generar derivaciones paso a paso de problemas de fisica o calculo en un telefono o Raspberry Pi, util para estudiantes sin conectividad, gracias a su tamano inferior a 500 MB cuantizado.
- Asistente educativo offline en aulas con hardware limitado: integrado en una aplicacion local, responde dudas de algebra lineal o mecanica clasica con explicaciones estructuradas sin depender de la nube.
- Primer filtro de clasificacion y explicacion de conceptos legales: para consultas sencillas sobre terminologia juridica en ingles, el modelo ofrece una respuesta inicial que un sistema mayor o un profesional puede revisar, aprovechando el SFT sobre Lawyer-Instruct.
- Generacion de borradores de derivaciones en cuadernos de laboratorio o documentacion tecnica: el modelo produce pasos intermedios explicitos que sirven como punto de partida para documentar calculos de ingenieria.
- Prototipado rapido de pipelines de destilacion: investigadores pueden usar este modelo como referencia reproducible de destilacion thinking-a-denso en entornos con una sola GPU consumer.
- Demostraciones y docencia sobre tecnicas de destilacion: sirve para ilustrar en clase como se transfiere estructura de razonamiento de un profesor MoE de 30B a un estudiante de 0,6B, con hiperparametros y perdidas documentados.
- Generacion de preguntas y ejercicios de repaso STEM: el modelo puede reformular problemas de fisica o matematicas en variantes con solucion, util para herramientas de autoaprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 1,5 GB (pesos de 751M parametros mas overhead de activaciones y cache KV).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,8-1 GB; en 4 bits, menos de 500 MB segun el autor.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU y en GPUs integradas.
- Cabe holgadamente en GPU consumer y en dispositivos moviles con cuantizacion agresiva.
- Opciones de despliegue: transformers (referencia oficial), llama.cpp y Ollama para cuantizaciones GGUF (previo conversion), vLLM y TGI para servicio con la etiqueta text-generation-inference del repo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera inferencia interactiva en CPU moderna y muy rapida en GPU consumer, aunque la ventana de 1024 tokens limita la longitud de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT | 0,6B | 1024 | Apache 2.0 | Destilacion thinking + SFT legal |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible en esta ficha | Apache 2.0 | Modelo base generalista |
| Qwen/Qwen3-30B-A3B-Thinking-2507 (profesor) | 30B totales / ~3B activos | no disponible en esta ficha | no disponible en esta ficha | MoE con razonamiento extendido |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Ventana de contexto de solo 1024 tokens, insuficiente para documentos largos, conversaciones extensas o analisis juridicos completos.
- Entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Riesgo elevado de alucinacion en dominios especializados (legal, medico, fisica avanzada) por el reducido numero de parametros y de muestras de entrenamiento.
- El SFT legal se basa en un unico dataset (Lawyer-Instruct) y una sola epoca; no constituye asesoramiento juridico y no debe usarse en produccion legal sin supervision humana.
- Sesgos no documentados: la model card no incluye analisis de sesgos, evaluaciones de seguridad ni filtros de contenido.
- El contexto de entrenamiento corto puede provocar degradacion rapida en generaciones largas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la calidad del modelo en tareas generales es limitada; se recomienda validacion exhaustiva antes de cualquier despliegue.
- El modelo no documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines automatizados que requieran invocacion de funciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Dataset legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Autor de los datasets STEM: https://huggingface.co/0xZee
- Web de Convergent Intelligence LLC: https://convergentintel.com
