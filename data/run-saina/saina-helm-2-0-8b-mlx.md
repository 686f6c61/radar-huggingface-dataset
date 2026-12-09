# run-saina/saina-helm-2-0.8b-MLX

## Resumen

Saina Helm 2 0.8B MLX es la conversión para Apple Silicon del modelo de decisión run-saina/saina-helm-2-0.8b, desarrollado por run-saina. No es un modelo generativo: responde preguntas tipadas devolviendo probabilidades sobre un conjunto cerrado de opciones (elección única o multi-etiqueta), sin producir texto libre. El backbone es un transformer de tipo qwen3_5 con 752.393.024 parámetros reales, cuantizado a FP16 (1,5 GB) y acompañado de una cabeza de decisión en FP32 distribuida en dos ficheros separados (head.safetensors y experts.safetensors).

La relevancia de esta build es práctica: permite ejecutar el modelo en macOS con mlx-lm 0.32 o superior mediante un script score.py incluido en el repositorio, manteniendo una paridad con el runtime oficial saina (PyTorch FP32) con desviaciones máximas de 0,00218 en las probabilidades. Está pensada para decisiones recuperables o sujetas a revisión humana, como enrutado de intenciones, triaje o preselección de herramientas.

El modelo está limitado al inglés y no admite truncado de entrada: rechaza cualquier petición que supere los 262.144 tokens. La licencia es Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer qwen3_5 con cabeza de decisión lineal más 16 expertos residuales (MoE en la cabeza) |
| Parametros totales | 752.393.024 |
| Parametros activos | Top-2 de 16 expertos residuales en la cabeza (no se especifica el recuento exacto de parámetros activos) |
| Longitud de contexto | 262.144 tokens (entrada superior rechazada, nunca truncada) |
| Tipos de cuantizacion | FP16 en el backbone; cabeza en FP32; no se recomienda cuantizar más el backbone |
| Idiomas soportados | Inglés únicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (backbone FP16, head.safetensors, experts.safetensors) |
| Libreria | mlx-lm 0.32 o superior |
| Tamano del repo | 4,6 GB |
| Opciones por pregunta | Entre 2 y 588 |
| Revision base | a00e9cda |

## Arquitectura y entrenamiento

El backbone es un transformer de la familia qwen3_5 con 752 millones de parámetros, ejecutado en FP16 en Apple Silicon. La innovación principal reside en la cabeza de decisión: en lugar de generar texto, el modelo procesa un prompt compartido que contiene el contexto y todas las preguntas, seguidas de una ranura de lectura por pregunta. En cada ranura, el estado oculto pasa por una capa lineal sobre los códigos de respuesta más 16 pequeños expertos residuales, de los cuales se enrutan los dos mejores (top-2). La softmax sobre los códigos ofrecidos produce probabilidades de elección única; una sigmoide por código produce probabilidades multi-etiqueta independientes.

Toda la petición se resuelve en una sola pasada sobre el prompt compartido, independientemente del número de preguntas. La cabeza no es lineal, por lo que no se pliega en lm_head como en la build MLX de Helm 1: se distribuye como ficheros separados y score.py la ejecuta en MLX. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada; la model card remite a la del modelo base para esos detalles.

## Capacidades

- Clasificación de texto con elección única: devuelve una distribución softmax que suma 1 sobre las opciones ofrecidas.
- Clasificación multi-etiqueta: devuelve probabilidades sigmoides independientes por etiqueta.
- Clasificación zero-shot: las opciones se definen en tiempo de inferencia, entre 2 y 588 por pregunta.
- Resolución de múltiples preguntas en una sola pasada sobre un contexto compartido.
- Enrutado de intenciones y triaje con probabilidades por categoría.
- Preselección de herramientas (tool shortlisting) mediante puntuación de opciones.
- Puntuación de pares pregunta-respuesta mediante el método score (por ejemplo, "¿se necesita respuesta?" con opciones Sí/No).
- Procesamiento de contextos largos de hasta 262.144 tokens.
- No genera texto: no hay decodificación autoregresiva, tool calling generativo ni razonamiento multi-paso en el sentido de un LLM generativo.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el texto del cliente y una pregunta con las opciones de equipo (Facturación, Soporte técnico, Envío), devolviendo la probabilidad de cada una para asignar el ticket con umbral configurable.
- Triaje de urgencia: con opciones como "Requiere respuesta inmediata" / "Puede esperar", permite priorizar bandejas de entrada usando probabilidades en lugar de reglas heurísticas.
- Preselección de herramientas en un agente: dado un mensaje de usuario y una lista de herramientas disponibles, el modelo puntúa cada una para que un orquestador decida cuáles pasar al LLM generativo.
- Etiquetado multi-etiqueta de feedback: con el modo multi_label se detectan simultáneamente categorías como "Solicitud de reembolso", "Problema de entrega", "Elogio" o "Soporte inaccesible" sobre un mismo mensaje.
- Listas de verificación de revisión: puntuar si un documento cumple cada criterio de una checklist (por ejemplo, en revisión de contenidos o cumplimiento interno), con revisión humana posterior.
- Clasificación zero-shot sin datos etiquetados: definir las categorías directamente en la petición para prototipar taxonomías antes de entrenar un clasificador específico.
- Filtrado de colas de correo: usar score para responder preguntas binarias como "¿se necesita respuesta?" y separar mensajes que requieren acción.
- Procesamiento de documentos largos: analizar contratos o hilos de correo de hasta 262.144 tokens en una sola pasada para extraer decisiones por pregunta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de paridad y latencia:

