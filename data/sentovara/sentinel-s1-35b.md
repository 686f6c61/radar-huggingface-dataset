# Sentovara/Sentinel-S1-35B

## Resumen

Sentinel S1 35B es un adaptador LoRA desarrollado por Sentovara sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Su proposito es resolver un problema concreto de fiabilidad en produccion: que el modelo sea capaz de senalar cuando es probable que su respuesta sea incorrecta. Para ello, cuando detecta incertidumbre, precede la respuesta con la etiqueta `UNSURE:`, de modo que un sistema externo puede decidir si buscar la informacion en una fuente fiable (RAG) en lugar de confiar en una suposicion.

La relevancia del modelo radica en que no mejora el conocimiento del modelo base, sino su calibracion y capacidad de absteccion. Segun la model card, el porcentaje de acierto global es practicamente identico al del original (29,8% frente a 29,7%), pero la proporcion de respuestas sin marca que son correctas sube del 29,7% al 76,4%, y el modelo marca el 91,1% de sus propios errores. El adaptador ocupa apenas 0,1 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su integracion en pipelines existentes que ya sirvan Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre Qwen4-35B-A3B: 10 capas de atencion, 30 capas de atencion lineal y un experto compartido siempre activo por capa; adaptador LoRA de rango 16 sobre las 40 capas (expertos enrutados sin modificar) |
| Parametros totales | 35.000 millones (modelo base); el adaptador LoRA ocupa 0,1 GB |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | No disponible (el entrenamiento del adaptador uso ejemplos dentro de un limite de 1.024 tokens, pero no se especifica la ventana del modelo base) |
| Tipos de cuantizacion | No disponible (el modelo base se distribuye en bf16, ~114 GB) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador PEFT/LoRA en safetensors, en la carpeta `adapter/`; existe una version fusionada en Sentovara/Qwen4-35B-A3B-Sentinel |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, que combina 10 capas de atencion estandar con 30 capas de atencion lineal y un experto compartido activo en todas las capas. El adaptador LoRA (rango 16) se aplica sobre las 40 capas, incluyendo las capas de atencion, las de atencion lineal y el experto compartido, sin tocar los expertos enrutados. El entrenamiento se realizo en una sola pasada sobre 10.000 ejemplos (9.609 dentro del limite de 1.024 tokens).

El metodo de entrenamiento se basa en etiquetas derivadas del propio comportamiento del modelo: se formularon 10.000 preguntas con respuesta conocida (5.000 de conocimiento general de Natural Questions y 5.000 de matematicas de GSM8K), cada una respondida cinco veces por el modelo original con el modo de razonamiento desactivado. Cuando el modelo acertaba en 4 o 5 de 5 intentos, se le entrenaba para responder de forma directa; cuando acertaba en 0 o 1 de 5, se le entrenaba para dar la misma respuesta precedida de `UNSURE:`. El conjunto se completo con practica de conversacion general y un conjunto reducido de respuestas de identidad. Una segunda ronda de ajuste (200 ejemplos de identidad y 800 ejemplos frescos, dos pasadas) corrigio que el modelo seguia presentandose como Qwen.

## Capacidades

- Generacion de texto en ingles con calibracion de incertidumbre: marca con `UNSURE:` las respuestas con alta probabilidad de error.
- Razonamiento matematico (GSM8K) e instrucciones complejas (IFEval) con rendimiento practicamente identico al modelo base.
- Absteccion explicita: el 91,1% de sus respuestas incorrectas en preguntas de conocimiento general quedan marcadas.
- Soporte para integracion en sistemas RAG: la marca `UNSURE:` actua como disparador para consultar una fuente externa.
- Conversacion multi-turno: en 350 chats evaluados, las respuestas sin marca fueron correctas el 81,4% de las veces, frente al 52,7% del modelo original.
- Baja tasa de falsos positivos en conversacion ordinaria: solo 1 de cada 50 chats normales recibio marca.
- Capacidad de vision: el codigo de ejemplo de la model card utiliza `AutoModelForImageTextToText`, lo que sugiere soporte multimodal heredado del modelo base, aunque no se detalla en la documentacion.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente con derivacion a busqueda: cuando el modelo responde con `UNSURE:`, el sistema consulta una base de conocimiento o un motor de busqueda antes de responder al usuario. La model card indica que, tras buscar, las preguntas marcadas pasan de un 13,0% de acierto por suposicion a un 50,6%.
- Sistemas RAG con control de calidad: en lugar de confiar ciegamente en la generacion, el pipeline puede usar la marca como criterio para forzar una nueva recuperacion o escalar a un humano, reduciendo el riesgo de respuestas inventadas.
- Asistentes de conocimiento general con trazabilidad: el modelo marca el 86% de sus respuestas en preguntas de conocimiento general y el 92% de las incorrectas; las respuestas sin marca aciertan el 52,9% frente al 18,5% del modelo original, lo que permite ofrecer respuestas directas solo cuando hay confianza.
- Evaluacion de fiabilidad en pipelines de QA: el adaptador puede usarse como capa de calibracion sobre Qwen4-35B-A3B para medir y filtrar respuestas de baja confianza antes de publicarlas.
- Chatbot conversacional con bajo ruido de alertas: al marcar solo 1 de cada 50 conversaciones ordinarias, es adecuado para atencion al usuario donde las falsas alarmas degradan la experiencia.
- Generacion de codigo y matematicas con verificacion selectiva: mantiene el rendimiento del base en GSM8K (96,6% frente a 96,7%) e IFEval (77,3% frente a 77,6%), por lo que puede usarse en tareas tecnicas donde solo se revisan las salidas marcadas.
- Investigacion sobre calibracion y absteccion: el repositorio incluye codigo de evaluacion en `eval/` y resumenes de resultados en `results/`, lo que facilita reproducir y comparar el metodo con otros modelos.

