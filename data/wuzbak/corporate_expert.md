# Wuzbak/corporate_expert

## Resumen

`Wuzbak/corporate_expert` no es un modelo de lenguaje con pesos entrenados, sino la definicion de un agente (un "charter") del ecosistema AxiomZero. El artefacto versionado es el texto de configuracion del agente (`agent.jsonc`), no un checkpoint de red neuronal. El autor, Wuzbak, lo describe como un "PsiCat domain expert" para las superficies corporativas y de producto de AxiomZero SPC: el portal de cumplimiento, la vision general de la empresa, un catalogo de 46 productos y el "outreach hub".

El agente responde preguntas sobre la empresa, sobre licencias de engagement y sobre productos, siempre a partir del "published record" (el registro publicado). La relevancia de esta ficha es acotada: sirve para entender un formato alternativo de distribucion de agentes en Hugging Face (definiciones versionadas con manifiesto SHA-256 en lugar de pesos), no para evaluar capacidades de un LLM. No se dispone de arquitectura, tamano, contexto ni datos de entrenamiento porque no existe un modelo subyacente declarado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (agente definido por configuracion, no por pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (tag `license:other`) |
| Formato de pesos | no disponible; artefactos: `agent.jsonc`, `MANIFEST.json` (SHA-256) |

## Arquitectura y entrenamiento

La model card indica explicitamente que se trata de "an agent's definition, not trained weights": el artefacto que define al agente es el texto del charter, que es lo que se versiona. El repositorio contiene dos ficheros: `agent.jsonc` (la definicion, copiada literalmente de la fuente que la ejecuta) y `MANIFEST.json` (su hash SHA-256, para demostrar que la copia publicada coincide con la que se ejecuto). La libreria declarada es `axiomzero-agent`, especifica del ecosistema del autor.

No se proporciona informacion sobre datos de entrenamiento, tokens, composicion del dataset, RLHF/DPO, ni innovaciones tecnicas de inferencia. El dominio declarado del agente es el corporativo y de producto de AxiomZero SPC: charter y portal de cumplimiento, vision general de la compania, catalogo de 46 productos y outreach hub.

## Capacidades

- Respuesta a preguntas sobre la empresa, sus productos y las condiciones de licencia de engagement, segun el registro publicado.
- Dominio acotado al catalogo de 46 productos y a las superficies corporativas de AxiomZero SPC.
- Ejecucion bajo la libreria `axiomzero-agent` (no se especifican capacidades de tool calling, agentes multi-paso ni razonamiento extendido).
- Capacidades multilingues: no disponibles.
- Capacidades de vision, audio o modo think: no disponibles.

## Casos de uso

- Consulta de condiciones de licencia de engagement: el agente responde a partir del "published record" del charter y del portal de cumplimiento de AxiomZero SPC, util para equipos comerciales que necesitan resolver dudas contractuales sin escalar.
- Atencion sobre el catalogo de productos: permite consultar los 46 productos declarados y sus caracteristicas dentro de la superficie de producto del ecosistema.
- Soporte al outreach hub: asiste en la resolucion de preguntas sobre la empresa y sus ofertas en el flujo de contacto comercial.
- Verificacion de integridad de la definicion del agente: el par `agent.jsonc` + `MANIFEST.json` (SHA-256) permite auditar que la definicion publicada coincide con la que se ejecuta en produccion.
- Versionado y trazabilidad de agentes: sirve como ejemplo de distribucion de agentes como texto versionado en Hugging Face, replicable para otros dominios del ecosistema AxiomZero.
- Documentacion interna de politicas corporativas: al responder solo desde el registro publicado, es adecuado como capa de consulta sobre informacion ya aprobada por la organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al no haber pesos declarados, no se puede estimar huella de memoria de inferencia del agente.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el agente se ejecuta bajo la libreria `axiomzero-agent`; la model card enlaza el despliegue en https://axiomzerospc.org y el espacio gemelo https://huggingface.co/spaces/Wuzbak/axiomzero-webspace. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Agente / modelo | Tipo de artefacto | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wuzbak/corporate_expert | Definicion de agente (`agent.jsonc` + manifiesto) | no disponible | no disponible | defensive-public-commons | Hugging Face y axiomzerospc.org |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada otros agentes o modelos comparables del mismo ecosistema o de la misma tarea.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no hay pesos, arquitectura ni ventana de contexto declarados; no puede evaluarse con benchmarks estandar de LLM.
- El alcance esta limitado al registro publicado de AxiomZero SPC (charter, portal de cumplimiento, vision general, catalogo de 46 productos, outreach hub); fuera de ese dominio no hay garantia de respuesta.
- Riesgo de alucinacion: no evaluado ni documentado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Licencia `defensive-public-commons` (tag `license:other`): las condiciones concretas de uso comercial no estan detalladas en la informacion proporcionada; deben revisarse antes de cualquier despliegue en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el fichero `MANIFEST.json` solo prueba integridad frente a la copia que se ejecuto, no calidad ni correccion del contenido.
- Dependencia de la libreria propietaria `axiomzero-agent`: la portabilidad a otros runtimes no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/corporate_expert
- Space gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio de despliegue: https://axiomzerospc.org
