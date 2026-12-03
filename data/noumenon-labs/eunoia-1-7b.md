# noumenon-labs/eunoia-1.7b

## Resumen

Eunoia es un modelo de lenguaje conversacional de 1.728 millones de parametros desarrollado por Noumenon Labs, un laboratorio que ya habia publicado anteriormente los modelos Morrow y Willow. Se trata de un ajuste fino (fine-tuning) del modelo base LiquidAI/LFM3-1.7B, y su proposito declarado no es competir en tareas tecnicas o de razonamiento complejo, sino optimizar la calidad de la conversacion: el flujo de las respuestas, la expresion de las ideas y el desarrollo natural del dialogo.

El modelo se presenta explicitamente como una alternativa de alcance limitado. La model card reconoce que puede manejar instrucciones simples, responder preguntas y asistir en tareas cotidianas, pero insiste en que estas capacidades son secundarias frente a su objetivo principal: la conversacion. Esta orientacion lo diferencia de la mayoria de modelos pequenos, que priorizan benchmarks de razonamiento o generacion de codigo.

Con 1.7 mil millones de parametros y pesos en formato safetensors, Eunoia es un modelo ligero, adecuado para despliegues con recursos limitados y aplicaciones interactivas como asistentes de voz. Su entrenamiento combina salidas de modelos de lenguaje con datos de escritura curada, y su licencia es de tipo "other", lo que exige revisar los terminos concretos antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basado en LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.728.801.536 (aproximadamente 1.7B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de uso emplea float16) |
| Idiomas soportados | ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3.5 GB |
| Pipeline | text-generation |
| Etiquetas | conversational, behavior-tuning, text-generation, custom_code |

## Arquitectura y entrenamiento

Eunoia parte del modelo LiquidAI/LFM3-1.7B, un transformer de aproximadamente 1.7 mil millones de parametros. La model card no detalla la arquitectura interna del modelo base ni confirma si incorpora innovaciones propias de la familia LFM3, por lo que los detalles estructurales mas alla del tamano y la familia de origen no estan disponibles en la informacion proporcionada.

En cuanto al entrenamiento, el autor indica que se desarrollo mediante una mezcla de salidas de modelos de lenguaje y datos de escritura curada, con un enfasis declarado en "behavior-tuning": ajustar como el modelo usa el lenguaje mas que en maximizar el rendimiento en tareas. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Un detalle operativo relevante es que la model card exige desactivar la cache KV durante la generacion (`use_cache=False`), algo poco habitual que puede afectar al rendimiento en inferencia con secuencias largas. Tambien recomienda no aplicar penalizacion por repeticion (valor 1.0) y ajustar la temperatura como principal palanca de estilo de respuesta.

## Capacidades

