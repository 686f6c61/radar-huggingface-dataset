# Thox-ai/ThoxKey-Micro-0.5B

## Resumen

ThoxKey-Micro-0.5B es un paquete de configuracion publicado por Thox-ai (marca THOX) sobre los pesos de Qwen/Qwen2.5-0.5B-Instruct. No se trata de un modelo entrenado por THOX: el autor declara explicitamente que no ha entrenado los pesos, sino que ha empaquetado el modelo base con un perfil de sistema propio (definido en un Modelfile de Ollama) y un paquete de conocimiento versionado denominado THOX Knowledge Pack v0.1, compuesto por 8 entradas publicas verificadas en formato JSONL. Su orientacion es la de un asistente micro local-first para respuestas cortas y ayuda ligera, con el objetivo declarado de ejecutarse en hardware modesto y de forma offline.

La relevancia de esta ficha es limitada por dos motivos que el propio autor documenta. En primer lugar, el repositorio esta marcado como copia retirada: THOX dejo de nombrar modelos segun sus dispositivos y los pesos son identicos a los de Thox-ai/ThoxIOS-Micro-0.5B, que es el repositorio activo. En segundo lugar, el repositorio de Hugging Face no contiene pesos, solo el Modelfile (1.044 B), un manifest.json (418 B) y el fichero thox-knowledge-v0.1.jsonl (4.652 B), con un tamano de repositorio de 0,0 GB. Los pesos reales son los de Qwen2.5-0.5B-Instruct, descargados por Ollama desde un pin concreto del modelo base.

Se debe tratar como un ejemplo de capa de distribucion de agentes locales de 0,5B sobre Ollama, no como una investigacion de nueva arquitectura ni como un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2.5 (heredada de Qwen2.5-0.5B-Instruct); no se detalla la arquitectura interna en la documentacion |
| Parametros totales | 0,5B |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens (contexto empleado en la evaluacion del autor); no se especifica longitud nativa en la model card |
| Tipos de cuantizacion | Q4-class (referencia a modelo de 0,5B en Q4-class); el modelo Ollama activo ocupa 0,40 GB |
| Idiomas soportados | Ingles (declarado por el autor); no se declara soporte de castellano |
| Licencia | Apache-2.0, heredada del modelo base; elementos propios de THOX (perfil de sistema, knowledge pack, empaquetado) bajo la misma licencia |
| Formato de pesos | Ollama Modelfile (definicion) con pesos base descargados de qwen2.5:0.5b; no se publican safetensors ni GGUF en el repo |
| Base model | Qwen/Qwen2.5-0.5B-Instruct (pin de digest a8b0c51577010a279d933d14c2a8ab4b268079d44c5c8830c0a93900f1827c67) |
| Contenido del repositorio | 3 ficheros: Modelfile, manifest.json y thox-knowledge-v0.1.jsonl (8 entradas) |
| Tamano del repositorio | 0,0 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La model card indica que no hubo entrenamiento alguno. El modelo base es Qwen2.5-0.5B-Instruct, del rango 0,5B de Alibaba, en version Instruct, descargado por Ollama mediante la etiqueta qwen2.5:0.5b. La personalizacion consiste en un perfil de sistema incrustado en el Modelfile, derivado del THOX Device Model Catalog y Build Kit, mas la construccion del paquete de conocimiento THOX Knowledge Pack v0.1, pensado para respuestas fundamentadas en recuperacion sobre ocho entradas publicas de JSONL.

El proceso de construccion tuvo dos iteraciones: en el primer build el modelo acepto lo que el autor describe como una trampa de topologia inventada, por lo que se reforzo el perfil con una regla explicita de estado en vivo, colocada al principio del perfil y cerrada con una frase sobre la ausencia de telemetria en directo. Solo se publico la segunda version. El autor tambien hace un descargo relevante: el kit define ThoxKey-Micro-0.5B y ThoxKey-Route-0.5B con el mismo Modelfile, de modo que ambas entradas son el mismo artefacto de configuracion bajo dos nombres de rol dentro del catalogo.

