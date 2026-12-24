# Wuzbak/space_atlas_expert

## Resumen

`space_atlas_expert` es un artefacto de agente publicado por el usuario Wuzbak bajo la librería `axiomzero-agent`, no un modelo de lenguaje con pesos entrenados. Según la model card, el repositorio contiene un charter o definición de agente (fichero `agent.jsonc`) junto con un `MANIFEST.json` con su hash SHA-256, de modo que la versión publicada pueda verificarse contra la que se ejecuta en producción.

El agente se presenta como un experto de dominio PsiCat para el Space Atlas y la Platform Ontology de AxiomZero: un mapa generado de rutas, funciones de backend, entidades, workflows y agentes, junto con los requisitos de ejecución de cada uno. Su función declarada es responder dónde vive una capacidad concreta y de qué depende realmente una página.

Es relevante para desarrolladores e investigadores por su enfoque de publicación: frente a checkpoints con pesos, versiona la definición textual del agente y su huella criptográfica. No obstante, la información disponible es muy escasa en cuanto a arquitectura, entrenamiento o evaluación, por lo que las filas correspondientes quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de agente, no un modelo con pesos publicados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (campo `license: other`) |
| Formato de pesos | no aplica; el repositorio contiene `agent.jsonc` y `MANIFEST.json` |

## Arquitectura y entrenamiento

El artefacto no expone una arquitectura de red neuronal ni datos de entrenamiento. La model card lo describe explícitamente como "the definition of an agent, not trained weights": los agentes de AxiomZero se publican como charters, y el elemento versionado es el texto de la definición contenido en `agent.jsonc`, copiado literalmente desde la fuente que lo ejecuta.

La trazabilidad se resuelve mediante `MANIFEST.json`, que almacena el SHA-256 del fichero de definición para demostrar que la copia alojada en Hugging Face coincide con la que se ejecutó. No se indica en la información disponible el modelo base que ejecuta el agente, el volumen de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO.

## Capacidades

- Interpretación del Space Atlas y de la Platform Ontology de AxiomZero, entendidos como un mapa generado de rutas, funciones de backend, entidades, workflows y agentes.
- Localización de capacidades: responder en qué componente vive una funcionalidad concreta dentro de la plataforma.
- Análisis de dependencias de páginas: determinar de qué depende realmente una página del mapa.
- Consulta de requisitos de ejecución de cada componente del atlas.
- Etiquetado como agente dentro del ecosistema AxiomZero (`axiomzero-agent`, `braid`).
- Verificación de integridad de la definición mediante el hash SHA-256 del manifiesto.
- No hay información disponible sobre generación de texto general, razonamiento, código, matemáticas, visión, tool calling, soporte multilingüe ni modo de pensamiento.

## Casos de uso

- Auditoría de dependencias de una página: el agente permite consultar qué rutas, funciones de backend y entidades necesita una página concreta del Space Atlas, lo que facilita detectar dependencias ocultas antes de refactorizar.
- Localización de funcionalidades en la plataforma: un desarrollador nuevo puede preguntar al agente dónde vive una capacidad determinada y obtener la referencia al componente correspondiente dentro de la ontología.
- Incorporación de nuevos miembros al equipo: el charter actúa como fuente de referencia sobre la estructura de rutas, entidades, workflows y agentes, reduciendo la necesidad de revisar manualmente la plataforma completa.
- Planificación de despliegues: al exponer los requisitos de ejecución de cada componente, el agente sirve para verificar qué necesita cada pieza antes de desplegarla en un entorno.
- Trazabilidad y conformidad: el par `agent.jsonc` + `MANIFEST.json` permite demostrar qué definición exacta de agente se ejecutó en un momento dado, útil en procesos de auditoría interna o revisiones de cambios.
- Documentación viva de la arquitectura: el Space Atlas se describe como un mapa generado, por lo que el agente puede apoyar la revisión de que la documentación refleja el estado real de rutas y workflows.
- Integración en flujos de agentes: al estar etiquetado con `braid` y `axiomzero-agent`, puede invocarse como experto de dominio dentro de un flujo mayor que reparta consultas entre distintos agentes especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible. El repositorio no publica pesos; el consumo dependerá del modelo que ejecute el charter, que no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el artefacto se distribuye como ficheros de definición (`agent.jsonc` y `MANIFEST.json`) para la librería `axiomzero-agent`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Entorno de ejecución declarado: instancia en línea en `https://axiomzerospc.org`, con un gemelo público en Hugging Face Spaces (`Wuzbak/axiomzero-webspace`).

## Comparativa con modelos similares

| Modelo | Tipo de artefacto | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| space_atlas_expert (Wuzbak) | Charter de agente (`agent.jsonc`) | no disponible | no disponible | defensive-public-commons | Hugging Face + instancia web |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se ha identificado en la información proporcionada ningún modelo o agente comparable de la misma categoría (expertos de dominio publicados como definiciones de agente) con el que realizar una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo entrenado: no hay pesos, tokenizador, config de arquitectura ni parámetros; cualquier expectativa de inferencia estándar (generación libre, contexto medible, cuantización) no está respaldada por el repositorio.
- Alcance de dominio estrecho: el charter se limita al Space Atlas y a la Platform Ontology de AxiomZero; no hay indicios de capacidades fuera de ese ámbito.
- Dependencia de la plataforma anfitriona: el comportamiento real del agente está definido por el entorno donde se ejecuta (`axiomzerospc.org`), no por los ficheros del repositorio por sí solos.
- Licencia propietaria: `defensive-public-commons` se registra como `license: other`; no se detallan en la información disponible los términos de uso comercial, redistribución ni modificación, por lo que conviene revisar el texto completo de la licencia antes de adoptarlo.
- Sin métricas de calidad: no existen benchmarks, evaluaciones ni informes de errores publicados, lo que impide estimar fiabilidad o tasa de alucinación.
- Sin información de idiomas: no se especifica si las respuestas del agente se limitan al inglés o admiten otros idiomas.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, con fecha de creación y actualización idénticas (2026-12-24), lo que sugiere un artefacto recién publicado y sin validación externa.
- Riesgo de desactualización: al versionarse como texto, el charter puede quedar desincronizado respecto al mapa real de la plataforma si este cambia sin actualizar la definición.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/space_atlas_expert
- Gemelo en Hugging Face Spaces: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Instancia de ejecución: https://axiomzerospc.org
