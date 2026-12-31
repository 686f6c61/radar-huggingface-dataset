# sliedes/Qwen3.8-27B-GGUF

## Resumen

Qwen3.8-27B-GGUF es una cuantizacion en formato GGUF del modelo Qwen3.8-27B, publicada por el usuario sliedes en Hugging Face. El modelo base pertenece a la familia Qwen3.8 de Alibaba (Qwen), con 27.320.697.856 parametros totales y arquitectura transformer densa (no MoE, segun los metadatos disponibles). El repositorio contiene una unica variante cuantizada de tipo dinamico, `Qwen3.8-27B-D-Q4_K_XL.gguf`, de 17,66 GB, con 5,10 bits por peso en las capas, pensada para ejecutarse en llama.cpp estandar.

La relevancia de esta ficha es que el autor no se limita a publicar el archivo: documenta una comparativa tecnica frente a la cuantizacion equivalente de Unsloth (UD-Q4_K_XL, revision `4af51b35`), midiendo divergencia KL frente al modelo original en BF16, resultados en MMLU-Pro, GSM8K e IFEval, y comportamiento en tareas reales de correccion de bugs con agentes. En texto web multilingue (cinco idiomas, codigo y matematicas) la divergencia KL del archivo es de 0,0061 nats por token frente a 0,0068 del de Unsloth, es decir, un 10% menor.

El modelo base incorpora una capa extra de prediccion (MTP, multi-token prediction), que exige llama.cpp b9180 (16 de mayo de 2026) o superior. El autor advierte de que no se ha probado la generacion con esa capa (`--spec-type draft-mtp`) y de que no se distribuye archivo de vision (mmproj). La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (segun metadatos del modelo base; no MoE) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de ejecucion usa `-c 16384` |
| Tipos de cuantizacion | GGUF dinamico Q4_K_XL (5,10 bits por peso en las capas), 17,66 GB |
| Idiomas soportados | No disponibles en los metadatos del Hub; la evaluacion de KL cubre texto web en cinco idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 27.320.697.856 parametros. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Un elemento arquitectonico destacable, mencionado en la model card del archivo cuantizado, es la presencia de una capa adicional de prediccion multi-token (MTP) en el modelo original, que llama.cpp expone mediante la opcion `--spec-type draft-mtp` para decodificacion especulativa. El autor confirma que el archivo carga correctamente con esa capa, pero no ha probado la generacion con ella.

El proceso de cuantizacion de sliedes es un procedimiento propio documentado en `METHOD.md`, con un manifiesto de calibracion (`calibration-manifest.json`) que lista fuentes, revisiones, licencias y hashes. Respecto al metodo compartido para sus modelos, esta cuantizacion introduce tres variaciones: la calibracion incluye tambien respuestas del modelo con el modo de razonamiento desactivado y prompts de codigo a nivel de repositorio con sus primeras respuestas (habitualmente cortas); no se emplearon transcripciones de agentes para construir el archivo; y la fase de "healing" aporto poco, ya que el mejor estado se alcanzo tras unos 0,2M de los 2M de tokens y redujo la KL en menos del 1%. El chat template es el del modelo original, sin modificar.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo de pensamiento ("thinking") activado por defecto y desactivable mediante `--reasoning off` en el servidor o `"chat_template_kwargs": {"enable_thinking": false}` por peticion.
- Generacion de codigo y resolucion de tareas de ingenieria de software: el autor evalua el archivo en tareas reales de correccion de bugs con dos modos de agente (llamadas nativas a herramientas y agente en texto plano).
- Soporte de tool calling / function calling nativo, verificado en el benchmark de agentes con 200 tareas resueltas en 117 casos.
- Capacidad de agente multi-paso: el modelo puede operar en sesiones de agente, aunque el autor documenta que el modelo original a veces describe el siguiente paso y termina el turno sin emitir el comando (7,3% de los turnos en el original, 7,1% en este archivo, 6,0% en el de Unsloth).
- Capacidades multilingues: la evaluacion de divergencia KL cubre texto web en cinco idiomas, codigo y matematicas; no se detalla la lista de idiomas soportados.
- Capacidades matematicas: evaluado en GSM8K sin diferencias significativas frente a la cuantizacion de Unsloth.
- Vision: no soportada en este repositorio; el autor indica explicitamente que no se distribuye archivo mmproj y que no se han probado imagenes.

