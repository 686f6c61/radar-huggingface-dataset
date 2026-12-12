# raahemnabeel/inkling-small-hybrid-qb2

## Resumen

Inkling-Small-Hybrid-QB2 es un paquete de despliegue publicado por el usuario raahemnabeel que sirve el modelo `thinkingmachines/Inkling-Small`, desarrollado por Thinking Machines Lab, sobre hardware Tenstorrent p300x2. No se trata de un modelo nuevo entrenado desde cero, sino de una capa de servicio (overlay) que adapta el checkpoint oficial para ejecutarse en dos placas QB2 con cuatro dies en total. El modelo base es un transformer de mezcla de expertos (MoE) de 276.000 millones de parametros totales y 12.000 millones activos, con 42 capas, 256 expertos enrutados mas 2 compartidos por capa MoE y seleccion top-6.

La relevancia de este paquete reside en la tecnica de servicio: dado que los expertos no caben en la DRAM de los cuatro dies, el sistema mantiene en dispositivo los 175 expertos mas usados de cada capa en formato bfp4 (con proyecciones down en bfp8 en las 16 capas mas sensibles), reserva 16 slots adicionales por capa para expertos recien fallados y calcula el resto en la CPU del host desde copias int4 (en decodificacion) o los transmite por PCIe (en prefill). Segun el autor, alrededor del 98% de las selecciones de expertos aciertan en dispositivo durante decodificacion en conversaciones cortas, y cerca del 88% en un prefill de 126.000 tokens.

