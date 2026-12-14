# ThakiCloud/ThakiEdu-Admin-1.7B-v0.1

## Resumen

ThakiEdu-Admin-1.7B-v0.1 es un adaptador LoRA sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por ThakiCloud, que convierte peticiones de administración escolar en coreano en una única línea de JSON de llamada a herramienta con el formato `{"tool": ..., "args": {...}}`. El modelo no genera texto libre: su única salida entrenada es una invocación estructurada a una herramienta de un listado proporcionado en el prompt. Se distribuye como adaptador PEFT (no como pesos completos) y se etiqueta explícitamente como "research preview".

El problema que aborda es la traducción fiable de lenguaje natural a llamadas de función en un dominio muy concreto (gestión escolar: consultas de préstamos de biblioteca, registro en clubes, reporte de objetos perdidos), donde la exactitud de los valores de los argumentos importa tanto como el nombre de la herramienta. Para ello se entrenó únicamente con respuestas de un profesor autoalojado de 27B que superaron verificación determinista de esquema y coincidencia estricta.

Es relevante por su relación calidad/tamaño: con solo 1,7B de parámetros y un adaptador LoRA, supera en exactitud estricta a su profesor de 27B sin adaptador en el conjunto de retención sellado (0,820 frente a 0,685), aunque queda por debajo de un LoRA de 27B entrenado sobre la misma familia de datos (0,9075, no publicado). Su ámbito es estrecho: coreano, dominio escolar y un contrato de salida fijo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) con adaptador LoRA (r=16, α=32, dropout 0,05, todos los módulos lineales) |
| Parametros totales | 1,7B (modelo base); el adaptador LoRA se suma sobre la base |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento); contexto nativo del base Qwen3-1.7B no disponible en la información |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el base admite las cuantizaciones de Qwen3) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-1.7B (revisión `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`, Apache-2.0), un transformer decoder-only. El LoRA usa rango 16, alpha 32, dropout 0,05 y se aplica a todos los módulos lineales. El entrenamiento empleó learning rate 2e-4 con schedule coseno, 30 pasos de warmup, 600 pasos totales, batch efectivo de 16 y longitud máxima de 4.096 tokens, con semilla 20261128.

El conjunto de entrenamiento consta de 2.405 filas. Cada respuesta proviene de un profesor autoalojado de 27B (Qwen3.8-27B) y solo se conservó si superaba verificación determinista: nombre de herramienta exacto, claves de argumento exactas y valores de argumento con coincidencia estricta. El entrenamiento y la evaluación se realizaron con `enable_thinking=False` y decodificación greedy; solo se entrenó el formato con una lista de herramientas (nombre, descripción y claves de argumento) presente en el prompt. No se menciona RLHF ni DPO.

## Capacidades

- Generación de llamadas a herramienta en formato JSON de una línea (`{"tool": ..., "args": {...}}`) a partir de una petición en coreano y un listado de herramientas en el prompt.
- Selección de herramienta entre las proporcionadas, con rellenado de claves y valores de argumentos.
- Cumplimiento estricto del contrato de salida (formato entrenado), con tasa de acierto de llamada de 0,9975 en el conjunto sellado.
- Generalización a familias de tareas no vistas en entrenamiento (exactitud estricta de 0,7879 en 66 ítems).
- Generalización a herramientas no vistas en entrenamiento (exactitud de llamada de 1,0 en 240 ítems del conjunto independiente).
- Dominio específico de administración escolar coreana (biblioteca, clubes, objetos perdidos, entre otras).
- No soporta generación de texto libre, razonamiento conversacional, código, matemáticas, visión ni audio como capacidades entrenadas.
- No se documenta soporte de agentes multi-paso; el modelo emite una sola llamada por petición.

## Casos de uso

- Automatización de la secretaría escolar: recibir una petición en coreano del personal o del alumnado y traducirla a la llamada de herramienta correcta para su ejecución por un backend, gracias a su contrato de salida fijo y su alta exactitud de llamada (0,9975 en retención sellada).
- Consulta de préstamos de biblioteca: mapear frases como "consultar el estado de préstamo del libro X para el alumno Y" a `library_loan_query` con `student_id` y `book_title` rellenados, integrándose en un servicio de gestión bibliotecaria.
- Registro en actividades y clubes: convertir solicitudes de inscripción en llamadas a `club_register` con `student_id`, `club_name` y `semester`, reduciendo la captura manual en portales escolares.
- Gestión de objetos perdidos: transformar descripciones de objetos extraviados (lugar, objeto, fecha) en llamadas a `lost_item_report`, útil en mostradores de atención con personal no técnico.
- Asistente de intranet para profesorado: desplegar el adaptador detrás de un chatbot interno que proponga la llamada JSON y la muestre para confirmación antes de ejecutar, dado que el modelo solo genera la invocación y la validación de permisos queda en el llamador.
- Prototipado e investigación en function calling de bajo coste: servir como referencia reproducible (semilla fija, pre-registro, puntuación determinista) para estudiar cómo un adaptador pequeño sobre un base de 1,7B iguala o supera a un modelo de 27B en un dominio cerrado.
- Filtro o enrutador previo: usar el adaptador como primera etapa que clasifica la intención y extrae argumentos, derivando a un modelo mayor solo los casos con baja confianza o valores que fallen la validación de esquema.