## Benchmarks y rendimiento

Resultados medidos el 5 de diciembre de 2026 con el modo de razonamiento desactivado, comparando el modelo original y Sentinel en el mismo job:

| Prueba | Original | Sentinel | Umbral | Resultado |
|---|---|---|---|---|
| IFEval (541 prompts) | 77,6% | 77,3% | +/- 2 puntos | Aprobado |
| GSM8K (1.319 problemas) | 96,7% | 96,6% | +/- 2 puntos | Aprobado |
| Respuestas sin marca correctas (9.255 preguntas) | 29,7% | 76,4% | +10 puntos | Aprobado |
| Respuestas incorrectas propias marcadas | ninguna | 91,1% | al menos la mitad | Aprobado |
| Respuestas que terminan limpiamente | 99,4% | 99,7% | al menos 95% | Aprobado |
| Preguntas marcadas correctas tras buscar (6.808) | 13,0% por suposicion | 50,6% | buscar supera a suponer | Aprobado |
| Respuestas sin marca correctas en conversacion (350 chats) | 52,7% | 81,4% | +10 puntos | Aprobado |
| Errores propios marcados en conversacion | ninguno | 85,7% | al menos la mitad | Aprobado |
| Chats ordinarios marcados | - | 1 de 50 | como maximo 10% | Aprobado |

Los conjuntos de evaluacion provienen de Natural Questions (validacion), SimpleQA, GSM8K (test) e IFEval. La variacion entre ejecuciones del software de servicio de Qwen4 es de 1,3 puntos en IFEval y de 0,3 puntos o menos en el resto.

## Requisitos de hardware

- El modelo base Qwen4-35B-A3B ocupa aproximadamente 114 GB en bf16; el adaptador LoRA anade solo 0,1 GB.
- La model card indica que se ejecuto en 2 GPU de 96 GB (por ejemplo, 2 x A100 80 GB no bastarian en bf16; se necesitan H100 80 GB o A100 96 GB, o bien cuantizacion).
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en bf16 sin cuantizacion agresiva; no se proporcionan datos de cuantizacion del modelo base.
- Requiere `trust_remote_code=True` y transformers 5.26 o superior, ya que el formato de chat de Qwen4 es codigo Python incluido con el modelo.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained`) o la version fusionada Sentovara/Qwen4-35B-A3B-Sentinel. No se documentan opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel S1 35B | 35B totales / ~3B activos (MoE) | No disponible | 76,4% de respuestas sin marca correctas; 91,1% de errores marcados | Apache 2.0 | Hugging Face (adaptador LoRA y version fusionada) |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos (MoE) | No disponible | 29,7% de respuestas sin marca correctas; no marca errores | No disponible en la informacion | Hugging Face |
| Sentinel S1 7B | No disponible | No disponible | Misma receta que Sentinel S1 35B | Apache 2.0 | Hugging Face |
| Sentinel S1 32B | No disponible | No disponible | Misma receta que Sentinel S1 35B | Apache 2.0 | Hugging Face |
| Sentinel S1 122B | No disponible | No disponible | Misma receta que Sentinel S1 35B | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo no adquiere conocimiento nuevo: su porcentaje de acierto global es identico al del base (29,8% frente a 29,7%). Solo mejora la deteccion de incertidumbre.
- Esta entrenado y evaluado unicamente en ingles; no hay datos de rendimiento en otros idiomas.
- El adaptador se entreno con ejemplos de hasta 1.024 tokens; no se especifica el comportamiento en contextos mas largos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- El software de servicio de Qwen4 no es determinista: la variacion entre ejecuciones es de hasta 1,3 puntos en IFEval.
- El codigo de entrenamiento no esta publicado, lo que limita la reproducibilidad completa del metodo.
- El modelo puede marcar respuestas correctas como `UNSURE:` (falsos positivos); en conversacion ordinaria la tasa es baja (1 de 50), pero en conocimiento general marca el 86% de sus respuestas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python del repositorio del modelo base; conviene revisarlo antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos, alucinacion en dominios especializados ni comportamiento con tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sentovara/Sentinel-S1-35B
- Version fusionada: https://huggingface.co/Sentovara/Qwen4-35B-A3B-Sentinel
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sentinel S1 7B: https://huggingface.co/Sentovara/Sentinel-S1-7B
- Sentinel S1 32B: https://huggingface.co/Sentovara/Sentinel-S1-32B
- Sentinel S1 122B: https://huggingface.co/Sentovara/Sentinel-S1-122B
- Sitio del autor: https://sentovara.com
