# Wuzbak/verification_suite_expert

## Resumen

`Wuzbak/verification_suite_expert` no es un modelo de lenguaje con pesos entrenados, sino el repositorio que contiene la definición de un agente del sistema AxiomZero. El artefacto principal es un archivo `agent.jsonc` que describe la constitución y el comportamiento de un agente experto en el dominio de Verification Suite y la pila de Lean: recepción de datos desde un dispositivo o repositorio público, escaneo de la superficie textual de Lean con sus lagunas admitidas, auditoría de fuentes y especificaciones, casos de mutación, la frontera entre kernel y parser y el diseño ciego del estudio de Lovelace.

El autor, Wuzbak, publica esta definición para que el agente tenga una existencia versionada que no dependa de que el espacio web de AxiomZero siga en línea. El repositorio incluye un `MANIFEST.json` con el hash SHA-256 de `agent.jsonc`, de modo que un lector puede verificar que la copia publicada coincide con la definición que se ejecutó.

Su relevancia actual es metodológica: documenta un enfoque alternativo al de los checkpoints, en el que el comportamiento de un agente se define mediante un texto versionable y auditable en lugar de mediante parámetros aprendidos. No se dispone de información sobre arquitectura de red, tamaño, contexto ni datos de entrenamiento, porque el repositorio no contiene un modelo entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; es una definición de agente en texto (`agent.jsonc`) |
| Parametros totales | no disponible (no hay pesos entrenados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Defensive Public Commons (`license: other` con `license_name: defensive-public-commons`) |
| Formato de pesos | no aplica: el artefacto es `agent.jsonc` y `MANIFEST.json` (SHA-256) |

## Arquitectura y entrenamiento

No existe una arquitectura de red neuronal en este repositorio. El agente se define mediante texto: un archivo `agent.jsonc` con la constitución y el charter del agente, copiado literalmente de la fuente que lo ejecuta y sin edición para la publicación. El modelo de coordinación descrito en la model card es un "braid" de cinco hebras con autoridad deliberadamente desigual: la hebra que fundamenta no puede bloquear y la hebra que bloquea no puede fundamentar. El acuerdo entre hebras se cuenta y nunca se acredita, y la ausencia de una hebra reduce el techo en lugar de leerse como consenso.

No se ha publicado información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO, ya que no hay un proceso de entrenamiento implicado. La innovación técnica que describe el repositorio es de gobernanza y trazabilidad: la definición del agente se versiona como texto, se acompaña de un manifiesto con huella SHA-256 y cada afirmación que produce el agente en su entorno de ejecución está sujeta a comprobación de recibos (receipt-gated).

## Capacidades

- Dominio declarado: experto de la Verification Suite y de la pila de Lean.
- Recepción (intake) de datos desde un dispositivo o desde un repositorio público.
- Escaneo de la superficie textual de Lean, incluyendo la declaración explícita de lagunas admitidas.
- Auditoría de fuentes y de especificaciones.
- Generación y gestión de casos de mutación.
- Razonamiento sobre la frontera entre kernel y parser.
- Participación en el diseño ciego del estudio de Lovelace.
- Coordinación mediante el esquema de cinco hebras del braid de AxiomZero, con autoridad desigual entre hebras y conteo de acuerdos sin acreditación.
- Trazabilidad mediante recibos: toda afirmación producida en el entorno de ejecución está condicionada a un recibo.
- No se declaran capacidades de generación de texto general, visión, audio, tool calling, agentes multi-paso fuera del braid ni multilingüismo; no disponibles en la información proporcionada.

## Casos de uso

- Auditoría de especificaciones frente a código: el agente puede revisar una especificación y compararla con la implementación, apoyándose en la hebra de auditoría de fuentes y especificaciones y en la exigencia de recibos para cada afirmación.
- Verificación de pruebas formales en Lean: el escaneo de la superficie textual de Lean con sus lagunas admitidas permite señalar qué partes de un desarrollo formal quedan sin cobertura explícita.
- Revisión de fronteras kernel-parser: útil para analizar si una cadena de verificación depende de supuestos del parser en lugar del kernel, un punto crítico en desarrollos formales.
- Pruebas de mutación sobre especificaciones: la generación de casos de mutación sirve para evaluar si una suite de verificación detecta cambios introducidos deliberadamente.
- Ingesta reproducible desde repositorios públicos: el intake desde dispositivo o repositorio público facilita auditar desarrollos de terceros con un procedimiento documentado.
- Diseño ciego de estudios: el componente de diseño ciego del estudio de Lovelace puede emplearse para preparar evaluaciones en las que el evaluador no conozca la identidad de las muestras.
- Archivo y trazabilidad de definiciones de agente: el par `agent.jsonc` más `MANIFEST.json` permite versionar y demostrar qué definición exacta se ejecutó en un momento dado, útil para reproducibilidad de auditorías.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el repositorio no contiene pesos y no ejecuta inferencia por sí mismo.
- GPU recomendadas: no disponible; no hay modelo que ejecutar.
- Cabe en GPU de consumo: no aplica.
- Opciones de despliegue: el agente se ejecuta en el espacio web de AxiomZero (https://axiomzerospc.org) o en su gemelo divergente en Hugging Face Spaces (https://huggingface.co/spaces/Wuzbak/axiomzero-webspace). El repositorio es un registro, no un servicio, y no ejecuta nada por sí solo.
- Latencia y throughput: no disponibles; dependen del entorno de ejecución del espacio web, no del repositorio.

## Comparativa con modelos similares

| Aspecto | Wuzbak/verification_suite_expert | Modelos con pesos (p. ej. LLM de código abierto) |
|---|---|---|
| Naturaleza del artefacto | Definición de agente en texto (`agent.jsonc`) | Checkpoint con pesos entrenados |
| Parámetros | No aplica | Variable según modelo |
| Contexto | no disponible | Variable según modelo |
| Ejecución | Requiere el espacio web o el gemelo | Inferencia local o servida |
| Trazabilidad | Manifiesto con SHA-256 de la definición | Hash de pesos y model card |
| Licencia | Defensive Public Commons | Habitualmente Apache 2.0, MIT o similar |

No se identifican en la información proporcionada modelos comparables de la misma categoría (definiciones de agente publicadas como texto con manifiesto de integridad); comparativa con alternativas concretas: no disponible.

## Limitaciones y advertencias

- El repositorio es un registro y no un servicio: no ejecuta el agente ni produce respuestas por sí mismo.
- Para ejecutar el agente se requiere el espacio web o su gemelo divergente; sin ellos el artefacto solo sirve como documentación versionada.
- Toda afirmación producida por el agente en su entorno de ejecución está condicionada a un recibo; fuera de ese entorno no hay garantía de comportamiento.
- La licencia es "other" con nombre "defensive-public-commons"; no se detallan en la información disponible los términos concretos de uso comercial, por lo que deben consultarse antes de reutilizar el contenido en producción.
- El sistema de cinco hebras cuenta los acuerdos pero no los acredita, y una hebra ausente reduce el techo en lugar de interpretarse como consenso: los resultados pueden ser más conservadores que los de un sistema de votación convencional.
- No hay información sobre sesgos, idiomas soportados, alucinación ni evaluación cuantitativa; no disponibles.
- Al no existir pesos ni benchmarks, no es posible estimar calidad, latencia ni coste computacional a partir de este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/verification_suite_expert
- Espacio web de AxiomZero: https://axiomzerospc.org
- Gemelo divergente (Hugging Face Spaces): https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Registro duradero (dataset): https://huggingface.co/datasets/Wuzbak/axiomzero-ledger
