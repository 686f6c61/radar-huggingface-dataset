# shash42/decision-assistant-594b

## Resumen

`shash42/decision-assistant-594b` es un adaptador LoRA de rango 64 entrenado mediante aprendizaje por refuerzo (RL) sobre el modelo base `thinkingmachines/Inkling-2-Small`. Su objetivo declarado es la prediccion calibrada de probabilidades en dominios como noticias, Reddit y ciencia, es decir, un asistente de decisiones orientado a forecasting. Lo publica el usuario `shash42` en Hugging Face con fecha de creacion el 18 de diciembre de 2026.

El adaptador se exporto desde la plataforma Tinker en el paso 600 de RL y actualiza las proyecciones de atencion, los expertos enrutados y la cabeza de salida. El repositorio pesa 33,4 GB, pero no incluye los pesos del modelo base ni el tokenizador: es exclusivamente un adaptador. La model card advierte de que el nombre del repositorio hace referencia al tamano del modelo base, no al del adaptador.

Su relevancia radica en que ilustra una tecnica de ajuste fino con RL sobre un modelo grande con arquitectura Mixture-of-Experts, y en que documenta de forma explicita las dificultades de exportar adaptadores LoRA con factores compartidos entre expertos fuera del entorno de entrenamiento (Tinker). No obstante, la informacion disponible sobre el modelo base es muy limitada y el propio autor califica la ruta de inferencia local como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 64) sobre modelo base Mixture-of-Experts; actualiza atencion, expertos enrutados y cabeza de salida |
| Parametros totales | No disponible (el adaptador ocupa 33,4 GB; el modelo base no se detalla) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El checkpoint nativo del modelo base mezcla NVFP4 y MXFP8; el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`) |
| Libreria | PEFT (formato Tinker, no compatible con auto-load estandar de PEFT) |
| Modelo base | thinkingmachines/Inkling-2-Small |
| Etapa de entrenamiento | RL step 600, exportado desde Tinker |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 (`lora_alpha` y `r` definidos en `adapter_config.json`) aplicado sobre `thinkingmachines/Inkling-2-Small`, un modelo base con arquitectura Mixture-of-Experts segun se deduce de las referencias a "routed experts" y a factores LoRA compartidos entre expertos. El adaptador modifica las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, el sesgo de posicion relativa (`relative_position_bias.linear`), la compuerta de atencion (`o_proj.gate_proj`) y la cabeza de salida (`language_model.lm_head`).

El entrenamiento se realizo con aprendizaje por refuerzo orientado a forecasting calibrado sobre datos de noticias, Reddit y ciencia, y se exporto en el paso 600. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas como DPO o RLHF clasico. La model card indica que el adaptador usa nombres de tensor propios de Tinker y comparte algunos factores LoRA entre expertos, lo que impide cargarlo con el auto-load estandar de PEFT: es necesario mapear las proyecciones, expandir los factores compartidos por lotes y fusionar la actualizacion en los pesos base en memoria. El checkpoint nativo del modelo base mezcla precisiones NVFP4 y MXFP8, y la ruta local propuesta reutiliza el desempaquetador de precision mixta de la variante Mini para los expertos de Small, lo que constituye una ruta de carga personalizada y no probada en generacion completa.

## Capacidades

- Generacion de texto con modo de razonamiento configurable mediante el parametro `reasoning_effort` (valor de ejemplo 0.5 en la documentacion).
- Forecasting calibrado: estimacion de efectos y probabilidades en escenarios como cambios de frecuencia de autobuses, con explicacion de la incertidumbre.
- Razonamiento multi-paso orientado a decisiones y analisis de escenarios.
- Capacidad de procesamiento de contexto conversacional multi-turno a traves de la API compatible con OpenAI de Tinker (`/oai/api/v1/chat/completions`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Prediccion calibrada de eventos en noticias: el modelo puede recibir un titular o un resumen de articulo y devolver una distribucion de probabilidad sobre el resultado esperado, junto con una explicacion de la incertidumbre, gracias a su entrenamiento especifico en forecasting sobre datos de News.
- Analisis de sentimiento y tendencias en Reddit: permite estimar la evolucion de la opinion en comunidades concretas a partir de hilos y comentarios, aprovechando el dominio Reddit presente en el entrenamiento.
- Asistencia a la decision en contextos cientificos: estimacion de probabilidades de resultados experimentales o de replicacion a partir de literatura, dado que el adaptador se entreno tambien sobre datos de Science.
- Simulacion de escenarios de politica publica: la model card incluye un ejemplo explicito de prevision del efecto de duplicar la frecuencia de autobuses sobre el numero de pasajeros a lo largo de seis meses, con explicacion de la incertidumbre.
- Sistema de soporte a la decision en entornos de investigacion: generacion de previsiones estructuradas con niveles de confianza para equipos que necesitan cuantificar riesgo antes de tomar decisiones.
- Evaluacion de riesgos en pipelines de analisis: integracion via la API compatible con OpenAI de Tinker para obtener estimaciones calibradas dentro de un flujo automatizado de monitorizacion de noticias o senales sociales.
- Prototipado de agentes de razonamiento con esfuerzo de razonamiento ajustable: el parametro `reasoning_effort` permite equilibrar coste y profundidad de analisis segun la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador por si solo ocupa 33,4 GB en disco, pero requiere descargar el modelo base `thinkingmachines/Inkling-2-Small` de forma separada.
- Inferencia local en BF16: la model card estima aproximadamente 1,19 TB solo para los pesos en BF16, mas espacio para carga, tensores temporales y cache de generacion.
- Se necesita suficiente memoria de acelerador para mantener los pesos residentes; el offload a disco no esta soportado en el ejemplo local.
- GPU recomendadas: no disponible de forma explicita; por el volumen de memoria requerido (mas de 1 TB en BF16) no cabe en GPUs de consumo como RTX 4090 ni en A100 de 80 GB individuales.
- Opciones de despliegue: Tinker (entorno original de servicio, con API compatible con OpenAI) o Transformers 5.27.1 con una ruta de carga personalizada y experimental.
- Latencia y throughput: no disponible.
- El ejemplo local no ha sido probado en generacion completa, segun la propia model card.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria ni resultados de benchmarks que permitan establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Es un adaptador LoRA exclusivamente: no contiene pesos base, tokenizador ni estado del optimizador; sin el modelo base no es funcional.
- El adaptador usa nombres de tensor de Tinker y factores LoRA compartidos entre expertos, por lo que el auto-load estandar de PEFT falla; se requiere una ruta de carga personalizada.
- La ruta de inferencia local es experimental y no se ha probado en generacion completa; la fusion en BF16 y las diferencias de servicio pueden alterar las salidas.
- El checkpoint nativo del modelo base mezcla NVFP4 y MXFP8; el ejemplo local reutiliza el desempaquetador de precision mixta de la variante Mini, lo que es una solucion no oficial.
- Licencia no disponible: no se puede confirmar si se permite uso comercial.
- Idiomas soportados no disponibles.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para conversaciones o documentos extensos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al tratarse de un modelo de forecasting, las previsiones deben tratarse como estimaciones probabilisticas y no como hechos.
- El uso de Tinker puede conllevar cargos por subir el adaptador, crear un sampler y generar texto.
- Sesgos conocidos: no disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/shash42/decision-assistant-594b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Documentacion de Tinker sobre checkpoints: https://tinker-docs.thinkingmachines.ai/tinker/howto/checkpoints/
- Endpoint de chat de Tinker: https://tinker.thinkingmachines.dev/services/tinker-prod/oai/api/v1/chat/completions
