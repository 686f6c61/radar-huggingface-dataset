# terracottahaniwa/anima-dpo-liquidai_d1-2b-lora

## Resumen

anima-dpo-liquidai_d1-2b-lora es un adaptador LoRA para generacion de texto a imagen desarrollado por el usuario terracottahaniwa sobre el modelo base circlestone-labs/Anima. Se trata de un LoRA de preferencias entrenado mediante DPO (Direct Preference Optimization) en el que el modelo de lenguaje LiquidAI/d1-2B actua como juez estetico: compara pares de imagenes generadas con el mismo prompt y decide cual es mas agradable visualmente.

El interes de esta ficha no reside en el rendimiento del adaptador en si (0 descargas, 0 likes, repo de 0,1 GB), sino en la metodologia: un flujo de alineacion de modelos de difusion usando un LLM pequeno como evaluador de preferencias, con control explicito del sesgo de posicion mediante evaluacion doble con orden intercambiado. Es un ejemplo reproducible de RLHF/DPO aplicado a generacion de imagenes sin anotacion humana.

El adaptador se publica como LoRA estandar de difusion (template:diffusion-lora) y su fuerza puede variarse entre -10.0 y 10.0, funcionando como un control de calidad o estilo sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion (base: circlestone-labs/Anima); el juez usado en el entrenamiento es LiquidAI/d1-2B |
| Parametros totales | no disponible (repo de 0,1 GB; el LoRA se aplica sobre Anima, cuyos parametros no se detallan) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica al adaptador; depende del modelo de difusion base y del juez d1-2B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (los prompts de entrenamiento se redactaron en ingles; el modelo base puede aceptar otros idiomas segun su propia model card) |
| Licencia | no disponible |
| Formato de pesos | pesos LoRA en el repositorio (formato exacto de ficheros no especificado en la informacion disponible) |

## Arquitectura y entrenamiento

El adaptador se entrena con DPO sobre el modelo de difusion Anima. El procedimiento descrito por el autor es el siguiente: se prepararon 100 prompts en ingles natural que describen situaciones variadas; para cada par de comparacion se eligio un prompt al azar y se generaron dos imagenes con ese mismo prompt. A continuacion, LiquidAI/d1-2B recibio la pregunta "Which of the two images is more aesthetically pleasing?" y tuvo que responder "first", "second" o "tie".

Para mitigar el sesgo de posicion del juez, cada par se evaluo dos veces intercambiando el orden de las imagenes, y se descartaron los pares con resultados contradictorios. Solo se conservaron pares sin empates y con un ganador consistente, y el entrenamiento se ejecuto durante 1000 pasos. No se detalla en la informacion disponible el rango LoRA, el learning rate, el tamano de lote ni la composicion final del dataset de preferencias.

La innovacion tecnica destacable es el uso de un LLM de 2B como evaluador estetico para construir senales de preferencia sin intervencion humana, junto con el control de sesgo de orden mediante doble evaluacion. Esto permite alinear el modelo de difusion hacia el criterio estetico implicito del juez, aunque sea de forma acotada (100 prompts, 1000 pasos).

## Capacidades

- Generacion de imagenes de estilo anime y RPG a partir de prompts en lenguaje natural, heredada del modelo base Anima.
- Aplicacion de preferencias esteticas aprendidas del juez d1-2B sobre las imagenes generadas.
- Control de intensidad del adaptador como "slider de calidad": la fuerza del LoRA puede ajustarse entre -10.0 y 10.0; a 1.0 se observan cambios en detalles y siluetas.
- Compatibilidad con el ecosistema de LoRA de difusion (template:diffusion-lora), lo que permite cargarlo en pipelines estandar de Stable Diffusion-like.
- No dispone de tool calling, capacidades de agente, vision ni audio: es un adaptador de generacion de imagenes, no un modelo de lenguaje.
- Multilingue: no documentado; los prompts de entrenamiento son en ingles.

## Casos de uso

