# RWKV-Agent-Lab/RWKV7-Decision-2.9B

## Resumen

RWKV7-Decision-2.9B es un modelo de decisión construido sobre una columna vertebral recurrente RWKV-7, desarrollado por RWKV-Agent-Lab como un fine-tune completo de RWKV7-G1l-2.9B. A diferencia de un modelo generativo convencional, recibe un estado (texto o JSON) y un conjunto de preguntas tipadas, y devuelve una probabilidad calibrada por cada opción en una sola pasada, sin generar texto. Con 2.948.065.280 parámetros y una ventana de contexto de 34.304 tokens, está diseñado para tareas de clasificación, enrutamiento de LLM, guardrails y puntuación con niveles ordenados.

El modelo es relevante porque traslada el paradigma "system-one" (decisión rápida y calibrada) a una arquitectura recurrente: el estado se lee una única vez y el estado recurrente resultante es un vector de tamaño fijo por capa, del que continúa cada pregunta. Es la primera entrega de la serie Jev-Style sobre RWKV-7 y se distribuye con pesos abiertos bajo licencia Apache-2.0, con formatos safetensors y GGUF para llama.cpp, así como un runtime y un servidor HTTP propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (recurrente, transformer-like sin atención cuadrática) |
| Parametros totales | 2.948.065.280 (2,95 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 34.304 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M (en la versión GGUF); bfloat16 en el checkpoint Transformers |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de RWKV7-G1l-2.9B-20261031, un checkpoint RWKV-7 en diseño oficial de Transformers (con `trust_remote_code`). RWKV-7 es una arquitectura recurrente que sustituye la atención por una actualización de estado, de modo que el estado recurrente tras leer la entrada es un vector de tamaño fijo por capa. El fine-tune completo (no adaptadores) convierte esa columna vertebral en un cabezal de decisión: la respuesta se lee de los logits de códigos de opción de un solo token en una posición fija de un renderizado también fijo.

El entrenamiento se realizó sobre el modelo base de 2,95 B y la evaluación se hizo con protocolos fijados antes de la ejecución y temperaturas de calibración ajustadas únicamente en filas de calibración propias, nunca en ítems de benchmark. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO; tampoco documenta mejoras adicionales como decodificación especulativa. El modelo se distribuye junto a un scorer evaluado (`rwkv7_decision.py`), con el código bajo `src/` verificable por `sha256` en `manifest.json`.

## Capacidades

- Decisiones de elección (`choice`): selecciona una entre N opciones con nombre, hasta 255 en una sola pasada y más en dos rondas.
- Preguntas booleanas (`noul`): devuelve la probabilidad de que una afirmación sobre el estado sea verdadera.
- Puntuación ordenada (`score`): distribución de probabilidad sobre 2 a 10 niveles ordenados, con etiquetas y descripciones opcionales.
- Preguntas múltiples en una sola llamada: el estado se lee una vez y cada pregunta parte de una copia del estado recurrente.
- Calibración explícita: las probabilidades están calibradas mediante temperaturas ajustadas en filas propias.
- Soporte de entrada en texto o JSON estructurado.
- Capacidades multilingües: inglés y chino.
- Servidor HTTP propio (`/v1/systemone`) y runtime CLI; no requiere paquetes adicionales para el servidor.
- Compatible con `AutoModelForCausalLM` para carga de pesos, aunque las decisiones exigen el runtime específico porque dependen de logits en una posición fija.

## Casos de uso

- Enrutamiento de tickets de soporte: se pasa el ticket en JSON con plan, historial y mensaje; el modelo devuelve la probabilidad de cada equipo (`billing`, `tech`, `sales`). La salida calibrada permite fijar un umbral de confianza y escalar a humano cuando ninguna opción supera ese umbral. En la model card, con un ticket de cargo duplicado, `billing` obtiene 0,974.
- Guardrails de entrada y salida: preguntas `noul` del tipo "el mensaje contiene datos personales" o "la respuesta pide credenciales", con probabilidad calibrada para gating sin generar texto. Al no poder responder fuera de las opciones dadas, el modelo no puede desviarse con contenido nuevo.
- Priorización de urgencia: con preguntas `score` sobre niveles ordenados ("no urgente", "pronto", "inmediatamente"), se obtiene la distribución y se envía a la cola adecuada. La model card muestra una distribución 0,457 / 0,203 / 0,339 para un ticket de reembolso.
- Moderación y política de contenido: clasificación multilabel usando varias preguntas `noul` en una sola llamada sobre un estado, con el estado leído una vez, lo que reduce el coste respecto a ejecutar un modelo generativo por pregunta.
- Evaluación de agentes: usar el modelo como juez binario o de puntuación con criterios declarados, por ejemplo "la respuesta cumple el requisito X" o "¿qué nivel de calidad tiene?", aprovechando la calibración para agregar probabilidades en un conjunto.
- Long-context states: clasificación o extracción de decisiones sobre documentos largos en inglés o chino (hasta 34.304 tokens), como resumen de incidentes o informes, en los que el rendimiento en estados largos (66,5 % frente a 23,6 % del base) supone una ventaja frente a correlacionar el estado sin fine-tune.
- Backend de decisión para pipelines: la API HTTP `/v1/systemone` permite integrar el modelo como microservicio en un flujo de CI/CD, agentes o automatización de back-office sin generar tokens intermedios, con una sola pasada por estado.

## Benchmarks y rendimiento

| Métrica | RWKV7-Decision-2.9B | RWKV7-G1l-2.9B (base sin fine-tune) |
|---|---:|---:|
| Decision Index 0.3 (índice público, auto-ejecución) | **47,04** | 15,4 sobre una muestra de 6.406 peticiones de la suite |
| Tareas no vistas (precisión por tarea, hold-out propio) | **71,5 %** | 56,5 % |
| Estados largos (precisión por tarea, hold-out propio) | **66,5 %** | 23,6 % |
| Contexto de entrenamiento del base | 34.304 tokens | 34.304 tokens |

Desglose del Decision Index 0.3 público (índice bruto 59,84): Knowledge & Reasoning 26,0; Language 47,7; Retrieval & Classification 63,3; Tools & Automation 63,5; Arts & Taste 37,2. La ejecución completa consta de 140.178 peticiones puntuables, todas respondidas, con 0 no soportadas y 0 errores, en bfloat16 sobre una A100 80 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 6 GB en bfloat16 (2,95 B × 2 bytes), con margen para el contexto; aproximadamente 5,9 GB en disco para el repo de safetensors. En GGUF, entre aproximadamente 2 y 6 GB según cuantización (Q5_K_M, Q6_K, Q8_0, F16 no disponible en cifras exactas en la información proporcionada).
- GPU recomendadas: A100 80 GB (configuración usada para la evaluación completa en bfloat16); NVIDIA L4 (configuración usada en el ejemplo de la model card). No se han publicado medidas en RTX 4090, H100 ni otras tarjetas.
- GPU de consumo: por tamaño, cabe en GPUs consumer con 8 GB o más en cuantizaciones GGUF, y en 8-12 GB en bfloat16; no hay medidas oficiales de latencia o throughput en estas tarjetas.
- Opciones de despliegue: runtime propio `rwkv7_decision.py`, servidor HTTP `systemone_server.py` (127.0.0.1:8000 por defecto, sin autenticación, una petición a la vez, texto solo), carga de pesos con Transformers (`trust_remote_code`) y `AutoModelForCausalLM`, y GGUF para llama.cpp (F16, Q8_0, Q6_K, Q5_K_M). No se documenta soporte de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles, salvo la nota de que el servidor atiende una petición a la vez y la indicación de que el estado se lee una única vez para varias preguntas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decision Index 0.3 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| **RWKV7-Decision-2.9B** | 2,95 B | 34.304 | 47,04 | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| RWKV7-G1l-2.9B (base) | 2,95 B | 34.304 | 15,4 (muestra de 6.406 peticiones; este modelo en la misma muestra: 45,4) | no disponible en la información proporcionada | Hugging Face |
| Jev-Style-2B-Decision-v4 | no disponible (nombre sugiere 2 B) | no disponible | no disponible | no disponible | Hugging Face (`chaoliangUNSW/Jev-Style-2B-Decision-v4`) |

## Limitaciones y advertencias

- El modelo no puede responder fuera de las opciones que se le dan; no es un generador de texto libre y no debe usarse como tal.
- Las decisiones dependen de un runtime y un renderizado fijos: cargar los pesos con `AutoModelForCausalLM` no basta para obtener decisiones; hay que reproducir el scorer y la posición exacta de los logits.
- Idiomas limitados a inglés y chino; sin datos de comportamiento en castellano en la información disponible.
- Riesgo de alucinación reducido por diseño (solo probabilidades sobre opciones), pero las probabilidades pueden estar mal calibradas fuera de las distribuciones de entrenamiento y de las temperaturas ajustadas; conviene revalidar umbrales en producción.
- La model card no documenta sesgos, composición del dataset ni riesgos de seguridad; no hay información sobre sesgos conocidos.
- El servidor HTTP incluido no tiene autenticación y escucha por defecto en 127.0.0.1; no debe exponerse directamente sin una capa de autenticación.
- Licencia Apache-2.0 permite uso comercial, pero la model card no detalla condiciones adicionales ni términos del dataset de entrenamiento.
- El modelo se encuentra en estado experimental o de comparación frente a su base, y no se publican medidas de latencia ni de throughput fuera de las configuraciones citadas.
- Las evaluaciones son auto-ejecutadas por el autor; no hay verificaciones independientes en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/RWKV-Agent-Lab/RWKV7-Decision-2.9B
- Versión GGUF para llama.cpp: https://huggingface.co/RWKV-Agent-Lab/RWKV7-Decision-2.9B-GGUF
- Modelo base: https://huggingface.co/RWKV/RWKV7-G1l-2.9B-20261031
- Modelo anterior de la serie: https://huggingface.co/chaoliangUNSW/Jev-Style-2B-Decision-v4
- Serie Jev-Style: https://jevstyle.com
