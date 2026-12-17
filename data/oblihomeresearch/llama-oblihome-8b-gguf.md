# ObliHomeResearch/Llama-ObliHome-8B-GGUF

## Resumen

Llama-ObliHome-8B-GGUF es un ajuste fino (fine-tuning) de meta-llama/Llama-3.1-8B-Instruct orientado a domotica (smart home) y privacidad, desarrollado por ObliHomeResearch. El modelo se especializa en dos tareas concretas sobre comandos en ingles: identificar dispositivos y acciones solicitadas, y reescribir comandos para reducir la divulgacion de datos personales antes de enviarlos a servicios externos. La distribucion se realiza unicamente en formato GGUF cuantizado a Q4_K_M para inferencia local con llama.cpp.

El entrenamiento se llevo a cabo con QLoRA sobre el split de entrenamiento del dataset ObliHome-Datasets, tras lo cual el adaptador se fusiono con el modelo base y el resultado se cuantizo. El repositorio ocupa 4,9 GB e incluye pesos y tokenizador en un unico fichero, sin necesidad de descargar el modelo base ni un adaptador separado. Con 8.030.261.312 parametros, hereda la arquitectura y la ventana de contexto de Llama 3.1 8B Instruct.

Su relevancia radica en que aborda un problema practico poco cubierto por modelos generalistas: la fuga de informacion personal en comandos de voz o texto enviados a asistentes en la nube. Al ejecutarse en local y ofrecer una tarea explicita de reescritura, permite desplegar asistentes de domotica con menor exposicion de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.1 8B Instruct) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no confirmada en la model card) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repositorio) |
| Idiomas soportados | ingles (en) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (fichero ObliHome_Q4_K_M.gguf con pesos y tokenizador) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.1-8B-Instruct, un transformer decoder-only de 8.030.261.312 parametros. El ajuste se realizo con QLoRA sobre el split de entrenamiento del dataset ObliHomeResearch/ObliHome-Datasets, un conjunto orientado a comandos de domotica en ingles. Posteriormente, el adaptador LoRA se fusiono con el modelo base y el resultado se cuantizo a Q4_K_M para inferencia local.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. La innovacion principal no es arquitectonica, sino de aplicacion: el modelo incorpora dos tareas seleccionables mediante el mensaje de sistema, una que comienza por "Identify" (identificacion de dispositivo y accion) y otra que comienza por "Rewrite" (reescritura de comandos para minimizar la divulgacion de detalles personales). La model card advierte de que la salida puede incluir una linea `map:` con los datos originales, que debe mantenerse en local.

## Capacidades

- Identificacion de dispositivos y acciones en comandos de domotica en ingles (tarea "Identify").
- Reescritura de comandos para reducir la divulgacion de datos personales (tarea "Rewrite").
- Generacion de texto conversacional heredada del modelo base Llama 3.1 8B Instruct.
- Ejecucion local mediante llama.cpp, sin dependencia de servicios en la nube.
- Soporte de inferencia en un unico fichero GGUF con tokenizador incluido.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Tool calling y function calling: no documentados en la informacion disponible.
- Modo de razonamiento (thinking): no documentado en la informacion disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente de domotica local: el modelo recibe comandos en ingles del tipo "apaga las luces del salon" y devuelve la accion y el dispositivo identificados, ejecutandose en llama.cpp sin enviar el comando original a la nube.
- Privacidad por diseno en asistentes de voz: antes de reenviar un comando a un servicio externo, la tarea "Rewrite" sustituye nombres, ubicaciones y otros datos personales por marcadores genericos, manteniendo la intencion del comando.
- Enrutamiento de comandos en un hub IoT: el modelo clasifica cada comando en dispositivo y accion, permitiendo que un sistema de automatizacion decida que actuador activar sin exponer el texto original.
- Filtrado previo en pipelines de telemetria: los comandos capturados por microfonos o interfaces de chat se reescriben antes de almacenarse en logs, reduciendo el riesgo de fuga de informacion personal en registros.
- Prototipado de asistentes de hogar en entornos de investigacion: al ser un GGUF de ~5 GB, se puede cargar en un portatil con llama.cpp para evaluar flujos de identificacion y reescritura sin infraestructura GPU dedicada.
- Auditoria de divulgacion de datos: la tarea "Rewrite" permite comparar el comando original con el reescrito y medir que detalles personales se eliminarian antes de un envio externo.
- Integracion en agentes de automatizacion del hogar: el modelo puede actuar como primer eslabon de un pipeline multi-paso que identifica la accion y luego delega la ejecucion en reglas o servicios locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantizacion Q4_K_M publicada (el repositorio ocupa 4,9 GB); el modelo base en precision completa requeriria del orden de 16 GB en FP16/BF16.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para Q4_K_M; para el modelo base sin cuantizar, A100, H100 o GPUs de 24 GB o superiores.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM o mas (por ejemplo, RTX 3060, RTX 4060, RTX 4070, RTX 4090) usando Q4_K_M.
- Opciones de despliegue: llama.cpp (libreria declarada en el repositorio); tecnicamente compatible con cualquier runtime que cargue GGUF, aunque no se documentan otras opciones en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-ObliHome-8B-GGUF | 8.030.261.312 | no disponible | Domotica y privacidad (fine-tuning QLoRA de Llama 3.1 8B Instruct) | llama3.1 | GGUF Q4_K_M en Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8.030.261.312 | no disponible en la informacion proporcionada | Asistente generalista | llama3.1 | Pesos originales en Hugging Face |
| Otros modelos de domotica ajustados sobre Llama 3.1 8B | no disponible | no disponible | Domotica | variable | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otros ajustes finos comparables en la informacion proporcionada. Frente a Llama-3.1-8B-Instruct, este modelo anade las tareas de identificacion y reescritura de comandos de domotica, pero restringe el uso principal al ingles y se distribuye unicamente en GGUF Q4_K_M.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Llama 3.1 8B Instruct, hereda los sesgos del modelo base.
- Riesgo de alucinacion: la model card recomienda revisar la salida antes de usarla, lo que implica que la identificacion de dispositivos o acciones puede ser incorrecta.
- Limitaciones de contexto o idioma: el modelo esta orientado al ingles; no se documenta soporte para otros idiomas. La longitud de contexto no se especifica en la model card.
- Restricciones de licencia: licencia llama3.1, con las condiciones de uso de la Llama 3.1 Community License; es necesario revisar sus terminos para uso comercial.
- Caveat de privacidad: la salida puede contener una linea `map:` con los datos personales originales; la model card indica explicitamente que debe mantenerse en local.
- Formato unico: solo se publica la cuantizacion Q4_K_M en GGUF; no hay versiones en safetensors ni otras cuantizaciones en este repositorio.
- Uso de la tarea: para seleccionar "Identify" o "Rewrite" hay que copiar el mensaje de sistema correspondiente de un registro de entrenamiento; no se documenta una interfaz alternativa.
- Madurez del proyecto: el repositorio tiene 345 descargas y 0 likes en el momento de la consulta, lo que sugiere un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ObliHomeResearch/Llama-ObliHome-8B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/ObliHomeResearch/ObliHome-Datasets
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
