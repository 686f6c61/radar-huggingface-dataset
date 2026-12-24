# Wuzbak/source_binder

## Resumen

`source_binder` es un agente definido como charter declarativo dentro del ecosistema AxiomZero, publicado por el usuario Wuzbak en Hugging Face bajo la librería `axiomzero-agent`. No se trata de un modelo de pesos entrenados: el artefacto versionado es la propia definición textual del agente (`agent.jsonc`), acompanada de un `MANIFEST.json` con hashes SHA-256 para verificar la correspondencia con la copia ejecutada. Su función declarada es vincular una fuente, librería u obra al rol autorizado a utilizarla, incorporando cita, versión y frontera de acceso, de modo que un sistema de recuperación no trate por igual una monografía y el resumen de una página. Corresponde al slot Z74[69] del sistema AxiomZero.

El repositorio no aporta parámetros, contexto, idiomas ni datos de entrenamiento, porque no existe un modelo neuronal subyacente descrito en la información disponible. La relevancia de este tipo de publicación radica en la trazabilidad: al versionar la definición del agente y su hash, se puede auditar qué charter exacto produjo un comportamiento dado, algo útil en pipelines de recuperación aumentada y sistemas multiagente donde la procedencia y los permisos de uso deben quedar registrados.

La ficha se completa a continuación con los datos disponibles y se marcan explícitamente como no disponibles todos los campos que la model card no cubre.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (definición declarativa de agente, sin pesos neuronales descritos) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (declarada como `license: other`) |
| Formato de pesos | no disponible (`agent.jsonc` como definición y `MANIFEST.json` con SHA-256) |

## Arquitectura y entrenamiento

El artefacto no es un transformer, un MoE ni un modelo híbrido: es un charter en texto JSONC que define el comportamiento del agente. La model card indica que la definición se vuelca literalmente desde la fuente que lo ejecuta (`agent.jsonc`) y que el `MANIFEST.json` contiene su SHA-256, lo que permite demostrar que la copia publicada coincide con la que se ejecutó. La librería asociada es `axiomzero-agent`.

No hay información sobre tokens de entrenamiento, composición del dataset, RLHF, DPO ni innovaciones de atención o decodificación. El slot identificado en la definición es Z74[69] y su función declarada es la vinculación entre fuentes y roles autorizados con cita, versión y frontera de acceso.

## Capacidades

- Vinculación de fuente, librería u obra a un rol autorizado de uso.
- Registro de cita, versión y frontera de acceso asociados a cada fuente.
- Diferenciación por tipo de fuente en procesos de recuperación, para evitar equiparar una monografía con un resumen de página.
- Trazabilidad mediante SHA-256 de la definición del agente.
- No se declaran capacidades de generación de texto, código, visión, audio, tool calling ni razonamiento multi-paso en la información disponible.
- Idiomas y capacidades multilingües: no disponibles.

## Casos de uso

- Auditoría de procedencia en pipelines de RAG: el charter registra qué fuente, versión y rol intervinieron en cada recuperación, permitiendo reconstruir el origen de una respuesta.
- Control de acceso documental por rol: la frontera de acceso declarada permite restringir qué agente o componente puede consultar cada obra según su autorización.
- Diferenciación de jerarquía documental: al impedir que un resumen de página se trate como una monografía, se usa para priorizar fuentes primarias en recuperaciones sensibles.
- Versionado reproducible de agentes: el par `agent.jsonc` más `MANIFEST.json` permite fijar en un repositorio qué definición exacta produjo un comportamiento, útil en revisión de cambios y en forense.
- Despliegue en el ecosistema AxiomZero: se ejecuta en la instancia descrita en la model card (https://axiomzerospc.org) y su gemelo en un Space de Hugging Face.
- Verificación de integridad en entornos regulados: el hash SHA-256 publicado permite comprobar que la definición en uso no ha sido modificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica como modelo de pesos; es una definición declarativa.
- GPU recomendadas: no disponible; el charter no requiere aceleradores para almacenarse o versionarse.
- Cabe en GPU consumer: no aplica.
- Opciones de despliegue: ejecución dentro del runtime AxiomZero descrito en la model card, con instancia en axiomzerospc.org y Space gemelo en Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. `source_binder` no es un modelo de lenguaje y la información proporcionada no identifica agentes comparables de la misma categoría con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No existe un modelo neuronal entrenado: cualquier evaluación de calidad como LLM no aplica a este repositorio.
- La model card no documenta sesgos, tasas de alucinación ni evaluación cualitativa del comportamiento del agente.
- La licencia `defensive-public-commons` se declara como `license: other`; el texto completo no figura en la información disponible, por lo que debe consultarse antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes, sin historial de adopción ni evidencia de mantenimiento más allá de su fecha de creación.
- La documentación no especifica idiomas ni formato de dependencias del runtime `axiomzero-agent`.
- El manifiesto SHA-256 permite verificar integridad, pero la información disponible no indica procedencia de la fuente original desde la que se copió `agent.jsonc`.
- Cualquier uso en producción depende de la disponibilidad y del comportamiento del runtime AxiomZero, no documentado aquí.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/source_binder
- Space gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio del proyecto: https://axiomzerospc.org