## Casos de uso

- Despliegue local de un modelo de 27B en una GPU de consumo: el archivo ocupa 17,66 GB y el autor reporta unos 47 tokens/s en una RTX 4090 con llama.cpp, lo que permite ejecutar un modelo de esta escala en hardware de gama alta para escritorio sin depender de la nube.
- Asistente de programacion en el IDE o en terminal: el modelo soporta tool calling nativo y fue evaluado en tareas de correccion de bugs sobre repositorios Python, por lo que es adecuado para flujos de edicion de codigo asistida con llamadas a herramientas.
- Agentes de ingenieria de software: integrado en un bucle de agente (por ejemplo, estilo SWE-agent u OpenHands), el modelo puede planificar y ejecutar pasos multi-turno; el autor midio su comportamiento en 200 tareas con llamadas nativas y 50 en modo texto plano.
- Atencion al cliente y chat multi-turno: el modelo conversacional con chat template propio y modo de pensamiento desactivable permite respuestas de baja latencia en produccion cuando no se necesita razonamiento extendido.
- Procesamiento de documentos largos y codigo a nivel de repositorio: el autor evaluo prompts de codigo y documentos largos en 700 casos, y el ejemplo de ejecucion usa una ventana de 16.384 tokens; es adecuado para resumen y analisis de repositorios o documentacion extensa.
- Razonamiento matematico y tareas de evaluacion: con resultados en GSM8K equivalentes a la cuantizacion de referencia, sirve para prototipado de pipelines de resolucion de problemas aritmeticos y verificacion de instrucciones (IFEval).
- Servidor compatible con la API de OpenAI: el repositorio esta etiquetado como `endpoints_compatible` y se ejecuta con `llama-server`, lo que facilita sustituir un endpoint en la nube por inferencia local sin reescribir el cliente.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan la divergencia KL frente al modelo original en BF16 y el rendimiento en tareas de agente. La tabla siguiente recoge la relacion entre la KL del archivo de sliedes y la del archivo de Unsloth (valores menores que 1 indican que el archivo de sliedes esta mas cerca del original):

| Evaluacion | sliedes / Unsloth | Intervalo del 95% |
|---|---|---|
| Texto web en cinco idiomas, codigo y matematicas | 0,902 | 0,860-0,946 |
| Respuestas de chat del modelo, thinking on | 0,990 | 0,962-1,018 (nivel) |
| Respuestas de chat del modelo, thinking off | 0,900 | 0,871-0,929 |
| Respuestas a prompts de codigo, thinking off | 0,939 | 0,923-0,955 |
| Transcripciones de OpenHands (24) | 1,28 | 1,14-1,44 (peor) |
| Transcripciones de SWE-agent (24) | 1,03 | 0,76-1,39 (sin diferencia clara) |

En terminos absolutos, la KL en texto web es de 0,0061 nats por token para el archivo de sliedes y 0,0068 para el de Unsloth.

Resultados en tareas reales de correccion de bugs (thinking off, una ejecucion por tarea):

| Archivo | Llamadas nativas a herramientas (resueltas de 200) | Agente en texto plano (resueltas de 50) |
|---|---|---|
| sliedes D-Q4_K_XL | 117 | 26 |
| Unsloth UD-Q4_K_XL | 117 | 25 |
| Q8_0 (referencia) | 115 | 26 |

Turnos terminados antes de tiempo en sesiones de agente en texto plano (480 turnos por archivo):

| Archivo | Turnos cortados |
|---|---|
| Modelo original | 7,3% |
| sliedes D-Q4_K_XL | 7,1% |
| Unsloth UD-Q4_K_XL | 6,0% |

