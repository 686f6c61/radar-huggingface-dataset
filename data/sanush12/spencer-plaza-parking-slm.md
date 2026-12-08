# sanush12/spencer-plaza-parking-slm

## Resumen

Spencer Plaza Smart Parking Assistant es un modelo de lenguaje pequeno (SLM) afinado a partir de Qwen2.5-0.5B-Instruct por el usuario sanush12. Su proposito es muy concreto: responder preguntas sobre el aparcamiento del centro comercial Spencer Plaza (Chennai, India), incluyendo disponibilidad de plazas, tarifas, horarios, puertas de acceso y plantas. No es un modelo de proposito general, sino un asistente de dominio cerrado entrenado para un caso de uso especifico.

El modelo parte de la arquitectura transformer decoder-only de Qwen2.5-0.5B-Instruct, con 494.032.768 parametros totales segun los pesos en safetensors, y hereda la ventana de contexto de la familia Qwen2.5 (32.768 tokens en el modelo base, aunque la model card no lo explicita para este fine-tune). El entrenamiento se realizo sobre 694 ejemplos, una cantidad muy reducida que sugiere un ajuste ligero orientado a memorizar hechos fijos y a interpretar un bloque de estado en vivo inyectado en el prompt.

Su relevancia es acotada pero ilustrativa: demuestra como un modelo de menos de 500 millones de parametros puede especializarse en una tarea de atencion al cliente con datos estructurados (aforo en tiempo real) y conocimiento estatico (tarifas, horarios). Es un ejemplo de SLM desplegable en hardware modesto para dominios verticales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune de Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-0.5B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar, sin mezcla de expertos ni mecanismos hibridos. No se documentan cambios en la arquitectura respecto al modelo base; el ajuste se limita a los pesos mediante entrenamiento supervisado sobre un conjunto de datos propio. La model card no especifica hiperparametros, epochs, tasa de aprendizaje ni si se aplicaron tecnicas como LoRA, QLoRA o ajuste completo.

Los datos de entrenamiento constan de 694 ejemplos que combinan 90 pares pregunta-respuesta estaticos con tres formulaciones alternativas cada uno, preguntas que dependen de un bloque LIVE STATUS inyectado en el prompt y prompts con multiples preguntas encadenadas. Los hechos fijos (tarifas, horarios, puertas, plantas) se aprenden durante el entrenamiento, mientras que los recuentos de plazas libres se proporcionan en tiempo de inferencia dentro del prompt. La model card indica que se usan valores de muestra para capacidad y tarifas, lo que implica que las cifras no son necesariamente reales. No se menciona RLHF, DPO ni ninguna fase de alineacion adicional.

## Capacidades

- Consulta de disponibilidad de aparcamiento para coches a partir del bloque LIVE STATUS incluido en el prompt.
- Localizacion de plazas libres para vehiculos de dos ruedas.
- Respuesta sobre tarifas, horarios, puertas de acceso y plantas del aparcamiento.
- Manejo de prompts con multiples preguntas en una sola interaccion.
- Generacion de texto conversacional en ingles dentro del dominio del aparcamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso fuera del dominio.
- No se documenta modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Atencion al cliente en el propio aparcamiento: el modelo responde a conductores sobre plazas libres, tarifas y horarios usando el bloque LIVE STATUS actualizado por el sistema de sensores, lo que permite integrarlo en totems o apps moviles sin depender de un LLM de gran tamano.
- Chatbot web del centro comercial: al ser un modelo de 0,5B parametros, puede servirse en CPU o en una GPU consumer con latencia baja para responder preguntas frecuentes sobre el aparcamiento sin coste de API externa.
- Integracion en sistemas de gestion de aforo: el modelo traduce recuentos numericos del bloque LIVE STATUS a respuestas en lenguaje natural, lo que facilita la comunicacion con el usuario final.
- Asistente de voz embebido: por su tamano reducido, puede desplegarse en dispositivos de borde (Raspberry Pi, mini-PC) para contestar preguntas de horarios y puertas sin conexion a la nube.
- Soporte multi-pregunta en mostrador: un operador puede consultar varias cuestiones a la vez (tarifas de coche y moto, horario de cierre, puerta recomendada) y recibir una respuesta consolidada.
- Prototipo de dominio vertical: sirve como plantilla para crear asistentes de aparcamiento en otros recintos sustituyendo los 694 ejemplos por datos del nuevo emplazamiento y manteniendo el mismo esquema de LIVE STATUS.
- Pruebas de concepto de SLM en produccion: util para evaluar el coste y la calidad de un modelo de menos de 500M parametros frente a alternativas mayores en tareas de FAQ con datos estructurados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB para los pesos (494M parametros x 2 bytes) mas overhead de activaciones y cache KV, en torno a 1,5-2 GB en total.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,5-0,7 GB de pesos; en 4 bits, en torno a 0,3-0,4 GB, aunque el autor no publica variantes GGUF ni cuantizadas.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4060 o superior ejecuta el modelo con holgura. Tambien cabe en GPUs de gama baja como GTX 1650 o en iGPU con suficiente memoria compartida.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers con PyTorch, vLLM, llama.cpp u Ollama si se generan pesos GGUF (no publicados por el autor), TGI. El formato safetensors es compatible con transformers y vLLM de forma directa.
- Latencia y throughput estimados: no disponibles. Por el tamano, se espera una latencia de decenas de milisegundos por token en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| sanush12/spencer-plaza-parking-slm | 494M | no disponible (base 32.768) | apache-2.0 | Fine-tune vertical de aparcamiento | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | 32.768 | apache-2.0 | Modelo general instruction-tuned | Hugging Face, ampliamente usado |
| TinyLlama-1.1B-Chat | 1,1B | 2.048 | apache-2.0 | Modelo general chat | Hugging Face, muy usado |
| SmolLM2-360M-Instruct | 360M | 8.192 | apache-2.0 | Modelo general instruction-tuned | Hugging Face, muy usado |

La comparativa es orientativa: el modelo de sanush12 esta especializado en un dominio cerrado y no compite en capacidades generales con los modelos base citados. Su ventaja es la respuesta ajustada al contexto del aparcamiento de Spencer Plaza; su desventaja es la falta de benchmarks, de variantes cuantizadas y de datos objetivos de calidad.

## Limitaciones y advertencias

- Entrenado unicamente en ingles; no soporta castellano ni otros idiomas de forma fiable.
- Dominio cerrado: fuera del aparcamiento de Spencer Plaza, el modelo probablemente responde con conocimiento generico heredado de Qwen2.5-0.5B-Instruct o alucina.
- Dataset de entrenamiento muy pequeno (694 ejemplos), lo que aumenta el riesgo de sobreajuste y de respuestas fragiles ante formulaciones no vistas.
- La model card indica que se usan valores de muestra para capacidad y tarifas; las cifras pueden no corresponder a la realidad del aparcamiento.
- Dependencia del bloque LIVE STATUS: si el prompt no incluye el estado en vivo, las respuestas sobre disponibilidad de plazas careceran de base.
- Riesgo de alucinacion en preguntas fuera del conjunto de hechos fijos (tarifas, horarios, puertas, plantas) o ante combinaciones no contempladas.
- No se publican benchmarks, evaluaciones ni tasas de error, por lo que la calidad real en produccion es desconocida.
- Licencia apache-2.0 permite uso comercial, pero el modelo hereda los sesgos y limitaciones del Qwen2.5-0.5B-Instruct subyacente.
- Sin variantes GGUF ni cuantizadas publicadas; el despliegue en CPU requiere convertir los pesos manualmente.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/sanush12/spencer-plaza-parking-slm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
