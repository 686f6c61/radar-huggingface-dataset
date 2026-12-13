# Voltron2112/FateEngine-Decider-Flash-v1.3-Q8-GGUF

## Resumen

FateEngine-Decider-Flash-v1.3-Q8-GGUF es un ajuste fino (fine-tune) del modelo Perplexity Decider Flash v1.3, desarrollado por el usuario Voltron2112 para el motor de ficcion interactiva FateEngine. El modelo responde preguntas de si/no y de eleccion multiple en dos puntos concretos de cada turno de juego: el rol de "Judge" determina que cambia la accion del jugador antes de escribir la siguiente pagina, y el rol de "Verifier" revisa la nueva pagina y las opciones en busca de incoherencias, como anular decisiones del jugador o revelar un secreto demasiado pronto.

El modelo base, Perplexity Decider Flash v1.3, deriva de Qwen3.5-4B, por lo que hereda una arquitectura transformer de aproximadamente 4.840 millones de parametros. Este repositorio publica unicamente una cuantizacion Q8_0 en formato GGUF (5,16 GB) con los pesos fusionados, la cabeza de decision y la plantilla System One integrados, de modo que no requiere un adaptador separado. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

La relevancia de esta ficha es acotada: se trata de un modelo de clasificacion de texto altamente especializado, con cero descargas en el momento de la consulta y pensado exclusivamente para integrarse en FateEngine a traves del servidor local de LM Studio. No es un modelo de proposito general ni sustituye a un modelo conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-4B), con atencion no causal y cabeza de decision |
| Parametros totales | 4.841.450.496 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (valor de carga probado en LM Studio) |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `flash-fit-q8.gguf`, 5.157.833.408 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Perplexity Decider Flash v1.3, que a su vez deriva de Qwen3.5-4B. La particularidad tecnica principal es que emplea atencion no causal: cada pregunta y su estado completo deben caber en un unico lote fisico (physical batch), lo que condiciona los parametros de carga en el runtime de llama.cpp. El GGUF incluye los pesos fusionados, la cabeza de decision y la plantilla System One, y opera con el protocolo v4 en modo separado, una pregunta a la vez, a traves del endpoint `/v1/systemone`.

El ajuste fino se realizo con LoRA de rango 16 sobre 28 proyecciones lineales de los ultimos ocho bloques, manteniendo congelado el backbone y actualizando tambien la cabeza de decision, lo que suma 4.617.728 parametros entrenables. Los datos de entrenamiento consistieron en 1.024 preguntas autorales repartidas a partes iguales entre Judge y Verifier, mas 512 preguntas de partidas privadas para las que el Flash v1.3 original aporto distribuciones de probabilidad destinadas a preservar su comportamiento previo. La optimizacion uso AdamW con lote efectivo de 32, cuatro epocas y 192 actualizaciones, con tasas de aprendizaje base de 0,00012 para los adaptadores y 0,00003 para la cabeza, calentamiento y decaimiento coseno, y semilla 131226. Se selecciono la epoca 3 por cometer menos errores en 256 preguntas de desarrollo; el checkpoint fusionado se cuantizo a Q8_0. Los ajustes de probabilidad calibrados sobre 192 preguntas aumentaron los errores de desarrollo, por lo que esta version usa las probabilidades en bruto.

## Capacidades

- Clasificacion de texto binaria y de eleccion multiple: responde preguntas de si/no y de opcion multiple orientadas a la toma de decisiones.
- Rol Judge: determina que cambia la accion del jugador antes de generar la siguiente pagina de la historia.
- Rol Verifier: comprueba si una pagina nueva y sus opciones anulan decisiones del jugador, revelan secretos antes de tiempo o introducen anadidos no autorizados en el dialogo.
- Deteccion de peticiones de reescritura: marca paginas para posible reescritura, con especial sensibilidad a cuestiones de habla y agencia del jugador.
- Modo separado con protocolo v4: procesa una pregunta a la vez a traves de `/v1/systemone`.
- Compatibilidad con endpoints: etiquetado como `endpoints_compatible`.
- Capacidades conversacionales limitadas: etiquetado como `conversational`, pero su funcion es la clasificacion, no la generacion libre de texto.
- Soporte unicamente de texto: el export admite decisiones de texto exclusivamente; no hay vision, audio ni tool calling documentados.
- Multilingue: no disponible; solo ingles.

## Casos de uso

- Motor de ficcion interactiva (Judge): el modelo decide, antes de escribir la siguiente pagina, que consecuencias tiene la accion del jugador. Es adecuado porque su entrenamiento se centro exactamente en este tipo de preguntas de decision con contexto de estado completo.
- Verificacion de coherencia narrativa (Verifier): revisa cada pagina generada y sus opciones para detectar incoherencias, como decisiones del jugador anuladas o secretos revelados antes de tiempo. El ajuste fino mejoro el Verifier de 112/128 a 123/128 en el examen independiente.
- Control de agencia del jugador: marca paginas donde el texto habla o decide por el jugador; en la prueba de dialogo etiquetada detecto 23 de 32 anadidos no autorizados, frente a 10 del modelo original.
- Validacion de dialogos reescritos: comprueba que las paráfrasis no introducen contenido no autorizado; en la misma prueba marco dos parafrasis fieles como problematicas, lo que exige supervision humana.
- Pipeline de generacion por turnos con dos pasadas de verificacion: integrado en FateEngine con LM Studio, completo 278 llamadas sin fallos con los parametros de carga recomendados.
- Prototipado de mecanicas de decision en videojuegos narrativos: sirve como clasificador local de bajo coste para preguntas de si/no sobre el estado del mundo, siempre que el estado quepa en el lote fisico configurado.
- Evaluacion comparativa de ajustes finos: util como referencia para medir el efecto de un LoRA pequeno (4,6 M de parametros entrenables) sobre un modelo base de decision.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y comparan el Q8 original con el Q8 ajustado, usando los mismos umbrales de decision de FateEngine.

