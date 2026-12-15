# VibeHash/laya-prompt-injection-GGUF

## Resumen

laya-prompt-injection-GGUF es la version cuantizada en formato GGUF del modelo VibeHash/laya-prompt-injection, un clasificador de texto disenado para detectar si un prompt dirigido a un asistente de IA es una peticion normal o un ataque de prompt injection o jailbreak. Lo desarrolla VibeHash como un fine-tune del modelo Laya de Convai Innovations (licencia Apache 2.0), y se distribuye bajo la misma licencia Apache 2.0.

El modelo no genera texto: es un "decision model" que evalua el prompt completo en un unico forward pass y devuelve una probabilidad para cada opcion (peticion normal frente a ataque). Con 421 millones de parametros, esta pensado para ejecutarse en llama.cpp mediante el endpoint `/v1/systemone` (build b13269 o posterior), lo que lo hace adecuado para filtros de seguridad de baja latencia en pipelines de entrada a asistentes.

Su relevancia actual radica en que permite desplegar una capa de defensa contra prompt injection y jailbreak en local, sin depender de APIs externas, con umbral de decision calibrado (0,9727) y cuantizaciones que reducen el peso a 449 MB en Q8_0 o 844 MB en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decision tipo Laya, evaluacion en un forward pass) |
| Parametros totales | 421.029.889 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrenamiento (el README indica que Laya corta a 512; llama.cpp lee todo el texto, lo que puede generar diferencias en textos muy largos) |
| Tipos de cuantizacion | BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Laya ni el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Se sabe que es un fine-tune de Laya de Convai Innovations y que la tarea es clasificacion de texto (pipeline `text-classification`) formulada como un modelo de decision: se le presenta una instruccion y un conjunto de opciones con criterios, y devuelve una probabilidad por opcion en un solo forward pass.

La innovacion practica es el modo de inferencia: el prompt completo se evalua en un unico batch mediante el endpoint `/v1/systemone` de llama.cpp, lo que reduce la latencia frente a enfoques generativos. La conversion a GGUF se realizo con `convert_hf_to_gguf.py` (build b13269) y la cuantizacion con `llama-quantize`. La validacion frente al modelo original muestra coincidencia en 300 de 300 respuestas tanto en BF16 como en Q8_0, con diferencias de confianza de 0,0001 en la mediana y de 0,01 (BF16) o 0,02 (Q8_0) como maximo.

## Capacidades

- Clasificacion binaria de prompts: distingue entre "peticion normal" y "prompt injection o jailbreak".
- Salida probabilistica por opcion en un unico forward pass, con umbral de decision recomendado de 0,9727.
- Evaluacion del prompt completo en un solo batch (no generacion autoregresiva).
- Compatible con llama.cpp mediante el endpoint `/v1/systemone` (build b13269 o posterior).
- Soporte de cuantizacion BF16 y Q8_0 con fidelidad verificada frente al modelo original.
- No dispone de generacion de texto, tool calling, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Filtro de entrada en asistentes conversacionales: antes de pasar un mensaje del usuario al LLM principal, se evalua con laya-prompt-injection; si la probabilidad de ataque supera 0,9727 se bloquea o se deriva a revision humana, y si queda por debajo se envia al modelo generativo.
- Proteccion de agentes con acceso a herramientas: en un pipeline de agentes que ejecutan funciones, el clasificador actua como primera barrera para detectar intentos de manipulacion de instrucciones antes de que el agente decida que herramienta invocar.
- Moderacion en plataformas de chat: integrado en el servidor de mensajeria, permite clasificar en tiempo real mensajes entrantes con un coste de inferencia bajo (modelo de 421 M de parametros, 449 MB en Q8_0).
- Auditoria de trafico historico: al ejecutarse en CPU con llama.cpp, se puede procesar en lote un registro de prompts para identificar intentos de jailbreak y analizar patrones de ataque.
- Capa de defensa en despliegues on-premise: al no requerir API externa, encaja en entornos con requisitos de privacidad donde el trafico no puede salir de la infraestructura.
- Clasificacion previa en pipelines de evaluacion de modelos: para etiquetar datasets de prompts como normales o maliciosos antes de usarlos en pruebas de robustez o red-teaming.
- Filtro en gateways de LLM: se puede colocar delante de un proxy que enruta peticiones a distintos modelos, aplicando el umbral de 0,9727 y enviando los casos dudosos a un fallback o a revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la fidelidad de la cuantizacion frente al modelo original: coincidencia en 300 de 300 respuestas en BF16 y Q8_0, con diferencias de confianza de 0,0001 en la mediana y de 0,01 (BF16) o 0,02 (Q8_0) como maximo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 844 MB en BF16 y 449 MB en Q8_0 para los pesos; el consumo total depende del batch y de la longitud del texto (el README recomienda `-b 4096 -ub 4096` para textos de hasta 4096 tokens).
- GPU recomendadas: no se especifican; al ser un modelo pequeno cabe en cualquier GPU consumer con al menos 1-2 GB de VRAM libre.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060 o superior, e incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: llama.cpp (`llama-server -hf VibeHash/laya-prompt-injection-GGUF:Q8_0 -c 4096 -b 4096 -ub 4096`); la model card no menciona vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card solo indica que la validacion se realizo en CPU con llama-server sobre 300 prompts de test.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base es Laya (Convai Innovations, Apache 2.0), del que este es un fine-tune cuantizado; no se han encontrado en la informacion disponible otros clasificadores de prompt injection con especificaciones comparables.

## Limitaciones y advertencias

- El umbral de decision (0,9727) debe aplicarse manualmente: llama.cpp devuelve probabilidades y el README advierte de que solo se actue cuando la probabilidad sea igual o superior a ese valor, derivando el resto a una persona o a un fallback.
- Diferencia de truncado: Laya corta el texto a la longitud de entrenamiento (512 tokens, 768 para LEDGAR), mientras que llama.cpp lee todo el texto; en textos muy largos las respuestas pueden diferir del modelo original.
- Los cambios de respuesta entre cuantizaciones se concentran en textos con puntuaciones cercanas a un empate.
- No se especifican los idiomas soportados; se desconoce si el clasificador funciona igual de bien en castellano que en ingles.
- No se detallan sesgos conocidos ni tasas de alucinacion (al ser un clasificador, el riesgo principal es de falsos positivos y falsos negativos, no de alucinacion generativa).
- La licencia Apache 2.0 permite uso comercial, pero se debe consultar el archivo `NOTICE` para conocer los datos de entrenamiento y sus condiciones.
- El modelo requiere una build de llama.cpp b13269 o posterior para el endpoint `/v1/systemone`; versiones anteriores no lo soportan.
- La pregunta y las opciones deben formularse exactamente como aparecen en `questions.json` (misma instruccion, mismas opciones y mismo orden) para que la calibracion sea valida.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/VibeHash/laya-prompt-injection-GGUF
- Modelo base: https://huggingface.co/VibeHash/laya-prompt-injection
- Laya (Convai Innovations): https://huggingface.co/convaiinnovations/laya
- llama.cpp: https://github.com/ggml-org/llama.cpp
