# Wuzbak/pellet_expert

## Resumen

`pellet_expert` es un repositorio publicado por el usuario Wuzbak bajo la librería `axiomzero-agent` que no contiene pesos de un modelo entrenado, sino la definición textual de un agente: una "charter" en formato `agent.jsonc` junto con un `MANIFEST.json` que incluye su hash SHA-256 para verificar integridad. Según la model card, el proyecto AxiomZero versiona agentes como artefactos basados en texto y no como checkpoints de red neuronal; el propio autor lo indica explícitamente: "An agent's definition, not trained weights".

El agente descrito se denomina PsiCat y se especializa como experto de dominio para la "PELLET production office": departamentos de una película, presupuesto, calendario, aspectos legales y de riesgo, guion y guionista, localizaciones, reparto y equipo, y un archivo de producción encadenado por hashes. La utilidad práctica, por tanto, no es la inferencia de un modelo propio, sino la reproducibilidad y trazabilidad de la configuración de un agente que se ejecuta en un servicio externo.

La ficha se completa con los datos disponibles en el repositorio, que son escasos: no se publican parámetros, arquitectura, contexto, benchmarks ni idiomas. Cualquier dato técnico no documentado se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene pesos; es una definición de agente en `agent.jsonc`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | `defensive-public-commons` (campo `license: other` con `license_name: defensive-public-commons`) |
| Formato de pesos | no disponible; los artefactos publicados son `agent.jsonc` y `MANIFEST.json` |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura de red neuronal ni proceso de entrenamiento en la información disponible. El artefacto versionado es una charter de agente: un archivo `agent.jsonc` con la definición operativa (rol, dominio, instrucciones y configuración) y un `MANIFEST.json` con su SHA-256 para demostrar que la copia publicada coincide con la que se ejecutó. Los tags del repositorio incluyen `axiomzero`, `agent` y `braid`, y la librería declarada es `axiomzero-agent`.

El agente se ejecuta en el servicio externo `axiomzerospc.org`, con un gemelo en el Space de Hugging Face `Wuzbak/axiomzero-webspace`. No hay datos sobre el modelo subyacente que interpreta la charter, ni sobre datos de entrenamiento, RLHF/DPO o innovaciones técnicas.

## Capacidades

- Definición de un agente denominado PsiCat especializado en la oficina de producción de la película PELLET.
- Cobertura de dominio declarada: departamentos de producción, presupuesto, calendario, aspectos legales y de riesgo, guion y guionista, localizaciones, reparto y equipo.
- Integración con un archivo de producción encadenado por hashes (hash-chained production archive).
- Verificación de integridad mediante SHA-256 en `MANIFEST.json`.
- Soporte de tool calling: no disponible.
- Soporte de agentes multi-paso: no disponible (la charter describe un agente, pero no se documentan capacidades de razonamiento multi-paso).
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Auditoría de la configuración del agente: descargar `agent.jsonc` y `MANIFEST.json` y verificar el SHA-256 para comprobar que la definición publicada coincide con la que se ejecutó, útil en entornos con requisitos de trazabilidad.
- Versionado y control de cambios de un agente de producción: almacenar la charter en Git junto con el manifiesto permite revisar diferencias entre versiones de la definición sin gestionar checkpoints.
- Asistencia en planificación de presupuesto: el agente está declarado como experto en presupuesto y calendario de la producción PELLET; se usaría a través de `axiomzerospc.org` o del Space gemelo.
- Consultas sobre aspectos legales y de riesgo: el dominio declarado incluye legal y risk, por lo que la charter serviría para orientar consultas de ese ámbito dentro de la producción.
- Gestión de localizaciones, reparto y equipo: el agente cubre esas áreas y podría usarse como punto de consulta estructurado en el flujo de trabajo de la oficina de producción.
- Revisión de guion y coordinación con guionista: el dominio declarado incluye script y screenwriter, lo que permite usar la charter para consultas guiadas sobre el guion.
- Archivo de producción verificable: el archivo encadenado por hashes permitiría registrar y comprobar la integridad de documentos de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no contiene pesos; la inferencia ocurre en el servicio externo `axiomzerospc.org`).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el agente se ejecuta en `axiomzerospc.org` y en el Space `Wuzbak/axiomzero-webspace`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El artefacto es una definición de agente en texto, no un modelo con pesos, por lo que no hay comparación homogénea con modelos de parámetros comparables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Wuzbak/pellet_expert` | no disponible | no disponible | no disponible | defensive-public-commons | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo entrenado: no contiene pesos, por lo que no puede cargarse con librerías de inferencia estándar (transformers, llama.cpp, etc.).
- La ejecución depende de un servicio externo (`axiomzerospc.org`) y de un Space de Hugging Face cuyo funcionamiento no se documenta.
- No se especifican idiomas soportados; la charter está redactada en inglés y no hay datos sobre multilingüismo.
- No hay benchmarks ni evaluación publicada, por lo que el rendimiento real del agente es desconocido.
- La licencia `defensive-public-commons` aparece con `license: other`; no se detallan en el repositorio las condiciones exactas de uso comercial, por lo que deben consultarse antes de desplegar.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- Riesgo de sesgos y alucinación: no evaluado en la información disponible.
- La especialización declarada es muy acotada (oficina de producción de la película PELLET); fuera de ese dominio no hay garantías de utilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/pellet_expert
- Space gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Servicio de ejecución: https://axiomzerospc.org
