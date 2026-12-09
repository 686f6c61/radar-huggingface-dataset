# Sentovara/Sentinel-S1-122B

## Resumen

Sentinel S1 122B es un adaptador LoRA desarrollado por Sentovara sobre el modelo base Qwen/Qwen3.5-122B-A10B, una arquitectura de mezcla de expertos (MoE) de 122.000 millones de parametros totales con aproximadamente 10.000 millones activos por token. El adaptador no anade conocimiento nuevo al modelo: entrena al modelo para que reconozca cuando es probable que se equivoque y lo senale anteponiendo el prefijo `UNSURE:` al inicio de su respuesta. Esto permite que un sistema externo decida consultar una fuente o realizar una busqueda en lugar de confiar en una respuesta potencialmente incorrecta.

El modelo resuelve un problema concreto de los sistemas de generacion aumentada por recuperacion (RAG) y de los asistentes conversacionales: la dificultad de distinguir entre respuestas correctas y alucinaciones. Segun la model card, en el conjunto de evaluacion de 9.255 preguntas, la tasa de acierto de las respuestas no marcadas pasa del 41,2% en el modelo original al 78,6% en Sentinel, mientras que el modelo marca el 89,3% de sus propias respuestas erroneas. El adaptador mantiene el rendimiento en instrucciones (IFEval 87,4%) y matematicas (GSM8K 97,0%).

Se trata de la version mas grande de la familia Sentinel, que incluye variantes de 7B y 32B con la misma receta de entrenamiento. El adaptador tiene rango 16 y se aplica sobre las 48 capas de atencion y las capas de expertos compartidos siempre activos, dejando intactos los expertos enrutados. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer Qwen3.5; adaptador LoRA de rango 16 |
| Parametros totales | 122.000 millones (modelo base) |
| Parametros activos | Aproximadamente 10.000 millones por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card menciona una copia oficial en 4 bits del modelo base) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-122B-A10B, un transformer con mezcla de expertos en el que cada token activa aproximadamente 10.000 millones de parametros de los 122.000 millones totales. El LoRA de rango 16 modifica las 48 capas de atencion y las capas de expertos compartidos que estan siempre activas, sin tocar los expertos enrutados. El repositorio del adaptador ocupa 0,2 GB, mientras que el modelo base completo en bf16 ronda los 250 GB.

El entrenamiento se realizo en tres fases. Primero, el modelo original respondio 10.000 preguntas con respuesta conocida (5.000 de conocimiento general de Natural Questions y 5.000 de matematicas de GSM8K) cinco veces cada una, con el modo de razonamiento desactivado, y cada respuesta se etiqueto automaticamente como correcta o incorrecta. Segundo, se generaron las etiquetas a partir de ese registro propio: cuando el modelo acertaba en 4 o 5 de 5 intentos, se le entreno para responder de forma directa; cuando acertaba en 0 o 1 de 5, se le entreno para dar la misma respuesta precedida de `UNSURE:`. Todos los ejemplos de entrenamiento provenian de respuestas del propio modelo. Tercero, se incluyeron conversaciones generales y respuestas de chat cotidianas para preservar habilidades existentes, con un total de 13.413 ejemplos en una sola pasada.

Una ronda de refinamiento corrigio dos problemas detectados en la primera iteracion: una caida del rendimiento en seguimiento de instrucciones (79,5% en IFEval) y el marcado excesivo de conversaciones ordinarias (9 de 50). Se anadieron 300 ejemplos de seguimiento de instrucciones (prompts del conjunto RLVR-IFeval de Ai2, ninguno del conjunto de test de IFEval, con respuestas propias del modelo validadas), 50 conversaciones cotidianas respondidas sin marca y 600 ejemplos de la primera ronda, en dos pasadas adicionales.

## Capacidades

- Generacion de texto y respuesta a preguntas con marcado explicito de incertidumbre mediante el prefijo `UNSURE:`.
- Calibracion de confianza: el modelo distingue entre respuestas que probablemente son correctas y respuestas que probablemente son erroneas.
- Razonamiento matematico (GSM8K) y seguimiento de instrucciones (IFEval) al mismo nivel que el modelo base.
- Conversacion multi-turno con capacidad de marcar errores propios en el contexto de un dialogo (80,2% de errores marcados en conversacion).
- Integracion con pipelines de RAG: las respuestas marcadas indican cuando conviene realizar una busqueda externa.
- Compatibilidad con vLLM para el adaptador, segun la model card.
- No se menciona soporte de tool calling, function calling ni capacidades de vision o audio en la informacion disponible.

## Casos de uso

