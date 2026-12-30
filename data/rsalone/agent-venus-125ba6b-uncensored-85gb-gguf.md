# rSalone/Agent-Venus-125BA6B-uncensored-85GB-GGUF

## Resumen

Agent-Venus-125BA6B-uncensored-85GB-GGUF es una cuantizacion GGUF en un unico archivo de 83,4 GB del modelo inclusionAI/Agent-Venus-125BA6B, a la que se han eliminado del peso las direcciones de rechazo (*refusal directions*). Lo publica el usuario rSalone y esta pensado para ejecucion local en una sola GPU de 32 GB mediante el motor Strata, que mantiene parte de los expertos en RAM del sistema. El modelo base se construye sobre Qwen/Qwen3.8-Flash-Next.

Su relevancia practica es doble: por un lado, permite servir un modelo de mezcla de expertos de gran tamano en hardware consumer de gama alta sin recurrir a multiplies GPUs; por otro, la variante "uncensored" busca reducir las negativas del modelo a peticiones que este declina. El autor reporta, con su propia configuracion y sobre AutomationBench 1.0.6 (120 tareas), 60 tareas superadas frente a 47 de un modelo comparable.

La informacion publicada no cubre el tamano exacto de parametros totales ni activos, la longitud de contexto nativa ni la composicion del dataset de entrenamiento; esos datos figuran como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE); se citan 48 capas con pesos de experto `gate`, `up` y `down`. Detalles de la arquitectura del modelo base: no disponibles |
| Parametros totales | No disponible (el nombre del base indica 125B, sin confirmacion en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como especificacion del modelo; la evaluacion del autor se realizo con 131.072 tokens |
| Tipos de cuantizacion | GGUF con pesos de experto `down` en IQ4_NL (las 48 capas), `gate` y `up` en IQ3_S (capas 23, 24, 27, 36), IQ3_XXS (capas 17, 19, 20, 21, 25, 26, 28, 31, 32) e IQ2_S (las otras 35 capas) |
| Idiomas soportados | Ingles, chino y japones |
| Licencia | `qwen-community-1.0` (etiqueta `other`, licencia del modelo original) |
| Formato de pesos | GGUF en un unico archivo (`Agent-Venus-125BA6B-uncensored-85GB.gguf`, 83.447.267.840 bytes) |

## Arquitectura y entrenamiento

El artefacto es una modificacion de pesos y una cuantizacion del modelo inclusionAI/Agent-Venus-125BA6B, que a su vez parte de Qwen/Qwen3.8-Flash-Next. La model card describe 48 capas con pesos de experto de tipo `gate`, `up` y `down`, lo que confirma una arquitectura de mezcla de expertos con compresion por capas no uniforme: las capas de mayor impacto reciben IQ3_S, otras IQ3_XXS y la mayoria IQ2_S, mientras que los pesos `down` se mantienen en IQ4_NL. No se publican detalles sobre numero de expertos, expertos activos por token, datos de entrenamiento, tokens vistos, composicion del dataset ni si el base uso RLHF o DPO.

La innovacion declarada es la eliminacion de direcciones de rechazo en el espacio de pesos, una intervencion de edicion de modelos (del tipo *abliteration*) que suprime la direccion responsable de las negativas del modelo. El autor indica que la compresion posterior altera las salidas de los expertos en aproximadamente un 13,8 % (raiz de la media cuadratica en las 48 capas, 32 textos fuera de muestra, comparado con los pesos sin comprimir una vez eliminadas las direcciones de rechazo). El motor Strata es quien permite ejecutar el archivo con parte de los expertos en RAM del sistema.

## Capacidades

- Generacion de texto en ingles, chino y japones.
- Comportamiento orientado a agentes: la evaluacion del autor mide tareas de automatizacion con busqueda de herramientas y multiturno.
- Modo de razonamiento extenso ("thinking"): la evaluacion se ejecuto con el ajuste `xhigh`, temperatura 1,0, `top_p` 0,95 y `top_k` 20.
- Ejecucion de flujos de varios pasos con llamadas a herramientas, segun las tareas de AutomationBench que el modelo supera.
- Reduccion de negativas mediante la eliminacion de direcciones de rechazo (la tasa de rechazo del archivo concreto no ha sido medida).
- Capacidad de vision: el modelo base puede aceptar imagenes, pero esta cuantizacion no incluye proyector de vision y la entrada de imagen no ha sido probada.

## Casos de uso

- Automatizacion de escritorio y tareas agente multi-paso: el modelo ha sido evaluado sobre tareas de AutomationBench con busqueda de herramientas, por lo que encaja en pipelines donde el modelo orquesta utilidades y consolida resultados de varias llamadas.
- Despliegue local en una sola workstation con GPU de 32 GB: con Strata y parte de los expertos en RAM, permite ejecutar un MoE de gran tamano sin clúster ni multiplies GPUs, util para laboratorios con presupuesto de hardware limitado.
- Agentes de investigación documental en contexto largo: la evaluacion usa 131.072 tokens, pero el autor advierte de que en 12 de 120 tareas el contexto se lleno, sobre todo por resultados de busqueda de herramientas; sirve para carga moderada de documentos si se amplia la ventana.
- Generacion y edicion de codigo asistida por agentes: el perfil de agente con tool calling encaja en asistentes que leen repositorios, ejecutan comandos y revisan cambios, siempre que el contexto requerido no supere la ventana disponible.
- Prototipado de asistentes multilingues para mercados de Asia Oriental: cubre ingles, chino y japones, lo que reduce la necesidad de modelos separados por idioma en demos y servicios internos.
- Evaluacion de seguridad y estudios de edicion de modelos: al ser una variante sin direcciones de rechazo con metricas de desviacion respecto al original (13,8 % RMS), sirve como objeto de estudio en investigación sobre abliteration y fidelidad de cuantizaciones extremas.
- Servicio de chat interno con requisitos de privacidad: el modelo corre en infraestructura propia y el GGUF unico simplifica el aprovisionamiento y la distribucion del artefacto entre maquinas.

## Benchmarks y rendimiento

Datos aportados por el autor: AutomationBench 1.0.6, 120 tareas (20 de cada uno de 6 dominios), una ejecucion por tarea, sobre una RTX 5090, con los mismos seeds y ajustes para ambos modelos (thinking `xhigh`, temperatura 1,0, `top_p` 0,95, `top_k` 20, contexto de 131.072 tokens).

| Modelo | Tareas superadas por completo | Puntuacion parcial media |
|---|---|---|
| Este modelo | 60 / 120 | 0,78 |
| Qwen3.8-Flash-Next uncensored L6-41 | 47 / 120 | 0,71 |

La diferencia declarada es de 10,8 puntos (intervalo del 95 %: 1,7 a 20,0, con remuestreo de tareas emparejadas dentro de cada dominio). El autor advierte de que estos numeros usan un subconjunto fijo y ajustes propios, por lo que no son comparables con las puntuaciones publicadas de AutomationBench.

Rendimiento con Strata 0.2.29 en una RTX 5090, mediana de 20 prompts cortos: 147 tokens/s en procesamiento de prompt y 102 tokens/s en generacion.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM: el autor indica que funciona en una sola GPU de 32 GB con Strata, que mantiene parte de los expertos en RAM del sistema. El archivo pesa 83,4 GB, por lo que el resto del peso reside en RAM del host.
- GPU probada: RTX 5090. No se han publicado pruebas en A100, H100, RTX 4090 ni otras tarjetas.
- En GPU consumer: viable segun el autor en tarjetas de 32 GB o mas con suficiente RAM de sistema; no hay datos para tarjetas de 24 GB.
- Opciones de despliegue: Strata 0.2.29 es el unico motor probado. Otros motores (llama.cpp, vLLM, Ollama, TGI) no han sido testeados con este archivo.
- Latencia y throughput: 147 tokens/s de procesamiento de prompt y 102 tokens/s de generacion en RTX 5090 con Strata 0.2.29 (mediana de 20 prompts cortos).
- Memoria de contexto: la evaluacion uso 131.072 tokens; el autor recomienda contexto mayor para cargas intensivas en herramientas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Agent-Venus-125BA6B-uncensored-85GB-GGUF) | No disponible (nombre de base: 125B) | Evaluado a 131.072 tokens | 60/120 en AutomationBench 1.0.6 (ajustes del autor) | qwen-community-1.0 | Hugging Face, GGUF unico de 83,4 GB |
| Qwen3.8-Flash-Next uncensored L6-41 (rSalone) | No disponible | No disponible | 47/120 en AutomationBench 1.0.6 (ajustes del autor) | No disponible | Hugging Face, GGUF |
| inclusionAI/Agent-Venus-125BA6B | No disponible | No disponible | No disponible en la informacion proporcionada | qwen-community-1.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo se ha probado con Strata 0.2.29; cualquier otro motor (llama.cpp, vLLM, Ollama, TGI) es terreno no verificado y puede no cargar los tipos de cuantizacion IQ del archivo.
- La entrada de imagen no ha sido probada y no se incluye proyector de vision, pese a que el modelo base tiene capacidad de vision.
- La tasa de rechazo del archivo concreto no ha sido medida: la supresion de negativas es un objetivo declarado, no un resultado cuantificado.
- La cuantizacion introduce una desviacion de aproximadamente el 13,8 % en las salidas de los expertos respecto al modelo sin comprimir tras la eliminacion de direcciones de rechazo (RMS en 48 capas, 32 textos fuera de muestra), lo que puede degradar tareas sensibles a precision fina.
- En 12 de las 120 tareas evaluadas el modelo lleno el contexto de 131.072 tokens, mayoritariamente con resultados de busqueda de herramientas, y fallo; en cargas intensivas en herramientas conviene una ventana mayor.
- La eliminacion de direcciones de rechazo suprime negativas de seguridad: no es adecuado para despliegues orientados al publico sin controles externos de moderacion, y su uso debe revisarse frente a la normativa aplicable.
- La licencia es `qwen-community-1.0` con etiqueta `other`; el autor remite al archivo `LICENSE` del base, cuyas condiciones no se detallan en la informacion disponible y deben revisarse antes de un uso comercial.
- Los benchmarks publicados corresponden a un subconjunto fijo de tareas y ajustes propios del autor; no son comparables con las puntuaciones oficiales de AutomationBench ni con tablas de terceros.
- Sesgos: no se documenta ningun analisis de sesgos. Idem sobre limitaciones de idioma mas alla del soporte declarado de ingles, chino y japones, sin datos sobre el resto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rSalone/Agent-Venus-125BA6B-uncensored-85GB-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Modelo origen del base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor de ejecucion Strata: https://github.com/Niko1221/Strata
- Comparativa citada (Qwen3.8-Flash-Next-GSQ-RCO-uncensored-L6-41-GGUF): https://huggingface.co/rSalone/Qwen3.8-Flash-Next-GSQ-RCO-uncensored-L6-41-GGUF
