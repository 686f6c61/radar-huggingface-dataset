# omarhatem33/TravelModel-Qwen3.5-0.8B-GGUF

## Resumen

TravelModel-Qwen3.5-0.8B es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario omarhatem33 para el proyecto cheaptrip.guru. Se trata de un asistente conversacional especializado en atracciones infantiles que funciona de forma totalmente offline en un telefono movil mediante llama.cpp, respondiendo unicamente a partir de tarjetas de locales recuperadas de una base de datos SQLite (RAG). El modelo esta disenado para rechazar lugares falsos o no verificados y para no inventar precios, horarios, direcciones ni telefonos.

El modelo cuenta con 752.393.024 parametros reales (segun safetensors) y se distribuye en formato GGUF cuantizado Q4_K_M (510 MB) junto con el adaptador LoRA en PEFT (43 MB). El repositorio completo ocupa 0,6 GB. Esta pensado para inferencia en dispositivo (on-device), con un enfoque de bajo coste computacional y latencia reducida en hardware movil.

Su relevancia actual radica en el nicho: demuestra que un modelo de menos de mil millones de parametros, ajustado con LoRA y combinado con RAG sobre una base de datos local, puede alcanzar un 99% de acierto en preguntas de test sobre locales no vistos, superando ampliamente tanto al modelo base como a una variante mayor de 2B en la misma tarea. Es un caso practico de destilacion de comportamiento mediante datos sinteticos y evaluacion especifica de alucinacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B); ajuste fino LoRA (PEFT) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptador LoRA en PEFT sin cuantizar |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, adaptador PEFT |
| Tamano del repo | 0,6 GB |
| Tamano del GGUF Q4_K_M | 510 MB |
| Tamano del adaptador | 43 MB |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Fecha de creacion | 2026-12-08 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5, y se ajusta mediante LoRA (Low-Rank Adaptation) sobre el mismo. El adaptador resultante se publica en formato PEFT y se ha fusionado/exportado a GGUF Q4_K_M para su uso con llama.cpp. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

El entrenamiento esta orientado a una tarea concreta: responder preguntas de padres sobre atracciones infantiles usando exclusivamente el contexto recuperado (tarjetas de locales de una base SQLite). El prompt del sistema instruye al modelo a responder solo desde el contexto, a declarar cuando no dispone de informacion verificada, a no adivinar precios, horarios, direcciones ni telefonos y a citar el identificador del local entre corchetes. Se recomienda usar la plantilla de chat con `enable_thinking=False` y temperatura 0. La evaluacion se realizo sobre 192 preguntas en ingles acerca de locales no vistos (held-out), midiendo acierto con redaccion de test, acierto con redaccion casual y tasa de alucinacion.

## Capacidades

- Generacion de texto conversacional en ingles orientada a preguntas y respuestas sobre atracciones infantiles.
- Respuesta fundamentada en contexto (RAG): responde solo a partir de las tarjetas de locales recuperadas.
- Rechazo de informacion no verificada: declara no disponer de datos cuando el contexto no contiene la respuesta.
- Citacion de fuentes mediante el identificador del local entre corchetes.
- No invencion de precios, horarios, direcciones ni numeros de telefono (comportamiento instruido y evaluado).
- Adaptacion al idioma de la pregunta segun el prompt del sistema (aunque el modelo esta entrenado principalmente en ingles).
- Inferencia offline en dispositivo mediante llama.cpp.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente de viaje offline para familias: la aplicacion cheaptrip.guru lo ejecuta en un telefono con llama.cpp y responde a padres sobre atracciones infantiles en cinco ciudades (Colombo, Kaunas, Pafos, Sarajevo y Pristina) sin conexion a internet, usando una base SQLite local.
- Respuestas con trazabilidad: al citar el identificador del local entre corchetes, el modelo permite que la interfaz enlace la respuesta con la tarjeta de origen, lo que facilita la verificacion por parte del usuario.
- Prevencion de alucinaciones en datos sensibles: al no adivinar precios, horarios, direcciones ni telefonos, es adecuado para escenarios donde un dato incorrecto (por ejemplo, un horario de apertura) tendria consecuencias practicas para la familia.
- Despliegue en hardware de gama baja: con 510 MB en Q4_K_M, cabe en telefonos de gama media y en equipos sin GPU dedicada, lo que permite distribuir la aplicacion sin costes de inferencia en la nube.
- Prototipado rapido de asistentes verticales con RAG: sirve como plantilla para construir asistentes de dominio cerrado (turismo, salud, tramites) que deban responder solo desde una base documental controlada.
- Evaluacion de tecnicas de ajuste fino para modelos pequenos: el par base vs. ajustado y la comparacion con una variante de 2B permiten estudiar el efecto de LoRA y de datos sinteticos en tareas de respuesta fundamentada.
- Atencion al cliente de bajo coste en dominios acotados: puede integrarse en un backend ligero para responder preguntas frecuentes a partir de una base de conocimiento, con la salvaguarda de rechazar lo no verificado.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 192 preguntas en ingles acerca de locales no vistos (held-out):

