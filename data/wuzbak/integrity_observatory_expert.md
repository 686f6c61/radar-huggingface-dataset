# Wuzbak/integrity_observatory_expert

## Resumen

`Wuzbak/integrity_observatory_expert` no es un modelo de pesos entrenados, sino la definicion en texto de un agente del ecosistema AxiomZero, publicado como charter versionado. El artefacto principal es un fichero `agent.jsonc` que contiene la definicion literal del agente tal y como se ejecuta en origen, acompanado de un `MANIFEST.json` con su hash SHA-256 para verificar la integridad de la copia respecto a la version que corre en produccion.

El agente se presenta como un experto de dominio "PsiCat" orientado a tres tareas concretas: la revision fechada del espacio web por parte del steward (Integrity Observatory), la comparacion a tres dias entre repositorio y sitio publicado (Repo Reconciliation) y la lectura del alcance de cada funcion de backend (Function Audit). Su relevancia practica no radica en capacidades de inferencia propias, sino en la trazabilidad y verificabilidad de la definicion del agente: al versionar el texto del charter en lugar de unos pesos, cualquier cambio de comportamiento queda auditable mediante comparacion de hashes.

No se dispone de informacion sobre arquitectura de red neuronal, numero de parametros, longitud de contexto ni datos de entrenamiento, ya que el repositorio no distribuye pesos. La libreria declarada es `axiomzero-agent` y la licencia es `defensive-public-commons` (etiquetada como `other` en los metadatos de Hugging Face).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (charter de agente en texto, sin pesos neuronales) |
| Parametros totales | no disponible (no aplica: no se distribuyen pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (`license: other`) |
| Formato de pesos | no disponible; artefactos en `agent.jsonc` y `MANIFEST.json` |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado. Segun la model card, los agentes de AxiomZero son "charters": el artefacto que los define es el texto de su definicion, y por eso es ese texto lo que se versiona. El fichero `agent.jsonc` reproduce literalmente la definicion que se ejecuta en origen, y `MANIFEST.json` almacena su SHA-256 para poder demostrar que la copia publicada coincide con la copia que se ejecuto.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, tecnicas de alineamiento (RLHF, DPO) ni innovaciones de inferencia como decodificacion especulativa o atencion lineal. La libreria asociada es `axiomzero-agent`, sin documentacion publica disponible en la informacion proporcionada sobre el runtime que interpreta el charter.

## Capacidades

- Revision fechada del espacio web (Integrity Observatory) en el rol de steward.
- Comparacion a tres dias entre repositorio y sitio publicado (Repo Reconciliation).
- Auditoria del alcance de funciones de backend (Function Audit).
- Versionado verificable de la definicion del agente mediante hash SHA-256.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso en la informacion disponible.
- No se documenta soporte multilingue.

## Casos de uso

- Auditoria de integridad de un espacio web: el agente actua como steward y produce una revision fechada del estado del sitio, permitiendo reconstruir que se reviso y cuando gracias al charter versionado.
- Reconciliacion entre repositorio y sitio publicado: la comparacion a tres dias sirve para detectar divergencias entre el codigo versionado y lo desplegado, un caso tipico de deriva de configuracion o despliegues parciales.
- Inventario de funciones de backend: la Function Audit documenta el alcance de cada funcion expuesta, util para revisiones de superficie de ataque o de exposicion accidental de endpoints.
- Trazabilidad de cambios de comportamiento del agente: al ser el charter el artefacto versionado, comparar hashes entre versiones permite saber si el comportamiento del agente ha cambiado entre dos ejecuciones.
- Reproduccion de una ejecucion pasada: el `MANIFEST.json` permite comprobar que la definicion publicada coincide con la que se ejecuto en un momento dado, requisito habitual en procesos de auditoria o cumplimiento.
- Publicacion de politicas de agente en abierto: el patron de publicar el charter en lugar de los pesos facilita compartir la definicion de un agente sin exponer el runtime ni los modelos subyacentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no distribuye pesos; el consumo dependera del runtime y del modelo subyacente que ejecute el charter, no especificado).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: libreria `axiomzero-agent`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables, ya que el artefacto es un charter de agente en texto y no un modelo de pesos con parametros, contexto y benchmarks medibles.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no puede ejecutarse por si solo sin el runtime `axiomzero-agent` y el modelo subyacente que corresponda.
- La licencia `defensive-public-commons` esta etiquetada como `other`; no se detallan en la informacion disponible las condiciones exactas de uso comercial, redistribucion ni modificacion.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma o contexto.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado en el mismo instante (2026-12-24T06:33:59Z / 06:34:00Z), lo que sugiere una publicacion sin validacion externa ni uso conocido.
- La fecha de creacion indicada es posterior a la fecha actual, un dato anomalo que conviene verificar antes de citar el repositorio.
- No existe documentacion publica del runtime `axiomzero-agent` en la informacion proporcionada, por lo que el comportamiento real del agente no es verificable solo con este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/integrity_observatory_expert
- Sitio del proyecto: https://axiomzerospc.org
- Space gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