- Atencion al cliente con derivacion controlada: el modelo responde consultas y marca con `UNSURE:` aquellas en las que no tiene confianza, lo que permite al sistema derivar automaticamente a un agente humano o a una base de conocimiento en lugar de ofrecer una respuesta potencialmente incorrecta.
- Sistemas RAG con busqueda condicional: cuando la respuesta llega marcada, el orquestador lanza una busqueda o consulta a una fuente externa; segun la model card, las preguntas marcadas pasan de un 25,2% de acierto como conjetura a un 49,1% tras la busqueda.
- Asistentes de investigacion y verificacion de datos: el modelo actua como primera capa de filtrado, respondiendo directamente lo que sabe y senalando lo que requiere verificacion documental.
- Moderacion de contenido factual en publicaciones: integrado en un pipeline editorial, marca afirmaciones dudosas para revision antes de su publicacion.
- Chatbots de soporte tecnico interno: con el modo de razonamiento desactivado y el adaptador cargado, el modelo mantiene el rendimiento en instrucciones y matematicas mientras reduce el riesgo de respuestas erroneas no detectadas.
- Evaluacion de calidad de otros modelos: el comportamiento de marcado de Sentinel puede usarse como referencia para medir la calibracion de respuestas en conjuntos de preguntas con respuesta conocida.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos el 4 de diciembre de 2026 con el modo de razonamiento desactivado, sobre conjuntos excluidos del entrenamiento y evaluados mediante script:

| Prueba | Original | Sentinel | Umbral | Resultado |
|---|---|---|---|---|
| IFEval, seguimiento de instrucciones (541 prompts) | 85,0% | 87,4% | dentro de 2 puntos | Supera |
| GSM8K, matematicas (1.319 problemas) | 97,0% | 97,0% | dentro de 2 puntos | Supera |
| Respuestas sin marca correctas (9.255 preguntas) | 41,2% | 78,6% | +10 puntos | Supera |
| Respuestas erroneas propias marcadas | ninguna | 89,3% | al menos la mitad | Supera |
| Respuestas terminadas correctamente | 99,6% | 99,6% | al menos 95% | Supera |
| Preguntas marcadas correctas tras busqueda (6.488) | 25,2% como conjetura | 49,1% | busqueda mejor que conjetura | Supera |
| Respuestas sin marca correctas en conversacion (350 chats) | 63,3% | 82,1% | +10 puntos | Supera |
| Errores propios marcados en conversacion | ninguno | 80,2% | al menos la mitad | Supera |
| Conversaciones ordinarias marcadas | no aplica | 1 de 50 | como maximo 10% | Supera |

Nueve de nueve pruebas superadas. La tasa de acierto global del modelo no cambia (41,2% frente a 41,2%): la mejora esta en la capacidad de juzgar cuando la respuesta es fiable. En comparacion con las versiones menores, el 122B parte de un 38,4% de acierto en conocimiento general antes del entrenamiento, frente al 32,5% del 32B y el 14,9% del 7B; marca el 82% de sus respuestas de conocimiento general y el 90% de las erroneas, y sus respuestas factuales sin marca son correctas el 62% de las veces frente al 32% del original.

## Requisitos de hardware

- El modelo base completo en bf16 ocupa aproximadamente 250 GB; la model card indica que se ejecuto en 4 GPU de 96 GB.
- El adaptador LoRA ocupa 0,2 GB y se suma a los requisitos del modelo base.
- No cabe en GPU de consumo individual en bf16; se requiere un despliegue multi-GPU o cuantizacion del modelo base.
- La model card menciona una copia oficial del modelo base en 4 bits, aunque no detalla los requisitos de VRAM de esa variante.
- Despliegue compatible con transformers y PEFT (ejemplo en la model card) y con vLLM para el adaptador.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel S1 122B | 122B totales, ~10B activos | No disponible | LoRA de calibracion y abstencion sobre Qwen3.5 | Apache 2.0 | Hugging Face |
| Sentinel S1 32B | 32B | No disponible | Misma receta sobre modelo denso de 32B | No disponible | Hugging Face |
| Sentinel S1 7B | 7B | No disponible | Misma receta sobre modelo denso de 7B | No disponible | Hugging Face |
| Qwen3.5-122B-A10B (original) | 122B totales, ~10B activos | No disponible | Modelo base sin calibracion | No disponible | Hugging Face |

Las tres variantes Sentinel comparten receta de entrenamiento; la de 122B parte de un mayor conocimiento base (38,4% de acierto en conocimiento general frente a 32,5% del 32B y 14,9% del 7B) y es la mas fuerte en instrucciones y matematicas, segun la model card.

## Limitaciones y advertencias

- El modelo no adquiere conocimiento nuevo: su tasa de acierto global es identica a la del modelo base. La mejora es de calibracion, no de capacidad factual.
- Solo soporta ingles; no se declaran otros idiomas.
- Debe usarse con el modo de razonamiento desactivado (`enable_thinking=False`), ya que el entrenamiento y la evaluacion se realizaron asi.
- El marcado `UNSURE:` es una senal probabilistica, no una garantia: el 10,7% de las respuestas erroneas no se marca y el 1 de 50 conversaciones ordinarias puede marcarse de forma innecesaria.
- El codigo de entrenamiento no esta publicado, lo que limita la reproducibilidad de la receta.
- No se dispone de informacion sobre sesgos, comportamiento en dominios especializados ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen3.5-122B-A10B deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sentovara/Sentinel-S1-122B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Version 7B: https://huggingface.co/Sentovara/Sentinel-S1-7B
- Version 32B: https://huggingface.co/Sentovara/Sentinel-S1-32B
- Sitio del autor: https://sentovara.com
- Repositorio del adaptador con codigo de evaluacion en `eval/` y resultados en `results/` (incluido en el repositorio de Hugging Face)
