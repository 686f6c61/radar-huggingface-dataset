# tbluhm/Tatubola-1

## Resumen
Tatubola-1 es un adaptador LoRA sobre el modelo base S5-nano (4B) de maritaca-ai, desarrollado por el usuario tbluhm y publicado en Hugging Face. Su función no es generar texto, sino actuar como modelo de decisión de intención en portugués brasileño: clasifica una consulta del usuario en una de cuatro acciones cerradas (`responder`, `esclarecimento`, `sem_dado` o `nao_responde`), indica la base de datos adecuada y determina si un seguimiento conversacional mantiene la misma entidad referida. Devuelve, para cada opción, una probabilidad explícita que puede ser consumida por un LLM "juez" o por un sistema de routing.

El modelo se propone como pieza de una arquitectura de "triangulación": varios decisores pequeños emiten opiniones probabilísticas y un LLM grande reconcilia esas opiniones con la conversación y los hechos antes de responder. La motivación es reducir la variabilidad y el coste de pedir a un único LLM que haga simultáneamente comprensión de intención, selección de base, verificación de cobertura de datos y redacción de la respuesta. Está pensado para sistemas RAG o de consulta sobre bases estructuradas en entornos empresariales en portugués.

Con solo 57 descargas y creado el 23 de diciembre de 2026, es un proyecto muy reciente y experimental. El propio autor advierte que la detección de ambigüedad es su punto débil y que la versión actual debería asesorar a otro sistema, no decidir de forma autónoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer base (maritaca-ai/S5-nano); el repo no detalla si el base es decoder-only o híbrido |
| Parametros totales | Modelo base de 4B parámetros; el adaptador LoRA ocupa 39 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos publicados están en safetensors sin cuantizar) |
| Idiomas soportados | Portugués de Brasil (pt, pt-br) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento
Tatubola-1 es un adaptador LoRA entrenado sobre `maritaca-ai/S5-nano`, un modelo base de 4B parámetros orientado al portugués. El adaptador añade cabeceras de clasificación que producen distribuciones de probabilidad sobre conjuntos cerrados de etiquetas. La librería declarada es PEFT y el tamaño del repo completo es de aproximadamente 0,1 GB, lo que coincide con el tamaño del ajuste indicado por el autor (39 MB).

El entrenamiento se realizó en menos de 50 minutos sobre una GPU de consumo típica, según la model card. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El autor señala que, al tratarse de un clasificador de opciones cerradas, la salida es determinista para una misma entrada en el mismo entorno, lo que reduce la oscilación frente a la generación libre. La innovación principal es de diseño de sistema más que de arquitectura: exponer probabilidades calibradas para que un LLM juicio pueda ponderarlas críticamente en lugar de obedecerlas.

## Capacidades
- Clasificación de intención en portugués brasileño: decide entre `responder`, `esclarecimento` (pedir aclaración), `sem_dado` (no existe dato) y `nao_responde` (rechazar).
- Selección de base de datos: indica qué base (por ejemplo Clientes, Ventas, Estoque) corresponde a una consulta.
- Detección de cambio de entidad en conversaciones multi-turno: distingue si un seguimiento sigue refiriéndose a la misma entidad mencionada antes.
- Devuelve probabilidades por clase, no texto libre, lo que facilita la integración con lógica de umbrales o con un LLM juez.
- Comportamiento determinista en inferencia en un mismo entorno.
- No soporta tool calling, ni generación de texto, ni razonamiento multi-paso por sí mismo.
- Capacidades multilingües limitadas al portugués brasileño; no se declaran otros idiomas.

