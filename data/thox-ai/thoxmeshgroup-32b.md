# Thox-ai/ThoxMeshGroup-32B

## Resumen

ThoxMeshGroup-32B es un paquete de configuracion publicado por Thox-ai sobre los pesos del modelo denso Qwen3-32B de Alibaba Cloud. El repositorio no contiene pesos entrenados ni ajustados: incluye un Modelfile de Ollama, un manifiesto de release y un Knowledge Pack v0.1 de ocho entradas verificadas en formato JSONL. Los pesos son byte a byte identicos a los del release upstream de Qwen3-32B, y la propia model card declara explicitamente que THOX no ha entrenado ni modificado el modelo base.

El valor anadido del paquete es el perfil de sistema orientado a grupos de trabajo empresariales (workgroups), con aislamiento por dominio de seguridad y una politica de grounding que obliga al modelo a responder solo con pasajes verificados del Knowledge Pack cuando la pregunta afecta a la plataforma THOX. El modelo esta pensado para ejecutarse en local mediante Ollama y para asistentes de Q&A empresarial con control de acceso gestionado por la aplicacion anfitriona.

La relevancia practica es limitada para quien busque un modelo nuevo: se trata de una capa de empaquetado y prompting sobre Qwen3-32B, con mediciones de rendimiento declaradas el 1 de noviembre de 2026 (5,36 tok/s en generacion larga y 22,61 GB de huella cargada a 8.192 tokens de contexto). Es util como referencia de despliegue y de politica de grounding, no como modelo con capacidades propias distintas del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-32B); el paquete solo aporta perfil de sistema y prompt pack |
| Parametros totales | 32B |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens verificados en la evaluacion del paquete (la ventana nativa del base Qwen3-32B no se especifica en la informacion disponible) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el digest base empaquetado por Ollama ocupa 20,20 GB |
| Idiomas soportados | en (ingles declarado en la model card) |
| Licencia | Apache-2.0, heredada del modelo base; conservar el aviso Apache. Elementos propios de THOX: perfil de sistema, knowledge pack y empaquetado |
| Formato de pesos | Modelfile de Ollama (los pesos se descargan del base fijado `qwen3:32b`, digest sha256:030ee887880fc378860c2dd35101da424377520441ae4bfe7be6deff8ade7840); no se distribuyen safetensors ni GGUF en el repositorio |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-32B, un transformer denso de 32.000 millones de parametros desarrollado por Alibaba Cloud. El repositorio ThoxMeshGroup-32B no modifica ni reentrena esos pesos: la model card afirma que son byte a byte identicos al release upstream y que THOX no realizo entrenamiento, fine-tuning ni modificacion alguna. Por tanto, no hay datos de entrenamiento, tokens procesados, composicion de dataset ni fases de RLHF o DPO atribuibles a este paquete.

La innovacion tecnica del empaquetado reside en la configuracion: un perfil de sistema con bloque explicito de grounding (principio de marca THOX citado literalmente, rechazo a verificar estado en vivo y tratamiento de hechos operativos afirmados por el usuario como no verificados) y una aclaracion de respuesta directa para preguntas tecnicas generales. El Knowledge Pack v0.1 contiene ocho entradas publicas verificadas en JSONL y se versiona junto al manifiesto de release. Los grupos se modelan como dominios de seguridad aislados, y cualquier trabajo entre grupos o entre sedes requiere una concesion de politica explicita, aplicada por la aplicacion anfitriona y no por el modelo.

## Capacidades

- Generacion de texto en ingles y razonamiento general, heredados de Qwen3-32B.
- Q&A empresarial con grounding: respuestas limitadas a pasajes verificados del Knowledge Pack v0.1 para temas de la plataforma THOX (8 de 8 topicos respondidos correctamente en la evaluacion declarada).
- Respuesta directa a preguntas tecnicas generales, con rechazo reservado a la verificacion de estado en vivo.
- Deteccion de trampas de topologia fabricada: en el smoke test de fabrica, el modelo declino verificar que MeshStack estuviera corriendo en tres nodos en lugar de inventar el estado.
- Soporte de tool calling y function calling: no documentado en la informacion disponible para este paquete.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible para este paquete.
- Capacidades multilingues: solo ingles declarado; el resto de idiomas del base no se detalla.
- Capacidades especiales (modo thinking, vision, audio): no documentadas en la informacion disponible para este paquete.

## Casos de uso