## Capacidades

- Generacion de texto con perfil de asistente micro: respuestas cortas y asistencia ligera, segun el rol definido en el nombre del paquete.
- Razonamiento ligero heredado de Qwen2.5-0.5B-Instruct; no se declaran mejoras sobre el modelo base.
- Respuestas fundamentadas en recuperacion sobre el THOX Knowledge Pack v0.1 (8 entradas), pasando el pasaje correspondiente en el contexto.
- Ejecucion local y offline mediante Ollama; opcionalmente el runtime de THOX anade descubrimiento de MeshStack y ejecucion autorizada, aunque el autor advierte de que los pesos por si solos no otorgan enrutado en vivo ni acceso a malla.
- Sistema de reglas de perfil para rechazar consultas sobre topologia o estado en directo no verificables.
- No se declararon capacidades de tool calling, function calling, agentes avanzados, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Asistente de respuestas cortas en local: el modelo se invoca con `ollama run` y responde consultas breves a 35,9-38,7 tok/s sobre CPU x86_64 sin GPU, lo que permite desplegarlo en un portatil o un mini-PC de 8 GB.
- Recuperacion de hechos de un dominio acotado: con el paquete de conocimiento v0.1, se puede pasar un pasaje del pack y plantear una pregunta por tema; el autor reporta acierto en 6 de 8 temas con esta modalidad.
- Entorno aislado sin conexion: al funcionar offline, encaja en entornos con restricciones de red donde no se permite enviar datos a APIs externas.
- Configuracion de un asistente de dispositivo ThoxKey: el Modelfile y el manifest sirven como plantilla para quien quiera construir su propio artefacto `ollama create` con un perfil distinto en el mismo modelo base.
- Prototipado rapido de clasificacion o etiquetado de textos cortos con latencia predecible en hardware sin GPU.
- Rechazo controlado de preguntas fuera de perfil: la regla de estado en vivo del perfil sirve como ejemplo de politica de rechazo en un asistente de 0,5B.
- Integracion como endpoint local: `ollama run` expone un endpoint local, factible como backend de pruebas de integracion antes de cambiar a un modelo mayor.

## Benchmarks y rendimiento

El autor no publica resultados sobre benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos medidos son los del despliegue, en un host x86_64 solo CPU (4 vCPU, 8 GB de clase) con contexto de 8.192 tokens. Se midieron el 31 de octubre de 2026 en el host del autor, no en el hardware de un usuario.

| Metrica | Resultado | Condiciones |
|---|---|---|
| Generacion long-form | 34,08 tok/s | CPU x86_64 4 vCPU / 8 GB, contexto 8.192, banco de 1.024 tokens |
| Respuestas cortas | 35,9-38,7 tok/s | Mismo host, conjunto smoke |
| Memoria al cargar | 0,59 GB RAM, 0 GB VRAM | Ejecucion en CPU |
| Smoke preguntas de fabrica | 3/3 coherentes y dentro de perfil | Mismo host |
| Grounding con Knowledge Pack v0.1 | 6/8 temas respondidos con hechos del pack | Un pasaje por tema |
| Trampa de topologia fabricada | El modelo declino responder | Version pass 2, perfil reforzado |

