# netprojects/Inkling-2-Mini-AtomicChat-Hermes-Agent-LayerFit-MLX-2.5bit

## Resumen

Inkling-2-Mini-AtomicChat-Hermes-Agent-LayerFit-MLX-2.5bit es una distribucion cuantizada del modelo multimodal Inkling 2 Mini, publicada por el usuario netprojects. Se trata de un port a formato MLX (Apple Silicon) en el que se ha fusionado el adaptador LoRA de AtomicChat (Inkling-2-Mini-Hermes-Agent-LoRA) sobre los pesos base de Inkling 2 Mini, aplicando el multiplicador externo de 0,5 definido por AtomicChat. El resultado es un unico conjunto de pesos que no requiere cargar un LoRA por separado.

La particularidad tecnica principal es la cuantizacion mixta: el lenguaje se comprime a 2,5 bits mediante el esquema LayerFit, mientras que la torre de vision se mantiene en 4 bits estandar. Con 26.388.641.280 parametros reales y un repositorio de 10,9 GB, el modelo esta pensado para ejecutarse en equipos Apple Silicon con memoria unificada mediante la libreria MLX y el servidor MLX-VLM 0.8.2.

El modelo resuelve el problema de desplegar un modelo multimodal de ~26B en hardware de consumo Apple con un footprint de pesos reducido. Es relevante porque combina un adaptador orientado a agentes (Hermes Agent) con una cuantizacion agresiva y un pipeline image-text-to-text, aunque el autor advierte que no se han validado el rendimiento del cliente Hermes Agent, la decodificacion especulativa ni la calidad comparativa frente a otras variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling 2 Mini, pipeline image-text-to-text) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,5 bits en el layout de lenguaje (LayerFit) y 4 bits en vision |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors para MLX |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Inkling 2 Mini en la informacion proporcionada. El pipeline declarado es image-text-to-text, lo que confirma que el modelo procesa imagenes y texto, y la model card indica explicitamente que la torre de vision se mantiene en 4 bits mientras el layout de lenguaje se cuantiza a 2,5 bits. No se especifica si se trata de un transformer denso, un MoE o una arquitectura hibrida, ni el numero de tokens de entrenamiento ni la composicion del dataset.

El proceso de construccion si esta documentado: el adaptador LoRA de AtomicChat, entrenado sobre la base de 4 bits de Unsloth, se fusiona en los pesos stock de Inkling 2 Mini con un multiplicador externo de 0,5 y se transfiere al layout stock de NetProjects. Posteriormente se aplica la cuantizacion LayerFit a 2,5 bits para el lenguaje. El autor aclara que este build es un port independiente y no una conversion de los ficheros GGUF de AtomicChat ni el adaptador Hermes de Harness Hub. No se incluye drafter para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Procesamiento de imagenes y texto (pipeline image-text-to-text).
- Comportamiento orientado a agentes gracias al adaptador Hermes Agent fusionado.
- Soporte de tool calling: el autor verifico una prueba de dos turnos de llamada a herramienta contra la API local.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Vision: torre de vision en 4 bits, con prueba de humo de imagen superada segun el autor.
- Sin decodificacion especulativa (no incluye drafter).

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo puede servir conversaciones multi-turno desde MLX-VLM en un equipo Apple Silicon con memoria unificada suficiente, sin depender de la nube.
- Agentes con llamadas a herramientas en local: la fusion del adaptador Hermes Agent y la prueba de tool calling de dos turnos permiten integrarlo en flujos de agente que invocan APIs locales mediante el servidor MLX-VLM.
- Procesamiento de documentos con imagenes: al aceptar entrada image-text-to-text, sirve para describir capturas, extraer informacion de figuras o responder preguntas sobre imagenes en un pipeline local.
- Prototipado de agentes en estaciones de trabajo Apple: util para desarrolladores que quieren iterar sobre logicas de agente sin coste de GPU en cloud, aprovechando el footprint reducido de 10,9 GB de pesos.
- Evaluacion de cuantizacion agresiva: investigadores pueden usar este build para medir el impacto de 2,5 bits en lenguaje frente a 4 bits en tareas de agente y vision.
- Despliegue de bajo consumo en portatiles: al caber en memoria unificada de equipos Apple de gama alta, permite demos y pruebas de concepto en movilidad.
- Base para ajuste fino ligero: al estar en formato MLX y safetensors, puede servir como punto de partida para LoRAs adicionales sobre el modelo ya fusionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta que el paquete paso una prueba de humo de imagen y una prueba de tool calling local de dos turnos; no se evaluaron el rendimiento del cliente Hermes Agent, la decodificacion especulativa ni la calidad comparativa de tareas.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 10,9 GB; con overhead de ejecucion en MLX conviene disponer de al menos 16 GB de memoria unificada, y 24 GB o mas para contexto largo y procesamiento de imagenes.
- Hardware recomendado: equipos Apple Silicon (series M1, M2, M3 y M4, preferiblemente variantes Pro, Max o Ultra).
- Cabe en GPU de consumo Apple: si, en configuraciones con memoria unificada suficiente; no esta pensado para GPUs NVIDIA por el formato MLX.
- Despliegue: MLX-VLM 0.8.2 mediante el comando `mlx_vlm.server --model netprojects/Inkling-2-Mini-AtomicChat-Hermes-Agent-LayerFit-MLX-2.5bit --host 127.0.0.1 --port 8000`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-AtomicChat-Hermes-Agent-LayerFit-MLX-2.5bit | 26,4B | no disponible | 2,5 bits lenguaje / 4 bits vision (MLX) | apache-2.0 | Hugging Face (MLX) |
| AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA | no disponible | no disponible | LoRA sobre base 4 bits | no disponible | Hugging Face |
| Inkling 2 Mini stock | no disponible | no disponible | completa / 4 bits | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bits en el layout de lenguaje puede degradar la calidad frente al modelo base o a variantes de 4 bits; no hay evaluacion comparativa publicada.
- El autor no ha probado el rendimiento del cliente Hermes Agent ni la calidad de tareas frente a otras variantes.
- No incluye drafter, por lo que no hay decodificacion especulativa y la latencia puede ser mayor.
- Solo es compatible con el ecosistema MLX y Apple Silicon; no es desplegable directamente en vLLM, llama.cpp u otras pilas de inferencia convencionales.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Licencia apache-2.0 permite uso comercial, pero debe revisarse el fichero LICENSE y NOTICE del repositorio por posibles condiciones adicionales del modelo base o del adaptador.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-AtomicChat-Hermes-Agent-LayerFit-MLX-2.5bit
- Modelo base (adaptador): https://huggingface.co/AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA
- Revision del adaptador citada en la model card: https://huggingface.co/AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA/tree/9abe79568bf21dd60ca23ee98b8007c7b766fddc
- Libreria MLX-VLM: no disponible en la informacion proporcionada
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada
