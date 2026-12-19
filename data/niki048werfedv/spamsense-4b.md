# Niki048werfedv/spamsense-4b

## Resumen

SpamSense-4B es un adaptador LoRA de rango 16 entrenado sobre el modelo base Qwen/Qwen3.5-4B, publicado por el usuario Niki048werfedv. Su tarea es clasificar mensajes SMS en ingles como spam o ham y anadir una justificacion de una linea. No es un modelo completo, sino un adaptador PEFT que debe cargarse junto al modelo base para funcionar.

El adaptador se entreno con el conjunto UCI SMS Spam Collection (Almeida e Hidalgo, 2011) reformulado como instrucciones. El proceso, denominado Adaption Adaptive Data + AutoScientist, reescribio etiquetas de una sola palabra en respuestas de tipo "etiqueta + razon" y elimino aproximadamente un 4% de filas donde la etiqueta reescrita no coincidia con la humana. El conjunto final de entrenamiento tiene 1.291 filas (259 spam), con un test reservado de 100 mensajes (50 spam, 50 ham). AutoScientist completo una iteracion de LoRA con 3 epocas.

Es relevante como ejemplo de adaptacion ligera y automatizada de un modelo de 4B a una tarea de clasificacion con justificacion, aunque el repositorio tiene 0 descargas y 0 likes, y la evaluacion propia del autor sobre el test reservado sigue pendiente. El unico dato de rendimiento reportado es un win rate de 0,8279 frente al modelo base segun el evaluador de Adaption, que no es una cifra de exactitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre transformer Qwen3.5-4B |
| Parametros totales | No disponible (adaptador; el base Qwen3.5-4B tiene ~4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (SMS en ingles unicamente, segun limitaciones del autor) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 aplicado sobre Qwen/Qwen3.5-4B, un transformer de la familia Qwen3.5 con aproximadamente 4.000 millones de parametros. El adaptador se exporta en formato PEFT con safetensors y un archivo adapter_config.json. El autor indica que el adaptador_config.json original listaba el base model como `togethercomputer/Qwen3.5-4B` y lo cambio a `Qwen/Qwen3.5-4B` para que cargue desde el modelo publico.

El entrenamiento uso el UCI SMS Spam Collection envuelto en un prompt de instrucciones. La fase Adaption Adaptive Data reescribio etiquetas de una palabra a respuestas "etiqueta + razon" y descarto alrededor del 4% de filas con desacuerdo frente a la etiqueta humana. El conjunto final tiene 1.291 filas (259 spam), con 100 mensajes reservados (50 spam, 50 ham). AutoScientist realizo una iteracion con LoRA y 3 epocas. No se especifican hiperparametros de optimizacion, tasa de aprendizaje ni composicion detallada del dataset mas alla del UCI SMS Spam Collection.

## Capacidades

- Clasificacion binaria de SMS como spam o ham.
- Generacion de una justificacion de una linea para la etiqueta asignada.
- Ejecucion sobre el modelo base Qwen3.5-4B mediante carga PEFT.
- Capacidades heredadas del modelo base (generacion de texto, razonamiento, codigo) no documentadas en la model card del adaptador.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion del adaptador.
- Capacidades multilingues: limitadas a ingles segun el autor.
- No se documenta modo thinking, vision ni audio en el adaptador.

## Casos de uso

- Filtrado de SMS en pasarelas de mensajeria: el adaptador clasifica cada mensaje entrante como spam o ham y devuelve una razon breve, lo que permite aplicar reglas de bloqueo o revision humana con trazabilidad.
- Moderacion de campanas de SMS marketing: permite etiquetar lotes de mensajes y revisar las justificaciones para auditar falsos positivos antes de enviar.
- Enriquecimiento de datasets de spam: el adaptador puede preetiquetar mensajes nuevos con etiqueta y razon, que luego se revisan manualmente para ampliar el corpus de entrenamiento.
- Prototipado rapido de clasificadores: al ser un adaptador LoRA de bajo coste, se puede desplegar junto a Qwen3.5-4B en entornos de desarrollo para validar la tarea antes de invertir en un modelo dedicado.
- Sistemas de atencion al cliente por SMS: el modelo puede separar mensajes legitimos de spam antes de enrutarlos a un agente o a un bot, reduciendo ruido en la cola.
- Investigacion sobre adaptacion automatica: sirve como caso de estudio reproducible de Adaption Adaptive Data + AutoScientist sobre un modelo de 4B con un dataset pequeno y publico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato reportado es un win rate de 0,8279 frente al modelo base segun el evaluador propio de Adaption, que el autor aclara explicitamente que no es una cifra de exactitud. La evaluacion del autor sobre el test reservado de 100 mensajes estaba pendiente en el momento de publicar la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen3.5-4B y de la cuantizacion elegida.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible; el modelo base de ~4B suele requerir cuantizacion para GPUs consumer, pero no se documenta en esta ficha.
- Opciones de despliegue: carga mediante PEFT sobre Qwen3.5-4B; el autor sugiere usar AutoModelForImageTextToText si AutoModelForCausalLM falla al cargar el base model, ya que Qwen3.5-4B esta etiquetado como image-text-to-text en Hugging Face. No se documenta vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion de la busqueda.

## Limitaciones y advertencias

- Solo funciona con SMS en ingles; no se documenta soporte para otros idiomas.
- El dataset de entrenamiento es pequeno (1.291 filas, 259 spam) y proviene de una coleccion publica de 2011, lo que puede limitar la generalizacion a spam moderno.
- Las justificaciones son generadas por el modelo y pueden ser incorrectas; no deben tratarse como explicaciones verificadas.
- El unico dato de rendimiento es un win rate de 0,8279 frente al base model segun el evaluador de Adaption, que no equivale a exactitud; la evaluacion propia del autor sobre el test reservado estaba pendiente.
- El adaptador_config.json fue modificado por el autor para apuntar a `Qwen/Qwen3.5-4B` en lugar de `togethercomputer/Qwen3.5-4B`; conviene verificar la carga en entornos de produccion.
- Qwen3.5-4B esta etiquetado como image-text-to-text, por lo que la carga con AutoModelForCausalLM puede fallar; el autor recomienda AutoModelForImageTextToText.
- La licencia del adaptador es Apache-2.0, pero el autor advierte de revisar la licencia del dataset antes de reutilizarlo.
- Repositorio con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Niki048werfedv/spamsense-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset UCI SMS Spam Collection (Almeida e Hidalgo, 2011): no se proporciona enlace en la informacion disponible.