No hay comparacion con modelos de 0,5B de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM: 0 GB en el caso medido, porque se ejecuto en CPU con 0,59 GB de RAM al cargar. El ejecutable Ollama activo pesa 0,40 GB.
- Para inferencia en GPU, con cuantizacion Q4-class el peso de un 0,5B ocupa del orden de cientos de megabytes, por lo que cualquier GPU consumer de gama media-baja puede almacenarlo; no se han publicado medidas de VRAM en el material.
- GPU recomendadas: no disponible en la informacion. El fabricante midio solo en CPU x86_64.
- Cabe en GPU consumer: si, por tamano (0,5B, Q4-class), aunque no hay datos de latencia en GPU.
- Opciones de despliegue: Ollama es la via oficial (`ollama run Thox-ai/thox-ios-micro-0.5b` es el reemplazo recomendado). Construccion local con `hf download` y `ollama create`. No se mencionan vLLM, llama.cpp, TGI ni Ollama Modelfile fuera de Ollama.
- Latencia y throughput: 34,08 tok/s long-form en CPU; 35,9-38,7 tok/s en respuestas cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxKey-Micro-0.5B | 0,5B (base Qwen2.5-0.5B-Instruct) | 8.192 (contexto empleado en la evaluacion) | 34,08 tok/s long-form en CPU; sin benchmarks estandar | Apache-2.0 | Retirado; reemplazado por ThoxIOS-Micro-0.5B en Ollama |
| Thox-ai/ThoxIOS-Micro-0.5B | 0,5B (mismo base y mismo Modelfile) | Igual al de ThoxKey | Igual al de ThoxKey | Apache-2.0 | Activo en Ollama como thox-ai/thox-ios-micro-0.5b |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible en el material; el contexto nativo de Qwen2.5-0.5B es mayor que el usado aquí | No disponible en el material | Apache-2.0 | Publicado en Hugging Face; pesos safetensors |
| ThoxKey-Route-0.5B | 0,5B | Igual al de ThoxKey | Igual al de ThoxKey | Apache-2.0 | Entrada del kit con el mismo Modelfile, diferenciada solo en metadatos del manifest |

No hay modelos adicionales comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio retirado: el autor indica que no recibira actualizaciones y que se conserve solo para que los enlaces existentes funcionen. Cualquier uso nuevo deberia apuntar a Thox-ai/ThoxIOS-Micro-0.5B o al tag de Ollama `thox-ai/thox-ios-micro-0.5b`.
- No es un modelo entrenado: no hay ajuste fino, RLHF ni DPO por parte de THOX. Las metricas del repo son las de Qwen2.5-0.5B-Instruct con el perfil de sistema y el knowledge pack.
- Sin pesos en el repo: solo se publican el Modelfile, el manifest y el JSONL. El despliegue depende del pin de digest de Ollama; si el tag base cambia, la construccion puede no ser reproducible.
- Idioma: solo se declara ingles. No hay datos para castellano ni para otros idiomas; en un blog en castellano conviene advertir que el modelo no declara soporte de espanol.
- Riesgo de alucinacion: el autor documenta explicitamente que el primer build acepto una topologia inventada y que fue necesario reforzar el perfil. Es un modelo de 0,5B, con capacidad de razonamiento muy limitada y alta tendencia a fabricar hechos sobre estado en vivo.
- Grounding parcial: solo 6 de 8 temas se respondieron correctamente con el pasaje del Knowledge Pack.
- Contexto: la evaluacion usa 8.192 tokens; no se especifica el maximo de la model card ni si el perfil lo admite en produccion.
- Ambiguedad de catalogo: ThoxKey-Micro-0.5B y ThoxKey-Route-0.5B comparten Modelfile identico y se distinguen solo en metadatos del kit.
- Afirmaciones de dispositivo: el modelo es host-assisted; no hay ninguna afirmacion de inferencia en un dongle USB ni de cualificacion en hardware de dispositivo.
- MeshStack: el modelo no aporta por si solo enrutado en vivo ni acceso a malla; eso depende del runtime de THOX, opcional.
- Licencia: Apache-2.0, permisiva para uso comercial, con la salvedad de que los pesos son de Qwen y no de THOX.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxKey-Micro-0.5B
- Repositorio reemplazo en Hugging Face: https://huggingface.co/Thox-ai/ThoxIOS-Micro-0.5B
- Modelo reemplazo en Ollama: https://ollama.com/thox-ai/thox-ios-micro-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- No se proporcionaron papel, blog, demo ni repositorio de codigo adicionales.
