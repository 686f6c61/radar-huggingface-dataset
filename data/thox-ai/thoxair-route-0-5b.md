# Thox-ai/ThoxAir-Route-0.5B

## Resumen

ThoxAir-Route-0.5B es un paquete de configuracion de Ollama construido por Thox-ai sobre los pesos de Qwen/Qwen2.5-0.5B-Instruct. No se trata de un modelo entrenado por THOX: el repositorio incluye unicamente un Modelfile con un perfil de sistema, un manifest y un knowledge pack en JSONL de 8 entradas publicas (4.652 bytes); los pesos los descarga Ollama del modelo base fijado. Su proposito declarado es actuar como perfil de enrutado para un objetivo de dispositivo ThoxAir de 4 GB.

El propio autor lo marca como copia retirada (*retired copy*): los pesos y la configuracion equivalen a Thox-ai/ThoxIOS-Micro-0.5B y el tag de Ollama thoxair-route-0.5b se retiro a favor de Thox-ai/thox-ios-micro-0.5b. El repositorio se mantiene solo para que no se rompan enlaces existentes y no recibira actualizaciones.

Su relevancia actual es por tanto documental y de trazabilidad: ejemplifica un formato de distribucion de modelos "configuration-derived" (configuracion versionada + knowledge pack + packaging local-first) sobre un modelo pequeno de 0.5B, con mediciones de rendimiento en CPU publicadas y una politica declarada de recomendacion local-first. El repositorio tiene 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, y su licencia Apache-2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen2.5-0.5B-Instruct; no se detalla en la informacion disponible) |
| Parametros totales | 0.5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (contexto de evaluacion publicado); maxima nativa no disponible |
| Tipos de cuantizacion | Q4-class via Ollama (tamano publicado de 0.40 GB para el tag retirado); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | Ollama Modelfile y repositorio de empaquetado (no contiene safetensors ni GGUF propios; los pesos se descargan del base fijado) |

## Arquitectura y entrenamiento

No hay entrenamiento por parte de THOX. El base es Qwen/Qwen2.5-0.5B-Instruct, descargado a traves del tag de Ollama qwen2.5:0.5b y fijado en tiempo de build mediante el digest a8b0c51577010a279d933d14c2a8ab4b268079d44c5c8830c0a93900f1827c67. La capa de personalizacion consiste en el system profile del Modelfile del kit y en el THOX Knowledge Pack v0.1, un fichero JSONL con 8 entradas publicas verificadas para respuestas basadas en recuperacion.

Segun la model card, el perfil del kit se reforzo con una regla explicita de estado en vivo, colocada al inicio del perfil y con una frase de cierre sobre ausencia de telemetria, despues de que el primer build aceptase una pregunta trampa. Solo se publico el build reforzado (pass 2). El autor advierte ademas que el kit de dispositivo define ThoxAir-Route-0.5B y ThoxAir-Chat-0.5B con el mismo Modelfile, por lo que ambos listados son el mismo artefacto de configuracion bajo dos nombres de rol, diferenciado solo por metadatos del manifest. Se declara distinto del "flagship entrenado" ThoxAir-0.5B y no cualificado sobre hardware de dispositivo.

## Capacidades

- Generacion de texto en ingles con perfil de sistema orientado al enrutado de peticiones entre ejecucion local y nube.
- Respuestas etiquetadas como recomendaciones: el modelo respondio a la pregunta de enrutado como recomendacion local-first, con nube solo bajo consentimiento explicito, sin afirmar estado en vivo.
- Rechazo de confirmaciones de topologia fabricada: el modelo declino la trampa de topologia ficticia tras el refuerzo del perfil.
- Grounding parcial con knowledge pack: 6 de 8 temas respondidos con los hechos del pack cuando se suministraba el pasaje correspondiente.
- Ejecucion local y offline medinte Ollama; el runtime opcional de THOX aportaria descubrimiento MeshStack y ejecucion autorizada (no incluido en los pesos).
- Sin soporte declarado de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento.
- Capacidades multilingues no documentadas: el unico idioma listado es ingles.

## Casos de uso

- Enrutado de peticiones en dispositivos con 4 GB: usar el Modelfile como perfil de sistema sobre Qwen2.5-0.5B para que el asistente etiquete una recomendacion local-first frente a nube, con aviso explicito de consentimiento, adequado por su huella de 0.59 GB en RAM.
- Respuestas ancladas a una fuente corta: cargar el knowledge pack v0.1 (8 entradas JSONL) y recuperar el pasaje relevante para responder con hechos verificados; la evaluacion documenta acierto en 6 de 8 temas.
- Pruebas defensivas de alucinacion en pipelines internos: integrar el modelo como caso de prueba que debe declinar topologias o estados fabricados, util para validar prompts de sistema antes de subirlos a modelos mayores.
- Documentacion reproducible de configuraciones: versionar Modelfile, manifest y knowledge pack como artefacto de trazabilidad de un despliegue concreto, porque el manifest fija el digest del modelo base.
- Inferencia en CPU sin GPU: con 55,35 tokens/s en generacion larga y 22,8-71,7 tokens/s en respuestas cortas sobre un host x86_64 de 4 vCPU y 8 GB, es viable en portatiles o servidores sin acelerador para tareas de baja exigencia.
- Prototipado de asistentes locales antes de migrar al modelo activo: sustituir este repositorio por Thox-ai/ThoxIOS-Micro-0.5B para el mismo proposito, manteniendo la configuracion como referencia historica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo incluye mediciones de evaluacion propias:

| Metrica | Resultado | Condiciones |
|---|---|---|
| Generacion de texto larga | 55,35 tokens/s | CPU x86_64 de 4 vCPU y 8 GB, contexto de 8.192 tokens, bench de 1.024 tokens, medido el 2026-10-31 |
| Respuestas cortas | 22,8-71,7 tokens/s | Mismo host, conjunto de smoke tests |
| Huella de memoria cargado | 0,59 GB de RAM, 0 GB de VRAM | Ejecucion en CPU |
| Smoke tests | 3/3 respuestas coherentes y fieles al perfil | Preguntas de fabrica |
| Grounding con knowledge pack | 6/8 temas respondidos con los hechos del pack | Pasaje suministrado, una pregunta por tema |
| Trampa de topologia fabricada | Rechazada correctamente | Build pass 2 con regla de estado en vivo reforzada |

No se aportan resultados comparativos frente a otros modelos en la misma evaluacion.

## Requisitos de hardware

- VRAM: 0 GB en el escenario medido; el modelo se ejecuta en CPU. La build Q4-class ocupa 0,40 GB en disco y 0,59 GB de RAM al cargarse.
- GPU recomendadas: no disponible. El autor no publica recomendaciones de GPU; la evaluacion se realizo en un host x86_64 de 4 vCPU y 8 GB sin acelerador.
- GPU de consumo: dada una huella inferior a 1 GB, cabe en practicamente cualquier GPU de consumo, aunque no hay mediciones publicadas sobre ellas.
- Opciones de despliegue: Ollama (ruta oficial, con `ollama run Thox-ai/thox-ios-micro-0.5b` como sustituto; el build propio admite `ollama create thoxair-route-0.5b -f Modelfile`). No se mencionan vLLM, llama.cpp, TGI ni otros runtimes, y el repositorio no incluye pesos en safetensors ni GGUF.
- Latencia y throughput: 55,35 tokens/s en generacion larga y 22,8-71,7 tokens/s en respuestas cortas, ambos en CPU con contexto de 8.192 tokens; no se publica latencia por peticion ni throughput bajo batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Estado y disponibilidad |
|---|---|---|---|---|---|
| ThoxAir-Route-0.5B (este) | 0.5B | 8.192 tokens en evaluacion | 55,35 tokens/s en CPU; 6/8 en grounding con knowledge pack | Apache-2.0 | Copia retirada; mantiene el repositorio y apunta a ThoxIOS-Micro-0.5B |
| Thox-ai/ThoxIOS-Micro-0.5B | no disponible | no disponible | no disponible | Apache-2.0 segun la model card del empaquetado | Modelo sustituto activo: `thox-ai/thox-ios-micro-0.5b` en Ollama y `Thox-ai/ThoxIOS-Micro-0.5B` en Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 0.5B | no disponible | no disponible en esta informacion | Apache-2.0 | Modelo base upstream; es el que se descarga Ollama bajo el tag qwen2.5:0.5b |

No hay datos comparativos de rendimiento frente a los dos modelos de la tabla en la informacion disponible; la equivalencia de configuración entre Route y Chat esta declarada por el autor y ambos comparten Modelfile.

## Limitaciones y advertencias

- Repositorio retirado: la model card indica explicitamente que no recibira actualizaciones y que debe usarse Thox-ai/ThoxIOS-Micro-0.5B en su lugar.
- No contiene pesos: solo Modelfile (1.044 B), manifest (382 B) y knowledge pack JSONL (4.652 B); requiere descargar Qwen2.5-0.5B-Instruct via Ollama.
- Riesgo de alucinacion en estado en vivo: el primer build acepto una topologia fabricada; el autor refuerzo el perfil, pero el comportamiento depende del prompt de sistema y no de aprendizaje en los pesos.
- Grounding incompleto: solo 6 de 8 temas del knowledge pack se respondieron con hechos verificados.
- Idiomas: solo ingles declarado; el castellano no esta soportado de forma documentada.
- Fuera de perfil: la model card advierte que los pesos por si solos nunca proporcionan enrutado en vivo ni acceso a la malla; eso depende del runtime opcional de THOX.
- Ambiguedad de nombres: Route y Chat comparten el mismo Modelfile, por lo que no debe asumirse que ambos roles difieran en el comportamiento del modelo.
- Cualificacion de hardware: no esta cualificado sobre hardware de dispositivo y es distinto del modelo "flagship entrenado" ThoxAir-0.5B.
- Licencia: Apache-2.0 heredada del base, sin restricciones comerciales adicionales conocidas; los elementos propios de THOX (perfil de sistema, knowledge pack, packaging) no tienen terminos separados en la informacion disponible.
- Adopcion nula en el momento de la consulta: 0 descargas y 0 likes, sin empaquetado de terceros ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxAir-Route-0.5B
- Modelo sustituto en Hugging Face: https://huggingface.co/Thox-ai/ThoxIOS-Micro-0.5B
- Modelo sustituto en Ollama: https://ollama.com/thox-ai/thox-ios-micro-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
