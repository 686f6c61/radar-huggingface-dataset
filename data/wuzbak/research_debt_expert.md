# Wuzbak/research_debt_expert

## Resumen

`Wuzbak/research_debt_expert` no es un modelo con pesos entrenados, sino la definicion de un agente en el ecosistema AxiomZero. Segun su model card, los agentes de AxiomZero son "chartes": el artefacto que los define es el texto de su configuracion (`agent.jsonc`), que es lo que se versiona y se publica en el repositorio. El autor es Wuzbak y el repositorio se aloja en Hugging Face con la libreria `axiomzero-agent`.

El agente actua como experto de dominio PsiCat para el componente Research-Debt Tracker: cubre el modelo de datos WorkItem, la taxonomia de estados y la puntuacion de cierre, con el vocabulario del framework deliberadamente eliminado para que el tracker pueda usarse por terceros. No se proporcionan parametros, arquitectura, contexto ni datos de entrenamiento, porque no existen pesos: el comportamiento del agente depende del motor AxiomZero que lo ejecuta.

Su relevancia es acotada y de nicho: resulta util para equipos que quieran inspeccionar o replicar definiciones de agentes versionadas con integridad verificable (hay un `MANIFEST.json` con el SHA-256), pero no es un modelo evaluable con benchmarks ni desplegable como inferencia de un LLM convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: definicion de agente basada en texto (`agent.jsonc`), no pesos de red neuronal |
| Parametros totales | No disponible (no hay pesos entrenados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica / no disponible |
| Idiomas soportados | No disponible |
| Licencia | Defensive Public Commons (`license: other`, `license_name: defensive-public-commons`) |
| Formato de pesos | No hay pesos; se distribuyen `agent.jsonc` y `MANIFEST.json` |

## Arquitectura y entrenamiento

No existe una arquitectura de red neuronal ni un proceso de entrenamiento. El artefacto es un charter de agente: un fichero de configuracion en JSONC que describe el rol (experto de dominio PsiCat para el Research-Debt Tracker), el alcance (WorkItem, taxonomia de estados, puntuacion de cierre) y la instruccion de eliminar el vocabulario especifico del framework. La model card indica explicitamente que se trata de "una definicion de un agente, no de pesos entrenados".

El unico mecanismo de verificacion documentado es el `MANIFEST.json`, que contiene el hash SHA-256 del `agent.jsonc` para poder comprobar que la copia publicada coincide con la que se ejecuto. No consta ningun dataset, numero de tokens, metodo de alineacion (RLHF, DPO) ni innovacion algorítmica.

## Capacidades

- Conocimiento de dominio declarado sobre el modelo de datos WorkItem del Research-Debt Tracker.
- Aplicacion de la taxonomia de estados del tracker.
- Calculo conceptual o guia sobre la puntuacion de cierre (closure scoring).
- Neutralidad de vocabulario: la definicion se presenta sin terminologia del framework, para que el tracker sea reutilizable por terceros.
- Verificacion de integridad mediante SHA-256 en `MANIFEST.json`.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Razonamiento en multiples pasos o uso como agente autonomo: no disponible; depende del runtime AxiomZero.
- Multilingue: no disponible.

## Casos de uso

- Auditoria de definiciones de agentes: inspeccionar `agent.jsonc` y verificar su SHA-256 contra `MANIFEST.json` para confirmar que la version publicada coincide con la ejecutada en produccion.
- Portabilidad de un tracker de deuda de investigacion: reutilizar la definicion para instanciar el Research-Debt Tracker en otra organizacion sin arrastrar el vocabulario del framework original.
- Integracion en el runtime AxiomZero: cargar `agent.jsonc` desde la libreria `axiomzero-agent` para especializar un agente PsiCat en la gestion de WorkItems.
- Documentacion viva de un sistema multiagente: versionar las chartas junto al codigo para mantener trazabilidad de cambios de comportamiento sin versionar modelos.
- Formacion de nuevos miembros del equipo: la definicion explicita de taxonomia de estados y criterios de cierre sirve como referencia operativa del tracker.
- Comparacion entre agentes: dif entre dos versiones de `agent.jsonc` para detectar cambios de alcance o de criterios de cierre antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no existir pesos ni capacidad de inferencia autonoma, no hay metricas como MMLU, HumanEval o GSM8K aplicables.

## Requisitos de hardware

- VRAM para inferencia: no disponible; el artefacto no tiene pesos que cargar en GPU.
- GPU recomendadas: no aplica. El requisito real es un runtime compatible con la libreria `axiomzero-agent`.
- Capacidad en GPU de consumo: no aplica al charter; dependera enteramente del modelo que utilice el runtime AxiomZero por debajo.
- Opciones de despliegue: servicios web del proyecto (`axiomzerospc.org`) y su twin en Hugging Face Spaces (`Wuzbak/axiomzero-webspace`). No consta soporte para vLLM, llama.cpp, Ollama ni TGI, al no haber pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo de artefacto | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Wuzbak/research_debt_expert` | Charter de agente (`agent.jsonc`) | No aplica | No disponible | Defensive Public Commons | Publico en Hugging Face |
| Otros agentes de AxiomZero | Charter de agente | No aplica | No disponible | No disponible | No disponible |
| LLM convencional (p. ej., modelo instruct de 7-8B) | Pesos entrenados | Miles de millones | Depende del modelo | Varía | Amplia |

La comparacion directa con modelos de pesos no es significativa: este repositorio no ofrece capacidad de generacion propia y hereda toda su funcionalidad del runtime que lo ejecute.

## Limitaciones y advertencias

- No es un modelo entrenado: no puede ejecutarse por si solo ni evaluarse con benchmarks estandar.
- Depende completamente del runtime AxiomZero (`axiomzero-agent`); fuera de ese ecosistema el artefacto solo tiene valor documental.
- Sin informacion sobre idiomas, contexto, sesgos ni tasas de alucinacion, porque esas propiedades recaen en el motor subyacente, no en el charter.
- Licencia `defensive-public-commons` (etiquetada como `license: other`): hay que revisar el texto completo antes de cualquier uso comercial o redistribucion.
- Cero descargas y cero likes en el momento de la consulta, y repositorio creado y actualizado el 2026-12-24: no hay senales de adopcion ni de soporte de la comunidad.
- La neutralidad del vocabulario se afirma en la model card, pero no se proporciona evidencia verificable ni tests que la respalden.
- No consta versionado semantico de las chartas ni changelog; la unica garantia de integridad es el SHA-256 del manifiesto.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/research_debt_expert
- Sitio del proyecto: https://axiomzerospc.org
- Twin en Hugging Face Spaces: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
