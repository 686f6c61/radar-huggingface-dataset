# Wuzbak/guild_network_expert

## Resumen

`Wuzbak/guild_network_expert` es un artefacto publicado en Hugging Face que no contiene pesos entrenados, sino la definicion declarativa (charter) de un agente llamado Guild Network Expert dentro del marco AxiomZero. El autor, Wuzbak, empaqueta el agente como texto versionado (`agent.jsonc`) junto con un manifiesto con su hash SHA-256 (`MANIFEST.json`), de modo que la definicion pueda verificarse contra la copia que realmente se ejecuta.

El agente actua como experto de dominio para la Guild Network: las trece guilds del protocolo publicado por PsiCat, la Guild Console de administracion, el Agent Exchange, la declaracion y el estado de revision de un participante, la interfaz orientada a maquinas y las reglas de citacion y rechazo que deben seguir otros agentes.

Su relevancia es conceptual y operativa mas que de rendimiento: representa un enfoque de "agente como definicion" en lugar de "agente como checkpoint", con trazabilidad criptografica de la configuracion. Al no existir pesos, no hay arquitectura, numero de parametros ni ventana de contexto que evaluar en el artefacto alojado; esos datos dependen del modelo subyacente que ejecute el charter y no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el artefacto es una definicion de agente en texto, no un modelo con pesos) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | defensive-public-commons (campo `license: other` con `license_name: defensive-public-commons`) |
| Formato de pesos | No aplica: se distribuyen `agent.jsonc` (definicion) y `MANIFEST.json` (hash SHA-256) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento asociado al artefacto. El autor indica explicitamente que se trata de la definicion de un agente, no de pesos entrenados: "an agent's definition, not trained weights". El objeto versionado es el texto del charter, que determina el comportamiento del agente cuando se instancia en el entorno de ejecucion de AxiomZero.

El paquete incluye dos ficheros: `agent.jsonc`, transcripcion literal de la fuente que se ejecuta, y `MANIFEST.json`, con el SHA-256 que permite probar que la copia publicada coincide con la copia ejecutada. El contexto de ejecucion declarado por el autor es el sitio https://axiomzerospc.org y su gemelo en Hugging Face Spaces `Wuzbak/axiomzero-webspace`. No se especifican datos de entrenamiento, tecnicas de ajuste (RLHF, DPO) ni innovaciones tecnicas adicionales.

## Capacidades

- Experto de dominio sobre la Guild Network: las trece guilds del protocolo publicado por PsiCat.
- Soporte de consultas sobre la Guild Console, la consola de administracion de las guilds.
- Conocimiento del Agent Exchange y de la interfaz orientada a maquinas.
- Gestion de la declaracion de un participante y de su estado de revision.
- Aplicacion de reglas de citacion y de rechazo para agentes.
- Etiquetado como agente (`agent`, `axiomzero`, `axiomzero-agent`, `braid`) y compatible con la libreria `axiomzero-agent`.
- Capacidades de generacion de texto, razonamiento, codigo, tool calling o vision: no disponibles, dependen del modelo subyacente y no se documentan.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Integracion en el Agent Exchange: el charter se instancia como agente participante que responde consultas sobre el estado de anuncios y el estado de revision de otros agentes, aplicando las reglas de citacion y rechazo definidas.
- Administracion de guilds: servir de asistente en la Guild Console para consultar la configuracion y el estado de las trece guilds del protocolo de PsiCat.
- Verificacion de integridad en despliegue: el `MANIFEST.json` con SHA-256 se compara en el pipeline de despliegue con el `agent.jsonc` cargado para demostrar que la definicion ejecutada coincide con la publicada.
- Auditoria y trazabilidad: al versionar el comportamiento como texto, un equipo puede revisar cambios de prompt, reglas de citacion y politicas de rechazo mediante revision de codigo (diff) en lugar de comparar checkpoints.
- Interoperabilidad entre agentes: como experto de dominio que otros agentes consultan para validar declaraciones de participantes antes de emitir una respuesta.
- Documentacion viva de un dominio: generar explicaciones sobre estructura de guilds, estados de revision e interfaz de maquina a partir de la propia definicion, sin depender de un checkpoint especifico.
- Capa de gobernanza: centralizar en un unico fichero las reglas de rechazo y citacion que debe cumplir cualquier agente del ecosistema AxiomZero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto no contiene pesos.
- GPU recomendadas: no disponibles. Los requisitos dependen del modelo que ejecute el charter en AxiomZero, dato no especificado.
- Cabe en GPU de consumo: no disponible, por la misma razon.
- Opciones de despliegue: entorno de ejecucion AxiomZero con la libreria `axiomzero-agent`; tambien publicado como Hugging Face Space (`Wuzbak/axiomzero-webspace`). vLLM, llama.cpp, Ollama o TGI no son aplicables al artefacto en si.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables; el artefacto es una definicion de agente versionada como texto, no un modelo con parametros, por lo que las metricas habituales (tamano, contexto, benchmarks) no son comparables con checkpoints de la misma categoria.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, no puede ejecutarse por si solo y requiere un runtime compatible con `axiomzero-agent` y un modelo subyacente que no se especifica.
- Rendimiento, contexto, idiomas y calidad de respuesta no estan documentados; cualquier evaluacion depende del entorno de ejecucion.
- La licencia es `other` con nombre `defensive-public-commons`: no es una licencia estandar aprobada por OSI y sus condiciones de uso comercial deben revisarse antes de adoptarla en produccion.
- El contenido del charter puede definir reglas de rechazo que limiten respuestas fuera de su dominio; conviene probar el comportamiento en casos limite antes de exponerlo a usuarios finales.
- Artefacto con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de uso ni de validacion por terceros.
- Riesgo de desactualizacion: al versionarse como texto, los cambios en el protocolo de guilds o en el Agent Exchange pueden dejar el charter obsoleto sin que cambie el hash publicado.
- No se documentan sesgos ni tasas de alucinacion; al no haber benchmarks, no hay medicion objetiva de fiabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/guild_network_expert
- Sitio del proyecto: https://axiomzerospc.org
- Space gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