| Modelo | Redaccion de test | Redaccion casual, no vista | Alucinacion (casual) |
|---|---|---|---|
| Qwen3.5-0.8B base | 69% | 73% | 13% |
| Qwen3.5-2B base | 84% | 74% | 16% |
| TravelModel v2 (este modelo) | 99% | 90% | 2% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB con la cuantizacion Q4_K_M (510 MB de pesos mas overhead de contexto y runtime); el adaptador LoRA sin cuantizar anade unos 43 MB si se aplica en tiempo de ejecucion.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. En GPU, cualquier tarjeta con 2 GB o mas de VRAM es suficiente (integrada, GTX 1650, RTX 3050, etc.).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual e incluso en telefonos moviles de gama media.
- Opciones de despliegue: llama.cpp (principal, formato GGUF), Ollama (a partir del GGUF), y PEFT/Transformers para el adaptador LoRA sobre el modelo base. No se documenta soporte especifico de vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; el diseno apunta a inferencia en dispositivo con temperatura 0 y sin modo de razonamiento extendido (`enable_thinking=False`), lo que reduce la longitud de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Acierto test (held-out) | Alucinacion (casual) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TravelModel-Qwen3.5-0.8B v2 | 752 M | no disponible | 99% | 2% | apache-2.0 | Hugging Face (GGUF + LoRA) |
| Qwen3.5-0.8B base | 0,8 B aprox. | no disponible | 69% | 13% | no disponible | Hugging Face |
| Qwen3.5-2B base | 2 B aprox. | no disponible | 84% | 16% | no disponible | Hugging Face |

La comparativa se limita a los modelos incluidos en la evaluacion del autor; no se dispone de datos de otros asistentes de viaje comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura geografica y linguistica muy limitada: solo cinco ciudades (Colombo, Kaunas, Pafos, Sarajevo y Pristina) y solo ingles en la fase 1.
- Dependencia estricta del contexto: fuera del RAG sobre la base SQLite, el modelo no esta entrenado para responder con conocimiento general y puede rechazar preguntas legitimas si el contexto no las cubre.
- Riesgo de alucinacion residual: la evaluacion reporta un 2% de alucinacion en redaccion casual, no cero; en produccion conviene mantener validacion de las respuestas y trazabilidad por identificador.
- El repositorio de codigo, datos y evaluacion (GitHub `rmant7/TravelModel`) es privado, lo que dificulta la reproducibilidad del entrenamiento y de la evaluacion.
- Sin datos publicados sobre sesgos, contexto maximo, composicion del dataset de entrenamiento ni tecnicas de alineacion (RLHF/DPO).
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B y de los datos de locales utilizados.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente por parte de la comunidad.
- El ajuste esta disenado para un producto concreto (cheaptrip.guru); su reutilizacion en otros dominios requerira reentrenamiento o nuevo RAG.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omarhatem33/TravelModel-Qwen3.5-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de codigo, datos y evaluacion (privado): GitHub `rmant7/TravelModel`
- Proyecto: cheaptrip.guru (sitio del producto; no se proporciona URL directa en la informacion disponible)
