# Wuzbak/coverage_auditor

## Resumen

`Wuzbak/coverage_auditor` no es un modelo de lenguaje con pesos entrenados, sino la definicion en texto de un agente del ecosistema AxiomZero. El autor lo describe explicitamente como "an agent's definition, not trained weights": el artefacto versionado es la propia charter o definicion del agente, recogida en un fichero `agent.jsonc` junto a un `MANIFEST.json` con su hash SHA-256 para verificar integridad.

La funcion declarada del agente es auditar coberturas: detectar superficies (areas de trabajo) sin experto asignado y detectar dos expertos realizando el mismo trabajo. El autor lo presenta como el mecanismo que decide si un agente nuevo aporta una capacidad real o es un duplicado, y lo etiqueta con el slot `Z74[67]`.

Es relevante para quienes operan despliegues multi-agente y necesitan control de solapamiento de roles, pero debe quedar claro que no se puede ejecutar como LLM: no hay parametros, contexto ni pesos publicados. Su utilidad practica depende del runtime `axiomzero-agent`, que no esta documentado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (definicion de agente en texto; no es una red neuronal con pesos publicados) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | no disponibles |
| Licencia | defensive-public-commons (campo `license: other`, `license_name: defensive-public-commons`) |
| Formato de pesos | No disponible; el repositorio contiene `agent.jsonc` y `MANIFEST.json` |

## Arquitectura y entrenamiento

La ficha no describe una arquitectura de red neuronal. Segun la model card, los agentes de AxiomZero son "charters": el artefacto que define lo que son es el texto de la definition, y por eso es ese texto lo que se versiona y distribuye. El repositorio incluye dos ficheros: `agent.jsonc`, con la definicion literal ("verbatim from the source that runs it"), y `MANIFEST.json`, que contiene el SHA-256 de la definicion para poder demostrar que la copia publicada coincide con la que se ejecuto.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni tecnicas de alineacion como RLHF o DPO, porque el artefacto no es un modelo entrenado. La libreria declarada es `axiomzero-agent`, un runtime especifico del autor del que no se detallan caracteristicas tecnicas en la informacion disponible. La unica innovacion operativa observada es el propio patron de versionado basado en charter mas manifiesto de integridad.

## Capacidades

- Auditoria de cobertura de superficies: identificar areas sin experto asignado.
- Deteccion de duplicidad de roles: senalar dos expertos que realizan el mismo trabajo.
- Decision sobre alta de nuevos agentes: determinar si un agente nuevo es una capacidad o un duplicado.
- Versionado y verificacion de definiciones mediante hash SHA-256 en `MANIFEST.json`.
- No se documenta soporte de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling, function calling ni capacidades multilingues.
- No se documenta soporte de agentes multi-paso mas alla del proposito declarado del propio agente.

## Casos de uso

- Inventario de cobertura en despliegues multi-agente: ejecutar el agente sobre el registro de agentes activos para obtener la lista de superficies sin experto, y usar esa lista como entrada para decisiones de contratacion de nuevos agentes.
- Control de duplicados antes de crear un agente: ejecutar la auditoria sobre la propuesta de agente nuevo y comparar su superficie con las existentes; si el agente devuelve duplicidad, no se da de alta.
- Integracion en un pipeline de revision de charters: el patron `agent.jsonc` + `MANIFEST.json` permite fijar el contenido exacto de la definicion revisada y verificar con SHA-256 que la version desplegada coincide con la aprobada en revision.
- Gobernanza de roles en organizaciones: mantener una tabla de superficies y responsables y usar la auditoria como chequeo periodico de solapamiento y huecos.
- Trazabilidad y auditoria de cambios: al versionarse la definicion en texto, cualquier cambio en los criterios de auditoria es diffeable y verificable contra el manifiesto, algo relevante en entornos con requisitos de control documental.
- Sincronizacion entre entornos: comparar el hash del `MANIFEST.json` en diferentes despliegues para confirmar que todos ejecutan la misma charter del auditor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no hay pesos ni arquitectura neuronal publicados que dimensionar.
- GPU recomendadas: no disponible.
- Ejecucion en GPU de consumo: no disponible; no aplica segun la informacion disponible.
- Opciones de despliegue: el entorno de ejecucion declarado es el sitio del proyecto (https://axiomzerospc.org) y su gemelo en Hugging Face Spaces (https://huggingface.co/spaces/Wuzbak/axiomzero-webspace); no se documentan vLLM, llama.cpp, Ollama ni TGI, lo que es coherente con la ausencia de pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria; el artefacto es una definicion de agente de un runtime propietario y no un modelo con parametros y benchmarks publicados.

## Limitaciones y advertencias

- No es un modelo ejecutable por si mismo: sin el runtime `axiomzero-agent` no hay inferencia posible, y ese runtime no esta documentado en la informacion disponible.
- Riesgo de alucinacion: no evaluable; no se han publicado datos sobre comportamiento, evaluaciones ni tasa de error del agente.
- La licencia `defensive-public-commons` no es una licencia OSI estandar y no se adjuntan terminos en el repositorio; es imprescindible leer el texto completo antes de cualquier uso comercial o redistribucion.
- Cero descargas y cero likes en el momento del registro, y creacion y actualizacion el mismo dia (2026-12-24): exposicion nula y madurez no verificable.
- No se declaran idiomas soportados; el contenido de la model card esta en ingles.
- El campo `pipeline` de Hugging Face no esta definido, por lo que la plataforma no lo reconoce como tarea estandar.
- Dependencia de un unico autor y de un sitio web externo para la ejecucion: riesgo de disponibilidad y de continuidad del proyecto.
- La integridad se garantiza solo mediante SHA-256 del propio fichero publicado; no hay firma criptografica ni atestacion de terceros descrita.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/coverage_auditor
- Space gemelo (twin): https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio del proyecto: https://axiomzerospc.org