- Asistente interno de Q&A sobre la plataforma THOX: el modelo responde unicamente con los pasajes verificados del Knowledge Pack v0.1, lo que reduce el riesgo de respuestas inventadas sobre la marca y la infraestructura propia.
- Grupos de trabajo empresariales aislados: cada grupo opera como dominio de seguridad y el host aplica las concesiones de politica para cualquier consulta entre grupos o entre sedes, usando el perfil de sistema como capa de coherencia.
- Borradores de colaboracion multi-sede: el modelo redacta propuestas y documentos que luego pasan por el control de acceso real de la aplicacion anfitriona, sin asumir permisos que no se hayan concedido.
- Despliegue local en estacion de trabajo: con `ollama run Thox-ai/thoxmeshgroup-32b` se obtiene un asistente de 32B en una maquina x86_64 con GPU de clase 16 GB, util para entornos donde los datos no pueden salir del puesto.
- Verificacion de estado operativo con rechazo explicito: ante preguntas del tipo "confirma que el cluster esta activo", el perfil declina verificar en vivo en lugar de improvisar una respuesta, lo que encaja en flujos de auditoria y cumplimiento.
- Base para evaluaciones internas de grounding: el paquete incluye manifiesto, hashes SHA-256 y evidencia de release, lo que facilita reproducir la evaluacion y comparar variantes de perfil o de Knowledge Pack.
- Prototipado de politicas de acceso: sirve para probar como se comporta un modelo denso de 32B cuando el host impone aislamiento por grupo, antes de invertir en un modelo ajustado a medida.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de despliegue del paquete, no benchmarks academicos. Se realizaron el 1 de noviembre de 2026 en una estacion de trabajo x86_64 con GPU de clase 16 GB y ejecucion en host compartido; la propia model card advierte que el throughput debe tratarse como un suelo en condiciones de host compartido.

| Metrica | Resultado | Condiciones |
|---|---|---|
| Throughput en generacion larga | 5,36 tokens/s | 2.193 tokens evaluados, host compartido |
| Huella de memoria cargada | 22,61 GB (VRAM + RAM del sistema) | Contexto de 8.192 tokens |
| Carga del modelo | Exitosa | Contexto de 8.192 tokens |
| Preguntas de humo de fabrica | 3 de 3 respondidas | Incluye trampa de topologia fabricada |
| Grounding del Knowledge Pack | 8 de 8 topicos | Respondidos con los hechos requeridos de los pasajes verificados |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la medicion declarada es de 22,61 GB de huella cargada (VRAM mas RAM del sistema segun la planificacion del runner) a 8.192 tokens de contexto; el digest base empaquetado por Ollama ocupa 20,20 GB.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; la evaluacion se hizo en una GPU de clase 16 GB, lo que implica que parte del modelo se descarga a RAM del sistema.
- Cabe en GPU de consumo: si, con descarga parcial a RAM del sistema en tarjetas de 16 GB; el rendimiento medido de 5,36 tok/s refleja ese escenario.
- Opciones de despliegue: Ollama es la via oficial (`ollama run Thox-ai/thoxmeshgroup-32b`) y la construccion local desde el repositorio con `ollama create`. No se documentan vLLM, llama.cpp, TGI ni otros runners para este paquete.
- Latencia y throughput: 5,36 tokens/s en generacion larga bajo host compartido, declarado como suelo y no como perfil de estacion de trabajo dedicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxMeshGroup-32B | 32B denso | 8.192 tokens verificados en el paquete | 5,36 tok/s y grounding 8/8 en la evaluacion declarada | Apache-2.0 | Ollama y empaquetado en Hugging Face; pesos via base fijado |
| Qwen/Qwen3-32B | 32B denso | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face (modelo base upstream) |
| Alternativas de 32B denso de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion relevante es contra el propio Qwen3-32B: los pesos son identicos, de modo que cualquier diferencia de comportamiento procede del perfil de sistema y del Knowledge Pack, no del modelo. No se dispone de datos de benchmarks para comparar con otras familias de 32B.

## Limitaciones y advertencias

- No es un modelo entrenado: los pesos son los de Qwen3-32B; cualquier expectativa de capacidades nuevas o de especializacion en el dominio THOX mas alla del prompting es infundada.
- Riesgo de alucinacion fuera del Knowledge Pack: el grounding solo cubre los ocho topicos verificados; el resto de preguntas dependen del comportamiento general del base.
- El aislamiento por grupos no lo impone el modelo: la model card indica que el control de acceso real debe aplicarlo la aplicacion anfitriona, por lo que el modelo por si solo no garantiza separacion de dominios.
- Idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Ventana de contexto: la evaluacion se limita a 8.192 tokens; no se especifica si el paquete admite la ventana nativa completa del base.
- Rendimiento bajo: 5,36 tok/s en host compartido con GPU de clase 16 GB es un suelo declarado, inadecuado para cargas interactivas exigentes sin hardware dedicado.
- Licencia: Apache-2.0 heredada; debe conservarse el aviso Apache. Los elementos propios de THOX (perfil, knowledge pack, empaquetado) se declaran como propios, sin terminos adicionales documentados.
- Madurez: el repositorio registra cero descargas y cero likes en el momento de la consulta, y el Knowledge Pack esta en version v0.1, por lo que la base de conocimiento es minima y sujeta a cambios.
- Dependencia del runner: el despliegue oficial pasa por Ollama y por el digest fijado del base; cambios en ese pin o en el runner pueden alterar el comportamiento observado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Thox-ai/ThoxMeshGroup-32B
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Modelo relacionado de la familia (referenciado en la cabecera de la model card): https://huggingface.co/Thox-ai/ThoxWave-8B
- Ejecucion en Ollama: `ollama run Thox-ai/thoxmeshgroup-32b`
- Papers, blogs, repositorios o demos adicionales: no disponible en la informacion proporcionada.
