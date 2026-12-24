# Wuzbak/cosmology_slider_expert

## Resumen

`cosmology_slider_expert` es una definición de agente (charter) publicada por Wuzbak dentro del marco AxiomZero, no un conjunto de pesos entrenados. El repositorio contiene únicamente dos ficheros: `agent.jsonc`, con la definición textual del agente tal como se ejecuta en el sistema de origen, y `MANIFEST.json`, con su hash SHA-256 para verificar la integridad de la copia publicada frente a la copia que realmente se ejecutó.

El agente se presenta como un experto de dominio «PsiCat» centrado en el llamado Cosmology Slider: el control diferenciado de índice escalar y gradiente, brecha de comparación frente a Planck 2018 y por qué un slider que reproduce un número no constituye una derivación de ese número. La propuesta relevante no es de rendimiento predictivo, sino de trazabilidad: el autor versiona el texto que define el comportamiento del agente en lugar de artefactos de pesos opacos.

Al tratarse de una definición de agente y no de un modelo con parámetros, la mayoría de las especificaciones habituales (arquitectura, tamaño, contexto, cuantización, idiomas) no están disponibles en la información proporcionada. El modelo se publica con licencia `defensive-public-commons` (campo `license: other`) y sin descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (definición de agente, no pesos entrenados) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | defensive-public-commons (`license: other`) |
| Formato de pesos | No disponible; el repositorio contiene `agent.jsonc` y `MANIFEST.json` |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal declarada. Según la model card, los agentes de AxiomZero son «charters»: el artefacto que los define es un texto versionado, y ese texto es el que se publica. En este repositorio ese texto es `agent.jsonc`, acompañado de `MANIFEST.json` con el SHA-256 para demostrar que la copia publicada coincide con la copia ejecutada en producción.

No se documentan datos de entrenamiento, número de tokens, composición del dataset, ni procesos de RLHF o DPO, porque no existe un entrenamiento de pesos asociado a este artefacto. La librería declarada es `axiomzero-agent` y las etiquetas incluyen `agent`, `braid` y `axiomzero`.

## Capacidades

- Ejecución como agente de dominio especializado en el Cosmology Slider, según la definición textual del charter.
- Razonamiento sobre índice escalar y gradiente en el contexto del control diferenciado del slider cosmológico.
- Análisis de la brecha de comparación frente a Planck 2018.
- Discusión metodológica sobre la diferencia entre reproducir un número y derivarlo.
- No se documentan capacidades de tool calling, visión, audio, generación de código ni multilingüismo.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Revisión metodológica de resultados cosmológicos: el agente puede utilizarse para contrastar si un ajuste del slider reproduce valores de Planck 2018 por construcción o mediante una derivación justificada.
- Auditoría de reproducibilidad: al publicarse el charter con su hash SHA-256, un revisor puede comparar la definición versionada con la ejecutada en `axiomzerospc.org` y verificar que no ha cambiado entre experimentos.
- Documentación de decisiones de ajuste: el charter sirve como registro textual de las reglas con las que el agente evalúa índice escalar y gradiente.
- Formación interna: equipos que trabajan con parámetros cosmológicos pueden usar el agente como interlocutor sobre el significado de la brecha frente a Planck 2018.
- Integración en el espacio web AxiomZero: el agente se ejecuta en `https://axiomzerospc.org` y en su gemelo en Hugging Face Spaces, por lo que puede invocarse desde esa interfaz.
- Versionado y control de cambios de agentes: el patrón de publicar `agent.jsonc` más `MANIFEST.json` sirve como plantilla para equipos que quieren versionar comportamiento de agentes sin publicar pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no contiene pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el artefacto se ejecuta en el marco `axiomzero-agent`, accesible en `https://axiomzerospc.org` y en el Space `https://huggingface.co/spaces/Wuzbak/axiomzero-webspace`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Wuzbak/cosmology_slider_expert` | Definición de agente (charter) | No disponible | No disponible | defensive-public-commons | Hugging Face y `axiomzerospc.org` |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican en la información proporcionada modelos equivalentes de la misma categoría (charters de agente versionados como texto) ni alternativas de dominio cosmológico con las que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo entrenado: no hay pesos, ni arquitectura de red, ni datos de entrenamiento; el comportamiento depende del motor `axiomzero-agent` que interpreta `agent.jsonc`.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluable sin benchmarks ni documentación del motor de ejecución.
- Limitaciones de contexto e idioma: no documentadas.
- Licencia: `defensive-public-commons` bajo el campo `license: other`; no se detallan en la model card los términos de uso comercial, por lo que conviene consultar el texto completo de la licencia antes de cualquier uso en producción.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validación externa observable.
- La fecha de creación y de última actualización declarada es 2026-12-24, simultánea, sin historial de revisiones visible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/cosmology_slider_expert
- Space gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio del proyecto: https://axiomzerospc.org
