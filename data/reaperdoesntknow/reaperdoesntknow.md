# reaperdoesntknow/reaperdoesntknow

## Resumen

`reaperdoesntknow/reaperdoesntknow` es un repositorio de Hugging Face publicado por el usuario `reaperdoesntknow` que, segun la informacion disponible, no contiene una model card tecnica de un modelo de lenguaje concreto, sino una pagina de presentacion de la division de investigacion "Convergent Intelligence — Research Division" del autor Roy C. El contenido describe su actividad como investigador independiente de ML y red-teamer, con mas de 50 checkpoints open-weight publicados, pipelines de destilacion sobre bases Qwen3, Gemma y LFM2.5, y escaleras completas de cuantizacion GGUF para despliegue en edge.

El repositorio no documenta arquitectura, numero de parametros, longitud de contexto ni datos de entrenamiento del propio artefacto alojado bajo ese ID. Los unicos metadatos disponibles son los de Hugging Face: 0 descargas, 2 likes, region `us`, sin pipeline declarado, sin licencia indicada y sin idiomas especificados. Las fechas de creacion (2026-08-03) y ultima actualizacion (2026-12-13) figuran en los metadatos.

Por tanto, esta ficha describe lo que el autor declara en su model card (metodologia, lineas de trabajo y modelos destacados) y marca explicitamente como "no disponible" todo dato tecnico del checkpoint que no aparece en la informacion proporcionada. No debe interpretarse como una ficha de un modelo evaluable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el autor declara escaleras completas de cuantizacion GGUF para modelos de su coleccion; no se especifican niveles concretos para este repositorio |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el autor menciona GGUF para otros repositorios de su coleccion) |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura del checkpoint alojado en este repositorio. La model card describe la metodologia general del autor, denominada "structure over scale", orientada a extraer capacidad de modelos por debajo de 2B parametros en lugar de aumentar el numero de parametros. Segun el texto, los pipelines de destilacion se aplican sobre bases Qwen3, Gemma y LFM2.5, con variantes "uncensored" de investigacion y arquitecturas de autocrítica con el esquema explore → examine → respond.

El autor menciona tambien un marco matematico propio, "Discrepancy Calculus", descrito como teoria de la medida para modelar la estructura que el entrenamiento estandar difumina, y lo situa en fase de investigacion. No hay datos sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones de inferencia (decodificacion especulativa, atencion lineal, etc.) para este repositorio concreto.

## Capacidades

- No se documentan capacidades verificables del checkpoint alojado en este ID.
- El autor declara experiencia en destilacion de modelos pequenos (sub-2B) sobre bases Qwen3, Gemma y LFM2.5, lo que sugiere generacion de texto en esos derivados, no necesariamente en este repositorio.
- Menciona arquitecturas de autocrítica (explore → examine → respond) en su linea de trabajo, sin detallar si este checkpoint las implementa.
- Menciona variantes "uncensored" de investigacion con eliminacion de guardarrailes, presentadas como material de red-teaming.
- No se especifican soporte de tool calling, capacidades de agente, multilingüismo ni modos especiales (thinking, vision, audio) para este repositorio.
- No se mencionan etiquetas think en la informacion disponible.

## Casos de uso

- Evaluacion de la ficha y del repositorio: dado que no hay datos tecnicos ni licencia, el uso realista inmediato es inspeccionar el repositorio y contactar con el autor antes de cualquier integracion.
- Red-teaming y evaluacion de fallos: el autor declara que su trabajo de eliminacion de guardarrailes es el mismo conjunto de competencias que se usa en red-teaming; sus variantes podrian emplearse en ejercicios de evaluacion adversarial, siempre que la licencia lo permita (no disponible).
- Investigacion sobre destilacion de modelos pequenos: los pipelines declarados sobre Qwen3, Gemma y LFM2.5 pueden servir de referencia metodologica para experimentos de destilacion en el rango sub-2B.
- Despliegue en edge con GGUF: los modelos de la coleccion del autor, no necesariamente este, se distribuyen con cuantizacion GGUF para entornos con recursos limitados; util para prototipos en CPU o GPUs de gama baja.
- Re-hosting independiente: el autor indica que terceros cuantizadores como mradermacher re-alojan sus checkpoints, lo que facilita la replicacion y la comparacion entre cuantizaciones.
- Estudio de marcos teoricos: los papers enlazados ("Structure Over Scale", "Three Teachers to Dual Cognition") pueden usarse como material de lectura para investigacion sobre estructura y destilacion, sin implicar uso del checkpoint.
- Contratacion de servicios de evaluacion: el autor declara disponibilidad para trabajos de red-team, evaluacion y ML open-weight a traves de convergentintel.com.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se conoce el tamano del modelo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el autor menciona GGUF para su coleccion, lo que abriria la puerta a llama.cpp u Ollama, pero no se confirma para este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen parametros, contexto ni rendimiento de este repositorio, por lo que no es posible establecer una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de especificaciones tecnicas: sin arquitectura, parametros, contexto ni formato de pesos declarados.
- Licencia no disponible: no puede asumirse uso comercial ni redistribucion.
- Idiomas no declarados: riesgo de comportamiento inconsistente fuera del idioma de entrenamiento, que se desconoce.
- Riesgo de alucinacion: no evaluable sin benchmarks ni model card tecnica.
- El repositorio parece ser una pagina de presentacion de autor y no un modelo documentado; conviene verificar que el artefacto contiene pesos utilizables.
- El autor declara variantes "uncensored" con guardarrailes eliminados: no aptas para produccion orientada a usuarios finales sin capas de seguridad adicionales.
- Cero descargas y dos likes: sin validacion comunitaria que respalde la calidad del artefacto.
- Los papers y afirmaciones metodologicas son del propio autor y estan en fase de investigacion; no hay replicacion independiente documentada en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/reaperdoesntknow
- Modelo destacado Qwen3.5-0.8-Cyber-GGUF: https://huggingface.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF
- Modelo destacado TopologicalQwen: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Paper "Structure Over Scale": https://doi.org/10.57967/hf/8165
- Paper "Three Teachers to Dual Cognition": https://doi.org/10.57967/hf/8184
- Sitio del autor: https://convergentintel.com
- Perfil de cuantizador externo mencionado: https://huggingface.co/mradermacher