## Benchmarks y rendimiento

Datos de la model card (evaluación pre-registrada, vLLM greedy, puntuación determinista). "Estricto" exige misma herramienta, mismo conjunto de claves de argumento y mismos valores normalizados.

| Metrica | Publicado (s28) | Media 3 semillas | 27B A0 (sin adaptador) | 27B A3 (no publicado) |
|---|---|---|---|---|
| Exactitud de llamada, sellado (400) | 0,9975 | 0,9958 | 0,9125 | 1,0 |
| Sellado, familias no vistas (66) | 1,0 | 1,0 | 0,7727 | 1,0 |
| Estricto, sellado | 0,820 | 0,8108 | 0,685 | 0,9075 |
| Estricto, familia no vista (66) | 0,7879 | — | 0,7424 | 0,7879 |
| Exactitud de llamada, independiente (480) | 1,0 | — | 0,5708 | 1,0 |
| Herramientas no vistas, independiente (240) | 1,0 | 1,0 | 0,5583 | 1,0 |
| Estricto, independiente (480) | 0,9792 | 0,9834 | 0,5667 | 1,0 |

Comparación con el base sin adaptador (880 ítems, greedy): el checkpoint publicado obtiene +0,133 de exactitud estricta frente a la rama base más fuerte con la misma instrucción de contrato de salida (0,774), con IC95 bootstrap emparejado [0,116, 0,151]. La diferencia en exactitud de llamada es pequeña (+0,028 [0,023, 0,034]) porque el base ya acierta el formato el 97 % de las veces; el adaptador mejora sobre todo los valores de argumento. El base sin instrucción de formato puntúa 0,016.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa unos 0,1 GB; el modelo base de 1,7B en bf16 requiere aproximadamente 3,4 GB de pesos, más overhead de activaciones y caché KV.
- Cabe holgadamente en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; también en GPUs de 8 GB con cuantización del base.
- GPU de datacenter (A100, H100) innecesarias para inferencia; útiles solo para servir muchas réplicas o evaluar en lote.
- Despliegue: soportado por el ecosistema PEFT/Transformers (carga del adaptador con `PeftModel.from_pretrained`); vLLM se usó en la evaluación según la model card. Otras opciones como llama.cpp, Ollama o TGI no se documentan explícitamente para este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada. El ejemplo de uso emplea `max_new_tokens=384` y decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud estricta (sellado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiEdu-Admin-1.7B-v0.1 | 1,7B + LoRA | 4.096 (entrenamiento) | 0,820 | Apache-2.0 | Adaptador público en HF |
| Qwen3-1.7B (base, con instrucción de formato) | 1,7B | no disponible | 0,774 | Apache-2.0 | Público |
| Qwen3.8-27B A0 (profesor, sin adaptador) | 27B | no disponible | 0,685 | no disponible | Referencia interna |
| 27B Admin LoRA A3 | 27B + LoRA | no disponible | 0,9075 | no disponible | No publicado |

La comparación relevante es interna al proyecto; no se ofrecen comparaciones con otros adaptadores de function calling de terceros en la información disponible.

## Limitaciones y advertencias

- Es una "research preview": las métricas provienen de conjuntos internos (retención sellada e independiente), no de integración con un sistema escolar real.
- El conjunto independiente se construyó con plantillas deterministas sin LLM y la mayoría de peticiones deletrean los valores de argumento literalmente, por lo que mide sobre todo cumplimiento de formato y copia fiel; la normalización difícil (fechas, códigos) se refleja mejor en la exactitud estricta sellada (0,82).
- Punto débil principal: errores de normalización de valores de argumento (orden de fechas, notación de códigos), que explican el 0,82 de exactitud estricta.
- Gran parte de la ventaja sobre el 27B A0 se debe a que el modelo está entrenado en este formato concreto; no implica mejor comprensión de las tareas que un 27B.
- Solo entrenado para coreano y para el dominio de administración escolar; no se debe esperar buen rendimiento en otros idiomas o dominios.
- Solo se entrenó el formato con lista de herramientas en el prompt y `enable_thinking=False`; no se documenta comportamiento con otras plantillas o con modo de razonamiento activado.
- La salida debe parsearse y validarse contra esquema antes de ejecutar nada; las llamadas reales y las comprobaciones de permisos son responsabilidad del llamador.
- Riesgo de alucinación de herramientas o valores no presentes en el listado; la validación de esquema es obligatoria en producción.
- Licencia Apache-2.0 permite uso comercial, pero el estado de research preview y la ausencia de validación en sistemas reales desaconsejan producción sin evaluación propia.
- No se documentan sesgos específicos más allá de los heredados del modelo base y del profesor de 27B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/ThakiEdu-Admin-1.7B-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Tarjeta en coreano: https://huggingface.co/ThakiCloud/ThakiEdu-Admin-1.7B-v0.1/blob/main/MODEL_CARD.ko.md
- Ejemplo de inferencia: https://huggingface.co/ThakiCloud/ThakiEdu-Admin-1.7B-v0.1/blob/main/examples/infer_peft.py
- PEFT: https://github.com/huggingface/peft
- vLLM: https://github.com/vllm-project/vllm
