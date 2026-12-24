# Thox-ai/Thox-Atlas

## Resumen

Thox-Atlas es una configuracion de persona digital ("digital human") desarrollada por THOX-ai sobre los pesos del modelo Qwen/Qwen3-8B. No se trata de un modelo entrenado desde cero ni de un fine-tuning con gradiente: el autor indica explicitamente que los pesos son los upstream de Qwen3-8B, byte a byte identicos, y que lo que aporta la publicacion es una capa de configuracion compuesta por un perfil de persona (Atlas, arquitecto de estrategia), un system prompt, un Modelfile y el llamado THOX Knowledge Pack v0.1.

El modelo resuelve un problema concreto de despliegue: empaquetar un asistente con rol, estilo de trabajo y base de conocimiento en un formato listo para ejecutar en local con Ollama, orientado a dispositivos de borde de propia marca (ThoxMini y ThoxClip, con SoC Allwinner A733 y 12 GB de RAM). Su interes ahora es doble: por un lado, sirve como caso de estudio de modelos "configuration-derived" frente a fine-tunings; por otro, publica una evaluacion estandar propia (GSM8K, MATH niveles 1-4, ARC-Challenge y function calling) que permite juzgar los pesos de Qwen3-8B en ese stack de ejecucion.

El repositorio de Hugging Face ocupa 0.0 GB porque solo contiene el empaquetado (Modelfile, manifiesto y Knowledge Pack); el binario ejecutable se distribuye via Ollama y tiene un tamano de 5,225,374,496 bytes en cuantizacion Q4_K_M. La model card comparte pesos con otra publicacion del mismo autor (Thox-ai/thoxmeshgroup-federated-8b), con el mismo SHA256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-8B); empaquetado como configuracion de persona sobre pesos Qwen3-8B |
| Parametros totales | no disponible de forma explicita en la informacion; el modelo base es Qwen3-8B |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (configuracion indicada para ThoxMini y ThoxClip) |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada; fichero de 5,23 GB) |
| Idiomas soportados | Ingles (`language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF para llama.cpp y Ollama (repo de HF con Modelfile, manifiesto y Knowledge Pack) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3-8B, un transformer decoder-only del que se heredan pesos, plantilla de chat y ajustes. Sobre esa base, THOX anade una capa de configuracion: un system prompt de persona (Atlas, con especializacion en estrategia, arquitectura de sistemas y planificacion), parametros de generacion, un Modelfile de Ollama y el THOX Knowledge Pack v0.1. La model card es explicita: "THOX did not train these weights"; se trata de configuracion, no de entrenamiento supervisado ni de RLHF/DPO aplicado por el autor de la publicacion.

No se proporcionan datos de volumen de entrenamiento, composicion de datasets ni refuerzos posteriores, porque esta publicacion no ejecuta entrenamiento: los datos relevantes son los del Qwen3-8B original, no detallados en la informacion disponible. La innovacion tecnica declarada es el propio formato de empaquetado: pesos congelados e identicos a la version upstream (SHA256 `a3de86cd1c132c822487ededd47a324c50491393e6565cd14bafa40d0b8e686f`), Knowledge Pack externo y un mecanismo de respuesta que niega confirmar estados en vivo del sistema que el modelo no puede observar. El mismo fichero de pesos se reutiliza en otra publicacion del autor, lo que muestra una estrategia de reempaquetado de un unico artefacto con multiples personas y prompts.

## Capacidades

- Generacion de texto en ingles con el estilo y rol de la persona Atlas (arquitectura de sistemas, estrategia, planificacion).
- Razonamiento matematico medido en GSM8K (89,3%) y MATH niveles 1-4 (73,3%).
- Responder al estilo de pregunta de ARC-Challenge (92,7% en la evaluacion del autor).
- Function calling y tool calling: en 146 prompts retenidos, el 100% emitio una llamada nativa, con un 52,7% de coincidencia exacta en los argumentos.
- Rechazo selectivo de llamadas: 100% de no-llamada en 100 preguntas donde ninguna herramienta ofrecida aplicaba.
- Modo de razonamiento activado durante la evaluacion ("thinking on"), con longitudes medianas de respuesta de 1.032 tokens en GSM8K, 1.826 en MATH y 525 en ARC.
- Anclaje en una base de conocimiento propia (THOX Knowledge Pack v0.1) para hechos de THOX.
- Declaracion explicita de limites: evita confirmar estado de sistema en vivo que no puede ver.
- Ejecucion local en dispositivo (on-device) mediante Ollama.
- Capacidades multimodales, de audio o de agentes multi-paso autonomos: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de arquitectura en el propio dispositivo: con 32.768 tokens de contexto y Q4_K_M de 5,23 GB, puede mantener sesiones tecnicas largas en portatiles modestos o en las placas Allwinner A733 con 12 GB de RAM del fabricante, sin salida a la nube.
- Planificacion de sistemas y descomposicion de proyectos: la persona esta especializada en estrategia y arquitectura de sistemas, y el Knowledge Pack permite apoyar las respuestas en documentos internos suministrados como contexto.
- Enrutado de herramientas en pipelines locales: el 100% de llamada nativa en el set del autor lo hace util como emisor de function calls en un orquestador local, siempre que el equipo valide los argumentos dado el 52,7% de coincidencia exacta.
- Agente con negativa controlada: el 100% de no-llamada cuando no hay herramienta aplicable reduce ejecuciones espurias en flujos donde ofrecer una lista de funciones fija al modelo era un riesgo.
- Resoluciones matematicas y de soporte tecnico cuantitativo: GSM8K 89,3% y MATH L1-4 73,3% cubren calculos de presupuesto, dimensionado de infraestructura o estimaciones de rendimiento con paso de razonamiento explicito.
- Q&A sobre documentacion corporativa cerrada: la combinacion de Knowledge Pack y la regla de no afirmar estado en vivo encaja en atencion interna o soporte donde el modelo debe citar y no improvisar.
- Linea base reproducible para comparar configuraciones de persona: al compartir pesos con otro artefacto del autor, permite aislar el efecto del prompt y del Knowledge Pack frente a cambios de modelo.
- Integracion en dispositivos de borde de bajo consumo: el empaquetado GGUF y la publicacion en Ollama permiten `ollama run Thox-ai/thox-atlas` con un footprint declarado de 6,68 GB y una medicion de 8,67 tok/s en CPU en generacion de texto largo (dato del autor, fecha 2026-10-31).

## Benchmarks y rendimiento

Evaluacion estandar THOX ejecutada el 2026-12-03 sobre el modelo publicado en Ollama, 150 elementos por conjunto, ollama 0.40.17, thinking activado, semilla por elemento y system prompt neutro (se sustituye el prompt de persona). El autor advierte de que no hay columna de base medida y de que con 150 elementos la incertidumbre es de ±4 puntos (±7 con 50), por lo que diferencias pequenas deben tratarse como empates.

| Test | Base | Thox-Atlas |
|---|---|---|
| GSM8K accuracy | no medido | 89,3% |
| MATH L1-4 accuracy | no medido | 73,3% |
| ARC-Challenge accuracy | no medido | 92,7% |
| Tool calls: llamada nativa emitida | no medido | 100,0% |
| Tool calls: coincidencia exacta | no medido | 52,7% |
| No llamada cuando ninguna herramienta aplica | no medido | 100,0% |
| GSM8K tokens medios de respuesta | no medido | 1.032 |
| MATH tokens medios de respuesta | no medido | 1.826 |
| ARC tokens medios de respuesta | no medido | 525 |

Rendimiento declarado en la model card (seccion de la version anterior del documento, no re-medida para esta pagina): 8,67 tok/s en generacion de texto largo sobre CPU, 6,68 GB de huella total, medicion del 2026-10-31. Pico de RAM medido en ThoxMini y ThoxClip: 10.028 MB con contexto de 32.768 y Q4_K_M. No hay comparaciones publicadas contra Qwen3-8B base ni frente a otros modelos de la misma categoria en la informacion disponible.

## Requisitos de hardware

- Huella de disco del artefacto Q4_K_M: 5,23 GB (5.225.374.496 bytes); footprint total declarado de 6,68 GB.
- Memoria: 10.028 MB de pico medido en placas ThoxMini y ThoxClip (Allwinner A733, 12 GB de RAM) con contexto de 32.768 tokens.
- GPU: no disponible la recomendacion especifica del autor; el reparto publicado es llama.cpp/Ollama con soporte CPU.
- Consumer GPU: no disponible como requisito oficial; con 5,23 GB de pesos en Q4_K_M el fichero cabe en GPUs de 8 GB o mas si se usa llama.cpp con offload, extremo no verificado en la documentacion.
- Despliegue: Ollama (`ollama run Thox-ai/thox-atlas`, probado sobre ollama 0.40.17) y llama.cpp por el formato GGUF; vLLM, TGI u otros servidores no estan documentados para esta publicacion.
- Throughput declarado: 8,67 tok/s en CPU para texto largo (medicion del autor en un PC, 2026-10-31); latencias por peticion no disponibles.
- Kits de desarrollo: ThoxMini y ThoxClip, placas Allwinner A733 con 12 GB; el segundo integra ademas un XIAO ESP32-S3 Sense.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-Atlas | Qwen3-8B (8B, tamano heredado) | 32.768 | GSM8K 89,3%; MATH L1-4 73,3%; ARC-C 92,7%; tool exact 52,7% | Apache 2.0 | Ollama y repo de empaquetado en Hugging Face |
| Qwen/Qwen3-8B (base) | 8B | no disponible en esta ficha | no medido en la evaluacion del autor | Apache 2.0 | Hugging Face |
| Thox-ai/thoxmeshgroup-federated-8b | mismos pesos (SHA256 identico) | 32.768 segun 	| mismas mediciones, por compartir peso | Apache 2.0 | Ollama |
| Otras personas THOX (once configuraciones en total) | Qwen3-8B | no disponible | no disponible por persona | Apache 2.0 | Ollama, segun el autor |

No se dispone de comparativas frente a otros modelos de 8B de terceros (Llama, Mistral, Gemma) en la informacion proporcionada; los unicos puntos de comparacion son el propio Qwen3-8B base, cuya evaluacion el autor marca como no realizada, y las variantes de empaquetado del mismo fichero.

## Limitaciones y advertencias

- No hay entrenamiento: cualquier mejora de comportamento proviene del system prompt, los ajustes de inferencia y el Knowledge Pack, no de los pesos.
- La unica evaluacion disponible usa un system prompt neutro, no el prompt de persona; por tanto los numeros miden los pesos y la configuracion de ejecucion, no la calidad del rol Atlas.
- No existe columna base medida: no se puede atribuir ninguna ganancia respecto a Qwen3-8B original.
- Sets pequenos (150 y 100 elementos) con incertidumbre de ±4 a ±7 puntos; el 100% en llamada nativa y en no-llamada debe leerse con esa cautela.
- El 52,7% de coincidencia exacta en argumentos de function calling implica que cerca de la mitad de las llamadas tendran argumentos no exactos; requiere validacion en produccion.
- Idioma: solo ingles declarado; comportamiento en castellano no documentado.
- Las capacidades que no sean texto (vision, audio) no estan soportadas segun la informacion disponible.
- Licencia Apache 2.0: uso comercial permitido con atribucion y manteniendo el aviso de licencia; al derivar de Qwen3-8B conviene revisar tambien las condiciones del modelo base.
- Repositorio de Hugging Face sin pesos (0.0 GB): quien necesite el modelo debe descargarlo desde Ollama; el repo solo sirve el empaquetado.
- La persona es un personaje sintetico abiertamente declarado por el fabricante; su tono y sus opiniones son parte de la configuracion, no del modelo base.
- Riesgo de alucinacion sobre hechos de THOX fuera del Knowledge Pack v0.1; el propio diseno exige no confirmar estado en vivo no observable.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion independiente por parte de la comunidad.
- Las cifras de 8,67 tok/s y 6,68 GB proceden de una version anterior de la model card y no se han re-medido para la publicacion actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/Thox-Atlas
- Ejecucion en Ollama: `ollama run Thox-ai/thox-atlas` (perfil `Thox-ai/thox-atlas:latest`)
- Publicacion hermana con los mismos pesos: https://ollama.com/Thox-ai/thoxmeshgroup-federated-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Fichero de pesos Q4_K_M: 5.225.374.496 bytes, SHA256 `a3de86cd1c132c822487ededd47a324c50491393e6565cd14bafa40d0b8e686f`
- Recursos graficos de la model card: `assets/thox-atlas-badges.png`, `assets/thox-atlas-stack.png`, `assets/devices.png`, `assets/thox-atlas-accuracy.png`, `assets/thox-atlas-tools.png`, `assets/thox-atlas-tokens.png` (en `https://huggingface.co/Thox-ai/Thox-Atlas/resolve/main/`)
- Paper, demo publica o repositorio de codigo adicional: no disponibles en la informacion proporcionada.