En MMLU-Pro, GSM8K e IFEval no se observa diferencia entre ambos archivos mayor que el ruido de la medicion; frente al original, el archivo de sliedes pierde 0,4 puntos en MMLU-Pro. No se publican cifras absolutas de MMLU-Pro, GSM8K ni IFEval en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 17,66 GB, por lo que se necesita al menos esa cantidad de memoria mas el espacio para la cache KV y overhead del runtime; con `-c 16384` el requisito real supera los 18 GB.
- GPU recomendadas: el autor reporta unos 47 tokens/s en una RTX 4090, dentro del 1-2% del rendimiento del archivo de Unsloth. Por tamano, encaja en GPUs de 24 GB o mas (RTX 4090, RTX 3090, A6000) y en GPUs de datacenter (A100, H100) para mayor contexto o concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o superiores; en tarjetas de 16 GB requeriria cuantizaciones menores (Q3/Q2), que el autor retiro por fallar sus pruebas de turnos de agente.
- Opciones de despliegue: llama.cpp estandar, version b9180 (16 de mayo de 2026) o superior, obligatoria para cargar la capa MTP del modelo. El ejemplo del autor usa `llama-server -m Qwen3.8-27B-D-Q4_K_XL.gguf -c 16384`. El repositorio esta etiquetado como `endpoints_compatible`.
- Latencia y throughput: aproximadamente 47 tokens/s en RTX 4090 segun el autor; no se proporcionan datos de latencia para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sliedes Qwen3.8-27B-D-Q4_K_XL | 27,3B (5,10 bits/peso, 17,66 GB) | No disponible (ejemplo con 16.384) | KL 0,0061 nats/token en texto web; 117/200 tareas de agente | Apache 2.0 | Hugging Face, GGUF para llama.cpp |
| Unsloth Qwen3.8-27B UD-Q4_K_XL (rev. `4af51b35`) | 27,3B (5,10 bits/peso, 17,66 GB) | No disponible | KL 0,0068 nats/token en texto web; 117/200 tareas de agente | Apache 2.0 (heredada del base) | Hugging Face, GGUF para llama.cpp |
| Qwen3.8-27B Q8_0 (referencia de cuantizacion) | 27,3B | No disponible | 115/200 tareas de agente; KL 0,0016 en transcripciones OpenHands | Apache 2.0 | Disponible como cuantizacion GGUF |
| Qwen3.8-27B original (BF16) | 27,3B | No disponible | Referencia de KL; 7,3% de turnos cortados en agente texto plano | Apache 2.0 | Modelo base `Qwen/Qwen3.8-27B` |

No se dispone de datos de modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al tratarse de un modelo Qwen de 27B, los sesgos del modelo base se heredan integramente.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; la cuantizacion introduce una divergencia KL de 0,0061 nats/token respecto al BF16, lo que implica una degradacion pequena pero no nula.
- Contexto e idioma: la longitud de contexto del modelo base no se detalla en la informacion disponible; los metadatos del Hub no enumeran los idiomas soportados, solo se indica que la evaluacion de KL cubre cinco idiomas.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el autor del archivo cuantizado no ofrece garantias sobre el comportamiento en produccion.
- Compatibilidad de llama.cpp: requiere b9180 (16 de mayo de 2026) o superior; versiones anteriores rechazan cargar el archivo por la capa MTP.
- Chat template: el template original rechaza un segundo mensaje de sistema, mientras que el de Unsloth lo fusiona con el primero. Si el cliente envia multiples mensajes de sistema, hay que pasar otro template con `--chat-template-file`.
- Agentes: el modelo original y las cuantizaciones pueden terminar turnos de forma prematura en sesiones de agente en texto plano (7,1% en este archivo); el autor recomienda revisar el comportamiento si se usa en bucles de agente.
- Vision: no hay archivo mmproj ni pruebas con imagenes; el modelo debe tratarse como solo texto en este repositorio.
- Cuantizaciones Q3 y Q2 retiradas: el autor las descarto porque fallaban sus pruebas de turnos de agente, aunque su KL media fuera igual o mejor que la de Unsloth.
- Alcance de la evaluacion: el benchmark de agentes es estrecho (un programa de agente en dos modos, thinking off, repositorios Python, una ejecucion por tarea, 50 tareas en modo texto plano); el comportamiento de agente solo se probo en ingenieria de software.
- Calibracion sin transcripciones de agentes: el archivo se construyo sin ese paso del metodo, y en transcripciones de OpenHands de otros modelos la KL es 1,28 veces la de Unsloth (peor), aunque ambos archivos estan muy cerca del original en ese dominio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sliedes/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantizacion de comparacion de Unsloth (revision citada): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF/tree/4af51b3542f775b0a8e4b310bfb3f17e01c306c9
- Detalles de resultados del autor: `DETAILS.md` en el repositorio
- Metodologia de cuantizacion del autor: `METHOD.md` en el repositorio
- Manifiesto de calibracion: `calibration-manifest.json` en el repositorio
- Informe tecnico e implementacion: en preparacion segun la model card, sin enlace disponible
