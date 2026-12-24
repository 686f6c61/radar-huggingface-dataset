# Wuzbak/retrieval_router

## Resumen

`Wuzbak/retrieval_router` no es un modelo de lenguaje con pesos entrenados, sino la definicion de un agente del sistema AxiomZero. El autor lo describe explicitamente como "an agent's definition, not trained weights": el artefacto versionado es la carta o charter del agente, un fichero de configuracion en texto (`agent.jsonc`) acompanado de un manifiesto con su hash SHA-256 para verificar integridad.

La funcion declarada del agente es decidir que corpus es la fuente autoritativa para una pregunta dada y negarse a responder cuando ningun corpus esta vinculado, en lugar de devolver la coincidencia mas cercana. Corresponde a la ranura Z74[70] del sistema. El repositorio pertenece a la libreria `axiomzero-agent` y se publica bajo la licencia `defensive-public-commons` (etiquetada como `other`).

Su relevancia es limitada para el publico general de desarrolladores: no hay pesos, no hay arquitectura de red neuronal, no hay datos de entrenamiento ni benchmarks. Es un componente de enrutamiento de recuperacion dentro de un ecosistema concreto (AxiomZero), y su interes reside en el patron de diseno (agentes como charters versionadas con verificacion criptografica) mas que en capacidades de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: definicion de agente en texto (`agent.jsonc`), sin red neuronal |
| Parametros totales | No disponible (no hay pesos entrenados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `defensive-public-commons` (etiqueta `other`) |
| Formato de pesos | No aplica; artefactos: `agent.jsonc` y `MANIFEST.json` (SHA-256) |

## Arquitectura y entrenamiento

No existe arquitectura de modelo ni proceso de entrenamiento. El artefacto es una charter de agente: un fichero `agent.jsonc` copiado literalmente de la fuente que lo ejecuta, mas un `MANIFEST.json` con el SHA-256 que permite demostrar que la copia publicada coincide con la que se ejecuto. La libreria declarada es `axiomzero-agent`.

La logica declarada del agente es de enrutamiento de recuperacion: selecciona el corpus autoritativo para una consulta y aplica una politica de rechazo cuando no hay corpus vinculado, evitando devolver el vecino mas cercano como respuesta por defecto. No se documentan datos de entrenamiento, tecnicas de ajuste (RLHF, DPO) ni innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Enrutamiento de consultas hacia el corpus autoritativo correspondiente.
- Politica de rechazo explicita cuando ningun corpus esta vinculado (no devuelve la coincidencia mas proxima).
- Versionado verificable mediante hash SHA-256 del fichero de definicion.
- Integracion en el ecosistema AxiomZero (ranura Z74[70]).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes multi-paso ni multilingues.

## Casos de uso

- Enrutamiento de preguntas en un sistema RAG multi-corpus: el agente decide que indice documental es la fuente valida para cada consulta antes de invocar la recuperacion, evitando mezclar dominios con politicas distintas.
- Control de respuestas sin evidencia: en escenarios donde la ausencia de corpus vinculado debe producir un rechazo explicito en lugar de una respuesta aproximada, el agente implementa esa politica de forma declarativa.
- Auditoria de configuracion de agentes: el par `agent.jsonc` + `MANIFEST.json` permite verificar que la definicion desplegada coincide bit a bit con la version revisada, util en pipelines de cumplimiento.
- Gestion de permisos por dominio documental: asignar distintos corpus autoritativos segun el ambito de la consulta (legal, tecnico, interno) con rechazo por defecto fuera de ambito.
- Versionado de comportamiento de agentes: tratar la definicion del agente como codigo versionado y revisable en pull requests, en lugar de como pesos opacos.
- Prototipado de politicas de recuperacion: probar reglas de seleccion de corpus y de rechazo sin reentrenar ningun modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el artefacto no contiene pesos ni requiere GPU.
- GPU recomendadas: no disponible; el agente se ejecuta dentro del entorno AxiomZero, cuyos requisitos de computo no se detallan.
- Ejecucion en GPU de consumo: no aplica al artefacto publicado.
- Opciones de despliegue: integracion en el sistema AxiomZero (https://axiomzerospc.org) y su espacio gemelo en Hugging Face Spaces; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos o artefactos comparables de la misma categoria (definiciones de agente enrutador de recuperacion publicadas como charter en texto).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no puede generar texto ni realizar inferencia por si mismo; requiere el runtime de AxiomZero.
- La model card no documenta idiomas, contexto, datos de entrenamiento ni evaluaciones; no es posible estimar su calidad de enrutamiento a partir del repositorio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni mantenimiento comunitario.
- La licencia `defensive-public-commons` se publica con la etiqueta `other`; no se detallan en la informacion disponible los terminos exactos para uso comercial, por lo que deben revisarse antes de cualquier despliegue productivo.
- El comportamiento depende por completo de la implementacion del sistema anfitrion (AxiomZero) y de los corpus que se le vinculen; la charter por si sola no garantiza el rechazo si el runtime no la aplica.
- Fecha de creacion y actualizacion registradas como 2026-12-24, sin historial de versiones adicional en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/retrieval_router
- Sitio del proyecto AxiomZero: https://axiomzerospc.org
- Espacio gemelo en Hugging Face Spaces: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
