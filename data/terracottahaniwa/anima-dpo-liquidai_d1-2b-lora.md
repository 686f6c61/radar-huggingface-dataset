# terracottahaniwa/anima-dpo-liquidai_d1-2b-lora

## Resumen

anima-dpo-liquidai_d1-2b-lora es un adaptador LoRA de tipo text-to-image publicado por el usuario terracottahaniwa sobre el modelo base circlestone-labs/Anima. No se trata de un modelo generativo completo, sino de un ajuste fino por preferencias (DPO) aplicado sobre un modelo de difusion ya existente, cuyo objetivo es modificar la percepcion estetica de las imagenes generadas.

El aspecto diferencial del proyecto es el metodo de construccion del dataset de preferencias: en lugar de usar anotadores humanos, se empleo el modelo de lenguaje LiquidAI/d1-2B como juez, preguntandole cual de dos imagenes generadas con el mismo prompt resultaba "mas atractiva esteticamente". Las respuestas del juez se usaron para entrenar el LoRA mediante DPO durante 1000 pasos, filtrando empates y pares con veredictos contradictorios al invertir el orden de presentacion.

El resultado es un adaptador de bajo rango que, segun el autor, actua como un ajuste de estilo y calidad: a fuerza 1.0 altera detalles y siluetas, y moviendo la fuerza en el rango de -10.0 a 10.0 puede usarse como un deslizador de calidad. Es relevante como ejemplo de destilacion de preferencias de un LLM juez hacia un modelo de difusion, un patron de alineacion automatica que evita el coste de anotacion humana. La informacion publica disponible es muy limitada: el repositorio figura con 0.0 GB, sin descargas ni likes, y sin licencia ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image circlestone-labs/Anima |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a difusion; el prompt de texto del modelo base no se especifica) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en el formato del repo; no se detallan variantes) |
| Idiomas soportados | no disponible (los prompts de entrenamiento fueron 100 prompts en ingles) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0.0 GB en el momento de la consulta) |

## Arquitectura y entrenamiento

El adaptador se construye sobre circlestone-labs/Anima, un modelo de difusion text-to-image cuyo detalle arquitectonico interno no se documenta en la informacion disponible. El LoRA introduce matrices de bajo rango entrenadas mediante DPO (Direct Preference Optimization), una tecnica que ajusta el modelo para favorecer las salidas preferidas frente a las rechazadas sin necesidad de un reward model separado.

El pipeline de datos consistio en 100 prompts en ingles de lenguaje natural que describen situaciones variadas. Para cada par de comparacion se eligio un prompt al azar y se generaron dos imagenes con ese mismo prompt. Al juez LiquidAI/d1-2B se le formulo la pregunta "Which of the two images is more aesthetically pleasing?" con respuesta forzada a "first", "second" o "tie". Para mitigar el sesgo de posicion del juez, cada par se evaluo dos veces intercambiando el orden de las imagenes, descartando los pares con empate o con veredictos contradictorios. Solo se usaron pares con ganador consistente y el entrenamiento se ejecuto durante 1000 pasos. No se especifican hiperparametros como rango del LoRA, tasa de aprendizaje, beta de DPO ni composicion final del dataset tras el filtrado.

## Capacidades

- Generacion de imagenes text-to-image condicionada por el modelo base Anima, con el estilo y sesgo estetico inducidos por el LoRA.
- Modulacion de calidad y detalle mediante la fuerza del LoRA, ajustable en el rango de -10.0 a 10.0.
- Alteracion de detalles y siluetas a fuerza 1.0, segun el autor.
- Uso como deslizador de calidad estetica: valores positivos o negativos desplazan la salida hacia o desde la preferencia aprendida del juez d1-2B.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un adaptador de difusion, no un modelo de lenguaje.
- Capacidades multilingues: no documentadas; los prompts de entrenamiento son en ingles.
- No dispone de modo thinking, vision de entrada ni audio.

## Casos de uso

- Ajuste estetico de un pipeline de generacion con Anima: cargar el LoRA con fuerza entre 0.5 y 1.5 para desplazar el estilo de las imagenes hacia el gusto aprendido del juez d1-2B, sin reentrenar el modelo base.
- Deslizador de calidad en interfaces creativas: exponer la fuerza del LoRA en el rango -10.0 a 10.0 como control de usuario para explorar variaciones de detalle y silueta en una misma semilla y prompt.
- Generacion de variantes para seleccion de arte conceptual: producir pares de imagenes con y sin el adaptador y usarlas en revisiones de direccion de arte, aprovechando el cambio de detalle a fuerza 1.0.
- Experimentacion en alineacion automatica: servir como referencia reproducible para investigar la destilacion de preferencias de un LLM juez (d1-2B) hacia un modelo de difusion mediante DPO.
- Prototipado de estilos para ilustracion: combinar el LoRA con prompts detallados en ingles (como el ejemplo de la model card con "masterpiece, best quality, score_7, safe, hatsune miku, dynamic pose") para obtener resultados con la estetica inducida.
- Docencia y divulgacion sobre DPO en difusion: usar el flujo descrito (100 prompts, juicio por pares, doble evaluacion con orden invertido, filtrado de empates y contradicciones, 1000 pasos) como caso de estudio de un pipeline de preferencias sin anotacion humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende enteramente del modelo base circlestone-labs/Anima, cuyas especificaciones no se detallan.
- GPU recomendadas: no disponible; el adaptador LoRA anade una sobrecarga minima sobre el modelo base.
- Compatibilidad con GPU de consumo: no determinada; depende del modelo base y de su cuantizacion.
- Opciones de despliegue: no documentadas; el adaptador es un LoRA y requiere el ecosistema del modelo base (no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que ademas no son herramientas de difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada adaptadores LoRA comparables sobre el mismo modelo base ni alternativas de alineacion por DPO con juez LLM documentadas con datos verificables.

## Limitaciones y advertencias

- Sesgo estetico inducido: el LoRA refleja la preferencia de LiquidAI/d1-2B, no un consenso estetico general; puede favorecer un estilo concreto y reducir diversidad visual.
- Dataset de preferencias pequeno: solo 100 prompts en ingles y un subconjunto tras filtrar empates y contradicciones, lo que limita la cobertura de estilos y temas.
- Riesgo de sobreajuste a la distribucion de prompts de entrenamiento y de degradacion de la coherencia a fuerzas altas del LoRA (hasta 10.0).
- Sesgo de posicion del juez mitigado pero no eliminado: el filtrado por doble evaluacion reduce, no garantiza, la ausencia de ruido en las etiquetas de preferencia.
- Idiomas: prompts de entrenamiento en ingles; el comportamiento con prompts en castellano no esta documentado.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni las obligaciones derivadas del modelo base circlestone-labs/Anima, cuya licencia debe verificarse por separado.
- Repositorio vacio o incompleto en el momento de la consulta (0.0 GB, 0 descargas, 0 likes): no se garantiza la disponibilidad de los pesos ni su integridad.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto (MMLU, HumanEval, GSM8K) ni usarse para tareas de razonamiento o codigo.

## Enlaces

- Hugging Face: https://huggingface.co/terracottahaniwa/anima-dpo-liquidai_d1-2b-lora
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- Juez utilizado: https://huggingface.co/LiquidAI/d1-2B
