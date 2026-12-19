# reaperdoesntknow/reaperdoesntknow

## Resumen

`reaperdoesntknow/reaperdoesntknow` es un repositorio de Hugging Face creado por el usuario independiente `reaperdoesntknow` (Roy C, investigador independiente de ML y red-teamer de IA, vinculado a Convergent Intelligence LLC). La model card no describe un modelo concreto: es una página de perfil que presenta el trabajo del autor en modelos open-weight de escala pequeña (sub-2B), destilación sobre bases Qwen3, Gemma y LFM2.5, cuantización GGUF para despliegue en edge y evaluación adversarial de seguridad.

El repositorio no declara arquitectura, número de parámetros, longitud de contexto, idioma, licencia ni formato de pesos. No tiene pipeline asignado, registra 0 descargas y 2 likes, y la única etiqueta disponible es `region:us`. Por tanto, no es posible evaluar su rendimiento ni su idoneidad para producción con la información disponible.

La relevancia de la ficha es documental: sirve para dejar constancia de que el identificador existe, de que su contenido es un perfil de autor y no una ficha técnica de modelo, y de que cualquier uso requiere consultar directamente los repositorios enlazados en la model card (Qwen3.5-0.8-Cyber-GGUF, TopologicalQwen y la colección DistilQwen).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para este repositorio; la model card menciona que el autor publica escaleras completas de cuantizacion GGUF en otros repositorios |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura de este repositorio. La model card no describe capas, tipo de atención, mecanismo de normalización ni configuración de entrenamiento asociada a `reaperdoesntknow/reaperdoesntknow`.

Como contexto del autor (no de este repositorio), la model card menciona pipelines de destilación sobre bases Qwen3, Gemma y LFM2.5, una metodología propia denominada "structure over scale" orientada a modelos de menos de 2B parámetros, arquitecturas de autocrítica con el esquema explorar → examinar → responder, y variantes de investigación sin guardarraíles. También cita un marco matemático en fase de investigación llamado Discrepancy Calculus. Ninguno de estos elementos se atribuye explícitamente al repositorio identificado por `reaperdoesntknow/reaperdoesntknow`.

## Capacidades

No se ha publicado información sobre las capacidades de este repositorio. La model card no enumera tareas, modos de razonamiento, soporte de tool calling, capacidades multimodales ni cobertura multilingüe para este identificador concreto.

## Casos de uso

No es posible proponer casos de uso concretos y realistas para este repositorio, porque no se dispone de datos sobre su arquitectura, tamaño, contexto, licencia ni capacidades. Cualquier escenario de despliegue sería especulativo. Se recomienda evaluar en su lugar los repositorios que la model card sí identifica como modelos:

- Evaluación de modelos pequeños cuantizados en edge: la model card enlaza `Qwen3.5-0.8-Cyber-GGUF` como ejemplo de modelo pequeño, cuantizado y desplegable en dispositivos limitados.
- Estudio de metodologías de destilación: la colección DistilQwen se presenta como una serie de destilación con ponderación por pruebas.
- Investigación en seguridad adversarial: el autor declara trabajo en eliminación de guardarraíles y evaluación de modos de fallo, aplicable a red-teaming.
- Re-hosting y verificación de cuantizaciones: la model card indica que cuantizadores de terceros como mradermacher re-alojan sus checkpoints, lo que permite comprobar reproducibilidad de cuantizaciones.
- Revisión de literatura técnica: los dos artículos enlazados (Structure Over Scale y Three Teachers to Dual Cognition) pueden usarse como material de estudio de destilación en modelos pequeños.
- Contratación de servicios de evaluación: la model card declara disponibilidad para trabajos de red-team, evaluación y ML open-weight.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

No se ha publicado información sobre requisitos de hardware para este repositorio. No hay datos de VRAM, GPU recomendadas, latencia ni throughput. La model card sí menciona que el autor publica cuantizaciones GGUF para despliegue local y en edge en otros repositorios, pero no se asocian a este identificador.

## Comparativa con modelos similares

No disponible. Al no conocerse el tipo de artefacto ni sus especificaciones, no es posible establecer una comparativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no contiene una ficha técnica de modelo: la model card es un perfil de autor con enlaces a otros repositorios. No debe interpretarse como documentación de un modelo desplegable.
- Ausencia total de licencia declarada: no hay autorización explícita de uso comercial, modificación ni redistribución. Cualquier uso en producción queda sin cobertura legal clara.
- Sin datos de arquitectura, parámetros, contexto ni idiomas: no es posible estimar calidad, sesgos ni riesgos de alucinación.
- Sin pipeline asignado y con 0 descargas: no hay evidencia de uso ni de validación por terceros.
- La model card menciona variantes "uncensored" y trabajo de eliminación de guardarraíles en el conjunto de la obra del autor; si se traslada a modelos concretos, implica riesgo de generar contenido no filtrado y requiere evaluación de seguridad antes de cualquier despliegue.
- Los marcos matemáticos citados (Discrepancy Calculus) se declaran en fase de investigación, sin validación independiente conocida.
- Fechas de creación y actualización (2026-08-03 y 2026-12-18) y un comentario HTML con marca temporal (`cix-keeper-ts`) sugieren mantenimiento automatizado del repositorio; conviene verificar el estado real antes de citarlo.

## Enlaces

- Repositorio: https://huggingface.co/reaperdoesntknow/reaperdoesntknow
- Qwen3.5-0.8-Cyber-GGUF: https://huggingface.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF
- TopologicalQwen: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Artículo "Structure Over Scale": https://doi.org/10.57967/hf/8165
- Artículo "Three Teachers to Dual Cognition": https://doi.org/10.57967/hf/8184
- Cuantizador de terceros mencionado: https://huggingface.co/mradermacher
- Sitio del autor: https://convergentintel.com
