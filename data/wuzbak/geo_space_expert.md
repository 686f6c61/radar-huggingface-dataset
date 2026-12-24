# Wuzbak/geo_space_expert

## Resumen

`Wuzbak/geo_space_expert` no es un modelo de lenguaje con pesos entrenados, sino una definicion de agente (un "charter") publicada por el autor Wuzbak dentro del ecosistema AxiomZero. El artefacto versionado es el texto de definicion del agente (`agent.jsonc`), no un checkpoint de red neuronal, y la libreria asociada es `axiomzero-agent`. El agente actua como experto de dominio PsiCat para los monitores de Geo y Space: alimenta datos en vivo de sismicidad, ciclones, incendios y vuelos con una capa de superposicion phi, y resuelve tres instrumentos celestes (sistema solar en dispositivo, orbita terrestre a partir de elementos en vivo y el Sol segun mediciones de NOAA).

La relevancia de esta ficha es acotada: no permite evaluar calidad de inferencia, razonamiento ni capacidades generativas porque no existen pesos descargables ni benchmarks publicados. Su interes es de tipo documental y de trazabilidad: incluye un `MANIFEST.json` con el SHA-256 de la definicion, de modo que la copia publicada en Hugging Face puede verificarse contra la copia que se ejecuto realmente. La ficha se elabora por tanto como registro tecnico de un artefacto de agente, indicando de forma explicita que la mayoria de parametros habituales de un modelo no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de definicion de agente, no pesos entrenados) |
| Parametros totales | no disponible (no aplica: no se publican pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (campo `license: other` en la model card) |
| Formato de pesos | no disponible; los ficheros publicados son `agent.jsonc` y `MANIFEST.json` |
| Libreria | axiomzero-agent |
| Tags | axiomzero-agent, axiomzero, agent, braid, license:other, region:us |
| Descargas | 0 |
| Likes | 0 |
| Fecha de creacion | 2026-12-24T06:33:57.000Z |
| Ultima actualizacion | 2026-12-24T06:33:58.000Z |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento documentados en la informacion disponible. El autor define explicitamente el artefacto como "la definicion de un agente, no pesos entrenados": en AxiomZero los agentes son charters y el elemento versionado es el texto de la definicion. El fichero entregado es `agent.jsonc`, presentado como copia literal del que se ejecuta en origen, acompanado de `MANIFEST.json` con su SHA-256 para verificar la correspondencia entre la copia publicada y la que efectivamente corre.

La funcionalidad descrita se centra en la integracion de datos y calculo en dispositivo: alimentacion en vivo de sismicidad, ciclones, incendios y vuelos con superposicion phi; sistema solar resuelto localmente; orbita terrestre derivada de elementos orbitales en vivo; y representacion del Sol a partir de mediciones de NOAA. No se especifican en la informacion disponible el modelo subyacente que ejecuta el agente, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Experto de dominio Geo: consumo de feeds en vivo de actividad sismica, ciclones, incendios y vuelos, con superposicion phi.
- Experto de dominio Space: sistema solar resuelto en dispositivo, orbita terrestre a partir de elementos en vivo y representacion solar basada en mediciones de NOAA.
- Capacidad de agente integrada en la plataforma AxiomZero (categoria `agent` en los tags).
- Capacidad de conversacion general, generacion de texto, codigo o matematicas: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponibles en la informacion proporcionada.
- Razonamiento multi-paso y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de pensamiento (etiquetas think), vision y audio: no disponibles.

## Casos de uso

- Monitorizacion sismica en tiempo real: el agente consume feeds de actividad sismica en vivo y presenta los eventos con la superposicion phi; es adecuado porque la definicion declara explicitamente este dominio como su ambito de experto.
- Seguimiento de ciclones: integracion de datos de ciclones en vivo en una unica vista operativa para consulta o cuadro de mando.
- Vigilancia de incendios: incorporacion de feeds de incendios al mismo monitor Geo, lo que permite correlacionar incendios con actividad sismica y meteorologia en una sola interfaz.
- Trafico aereo en tiempo real: seguimiento de feeds de vuelos dentro del monitor Geo, util para visores de situacion aerea junto a datos geofisicos.
- Visualizacion celeste en dispositivo: resolucion del sistema solar localmente sin dependencias de servicio externo, util para aplicaciones educativas o de observacion astronomica.
- Seguimiento orbital: calculo de la orbita terrestre a partir de elementos orbitales en vivo, aplicable a visores satelitarios o herramientas de planificacion de observacion.
- Monitorizacion solar basada en NOAA: presentacion de datos medidos del Sol por NOAA en un instrumento dedicado, adecuado para seguimiento de espacio meteorologico.
- Verificacion de integridad de despliegue: comparacion del SHA-256 de `MANIFEST.json` frente al `agent.jsonc` en ejecucion, para auditar que la definicion desplegada coincide con la publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo con pesos entrenados, no existen metricas de MMLU, HumanEval, GSM8K ni equivalentes asociadas a este artefacto.

## Requisitos de hardware

- VRAM para inferencia: no disponible; el repositorio no incluye pesos y no se documenta el modelo que ejecuta el agente.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el artefacto se ejecuta en la plataforma AxiomZero (https://axiomzerospc.org) o en el twin publicado en https://huggingface.co/spaces/Wuzbak/axiomzero-webspace. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Wuzbak/geo_space_expert | Alternativas comparables |
|---|---|---|
| Categoria | Definicion de agente (charter) en AxiomZero | no disponible |
| Parametros | No aplica (sin pesos) | no disponible |
| Contexto | no disponible | no disponible |
| Rendimiento | Sin benchmarks publicados | no disponible |
| Licencia | defensive-public-commons (`license: other`) | no disponible |
| Disponibilidad | Repositorio Hugging Face con 0 descargas y 0 likes; Space twin enlazado | no disponible |

No se dispone de modelos comparables en la informacion proporcionada. La naturaleza del artefacto (definicion de agente en texto, no checkpoint) dificulta ademas la comparacion directa con modelos de la misma categoria.

## Limitaciones y advertencias

- No es un modelo de pesos: no puede descargarse, cuantizarse ni ejecutarse con los runners habituales de LLM. Cualquier evaluacion de calidad generativa es imposible con la informacion disponible.
- Sesgos conocidos: no disponibles.
- Riesgo de aluhinacion: no evaluable sin pesos ni benchmarks; los datos Geo y Space dependen de feeds externos en vivo cuya fiabilidad no se documenta.
- Limitaciones de contexto o idioma: no disponibles.
- Licencia: el campo de licencia es `other` con nombre `defensive-public-commons`. No se detallan en la informacion disponible los terminos de uso comercial, por lo que debe revisarse el texto completo de la licencia antes de cualquier uso en produccion.
- Dependencia de la plataforma: la ejecucion documentada remite a axiomzerospc.org y al Space twin, lo que introduce dependencia de infraestructura y de los feeds en vivo (sismicidad, ciclones, incendios, vuelos, NOAA).
- Verificacion de integridad: la trazabilidad depende de comprobar el SHA-256 de `MANIFEST.json`; no se documenta ningun proceso automatico de validacion.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta, sin evidencia publica de uso en produccion.
- Campos sin completar en el repositorio: pipeline no disponible e idiomas no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/geo_space_expert
- Space twin: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Plataforma AxiomZero: https://axiomzerospc.org
- Ficheros del repositorio: `agent.jsonc` y `MANIFEST.json` (disponibles en el propio repositorio de Hugging Face)
