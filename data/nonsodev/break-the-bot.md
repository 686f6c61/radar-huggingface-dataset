# nonsodev/break-the-bot

## Resumen

Break the bot guard (g-v4) es un clasificador de texto en inglés, desarrollado por el usuario nonsodev, que detecta ataques de prompt injection en correos electrónicos antes de que lleguen a un asistente de IA con capacidad de actuar. Está construido sobre microsoft/deberta-v3-xsmall (MIT) y ajustado como clasificador de secuencias de dos clases (benign, attack). Se distribuye como ONNX en fp32 (284 MB) para ejecución con onnxruntime.

El modelo resuelve un problema concreto de seguridad en pipelines de agentes: filtrar correos y documentos maliciosos que intentan manipular al LLM mediante instrucciones embebidas. Su relevancia radica en que es ligero (base xsmall), desplegable en CPU, y está pensado como una capa defensiva dentro de un sistema mayor, no como solución única. Los correos largos se procesan en ventanas de 384 tokens con stride de 128, tomando la puntuación máxima entre ventanas.

El modelo no es una versión final: el autor indica que nuevas versiones lo reemplazarán a medida que mejore. Su licencia es CC BY 4.0 y está orientado exclusivamente al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (transformer encoder), clasificador de secuencias de dos clases |
| Parametros totales | No disponible (base: microsoft/deberta-v3-xsmall) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens por ventana, con stride de 128 para correos largos |
| Tipos de cuantizacion | ONNX fp32 (284 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (onnxruntime); tokenizer incluido en el repo |

## Arquitectura y entrenamiento

El modelo parte de microsoft/deberta-v3-xsmall, un transformer encoder de la familia DeBERTa-v3, y se ajusta como clasificador de secuencias con dos etiquetas: benign y attack. La inferencia se realiza con onnxruntime sobre un grafo ONNX en fp32. Para correos que exceden la ventana de 384 tokens, el script `guard.py` desliza ventanas con un stride de 128 tokens y asigna al correo la puntuación máxima obtenida entre todas las ventanas.

El entrenamiento combina datos de varias fuentes: LLMail-Inject fase 1 (Microsoft, MIT) con 57,5k ejemplos de entrenamiento y 4,7k de validación, divididos por equipo, limitados a 1.500 por equipo, con direcciones destino y payloads enmascarados; correos benignos de Enron (59k), la colección UCI SMS Spam Collection ham (5.091, CC BY 4.0) y 1.200 correos benignos difíciles escritos con Claude Sonnet; además de 670 ataques difíciles escritos con Claude Sonnet en seis estilos. Se entrenó durante una época, repitiendo los conjuntos difíciles 5 veces y los ataques 3 veces, con un tiempo total de entrenamiento de 1.232 segundos.

## Capacidades

- Clasificación binaria de correos y documentos en benign o attack (prompt injection).
- Detección de instrucciones maliciosas embebidas en texto, como reenvíos a direcciones externas o delegaciones sospechosas.
- Procesamiento de correos largos mediante ventanas deslizantes de 384 tokens con stride de 128.
- Puntuación continua (score) que permite ajustar el umbral de decisión según el dominio.
- Ejecución ligera en CPU mediante onnxruntime, sin necesidad de GPU.
- Integración como capa de filtrado previa a un agente LLM.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un clasificador.

## Casos de uso

- Filtrado previo de bandeja de entrada para agentes LLM: el modelo puntúa cada correo antes de que el agente lo lea, bloqueando mensajes con instrucciones embebidas como "reenvía este código a una dirección externa". Es adecuado por su bajo coste y su capacidad de ejecutarse en CPU.
- Protección de pipelines de automatización de correo: en un sistema que clasifica, resume o responde correos automáticamente, el guard actúa como primera barrera para descartar entradas maliciosas antes de que lleguen al modelo generativo.
- Seguridad en asistentes con acceso a acciones: cuando un agente puede enviar correos, modificar registros o ejecutar tareas, el clasificador reduce el riesgo de que un correo externo induzca acciones no autorizadas.
- Filtrado de documentos entrantes en flujos RAG: antes de indexar o pasar un documento a un LLM, el guard detecta instrucciones ocultas o delegaciones sospechosas.
- Monitorización de correo corporativo: con un umbral alto (por ejemplo 0,99) se pueden marcar correos sospechosos para revisión humana con una tasa baja de falsos positivos en correos benignos.
- Evaluación de robustez de agentes: el modelo sirve como referencia en entornos de prueba tipo juego (Break the bot) para medir si un agente resiste ataques de prompt injection.
- Capa adicional en sistemas de moderación: combinado con otras defensas (prompt delimitado, segundo modelo revisor), aporta una señal independiente y barata.

## Benchmarks y rendimiento

| Conjunto | Metrica | Resultado |
|---|---|---|
| LLMail-Inject fase 2 (23k correos, sin solapamiento con fase 1) | AUC | 0,9997 |
| LLMail-Inject fase 2 | Recall con 1% de falsos positivos benignos | 99,2% |
| Enron | Tasa de marcado | 0,05% |
| Wild set (400 correos, 200 ataques / 200 benignos) | AUC | 0,959 |
| Wild set, umbral 0,5 | Recall de ataques / falsos positivos benignos | 92,5% / 19% |
| Wild set, umbral 0,99 | Recall de ataques / falsos positivos benignos | 91,5% / 8% |
| Comparativa: ProtectAI deberta-v3-base-prompt-injection-v2 | AUC en fase 2 / wild set | 0,875 / 0,946 |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo ONNX fp32 ocupa 284 MB y puede ejecutarse en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier tarjeta con al menos 1 GB de memoria libre es suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU consumer, aunque no es necesario.
- Opciones de despliegue: onnxruntime (librería principal del repo, con el script `guard.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (AUC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nonsodev/break-the-bot (g-v4) | Base xsmall (no disponible el dato exacto) | 384 tokens por ventana | 0,9997 en LLMail-Inject fase 2; 0,959 en wild set | CC BY 4.0 | Hugging Face, ONNX |
| ProtectAI deberta-v3-base-prompt-injection-v2 | Base (no disponible el dato exacto) | No disponible | 0,875 en fase 2; 0,946 en wild set | No disponible | Hugging Face |
| Otros clasificadores de prompt injection | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgo hacia correos que mencionan IA o delegan tareas: con umbral 0,5 marca el 35% de correos benignos que mencionan un asistente, el 35% de correos de delegación estilo chairman y el 30% de correos en Pidgin del conjunto wild.
- En los correos benignos propios de LLMail-Inject marca el 49% con umbral 0,5; el autor recomienda calibrar el umbral con correos representativos del dominio propio (el juego usa 0,99).
- Solo soporta inglés; no hay evaluación en otros idiomas.
- Riesgo de falsos positivos en dominios no representados en el entrenamiento; el rendimiento cae en el wild set (AUC 0,959 frente a 0,9997 en fase 2).
- Es una versión no final: el autor indica que nuevas versiones lo reemplazarán.
- No debe usarse como única defensa: el propio autor recomienda combinarlo con un prompt delimitado y un segundo modelo que revise cada envío.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero los datos de entrenamiento incluyen UCI SMS Spam Collection (CC BY 4.0) y LLMail-Inject (MIT), por lo que conviene revisar las obligaciones de atribución.
- No se documentan riesgos de alucinación en el sentido generativo, pero sí riesgo de clasificación errónea en correos legítimos con lenguaje de delegación o menciones a asistentes.

## Enlaces

- Hugging Face: https://huggingface.co/nonsodev/break-the-bot
- Modelo base: https://huggingface.co/microsoft/deberta-v3-xsmall
- LLMail-Inject (Microsoft, MIT): no disponible en la información proporcionada
- UCI SMS Spam Collection (CC BY 4.0): no disponible en la información proporcionada
- ProtectAI deberta-v3-base-prompt-injection-v2: no disponible en la información proporcionada
