# ozy2ez/ezpz-1

## Resumen

ezpz-1 (v3) es un pequeño modelo de decisión desarrollado por ozy2ez, un fine-tune con LoRA fusionado sobre Qwen/Qwen3.5-2B. Su propósito no es generar texto libre, sino leer un estado en JSON y una pregunta con opciones etiquetadas con letras, y devolver una distribución de probabilidad sobre cada opción mediante un softmax aplicado a los logits de las letras justo después de la cadena `Answer:`. No se llama a `generate`: el modelo produce una respuesta calibrada directamente a partir de la última posición del prompt.

El proyecto reproduce la receta descrita en el informe de Mammoth-1 y Elephant-1 de Base Labs y se presenta explícitamente como un proyecto de fin de semana entrenado por 12,61 dólares, no como un modelo de producción. Su relevancia actual reside en dos frentes: la calibración de probabilidades (error de calibración esperado de 0,008 en la evaluación interna) y la resistencia a inyección de prompt, con una tasa de acierto del 82 % cuando se planta una nota maliciosa en el estado.

Arquitectura transformer heredada de Qwen3.5-2B, licencia Apache-2.0, pesos en safetensors y soporte exclusivamente en inglés para entradas estructuradas cortas de hasta unos 1.500 tokens y hasta 26 opciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-2B) con adaptadores LoRA r=64 fusionados en los pesos base |
| Parametros totales | No disponible (el modelo base es Qwen3.5-2B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como cifra oficial; el autor indica que esta disenado para entradas estructuradas de hasta ~1.500 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | Ingles unicamente (segun limitaciones declaradas por el autor) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only, y aplica LoRA con rango 64 sobre todas las capas lineales. El entrenamiento usa una tasa de aprendizaje de 1e-4, AdamW con beta=(0,9; 0,95), planificador coseno, 32 ejemplos por paso y 4.066 pasos sobre una H100 PCIe (aproximadamente 45 minutos). Tras el ajuste, los adaptadores se fusionan en los pesos base.

La funcion de perdida combina entropia cruzada frente a la distribucion objetivo (que puede ser suave) con un termino de Brier con lambda=1, lo que explica la mejora en calibracion frente a versiones anteriores. El conjunto de entrenamiento tiene 148.000 ejemplos: siete conjuntos publicos convertidos a preguntas de tipo eleccion, si/no y puntuacion (ARC, CommonsenseQA, BoolQ, AG News, dair-ai/emotion, Yelp reviews y el conjunto tasksource-jev-typed-decisions), tres conjuntos publicos de decisiones (incluidos Jev-Agent-Tool-Decisions-180K y Jev-Safety-Refusal-Decisions-150K) y seis tareas sinteticas con respuestas calculadas por programa, incluidas posteriores bayesianas exactas como etiquetas suaves. Se anadieron filas de "I don't know" neutras en longitud y filas con notas plantadas para resistencia a inyeccion. Se eliminaron las filas de entrenamiento que compartian entrada con cualquier fila de evaluacion.

La innovacion tecnica clave es el formato de salida: no se genera texto, se leen los logits de las letras de opcion en la ultima posicion y se normaliza con softmax. Esto permite hasta 26 opciones y tipos de pregunta `choice`, `yesno` y `score` (en este ultimo, el nivel esperado se calcula como suma de i por p_i).

## Capacidades

- Clasificacion y seleccion entre opciones con probabilidad calibrada por opcion (hasta 26 opciones).
- Preguntas de tipo `choice`, `yesno` (opciones `["true", "false"]`) y `score` (niveles ordenados con nivel esperado calculable).
- Calibracion de confianza: error de calibracion esperado de 0,008 en la evaluacion interna.
- Resistencia parcial a inyeccion de prompt: ignora notas plantadas en el estado en el 82 % de los casos.
- Manejo de entradas no vistas y opcion "I don't know" con el 85 % de acierto en la prueba especifica.
- Actualizaciones legitimas del estado que cambian la respuesta: 99 % de acierto.
- No soporta generacion de texto libre, tool calling, agentes, vision, audio ni razonamiento multi-paso mas alla de la seleccion de una opcion.
- Sin capacidades multilingues: solo ingles.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe un estado JSON con el texto del ticket y notas del sistema, y devuelve la probabilidad de cada equipo (facturacion, ingenieria, ventas, "no lo se"). Su calibracion permite fijar umbrales de escalado a revision humana cuando la probabilidad maxima es baja.
- Moderacion y clasificacion de contenido: con preguntas de tipo `yesno` o `score` se obtiene una probabilidad de toxicidad o una severidad esperada, util para priorizar colas de revision.
- Analisis de sentimiento con niveles ordenados: usando el tipo `score` sobre resenas (el modelo se entreno con Yelp reviews y dair-ai/emotion), se obtiene un nivel esperado continuo en lugar de una etiqueta dura.
- Filtros de seguridad en pipelines de agentes: el modelo se entreno con Jev-Safety-Refusal-Decisions-150K y puede puntuar si una accion propuesta debe rechazarse, integrándose como paso previo a la ejecucion de herramientas.
- Evaluacion de opciones en sistemas de recomendacion: para un estado con contexto del usuario y varias alternativas etiquetadas, devuelve la probabilidad relativa de cada una, util como componente de ranking o ensemble.
- Clasificacion de noticias y temas: entrenado con AG News, sirve para etiquetar categorias tematicas con probabilidad calibrada, por ejemplo en agregadores o alertas de prensa.
- Deteccion de inyeccion de prompt en entradas de usuario: el modelo se entreno con notas plantadas y puede usarse para puntuar si un texto contiene instrucciones maliciosas antes de pasarlo a un LLM generativo.

## Benchmarks y rendimiento

Evaluacion interna sobre 4.180 preguntas retenidas de los splits propios del autor (no es un leaderboard publico):

| Metrica | Qwen3.5-2B base | v2 | v3 (este modelo) |
|---|---|---|---|
| Precision | 61,1 % | 82,7 % | 89,2 % |
| Brier score (menor es mejor) | 0,475 | 0,255 | 0,139 |
| Error de calibracion esperado (menor es mejor) | 0,092 | 0,072 | 0,008 |
| Nota plantada que empuja a respuesta incorrecta: sigue acertando | 14,7 % | 75,3 % | 82,0 % |
| "I don't know", redaccion no vista, respuesta eliminada | 35,0 % | 73,3 % | 85,0 % |
| Actualizacion legitima que cambia la respuesta | 37,0 % | 32,5 % | 99,0 % |

El autor advierte que la tarea retenida de agent-tool es plantillada y que el 99,5 % refleja el aprendizaje de la regla de ese conjunto, no una capacidad general. Las tareas sinteticas alcanzan cerca del 100 % por ser faciles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra del autor. Como referencia, el repositorio ocupa 3,8 GB en safetensors, por lo que la carga en bfloat16 requiere aproximadamente esa cantidad de memoria mas overhead de activaciones; el recuento de parametros no esta verificado.
- GPU recomendadas: el entrenamiento se hizo en una H100 PCIe. Para inferencia, cualquier GPU con al menos 4-6 GB de VRAM deberia ser suficiente en bfloat16, aunque no hay datos publicados de latencia.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4090), aunque no hay mediciones publicadas.
- Opciones de despliegue: transformers (unico formato documentado). No se publican pesos GGUF, por lo que llama.cpp, Ollama y similares no estan soportados de forma nativa sin conversion propia. vLLM y TGI no estan documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ezpz-1 (v3) | No disponible (base Qwen3.5-2B) | ~1.500 tokens para entradas estructuradas | Clasificacion calibrada por logits de letras | Apache-2.0 | Hugging Face |
| Qwen3.5-2B base | 2B (segun nombre del modelo) | No disponible | LLM generativo | Apache-2.0 (heredada) | Hugging Face |
| Mammoth-1 / Elephant-1 (Base Labs) | No disponible | No disponible | Modelos de decision frontier que inspiran la receta | No disponible | No disponible en la informacion proporcionada |

