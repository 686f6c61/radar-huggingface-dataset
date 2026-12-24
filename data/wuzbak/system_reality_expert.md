# Wuzbak/system_reality_expert

## Resumen
`system_reality_expert` es un agente publicado por el usuario Wuzbak bajo el proyecto AxiomZero. A diferencia de un modelo de lenguaje convencional, el repositorio no contiene pesos entrenados: la model card lo define explicitamente como "la definicion de un agente, no pesos entrenados", es decir, un charter textual versionado que determina el comportamiento del agente. El artefacto principal es `agent.jsonc`, acompanado de un `MANIFEST.json` con su hash SHA-256 para verificar integridad.

El agente se describe como "PsiCat domain expert" especializado en cuatro areas: System Reality (la capa de evidencia publica de lo que existe y se ejecuta), What's Running (que procesos o servicios estan activos), Living Space (el espacio que lee su propio registro) y Offline Readiness (que sigue funcionando cuando no hay red). Se distribuye como biblioteca `axiomzero-agent` y esta pensado para ejecutarse dentro del ecosistema AxiomZero, con una instancia web en axiomzerospc.org y un twin en un Hugging Face Space.

Su relevancia actual es metodologica mas que de rendimiento: propone versionar agentes como documentos de definicion verificables por hash en lugar de como checkpoints. No hay informacion publica sobre arquitectura de modelo subyacente, tamano de parametros ni contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (agente definido por charter textual, no por pesos) |
| Parametros totales | no disponible (no contiene pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (`license: other`) |
| Formato de pesos | no disponible; el repositorio contiene `agent.jsonc` y `MANIFEST.json` |

## Arquitectura y entrenamiento
No se ha publicado informacion sobre arquitectura de red neuronal ni sobre proceso de entrenamiento. El autor indica explicitamente que el artefacto versionado es el texto de definicion del agente, no un conjunto de pesos: "lo que lo hace ser lo que es es el texto de abajo, asi que eso es lo que se versiona". No consta numero de tokens de entrenamiento, composicion del dataset ni tecnicas de alineamiento como RLHF o DPO.

Los unicos componentes tecnicos verificables son dos ficheros: `agent.jsonc` (definicion en JSON con comentarios, copiada literalmente del codigo fuente que la ejecuta) y `MANIFEST.json` (que registra el SHA-256 de la definicion, de modo que la copia publicada pueda demostrarse identica a la que se ejecuto). El agente depende de la libreria `axiomzero-agent` y esta etiquetado con los tags `axiomzero`, `agent` y `braid`.

## Capacidades
- Especializacion declarada en cuatro dominios: System Reality, What's Running, Living Space y Offline Readiness.
- Perfil de "domain expert" dentro del sistema PsiCat/AxiomZero, orientado a consultas sobre evidencia publica de sistemas y su estado operativo.
- Capacidad de trabajar como agente dentro de la infraestructura AxiomZero (biblioteca `axiomzero-agent`).
- Verificabilidad por hash: el par `agent.jsonc` + `MANIFEST.json` permite comprobar integridad de la definicion.
- No disponible: generacion de texto general, razonamiento generico, codigo, matematicas, vision, tool calling, uso de herramientas, despliegue multilingue, modo de razonamiento explicito o cualquier otra capacidad propia de un LLM.

## Casos de uso
- Auditoria de integridad de definiciones de agente: almacenando `agent.jsonc` junto a su `MANIFEST.json` es posible verificar en pipelines de despliegue que la definicion que corre en produccion coincide bit a bit con la publicada en el repositorio.
- Inventario de sistemas en ejecucion: como expert en "What's Running", el agente puede emplearse para responder consultas sobre que servicios o procesos estan activos dentro del espacio AxiomZero.
- Analisis de disponibilidad offline: para escenarios de "Offline Readiness", el agente cubre la evaluacion de que funciones siguen operativas sin conectividad de red.
- Archivado y consulta de eventos: la definicion menciona archivo de census y eventos; el agente puede servir como capa de interpretacion sobre ese registro.
- Integracion en el twin de Hugging Face Spaces: el Space `Wuzbak/axiomzero-webspace` actua como gemelo del despliegue principal en axiomzerospc.org, util para pruebas y demostraciones reproducibles.
- Documentacion viva de agentes: el patron de publicar charter textual con hash sirve de referencia para equipos que quieran versionar agentes declarativos en lugar de checkpoints.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene pesos ni metricas de evaluacion; las descargas y likes registrados en el momento de la consulta son 0.

## Requisitos de hardware
- VRAM para inferencia: no disponible. El artefacto no incluye pesos; los requisitos de hardware dependeran del motor que ejecute el agente dentro de AxiomZero.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: ejecucion a traves de la libreria `axiomzero-agent`; despliegue web en axiomzerospc.org y Hugging Face Space `Wuzbak/axiomzero-webspace`. No consta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible. La pieza no es un modelo de pesos y no se han publicado agentes comparables dentro de la misma categoria en la informacion proporcionada.

| Aspecto | system_reality_expert | Alternativas |
|---|---|---|
| Tipo de artefacto | definicion de agente (charter textual) | no disponible |
| Parametros | no disponible (sin pesos) | no disponible |
| Contexto | no disponible | no disponible |
| Licencia | defensive-public-commons | no disponible |
| Disponibilidad | Hugging Face + web + Space | no disponible |

## Limitaciones y advertencias
- No es un modelo de lenguaje: no puede invocarse como un LLM generico ni se le pueden pedir tareas fuera de su dominio declarado sin un motor subyacente no especificado en el repositorio.
- Ausencia total de datos de rendimiento: no hay benchmarks, evaluaciones ni metricas publicadas, por lo que no es posible estimar calidad en produccion.
- Licencia `defensive-public-commons` (campo `license: other`): no es una licencia OSI estandar; deben revisarse los terminos exactos antes de cualquier uso comercial o redistribucion.
- Idiomas no declarados: se desconoce si el agente responde en castellano, ingles u otros idiomas.
- Riesgo de alucinacion: no evaluable con la informacion disponible al no haber pesos ni evaluaciones.
- Sesgos conocidos: no disponible.
- Adopcion nula registrada (0 descargas, 0 likes) y creacion muy reciente (2026-12-24), por lo que la estabilidad de la API y del formato `axiomzero-agent` no esta contrastada.
- Dependencia de infraestructura propietaria: su funcionamiento depende del ecosistema AxiomZero y de servicios web externos (axiomzerospc.org).

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/system_reality_expert
- Twin en Hugging Face Spaces: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio del proyecto: https://axiomzerospc.org