El contexto maximo es de 131.072 tokens, la licencia es Apache 2.0 y el pipeline declarado es text-generation. El paquete incluye soporte de vision y audio mediante torres propias del checkpoint que codifican en el host, y decodificacion especulativa con la cabeza MTP nativa del modelo (2 borradores por pasada de verificacion, exacta respecto al modelo objetivo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion de ventana deslizante y global con sesgo relativo aprendido, convoluciones cortas y cabeza MTP |
| Parametros totales | 276.000 millones (276B) |
| Parametros activos | 12.000 millones (12B) |
| Longitud de contexto | 131.072 tokens (perfil por defecto p300x2-128k); 32.768 tokens en perfil p300x2-32k |
| Tipos de cuantizacion | bfp4 para expertos residentes, bfp8 en proyecciones down de las 16 capas mas sensibles, int4 para copias de CPU, BF16 para el checkpoint original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint BF16 original (~530 GB) mas imagenes de dispositivo generadas en el primer arranque (~110 GB) y copias int4 (~49 GB) y de formato dispositivo (~66 GB) |
| Hardware objetivo | Tenstorrent p300x2 (4 dies) |
| Tamano del repo | 24,6 GB |
| Modelo base | thinkingmachines/Inkling-Small (commit 8cc5877b44d343f88b92086aa1fb72897950f06a) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 42 capas, 256 expertos enrutados mas 2 compartidos por capa MoE y enrutamiento top-6. Combina atencion de ventana deslizante con atencion global y un sesgo relativo aprendido, ademas de convoluciones cortas. El checkpoint incorpora una cabeza de prediccion multi-token (MTP) que se usa como borrador especulativo nativo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, ya que la model card proporcionada se centra en el despliegue y no en el entrenamiento.

La innovacion tecnica principal de este paquete es el esquema de servicio hibrido: los 175 expertos mas usados por capa residen en la DRAM de los cuatro dies, 16 slots adicionales por capa almacenan expertos recien fallados cuyas copias se decodifican por PCIe, y el resto se calcula en la CPU del host desde copias int4 (decodificacion) o se transmite al dispositivo por PCIe (prefill, con los de menos tokens en CPU). La decodificacion es especulativa con la cabeza MTP del checkpoint, con 2 borradores por pasada de verificacion y resultado exacto respecto al modelo objetivo. Las imagenes y el audio se codifican en el host con las torres propias del checkpoint (un codificador de parches de 4 capas sobre parches de 40 x 40 pixeles y un embedding de audio dMel) y entran al prompt como embeddings.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable mediante el kwarg de plantilla de chat `reasoning_effort` (valores: none, minimal, low, medium, high, max; por defecto high).
- Separacion del texto de razonamiento en el campo `reasoning`, aparte de `content`, mediante el parser de razonamiento de vLLM.
- Llamada a herramientas (tool calling) mediante el parser `inkling` de vLLM: una peticion con `tools` devuelve `tool_calls` y `finish_reason: tool_calls`.
- Uso como agente y razonamiento multi-paso, segun el uso previsto declarado (chat, coding y agentes para un unico usuario).
- Vision: acepta partes de contenido `image_url` en los mensajes, codificadas por la torre de parches del checkpoint en el host.
- Audio: acepta `input_audio` (por ejemplo wav), codificado por el embedding dMel en el host.
- Decodificacion con temperatura, top-p, top-k, semilla y penalizaciones de presencia, frecuencia y repeticion dentro del paso especulativo; tambien soporta min_p, logit_bias, logprobs, bad words y salidas estructuradas (json_schema), decodificando un token por paso (~25 tok/s).
- Cache de prefijo de vLLM con instantaneas de estado del modelo: un prompt que empieza por un prompt largo anterior (2048 tokens o mas) reanuda desde el ultimo limite de chunk de prefill, con TTFT de ~0,4 a 2 s independientemente de la longitud de la parte compartida.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Chat interactivo de un solo usuario: el perfil por defecto admite hasta 128K tokens de contexto y mantiene conversaciones multi-turno con cache de prefijo, reanudando desde el ultimo limite de chunk del turno anterior con TTFT de 0,4 a 2 s.
- Asistencia a programacion en local: el modelo soporta tool calling y salidas estructuradas (json_schema), lo que permite integrarlo en flujos de edicion de codigo y ejecucion de herramientas desde un servidor compatible con la API de OpenAI en el puerto 20000.
- Agentes con razonamiento multi-paso: el esfuerzo de razonamiento configurable (de none a max) permite ajustar el coste computacional por peticion, y la separacion de `reasoning` facilita registrar y auditar la traza de pensamiento.
- Analisis de documentos largos: con 131.072 tokens de contexto y cache de prefijo, es adecuado para resumir o consultar documentos extensos reutilizando el prefill entre consultas sucesivas sobre el mismo texto.
- Procesamiento de imagenes en conversacion: al aceptar `image_url`, puede describir o razonar sobre imagenes enviadas en el chat, codificadas en el host por la torre de parches del checkpoint.
- Transcripcion y analisis de audio en chat: al aceptar `input_audio` (por ejemplo wav), permite incorporar audio a la conversacion mediante el embedding dMel.
- Evaluacion de modelos MoE de gran tamano en hardware no GPU: el paquete permite ejecutar un modelo de 276B en dos placas Tenstorrent p300x2 con 135 GB de RAM de host y 790 GB de disco, sin necesidad de un clúster de GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta metricas de servicio: aproximadamente el 98% de aciertos de expertos en dispositivo durante decodificacion en conversaciones cortas, aproximadamente el 88% en un prefill de 126.000 tokens, y una velocidad de decodificacion de aproximadamente 25 tok/s con una sola peticion simultanea (max_num_seqs 1).

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p300x2 (dos placas QB2, cuatro dies en total).
- CPU de host con AVX-512 (necesario para el kernel de expertos en host) y 8 o mas nucleos.
- RAM de host: aproximadamente 135 GB libres (unas 49 GB de copias int4 para CPU y unas 66 GB de copias en formato dispositivo para streaming de prefill y fetch de decodificacion, mas el servidor). El servidor comprueba este requisito al arrancar; `HYB_RAM_CHECK=warn` permite iniciar de todos modos.
- Disco: aproximadamente 790 GB (checkpoint BF16 de unos 530 GB, unas 49 GB de copias int4, unas 66 GB de copias en formato dispositivo y unas 110 GB de imagenes de dispositivo que se escriben en la cache de pesos en el primer arranque).
- Despliegue: mediante la CLI de Tenstorrent (`tt serve raahemnabeel/inkling-small-hybrid-qb2`) o `tt-model serve`; requiere Docker. El servidor expone una API compatible con OpenAI en el puerto 20000 (o el siguiente libre) con endpoints de chat completions, completions y `/v1/models`.
- Perfiles de servicio: `p300x2-128k` (por defecto, max_model_len 131072, max_num_seqs 1) y `p300x2-32k` (max_model_len 32768, con mas slots de staging de prefill para prompts de varios miles de tokens).
- Primer arranque: compila kernels para el dispositivo, lo que tarda varios minutos; los arranques posteriores hacen un calentamiento de unos 2 minutos antes de aceptar peticiones.
- No cabe en GPU de consumo: el modelo base requiere 530 GB solo en BF16 y el paquete esta disenado exclusivamente para Tenstorrent p300x2. No se documentan opciones para vLLM estandar, llama.cpp, Ollama ni TGI sobre GPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de la misma categoria, y el paquete esta atado a hardware Tenstorrent p300x2, lo que limita la comparacion directa con despliegues en GPU.

## Limitaciones y advertencias

- Una sola peticion simultanea (max_num_seqs 1): no es adecuado para servir a multiples usuarios en produccion concurrente.
- Hardware muy especifico: requiere Tenstorrent p300x2, CPU con AVX-512, 135 GB de RAM de host y 790 GB de disco; no es desplegable en infraestructura GPU convencional.
- El primer arranque tarda varios minutos en compilar kernels y genera unos 110 GB de imagenes de dispositivo en la cache de pesos.
- La decodificacion con salidas estructuradas, min_p, logit_bias, logprobs y bad words funciona pero decodifica un token por paso, con un rendimiento de aproximadamente 25 tok/s.
- La tasa de acierto de expertos en dispositivo baja del 98% en conversaciones cortas al 88% en prefills de 126.000 tokens, lo que puede afectar a la latencia en prompts muy largos.
- No hay informacion sobre sesgos, riesgo de alucinacion ni calidad multilingue del modelo base en la documentacion proporcionada; deben evaluarse empiricamente antes de un uso en produccion.
- Licencia Apache 2.0, que permite uso comercial, pero el paquete depende del checkpoint base `thinkingmachines/Inkling-Small`, cuyos terminos deben verificarse por separado.
- El identificador de modelo que debe pasarse en las peticiones es `thinkingmachines/Inkling-Small`, no el nombre del paquete.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento en castellano ni en otros idiomas.

## Enlaces

- Repositorio del paquete: https://huggingface.co/raahemnabeel/inkling-small-hybrid-qb2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-Small
- Herramienta de empaquetado tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- CLI de Tenstorrent (requisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
