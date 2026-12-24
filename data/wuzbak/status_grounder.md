# Wuzbak/status_grounder

## Resumen

`status_grounder` es un artefacto publicado por el usuario Wuzbak dentro de lo que su autor denomina AxiomZero. No es un modelo de lenguaje con pesos entrenados, sino la definicion declarativa de un agente: segun la propia model card, "un agente de AxiomZero es una carta fundacional" y lo que se versiona es el texto de su definicion, no un checkpoint. El repositorio contiene dos ficheros, `agent.jsonc` (la definicion literal del agente) y `MANIFEST.json` (un manifiesto con el hash SHA-256 para verificar que la copia publicada coincide con la que se ejecuto).

El agente se describe como un "grounder" de estado: fija recuentos de version, pilar y tests a una fuente que realmente ha leido y rechaza cualquier cifra que no haya leido, con el objetivo de defenderse frente a cifras obsoletas presentadas como actuales. Se identifica con la ranura `Z74[64]` y las etiquetas `axiomzero-agent`, `axiomzero`, `agent` y `braid`.

Su relevancia practica es limitada como modelo de IA: no hay parametros, no hay arquitectura de red neuronal declarada y no hay resultados de evaluacion. Debe tratarse como una configuracion de agente reproducible y auditable, no como un LLM. La licencia es "defensive-public-commons" bajo la etiqueta `other`, y el artefacto no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal con pesos; es una definicion de agente en `agent.jsonc`) |
| Parametros totales | no disponible (no se publican pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (etiqueta `other` en Hugging Face) |
| Formato de pesos | no disponible; artefactos en JSONC (`agent.jsonc`) y JSON (`MANIFEST.json`) |

Datos adicionales del repositorio: ID `Wuzbak/status_grounder`, libreria `axiomzero-agent`, creado y actualizado el 2026-12-24, pipeline no disponible, 0 descargas y 0 "likes".

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento publicados. El artefacto consiste en una carta de agente en formato JSONC que, segun la model card, se copia literalmente de la fuente que lo ejecuta. El comportamiento descrito es una restriccion de grounding: el agente debe fijar version, pilar y recuentos de tests a una fuente que haya leido, y debe rechazar cualquier numero que no haya leido directamente. No se documentan datos de entrenamiento, numero de tokens, composicion del corpus ni tecnicas de alineamiento como RLHF o DPO, porque el artefacto no se entrena.

La innovacion declarada es de trazabilidad y no de arquitectura: el repositorio separa la definicion legible (`agent.jsonc`) de su manifiesto de integridad (`MANIFEST.json`, con SHA-256) para poder demostrar que la copia alojada en Hugging Face coincide con la que se ejecuto. La model card no describe ningun mecanismo de decodificacion especulativa, atencion lineal ni otras optimizaciones.

## Capacidades

- Grounding de cifras: segun la model card, fija version, pilar y recuentos de tests a una fuente leida y rechaza cualquier numero no leido.
- Defensa frente a datos obsoletos: el proposito declarado es impedir que cifras antiguas se presenten como vigentes.
- Trazabilidad: la definicion se publica verbatim junto a un SHA-256 verificable.
- Identificacion de ranura: el agente se etiqueta como `Z74[64]` dentro del esquema AxiomZero.
- Generacion de texto, razonamiento, codigo, matematicas, vision, audio: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (mas alla de la propia definicion de agente).
- Capacidades multilingues: no disponible.
- Modo de pensamiento o etiquetas think: no disponible.

## Casos de uso

- Verificacion de integridad de definiciones de agente: comparar el SHA-256 de `MANIFEST.json` con el del `agent.jsonc` en ejecucion para demostrar que la version desplegada es la publicada. Es el uso que el propio repositorio documenta.
- Control de cifras en informes tecnicos: usar la regla de grounding para que un informe de estado solo pueda citar recuentos de tests o versiones que provengan de una fuente leida en la misma ejecucion, evitando cifras copiadas de un informe anterior.
- Auditoria de configuraciones de agentes en un pipeline interno: versionar `agent.jsonc` junto al manifiesto permite reconstruir que definicion se uso en cada ejecucion y detectar cambios no declarados.
- Deteccion de deriva de documentacion: si una cifra declarada en la documentacion no aparece en la fuente canonica que el agente lee, la regla de rechazo la marca en lugar de propagarla.
- Plantilla para otros agentes del mismo esquema: el par `agent.jsonc` mas `MANIFEST.json` sirve como formato de partida para publicar definiciones de agentes con integridad comprobable en Hugging Face.
- Integracion en el despliegue web de AxiomZero: el agente esta pensado para ejecutarse en `axiomzerospc.org` y en su copia en Hugging Face Spaces (`Wuzbak/axiomzero-webspace`); el repositorio sirve como referencia de la definicion que corre alli.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible; al no publicarse pesos, no hay requisito de memoria de GPU derivable.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el artefacto se describe como ejecutable en `axiomzerospc.org` y en el Space `Wuzbak/axiomzero-webspace`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican sin pesos.
- Latencia y throughput: no disponibles. La carga se limita a leer un JSONC y un JSON, pero el coste depende del motor de agentes de AxiomZero, que no se detalla.

## Comparativa con modelos similares

No hay modelos comparables disponibles en la informacion proporcionada. El artefacto no es un LLM con parametros y contexto comparables, sino una definicion de agente; las alternativas habituales en Hugging Face (checkpoints de modelos de lenguaje) no son equivalentes en ninguna de las dimensiones de comparacion.

| Criterio | `Wuzbak/status_grounder` | Alternativas de la misma categoria |
|---|---|---|
| Tipo de artefacto | Definicion de agente en JSONC mas manifiesto SHA-256 | no disponible |
| Parametros | no disponible (sin pesos) | no disponible |
| Contexto | no disponible | no disponible |
| Licencia | defensive-public-commons (`other`) | no disponible |
| Disponibilidad | Repositorio de Hugging Face y ejecucion web en `axiomzerospc.org` | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no puede usarse como sustituto de un LLM y no se le pueden atribuir capacidades de generacion, razonamiento o codigo.
- Sin pesos ni arquitectura publicados, no hay informacion de sesgos, alucinacion, contexto maximo ni idiomas.
- La licencia se declara como `defensive-public-commons` con etiqueta `other`; no se detallan terminos de uso comercial, atribucion ni redistribucion, por lo que cualquier despliegue en produccion exige revisar el texto completo de esa licencia.
- El repositorio registra 0 descargas y 0 "likes", y no hay documentacion independiente, issues ni evaluaciones externas que respalden el comportamiento descrito.
- Los ficheros `agent.jsonc` y `MANIFEST.json` no se muestran en la informacion disponible; su contenido concreto y la equivalencia del hash deben verificarse antes de confiar en la trazabilidad.
- El funcionamiento del agente depende del motor de AxiomZero, que no se documenta en este repositorio; sin ese motor, la definicion no ejecuta nada por si sola.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/status_grounder
- Space espejo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio del proyecto: https://axiomzerospc.org
- Paper, blog o demo adicionales: no disponible