- Generacion de texto conversacional con enfasis en fluidez, expresividad y desarrollo natural del dialogo.
- Respuesta a preguntas generales e instrucciones simples.
- Asistencia en tareas cotidianas y escritura (incluida escritura tecnica y creativa segun la model card).
- Conversaciones multi-turno orientadas a aplicaciones interactivas.
- Uso previsto en asistentes de voz y experiencias de lenguaje interactivas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card descarta el razonamiento complejo como objetivo.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistentes conversacionales de proposito general: el modelo esta afinado especificamente para mantener dialogos naturales, por lo que encaja en chatbots donde la calidad de la conversacion prima sobre la precision tecnica.
- Asistentes de voz: la model card menciona explicitamente las experiencias orientadas a voz como uso previsto; su tamano de 1.7B permite latencias bajas en hardware modesto.
- Prototipado rapido de productos conversacionales: al ser un modelo pequeno con pesos safetensors y carga directa en Transformers, sirve para validar ideas de producto sin infraestructura pesada.
- Escritura asistida y creativa: la model card sugiere probarlo en escritura tecnica y creativa, donde su enfasis en el estilo de expresion puede aportar valor.
- Educacion y practica de conversacion en ingles: su orientacion a dialogos naturales lo hace util para tutores conversacionales o simulaciones de entrevista, siempre con verificacion humana.
- Generacion de variantes de texto con control de estilo: la sensibilidad a la temperatura documentada permite generar respuestas mas sobrias o mas exploratorias segun el caso, util en pruebas A/B de tono.
- Companeros conversacionales o entretenimiento: por su foco en la expresion y el flujo del dialogo, puede emplearse en experiencias de narrativa interactiva o personajes conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion estandar, y el autor declara explicitamente que el modelo no esta orientado a rendimiento tecnico ni a razonamiento complejo.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 3.5 GB solo para los pesos (1.73B parametros x 2 bytes), mas overhead de activaciones y tokenizador.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1.8-2 GB; en 4 bits, alrededor de 1-1.2 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM deberia poder ejecutar el modelo en fp16; una RTX 3060, RTX 4060 o superior es suficiente. Para despliegue en servidor, A100 o H100 no son necesarias por tamano, aunque permitirian mayor throughput por batching.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6-8 GB de VRAM en fp16, y en tarjetas de 4 GB con cuantizacion.
- Opciones de despliegue: Hugging Face Transformers es la via documentada por el autor. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible; la exigencia de desactivar la cache KV puede limitar la compatibilidad con algunos motores de inferencia optimizados.
- Latencia y throughput: no disponibles. La desactivacion de la cache KV implica recalcular el contexto en cada paso, lo que reduce el throughput en conversaciones largas en comparacion con modelos que la emplean.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Eunoia (noumenon-labs) | 1.7B | no disponible | en | other | Conversacion y estilo |
| LiquidAI/LFM3-1.7B (modelo base) | 1.7B | no disponible | no disponible | no disponible | Modelo base de proposito general |
| Modelos pequenos conversacionales de 1-2B | 1-2B | variable | variable | variable | no disponible |

La informacion proporcionada no incluye datos de rendimiento que permitan una comparacion cuantitativa con alternativas. El unico punto de referencia directo es el modelo base LiquidAI/LFM3-1.7B, del que Eunoia es un ajuste fino orientado a conversacion; no se dispone de cifras que indiquen cuanto mejora o empeora respecto a el en tareas estandar.

## Limitaciones y advertencias

- Razonamiento complejo limitado: el propio autor advierte que el modelo puede tener dificultades con razonamiento detallado, tareas tecnicas y precision factual.
- Riesgo de alucinacion: la model card reconoce que puede producir informacion inexacta y que sus salidas requieren verificacion.
- Perdida de contexto: se advierte explicitamente de que puede perder el hilo de la conversacion.
- Solo ingles: el modelo esta etiquetado unicamente para el idioma ingles, sin soporte multilingue declarado.
- Licencia "other": no es una licencia estandar de codigo abierto; es imprescindible revisar los terminos concretos antes de cualquier uso comercial o redistribucion.
- Cache KV desactivada obligatoriamente: incumplir esta indicacion puede degradar la calidad o el comportamiento del modelo, y ademas penaliza el rendimiento en contextos largos.
- Penalizacion por repeticion desaconsejada: su uso puede alterar la fluidez natural para la que fue afinado.
- Sensibilidad a la temperatura: el estilo de respuesta cambia notablemente con este parametro, lo que exige calibracion por caso de uso.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento que respalde decisiones de produccion.
- Modelo de nicho con pocas descargas (400) y sin likes: comunidad reducida y escasa validacion externa.
- Posible desajuste de identificador: el ejemplo de la model card usa el identificador "noumenon-labs/Eunoia-v1", distinto del ID del repositorio "noumenon-labs/eunoia-1.7b"; conviene verificar cual carga correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noumenon-labs/eunoia-1.7b
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio de Noumenon Labs en Hugging Face: https://huggingface.co/noumenon-labs
