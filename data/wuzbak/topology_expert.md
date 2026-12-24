# Wuzbak/topology_expert

## Resumen

`Wuzbak/topology_expert` no es un modelo de lenguaje con pesos entrenados, sino una definicion de agente (charter) publicada en Hugging Face bajo la libreria `axiomzero-agent`. El artefacto versionado es el texto de la definicion del agente, acompanado de un fichero `agent.jsonc` con la configuracion verbatim y un `MANIFEST.json` con su hash SHA-256 para verificar integridad. Segun la model card, el agente actua como experto de dominio PsiCat para la pagina principal de topologia 3D de AxiomZero, cubriendo visualizacion cosmica, variedad toroidal (toroidal manifold), datos estelares y navegacion del hub.

El modelo se publica con fecha de creacion y actualizacion 2026-12-24, sin descargas ni likes registrados en el momento de la consulta. La licencia declarada es `defensive-public-commons` (etiqueta `license: other`). No hay informacion disponible sobre arquitectura de red neuronal, parametros, contexto, cuantizacion ni idiomas, ya que el artefacto no contiene pesos.

Su relevancia es metodologica: propone versionar agentes como charters textuales verificables en lugar de como checkpoints binarios, lo que permite auditar que definicion exacta se ejecuto en produccion mediante el hash del manifiesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (definicion de agente, sin pesos entrenados) |
| Parametros totales | no disponible (no aplica: no hay pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (`license: other`) |
| Formato de pesos | no disponible; artefactos: `agent.jsonc` y `MANIFEST.json` |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento asociado. El artefacto es una charter: un documento de definicion de agente que describe su rol, dominio y comportamiento esperado. La libreria declarada es `axiomzero-agent`, y la model card indica explicitamente que "AxiomZero's agents are charters: the artefact that makes them what they are is the text below, so that is what is versioned". No se documentan tokens de entrenamiento, composicion del dataset, RLHF, DPO ni innovaciones tecnicas de inferencia.

El mecanismo de verificabilidad es el `MANIFEST.json`, que contiene el SHA-256 del `agent.jsonc` para demostrar que la copia publicada coincide con la copia que se ejecuto. Los tags incluyen `axiomzero`, `agent` y `braid`, aunque no se detalla que significa `braid` en este contexto.

## Capacidades

- Asistencia de dominio sobre la visualizacion de topologia 3D de AxiomZero: explicar la visualizacion cosmica, las variedades toroidales y la estructura del Unitary Manifold.
- Guia sobre destinos cosmicos y datos estelares presentados en la pagina principal.
- Soporte de navegacion del hub de AxiomZero.
- Rol de experto PsiCat dentro del ecosistema AxiomZero.
- No disponible: generacion de texto general, razonamiento, codigo, matematicas, vision, tool calling, function calling, capacidades de agente multi-paso, multilingue, modo de razonamiento o audio. La model card no documenta ninguna de estas capacidades.

## Casos de uso

- Asistente de la pagina principal de AxiomZero: el agente responde preguntas de visitantes sobre que muestra la visualizacion 3D de topologia y como interpretarla, usando la definicion del charter como guia de dominio.
- Explicacion de variedades toroidales: un usuario que no conoce geometria diferencial puede preguntar por la forma toroidal del manifold representado y recibir una explicacion orientada a la visualizacion concreta de la pagina.
- Navegacion guiada del hub: el agente orienta al usuario entre las secciones de la web (visualizacion cosmica, datos estelares, destinos cosmicos) segun el charter de "navigation hub".
- Interpretacion de datos estelares mostrados: el agente ayuda a contextualizar los datos de estrellas que aparecen en la visualizacion, dentro del alcance descrito en la definicion.
- Auditoria de definiciones de agente en produccion: un equipo puede descargar `agent.jsonc` y `MANIFEST.json`, calcular el SHA-256 y comprobar que el agente desplegado coincide con la version publicada, util para trazabilidad y cumplimiento.
- Versionado y comparacion de charters: al ser el texto el artefacto versionado, permite diff entre versiones de un mismo agente para revisar cambios de comportamiento antes de desplegarlos.
- Replicacion del gemelo en Hugging Face Spaces: la model card enlaza un twin en `https://huggingface.co/spaces/Wuzbak/axiomzero-webspace`, lo que permite desplegar el mismo charter en un entorno publico de demostracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto no contiene pesos; el consumo dependera del modelo base que ejecute el charter, que no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible para inferencia de pesos. El despliegue documentado es como agente AxiomZero mediante la libreria `axiomzero-agent`, con un twin en Hugging Face Spaces (`Wuzbak/axiomzero-webspace`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables directos en la informacion proporcionada: el artefacto es una definicion de agente, no un modelo con pesos, por lo que la comparacion con LLM de parametros y contexto equivalentes no aplica. Como referencia de categoria (agentes definidos por charter o prompt versionado):

| Modelo | Tipo de artefacto | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wuzbak/topology_expert | Charter de agente (`agent.jsonc` + manifiesto SHA-256) | no aplica | no disponible | defensive-public-commons | Hugging Face + Space twin |
| Agentes basados en prompt versionado (categoria generica) | Prompt o system card | no aplica | depende del modelo base | variable | variable |
| LLM con pesos publicados (categoria generica) | Checkpoint safetensors/GGUF | miles de millones | variable | variable | variable |

Los datos de las dos ultimas filas son genericos de categoria; no se dispone de cifras concretas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: no tiene pesos, no genera texto por si mismo y depende de un runtime AxiomZero que interprete el charter.
- Alcance muy restringido: el dominio declarado es la pagina de topologia 3D de AxiomZero; fuera de ese ambito no hay garantia de comportamiento util.
- Sin datos de evaluacion: no hay benchmarks, descargas ni likes que permitan estimar calidad o adopcion.
- Licencia `defensive-public-commons`: es una licencia personalizada (`license: other`) y no se detallan en la informacion disponible los terminos exactos de uso comercial, redistribucion ni atribucion; hay que consultar el texto completo de la licencia antes de usarla en produccion.
- Idiomas no declarados: la model card esta en ingles y no se especifica soporte multilingue.
- Riesgo de alucinacion: no evaluado; al tratarse de un charter sin metricas, no hay evidencia publicada sobre fidelidad de las respuestas.
- Fecha de publicacion 2026-12-24: el registro aparece con fecha futura respecto a la mayoria de catalogos, lo que conviene verificar antes de tomar el artefacto como referencia estable.
- El tag `braid` y la libreria `axiomzero-agent` no tienen documentacion publica en la informacion disponible; su semantica operativa es desconocida.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/topology_expert
- Twin en Hugging Face Spaces: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio del proyecto: https://axiomzerospc.org
- Ficheros del repo: `agent.jsonc`, `MANIFEST.json` (dentro del repositorio de Hugging Face)
