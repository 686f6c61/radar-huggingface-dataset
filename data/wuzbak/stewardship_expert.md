# Wuzbak/stewardship_expert

## Resumen
`Wuzbak/stewardship_expert` es una definicion de agente publicada en Hugging Face por el autor Wuzbak dentro del ecosistema AxiomZero. No se trata de un modelo con pesos entrenados, sino de un charter de agente (ficheros `agent.jsonc` y `MANIFEST.json`) que describe el comportamiento de un experto de dominio PsiCat para la consola Stewardship, el Records Hub y el Governance Ledger.

Su ambito funcional cubre la ingestion de medios, la exportacion SEED, el paquete soberano con su arbol de fuentes e instalador, el registro de pares, tareas y libros contables, y el rastro de decisiones append-only. El repositorio no incluye pesos, arquitectura ni datos de entrenamiento; por tanto, las especificaciones de parametros, contexto, cuantizacion o idiomas no estan disponibles.

La relevancia actual reside en su enfoque de versionado: al ser un agente definido por texto, el artefacto principal es la propia definicion, y el `MANIFEST.json` con hashes SHA-256 permite verificar que la copia publicada coincide con la que se ejecuto. La licencia es `other` con nombre `defensive-public-commons`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (definicion de agente, no pesos entrenados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (etiqueta `other`) |
| Formato de pesos | no disponible (ficheros `agent.jsonc` y `MANIFEST.json`) |

## Arquitectura y entrenamiento
El artefacto es un charter de agente, no un modelo neuronal. La model card indica explicitamente que se trata de la definicion de un agente y no de pesos entrenados, y que el texto que define al agente es lo que se versiona. Por ello no hay arquitectura de red, datos de entrenamiento, numero de tokens ni procesos de RLHF o DPO que reportar.

Los ficheros publicados son `agent.jsonc`, con la definicion literal del agente tal como se ejecuta en origen, y `MANIFEST.json`, con su SHA-256 para verificar la correspondencia entre la copia publicada y la ejecutada. La libreria declarada es `axiomzero-agent` y las etiquetas incluyen `axiomzero`, `agent` y `braid`, ademas de `axiomzero-agent` y `region:us`.

## Capacidades
- Definicion de un agente experto de dominio PsiCat para la consola Stewardship, el Records Hub y el Governance Ledger.
- Gestion de ingestion de medios.
- Exportacion SEED.
- Gestion del paquete soberano, incluido su arbol de fuentes e instalador.
- Gestion del registro de pares.
- Gestion de tareas y libros contables (ledgers).
- Mantenimiento de un rastro de decisiones append-only.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni multilingues, porque el repositorio no contiene pesos ni evaluacion de estas funciones.

## Casos de uso
- Versionado verificable de agentes: publicar la definicion del agente junto con un manifiesto SHA-256 permite auditar que la copia en produccion coincide con la version archivada.
- Auditoria de gobernanza: el agente opera sobre un Governance Ledger con rastro de decisiones append-only, adecuado para registrar y revisar decisiones sin modificaciones retroactivas.
- Gestion de registros y medios: su ambito incluye la ingestion de medios y el Records Hub, por lo que encaja en flujos de catalogacion y trazabilidad documental.
- Exportacion de datos: la capacidad de exportacion SEED puede emplearse para producir paquetes de datos portables desde el entorno gestionado.
- Despliegue de paquetes soberanos: el agente cubre el paquete con arbol de fuentes e instalador, lo que permite gestionar instalaciones reproducibles en infraestructura propia.
- Coordinacion entre pares: el registro de pares y las tareas permiten organizar interacciones entre nodos o agentes del ecosistema AxiomZero.
- Integracion en el twin web: el agente se ejecuta en https://axiomzerospc.org y su gemelo en el Space de Hugging Face, lo que facilita demos y pruebas en un entorno publico.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia: no disponible; el repositorio no contiene pesos y no se especifica el modelo subyacente que ejecuta el agente.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el entorno declarado es `axiomzero-agent`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wuzbak/stewardship_expert | Definicion de agente (sin pesos) | no disponible | no disponible | defensive-public-commons | Hugging Face y https://axiomzerospc.org |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada modelos equivalentes de la misma categoria para establecer una comparativa cuantitativa.

## Limitaciones y advertencias
- No es un modelo entrenado: no contiene pesos ni arquitectura, por lo que no puede ejecutarse por si solo sin el runtime `axiomzero-agent` y el modelo subyacente correspondiente.
- No se dispone de evaluacion de sesgos, alucinacion ni rendimiento; las etiquetas del repositorio no documentan estos aspectos.
- No se especifican idiomas soportados, por lo que no puede garantizarse cobertura multilingue.
- La licencia `defensive-public-commons` (etiqueta `other`) no es una licencia estandar OSI; deben revisarse sus terminos antes de cualquier uso comercial o redistribucion.
- El repositorio registra 0 descargas y 0 likes, lo que implica ausencia de validacion por parte de la comunidad.
- La especificacion del agente esta en JSONC y depende de la implementacion de AxiomZero; cambios en el runtime pueden afectar al comportamiento sin cambios en la definicion.

## Enlaces
- Hugging Face: https://huggingface.co/Wuzbak/stewardship_expert
- Sitio del proyecto: https://axiomzerospc.org
- Twin en Hugging Face Spaces: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