## Casos de uso
- Enrutado de consultas en sistemas RAG empresariales: antes de recuperar documentos, ejecutar Tatubola-1 para decidir si la pregunta está suficientemente definida, qué base consultar y si la consulta cae fuera del dominio, y usar las probabilidades para decidir umbrales.
- Asistente de atención al cliente en portugués: el modelo intercepta preguntas ambiguas (por ejemplo "el límite de crédito de Livia Prado" cuando hay varios homónimos) y devuelve `esclarecimento` para que el sistema formule una aclaración en lugar de responder con datos erróneos.
- Detección de peticiones fuera de alcance: consultas que piden juicios u opiniones sobre datos ("¿la tienda X está engañando a los clientes?") se clasifican como `nao_responde`, evitando que el LLM de generación improvise.
- Gestión de conversaciones multi-turno: comprobar si cada nuevo turno sigue tratando la misma entidad, de modo que el sistema reinicie el contexto de consulta cuando cambia (por ejemplo de la tienda Ipê a la tienda Jatobá).
- Arquitecturas de "LLM juez" con triangulación: alimentar al LLM principal con las probabilidades emitidas por varios Tatubola-1 especializados (uno por base o por tipo de decisión) para que pondere y resuelva conflictos.
- Sustitución parcial de reglas heurísticas en pipelines de clasificación: convertir reglas de negocio escritas a mano en un decisor entrenable y reentrenable cuando cambian los criterios, con tiempos de reentrenamiento inferiores a una hora en GPU de consumo.
- Componente de seguridad en routing de datos sensibles: forzar `esclarecimento` o `nao_responde` cuando las probabilidades superan ciertos umbrales, dejando las travas de permisos al código.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card reporta una única medición cualitativa de evaluación: en un conjunto de 49 preguntas reales elegidas por ser ambiguas, el modelo pidió aclaración en 10 de las 33 que la necesitaban, lo que el autor reconoce como punto débil. También se menciona que el LLM juez se probó una sola vez con resultado mixto, sin cifras detalladas en la información disponible.

## Requisitos de hardware
- VRAM estimada: el adaptador LoRA ocupa 39 MB; el modelo base S5-nano (4B parámetros) requiere aproximadamente 8–10 GB en bf16/fp16 y del orden de 2–3 GB en cuantización de 4 bits, aunque no se publican configuraciones de cuantización en el repo.
- GPU recomendadas: el autor ha medido latencias en una RTX 4070 Ti; no se reportan mediciones en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, al menos en RTX 4070 Ti y tarjetas con capacidad equivalente o superior. No se especifica el requisito mínimo.
- Opciones de despliegue: al ser un adaptador PEFT sobre el base S5-nano, debe servirse junto con el modelo base usando PEFT o transformers. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 0,4–0,9 segundos por decisión medidos en RTX 4070 Ti según la model card. No se reporta throughput ni latencia en otros entornos.

## Comparativa con modelos similares
No se han identificado modelos comparables directamente en la información proporcionada. Tatubola-1 es un adaptador LoRA especializado en clasificación de intención en portugués brasileño, una categoría muy específica. Como referencia del propio repo, la única alternativa descrita es el planteamiento de pedir a un LLM generalista (como un modelo de 4B o superior sin ajuste) que decida y responda a la vez, pero no se dispone de cifras comparativas.

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tatubola-1 | LoRA de 39 MB sobre base 4B | No disponible | Clasificación de intención en pt-br | Apache 2.0 | Hugging Face (57 descargas) |
| LLM generalista sin ajuste (e.g. S5-nano base) | 4B | No disponible | Generación de texto | Según base | Hugging Face |
| Otros clasificadores de intención en pt-br | No disponible | No disponible | Clasificación | No disponible | No disponible |

## Limitaciones y advertencias
- Detección de ambigüedad débil: en la evaluación del autor solo pidió aclaración en 10 de 33 preguntas que lo requerían; no debe usarse como único decisor en producción.
- No genera texto: cualquier respuesta al usuario requiere un LLM adicional y un componente de consulta.
- Dependencia del modelo base: no funciona aislado; hay que servirlo con `maritaca-ai/S5-nano` cargado y PEFT.
- No se detallan datos de entrenamiento, sesgos potenciales ni procedencia del dataset; el riesgo de sesgo específico no está documentado.
- Riesgo de alucinación bajo en tanto que la salida es una clase, pero el modelo puede clasificar incorrectamente consultas fuera de distribución y activar `responder` cuando debería pedir aclaración.
- Limitado al portugués brasileño; no se declara soporte de otros idiomas.
- Licencia Apache 2.0 permite uso comercial con atribución y aviso de cambios, pero no se documentan cláusulas adicionales de uso responsable.
- Rendimiento de la triangulación con LLM juez probado una sola vez con resultado mixto; la reducción de reglas heurísticas y la economía en producción no se han medido.
- Proyecto con muy pocas descargas (57) y sin likes; la versión actual se declara explícitamente como limitada y sujeta a iteración.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tbluhm/Tatubola-1
- Modelo base: https://huggingface.co/maritaca-ai/S5-nano
- Repositorio y documentación: no disponible
- Paper o blog técnico: no disponible