- Ajuste estetico de generaciones anime: aplicar el LoRA con fuerza entre 0.5 y 1.5 sobre Anima para desplazar el estilo hacia la preferencia estetica aprendida del juez d1-2B, util en produccion de ilustracion estilo anime.
- Control de calidad como slider: usar valores negativos del LoRA (-1.0 a -5.0) para degradar o "desafinar" el estilo de forma controlada, util en experimentos de ablacion o generacion de variantes.
- Experimentos de alineacion con juez LLM: reutilizar la metodologia (juez d1-2B, doble evaluacion con intercambio de orden) como plantilla para alinear otros modelos de difusion con preferencias definidas por LLM.
- Investigacion sobre sesgo de posicion en evaluadores multimodales: el flujo de evaluacion doble documentado sirve como referencia para disenar experimentos que midan la consistencia de jueces LLM.
- Generacion de pares de imagenes para datasets de preferencias: el adaptador y el pipeline asociado permiten producir pares etiquetados por un juez automatico para entrenar otros adaptadores DPO.
- Prototipado rapido de estilos en entornos de bajo presupuesto: al ser un LoRA de 0,1 GB, se puede cargar y descargar rapidamente en entornos de investigacion sin necesidad de reentrenar el modelo base.
- Demostraciones educativas de DPO en difusion: ilustra el ciclo completo prompt -> generacion de pares -> juicio LLM -> filtrado por consistencia -> entrenamiento DPO -> evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al ser un LoRA de 0,1 GB, el requisito dominante es el del modelo base Anima, no el del adaptador. El juez LiquidAI/d1-2B solo se necesita durante el entrenamiento o la generacion de datos, no en inferencia del LoRA.
- GPU recomendadas: no disponibles en la informacion proporcionada; dependen del modelo base Anima.
- Cabe en GPU consumer: no disponible; depende del modelo base y de la cuantizacion empleada.
- Opciones de despliegue: el adaptador es un LoRA de difusion compatible con pipelines que soporten template:diffusion-lora (por ejemplo, entornos tipo diffusers o interfaces de generacion que carguen LoRA). No se documentan opciones especificas como vLLM, llama.cpp u Ollama, que no aplican a modelos de difusion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre adaptadores LoRA comparables en la busqueda proporcionada. La comparativa se limita a la relacion con el modelo base y el juez:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anima-dpo-liquidai_d1-2b-lora | LoRA de difusion (DPO) | no disponible (repo 0,1 GB) | no aplica | no disponible | Hugging Face, 0 descargas |
| circlestone-labs/Anima | Modelo de difusion base | no disponible | no aplica | no disponible | Hugging Face |
| LiquidAI/d1-2B | LLM juez (usado en entrenamiento) | 2B (segun nombre) | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador hereda el sesgo estetico de LiquidAI/d1-2B, que actua como juez unico; no se documenta ninguna diversidad de evaluadores.
- Riesgo de sobreajuste: el entrenamiento se realizo con solo 100 prompts y 1000 pasos, lo que puede limitar la generalizacion a dominios fuera de las situaciones descritas.
- Sesgo de posicion del juez: aunque se mitigo con evaluacion doble e intercambio de orden, el filtrado descarta pares contradictorios, lo que puede introducir un sesgo de seleccion en el dataset de preferencias.
- Limitaciones de contexto o idioma: los prompts de entrenamiento son en ingles; el comportamiento con prompts en otros idiomas no esta documentado.
- Restricciones de licencia: la licencia del adaptador no esta disponible, y tampoco la del modelo base Anima; no se puede confirmar el uso comercial sin verificar ambas.
- Caveat para produccion: el adaptador tiene 0 descargas y 0 likes y fue creado en diciembre de 2026 segun los metadatos; no hay evidencia de validacion externa ni de pruebas de robustez.
- A fuerza 1.0 el autor advierte de cambios en detalles y siluetas; el rango -10.0 a 10.0 puede producir degradaciones severas si se usa en extremos.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto (MMLU, HumanEval, GSM8K) ni usarse para tareas de razonamiento o codigo.

## Enlaces

- Hugging Face: https://huggingface.co/terracottahaniwa/anima-dpo-liquidai_d1-2b-lora
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- Juez usado en el entrenamiento: https://huggingface.co/LiquidAI/d1-2B
- Ficheros del repositorio: https://huggingface.co/terracottahaniwa/anima-dpo-liquidai_d1-2b-lora/tree/main
