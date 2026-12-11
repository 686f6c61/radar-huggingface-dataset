# Snapkitty/holy-agents

## Resumen

Holy Agents es un runtime de agentes publicado por Snapkitty (usuario Snapkitty en Hugging Face, repositorio fuente en github.com/SNAPKITTYWEST/holy-agents) bajo la etiqueta de "faith-governed agent runtime for SnapKitty OS". No se trata de un modelo de lenguaje con pesos entrenados, sino de un repositorio de software que orquesta un pipeline de agentes (SCRIBE, JUDGE, PROPHET, SENTINEL, LEDGE) con validacion logica en Lean 4 y un registro append-only (WORM) de decisiones. La model card no declara arquitectura de red neuronal, numero de parametros, contexto ni datos de entrenamiento.

El sistema propone un flujo de cinco etapas antes de ejecutar cualquier accion: recuperacion de "constitucion" biblica (Scripture Gate), formalizacion logica verificable en Lean (Logic Gate) y firma/registro de la accion (Witness Gate). Se distribuye como proyecto Node.js con API HTTP y pruebas automatizadas, y su relevancia actual es la de un experimento de gobernanza de agentes con verificacion formal y trazabilidad, no la de un modelo generativo evaluable por benchmarks.

Al no existir pesos, tokenizador ni pipeline declarado, esta ficha documenta el artefacto como lo que es: un framework de agentes. Cualquier dato de rendimiento, contexto o cuantizacion debe considerarse no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (runtime de agentes en Node.js con validador formal en Lean 4; no se declara red neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se publican pesos) |
| Idiomas soportados | No disponibles |
| Licencia | Sovereign Source License (license_name: sovereign-source-license, license: other) |
| Formato de pesos | No disponible (repositorio de codigo; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

La "arquitectura" descrita es un pipeline de agentes con cinco roles: SCRIBE (recuperacion teologica: escrituras, comentarios, diccionario, Wikipedia), JUDGE (conversion de afirmaciones en logica verificable por Lean), PROPHET (deteccion de contradiccion, orgullo, explotacion y engano), SENTINEL (bloqueo de salidas inseguras, enganosas o sin cita) y LEDGE (sellado de cada decision en un log append-only tipo WORM). El flujo de arranque es USER INTENT → SCRIBE → JUDGE → PROPHET → SENTINEL → LEDGE → accion o "arrepentimiento". La especificacion formal se encuentra en `lean/TheologyValidator.lean` y comprueba si las acciones violan reglas RTRUST declaradas; se ejecuta con `npm run verify`.

No se documenta ningun proceso de entrenamiento: no hay numero de tokens, composicion de dataset, RLHF, DPO ni ajuste fino. El repositorio se distribuye como proyecto Node.js (comandos `npm install`, `npm run build`, `npm run doctor`, `npm test`, `npm start`) con una API HTTP que expone `/health`, `/query`, `/state`, `/worm`, `/worm/verify`, `/agents/:name` y `/agents/:name/action`. La innovacion tecnica declarada es la combinacion de verificacion formal en Lean 4 con un sello criptografico append-only y una puerta de seguridad previa a la ejecucion; no hay decodificacion especulativa, atencion lineal ni mecanismos de inferencia neuronal.

## Capacidades

- Orquestacion de agentes con roles diferenciados (SCRIBE, JUDGE, PROPHET, SENTINEL, LEDGE) y estado consultable por agente via `/agents/:name`.
- Recuperacion documental: busqueda en escrituras, comentarios, diccionario y Wikipedia segun la model card.
- Validacion logica formal: traduccion de afirmaciones a logica comprobable en Lean 4 y verificacion de reglas RTRUST.
- Deteccion de riesgos morales y de seguridad: contradiccion, orgullo, explotacion y engano (PROPHET), y bloqueo de salida insegura o sin cita (SENTINEL).
- Trazabilidad: cadena WORM append-only con endpoint de verificacion de integridad (`/worm/verify`).
- API HTTP para integrar el pipeline en otros sistemas; eventos de accion por agente.
- No se declaran capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling generico ni modo de razonamiento extendido mas alla de la formalizacion Lean.

## Casos de uso

- Auditoria de decisiones automatizadas: cada accion pasa por LEDGE y queda sellada en una cadena WORM verificable, lo que permite reconstruir por que se autorizo o bloqueo una accion en un entorno con requisitos de cumplimiento.
- Gate de seguridad previo a la ejecucion: SENTINEL actua como ultima puerta antes de ejecutar una accion, util en pipelines donde una salida sin cita o potencialmente enganosa no debe llegar a produccion.
- Verificacion formal de reglas de negocio: el validador `lean/TheologyValidator.lean` permite codificar reglas RTRUST y comprobar mecanicamente si una accion las viola, como paso de CI antes de desplegar cambios en el runtime.
- Prototipado de agentes con separacion de responsabilidades: los cinco roles permiten experimentar con arquitecturas multiagente donde recuperacion, validacion logica y seguridad son etapas distintas y auditables.
- Integracion via API en sistemas existentes: los endpoints `/query`, `/state` y `/agents/:name/action` permiten conectar el pipeline a un backend propio para pruebas de concepto de gobernanza de agentes.
- Investigacion en gobernanza de IA: el enfoque "source → definition → Lean check → SENTINEL pass → WORM seal" sirve como banco de pruebas academico para estudiar verificacion formal aplicada a agentes.
- Monitorizacion de integridad: el endpoint `/worm/verify` permite comprobar periodicamente que el registro de decisiones no ha sido alterado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el artefacto no publica pesos ni requiere GPU para su funcionamiento declarado.
- GPU recomendadas: no disponibles; no se declara inferencia neuronal.
- Cabe en GPU consumer: no aplica.
- Despliegue: el proyecto se ejecuta como aplicacion Node.js (`npm install`, `npm run build`, `npm run doctor`, `npm test`, `npm start`), con verificacion Lean 4 mediante `npm run verify`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Sistema | Tipo | Parametros | Contexto | Licencia | Verificacion formal | Registro WORM |
|---|---|---|---|---|---|---|
| Holy Agents (Snapkitty) | Runtime de agentes | No disponible | No disponible | Sovereign Source License | Si (Lean 4) | Si |
| LangGraph | Framework de agentes | No aplica | Depende del LLM | MIT | No | No |
| CrewAI | Framework multiagente | No aplica | Depende del LLM | MIT | No | No |
| AutoGen (Microsoft) | Framework multiagente | No aplica | Depende del LLM | MIT | No | No |

La comparacion es estructural, no de rendimiento: Holy Agents se diferencia por incorporar un validador Lean y un sello append-only, pero no ofrece datos de calidad, latencia ni resultados medibles frente a estos frameworks.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no hay pesos, tokenizador, contexto ni capacidad generativa evaluable; no puede usarse como sustituto de un LLM.
- Ausencia total de benchmarks, metricas de latencia o evaluaciones de calidad; cualquier afirmacion de rendimiento carece de respaldo publicado.
- La licencia "Sovereign Source License" no es una licencia open source reconocida por la OSI; las condiciones exactas estan en el archivo LICENSE del repositorio y deben revisarse antes de cualquier uso comercial.
- El sistema incorpora una "constitucion biblica" como criterio normativo, lo que introduce un sesgo ideologico explicito en la puerta Scripture; no es neutral respecto a valores.
- Riesgo de alucinacion en la etapa SCRIBE al depender de recuperacion en fuentes externas (Wikipedia, comentarios) sin que se documente un mecanismo de verificacion factual de esas fuentes.
- La garantia de seguridad depende de la cobertura de reglas RTRUST codificadas en Lean; reglas incompletas dejan acciones sin cubrir.
- Proyecto con 0 descargas y 0 likes en Hugging Face en la fecha de consulta: madurez y mantenimiento no verificables.
- Idiomas soportados no declarados; el contenido teologico y las fuentes de recuperacion parecen orientados al ingles.
- No se documenta escalado, concurrencia ni comportamiento bajo carga del servidor Node.js.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/holy-agents
- Repositorio fuente: https://github.com/SNAPKITTYWEST/holy-agents
- Licencia: https://huggingface.co/Snapkitty/holy-agents/blob/main/LICENSE
