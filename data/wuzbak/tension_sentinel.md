# Wuzbak/tension_sentinel

## Resumen

`Wuzbak/tension_sentinel` es un artefacto de tipo *charter* o definición declarativa de agente, publicado bajo el ecosistema AxiomZero (slot Z74[65]). No se distribuyen pesos entrenados: el repositorio contiene exclusivamente el fichero `agent.jsonc` con la definición del agente y un `MANIFEST.json` con su hash SHA-256 para verificar la correspondencia con la copia que se ejecuta en producción.

La función declarada del agente es realizar comprobaciones cruzadas de las salidas generadas por otros modelos contra los registros de falibilidad (*fallibility*) y de tensión (*tension*) del sistema, de modo que una afirmación nueva en un área con tensión conocida reciba una advertencia explícita en lugar de una respuesta limpia. Es relevante para equipos que despliegan agentes con trazabilidad y auditoría: el repositorio versiona la definición completa del agente en lugar de solo sus pesos, lo que permite reproducir su comportamiento declarado.

Al tratarse de un agente declarativo y no de un modelo de lenguaje entrenado, carece de arquitectura de red, parámetros, ventana de contexto, idiomas o benchmarks publicados. La información disponible se limita a metadatos del repositorio y a la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (no es un modelo neuronal; el artefacto es una definición de agente en `agent.jsonc`) |
| Parametros totales | No disponible (no se distribuyen pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no hay pesos que cuantizar) |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | `defensive-public-commons` (etiquetada como `other` en el campo `license`) |
| Formato de pesos | No aplica; los ficheros son `agent.jsonc` y `MANIFEST.json` |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento asociado a este repositorio. El agente se define mediante un *charter* textual: un fichero `agent.jsonc` que describe su comportamiento, su rol y las reglas con las que se invoca. Según la model card, el artefacto que determina qué es el agente es ese texto, y por eso se versiona en lugar de los pesos.

No se ha documentado número de tokens de entrenamiento, composición de dataset, técnicas de alineamiento (RLHF, DPO) ni innovaciones de inferencia como decodificación especulativa o atención lineal. El único mecanismo técnico descrito es la integración del agente con los registros de falibilidad y tensión del sistema AxiomZero para señalar áreas de tensión conocida antes de que una salida se dé por buena.

## Capacidades

- Comprobación cruzada de salidas de otros modelos frente a los registros de falibilidad y tensión del ecosistema AxiomZero.
- Detección de afirmaciones nuevas en áreas con tensión conocida y devolución explícita de esa tensión en lugar de una confirmación sin matices.
- Ejecución dentro del runtime `axiomzero-agent`, indicado por la librería del repositorio.
- Verificación de integridad del artefacto mediante SHA-256 (`MANIFEST.json`).
- Tool calling, razonamiento multi-paso, capacidades multilingües, visión o modo de pensamiento: no disponibles en la información proporcionada.

## Casos de uso

- Auditoría de respuestas en un pipeline de agentes: el charter permite interceptar salidas antes de que se usen y contrastarlas con los registros de tensión, evitando que una afirmación problemática pase sin marcar.
- Revisión de contenido factual en dominios con contradicciones documentadas: si una nueva salida cae en un área con tensión registrada, el agente devuelve la advertencia correspondiente en lugar de una respuesta cerrada.
- Trazabilidad en entornos regulados: la definición textual versionada y su hash permiten demostrar qué configuración exacta del agente estaba activa durante una ejecución concreta.
- Portabilidad entre instancias: al no requerir pesos, el charter se puede desplegar en cualquier entorno que ejecute el runtime `axiomzero-agent`, incluido el espacio web gemelo.
- Control de calidad en producción: el agente actúa como capa de verificación previa a la entrega de respuestas en sistemas que encadenan varios modelos.
- Reproducción de incidentes: al versionar la definición y no solo la salida, es posible restaurar una hora exacta del agente para investigar un comportamiento discrepante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el repositorio no contiene pesos y el charter es un fichero de texto.
- GPU: no disponible; el consumo real depende del modelo que ejecute las comprobaciones bajo el runtime `axiomzero-agent`.
- GPU de consumo: no disponible por la misma razón.
- Opciones de despliegue: runtime `axiomzero-agent`, integrado en la web https://axiomzerospc.org y en el space gemelo https://huggingface.co/spaces/Wuzbak/axiomzero-webspace.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Wuzbak/tension_sentinel` | Charter de agente (sin pesos) | No aplica | No disponible | `defensive-public-commons` | Hugging Face y runtime AxiomZero |
| Otros agentes comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre alternativas equivalentes en el material proporcionado.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto de forma autónoma ni se puede evaluar con MMLU, HumanEval o GSM8K; los benchmarks no aplican.
- La licencia `defensive-public-commons` es una licencia personalizada etiquetada como `other`; el texto no está en la información disponible, por lo que conviene revisar las condiciones exactas antes de un uso comercial.
- No se declaran idiomas soportados, por lo que no se puede asumir cobertura multilingüe.
- El rendimiento efectivo del agente depende del modelo que invoque las comprobaciones y de la calidad de los registros de falibilidad y tensión que consulte; el charter no los garantiza por sí mismo.
- Los registros de tensión son tan fiables como su mantenimiento: si están desactualizados o incompletos, la detección de áreas conflictivas se degrada.
- No se han publicado datos de sesgo, tasa de alucinación ni latencia; cualquier uso en producción debe ir precedido de una validación propia.
- La fecha de creación y de última actualización coincide (2026-12-24) y no hay historial de versiones visible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wuzbak/tension_sentinel
- Sitio del proyecto: https://axiomzerospc.org
- Space gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