| Evaluacion | Flash v1.3 Q8 original | Flash v1.3 Q8 ajustado |
|---|---:|---:|
| Examen independiente · Judge | 115 / 128 | 117 / 128 |
| Examen independiente · Verifier | 112 / 128 | 123 / 128 |
| Examen independiente · total | 227 / 256 | 240 / 256 |
| Turnos completos · 16 historias | 192 / 208 | 203 / 208 |
| Dialogo reescenificado | 42 / 64 | 53 / 64 |

El examen independiente constaba de 128 pares de preguntas en los que cada par variaba un hecho que cambiaba la respuesta correcta. Los errores del examen cayeron de 29 a 16, una reduccion del 44,8 %, con 11 de las 13 respuestas correctas adicionales atribuidas al Verifier. Las tres evaluaciones se mantuvieron fuera del entrenamiento y de la seleccion de checkpoint. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

En cuanto a falsos positivos, sobre 343 turnos guardados el modelo ajustado marco 111 paginas para posible reescritura frente a 62 del original; la mayoria de las marcas adicionales concernian al habla o a la agencia del jugador, y esas paginas no tenian etiquetas independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,2 GB solo para los pesos en Q8_0; hay que sumar la cache KV para 8.192 tokens de contexto, por lo que conviene reservar entre 6 y 8 GB en funcion del runtime.
- GPU recomendadas: no disponible en la informacion proporcionada. El autor probo el modelo en el runtime Linux CUDA 12 de llama.cpp 2.86.1 integrado en LM Studio, sin especificar el modelo de GPU.
- GPU de consumo: por tamano, cabe en tarjetas con 8 GB o mas de VRAM, como una RTX 3060 Ti, 4060 Ti o 4070, aunque el autor no lo confirma.
- Opciones de despliegue: LM Studio con servidor local (via `lms get` o la interfaz Discover) y llama.cpp; no se documentan vLLM, TGI ni Ollama.
- Parametros de carga probados: contexto 8.192, evaluation batch size 4.096, physical batch size (microbatch) 4.096, peticiones paralelas 1, Flash Attention activado y offload de la cache KV a GPU activado. Es obligatorio fijar ambos tamanos de lote, porque la atencion no causal exige que cada pregunta y su estado completo quepan en un unico lote fisico; un lote fisico de 512 tokens provoco 134 llamadas fallidas por ejecucion de Auto-tune.
- Latencia y throughput: no disponible; el autor solo reporta que las dos pasadas de verificacion completaron las 278 llamadas sin fallos ni cambios de decision con los parametros anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FateEngine-Decider-Flash-v1.3-Q8 | 4.841.450.496 | 8.192 (probado) | Clasificacion de decisiones (Judge/Verifier) | Apache 2.0 | GGUF en HF, 0 descargas |
| Perplexity Decider Flash v1.3 (base) | No disponible | No disponible | Clasificacion de decisiones | Apache 2.0 | Modelo base en HF |
| Qwen3.5-4B (origen) | No disponible | No disponible | Modelo de lenguaje general | No disponible | HF |

El modelo original supera al ajustado en el examen independiente (227/256 frente a 240/256) y en las pruebas de turnos completos y dialogo, pero genera menos marcas de reescritura (62 frente a 111). No se dispone de datos de benchmarks estandar para comparar con alternativas de proposito general.

## Limitaciones y advertencias

- Modelo altamente especializado: solo responde preguntas de decision para FateEngine; no es adecuado como modelo conversacional general ni para generacion libre de texto.
- Solo ingles: no hay soporte documentado de otros idiomas.
- Atencion no causal: exige que cada pregunta y su estado completo quepan en un unico lote fisico; configurar mal el lote provoca fallos de llamada, como los 134 fallos documentados con lote de 512 tokens.
- Exceso de marcas de reescritura: el ajuste fino genera casi el doble de peticiones de reescritura que el original (111 frente a 62 sobre 343 turnos), lo que puede aumentar la carga de supervision.
- Falsos positivos en el Verifier: marco dos parafrasis fieles como problemáticas en la prueba de dialogo etiquetada, por lo que requiere revision humana.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un clasificador, el riesgo se traslada a decisiones incorrectas mas que a texto inventado.
- Sesgos conocidos: no disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor remite a la licencia y al aviso de atribucion del modelo base de Perplexity, que deben conservarse.
- Privacidad: los ejemplos de partidas usados para el ajuste fino permanecieron locales; la release publica solo contiene el GGUF y su documentacion.
- Madurez: cero descargas y un solo "like" en el momento de la consulta, lo que indica escasa validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Voltron2112/FateEngine-Decider-Flash-v1.3-Q8-GGUF
- Archivo GGUF directo: https://huggingface.co/Voltron2112/FateEngine-Decider-Flash-v1.3-Q8-GGUF/blob/9e1626421a8751a2809cf96ba8ee2ea08d7ef351/flash-fit-q8.gguf
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Modelo origen: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3/blob/3df8d577c17facbdc995536bfb65785f1582a1e6/LICENSE
- Aviso de atribucion: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3/blob/3df8d577c17facbdc995536bfb65785f1582a1e6/NOTICE
- LM Studio: https://lmstudio.ai/
- Documentacion del CLI de LM Studio: https://lmstudio.ai/docs/cli/local-models/get