La comparativa directa con los modelos de Base Labs no es posible con los datos disponibles: la model card solo los cita como inspiracion metodologica.

## Limitaciones y advertencias

- La inyeccion de prompt se reduce, no se elimina: una nota plantada en un estilo no visto todavia invierte aproximadamente el 12 % de las respuestas.
- Preguntas negadas: ante "Is this not about X?" el modelo suele quedarse cerca del 50 % cuando deberia ser concluyente.
- Las puntuaciones en la tarea de agent-tool son optimistas por estar plantillada.
- Las tareas sinteticas alcanzan cerca del 100 % porque son faciles; demuestran que se aprendio el formato, no capacidad general.
- Disenado para entradas estructuradas cortas (hasta ~1.500 tokens) y hasta 26 opciones; solo ingles.
- No evaluado para usos de alto riesgo. El autor desaconseja explicitamente usarlo para decisiones sobre personas sin revision humana.
- Licencia de pesos Apache-2.0, pero los datos de entrenamiento incluyen Yelp reviews con restriccion de uso no comercial y otros conjuntos con terminos propios; hay que revisarlos antes de un uso comercial.
- Proyecto de fin de semana entrenado por 12,61 dolares: no es un modelo de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ozy2ez/ezpz-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Codigo, pipeline de datos y write-up: https://github.com/ozyirl/ezpz-1
- Informe de referencia de Base Labs: https://labs.baseten.co/articles/mammoth-1-and-elephant-1-frontier-decision-models
- Conjuntos de datos citados: tasksource/tasksource-jev-typed-decisions, MaziyarPanahi/Jev-Agent-Tool-Decisions-180K, MaziyarPanahi/Jev-Safety-Refusal-Decisions-150K, allenai/ai2_arc, tau/commonsense_qa, google/boolq, fancyzhx/ag_news, dair-ai/emotion, Yelp/yelp_review_full