| Metrica | Valor |
|---|---|
| Desviación máxima de probabilidad frente al runtime saina (PyTorch FP32) | 0,00218 |
| Latencia en petición corta (M3 Max) | ~55 ms |
| Latencia en petición de 4K tokens (M3 Max) | ~0,7 s |
| Coste adicional por número de preguntas | No se especifica; la pasada es compartida |

La paridad se verificó con pesos FP16 almacenados evaluados en FP32 sobre CPU Linux; la ejecución FP16 en GPU de Apple no se ha revalidado según la model card.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 1,5 GB para el backbone FP16 más la cabeza FP32 (el repo completo ocupa 4,6 GB, pero la carga en memoria es inferior).
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Max/Ultra) mediante MLX; no está pensado para GPU NVIDIA.
- Cabe en cualquier Mac con memoria unificada de 8 GB o superior; en la práctica el límite es el contexto de 262.144 tokens, que incrementa el uso de memoria.
- Despliegue: mlx-lm 0.32 o superior con el script score.py del repositorio; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia de referencia en M3 Max: ~55 ms por petición corta y ~0,7 s por petición de 4K tokens, con independencia del número de preguntas.
- No se recomienda cuantizar más el backbone sin revalidar la paridad, porque la cabeza lee directamente sus estados ocultos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saina-helm-2-0.8b-MLX (este) | 752 M | 262.144 | Clasificación por probabilidades | Apache-2.0 | Hugging Face, MLX |
| run-saina/saina-helm-2-0.8b | No disponible | No disponible | Clasificación por probabilidades | Apache-2.0 | Hugging Face, runtime saina (PyTorch) |
| run-saina/saina-helm-0.8b-MLX | No disponible | No disponible | Clasificación por probabilidades | No disponible | Hugging Face, MLX |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos alternativos en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas, incluido el castellano.
- No es un modelo generativo: no produce texto, no hace tool calling generativo ni razonamiento multi-paso.
- Las probabilidades no están calibradas; es necesario fijar umbrales sobre datos etiquetados propios antes de usarlas en producción.
- Uso previsto limitado a decisiones recuperables o revisadas; no debe emplearse para filtrado de seguridad ni para decisiones sobre personas.
- La entrada superior a 262.144 tokens se rechaza, nunca se trunca; hay que gestionar ese error en la integración.
- El prompt debe construirse byte a byte como en el entrenamiento; variaciones provocan deriva en las probabilidades. Usar score.py evita este problema.
- La paridad FP16 en GPU de Apple no se ha revalidado; la verificación se hizo en CPU Linux con evaluación FP32.
- No cuantizar más el backbone sin revalidar la paridad.
- Los términos de las fuentes de datos de entrenamiento son independientes de la licencia Apache-2.0 del modelo; consultar la model card del modelo base.
- El formato de petición enriquecido (sí/no, escalas, umbrales, fallbacks) no está en esta build: solo devuelve probabilidades brutas y requiere el paquete saina o la API alojada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/run-saina/saina-helm-2-0.8b-MLX
- Modelo base: https://huggingface.co/run-saina/saina-helm-2-0.8b
- Build MLX anterior: https://huggingface.co/run-saina/saina-helm-0.8b-MLX
- Paquete saina en PyPI: https://pypi.org/project/saina/
- API alojada: https://saina.run
