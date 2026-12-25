# zenlm/zen5-max-gguf

## Resumen

Zen 5 Max GGUF es un repositorio de artefactos GGUF publicado por zenlm (Hanzo AI, Inc. y Zoo Labs Foundation) bajo licencia Apache-2.0. El repositorio ha sido marcado como "superseded": segun la model card, se trata de un espacio de staging heredado que ha sido retirado y cuyos artefactos GGUF de terceros sin marca han sido eliminados como parte de una auditoria de licencias del proyecto Zen LM ("Zen LM Pure Apache-2.0 audit"). El repositorio conserva 464,6 GB de datos y registra 458 descargas y 2 likes en Hugging Face.

No es, por tanto, un modelo descargable ni utilizable en su estado actual: la model card no documenta arquitectura, parametros, contexto ni datos de entrenamiento, y redirige explicitamente a las releases verificadas del proyecto (Zen 5, Zen 6 y Zen 7). Cualquier evaluacion tecnica debe realizarse sobre esas releases canonicas, no sobre este repositorio.

Su relevancia actual es documental: sirve como aviso de deprecacion y como referencia de trazabilidad para quien encuentre copias o referencias antiguas a "Zen 5 Max GGUF" en pipelines, scripts de descarga o mirrors. La ausencia total de especificaciones verificables en el propio repositorio lo convierte en un caso claro de artefacto retirado por motivos de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio se describe como GGUF, sin detalle de niveles Q) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (artefactos retirados del repositorio) |

Datos adicionales del repositorio: ID `zenlm/zen5-max-gguf`, autor `zenlm`, tamano del repo 464,6 GB, creado el 2026-05-30, actualizado el 2026-12-24, 458 descargas, 2 likes, pipeline no disponible, region `us`.

## Arquitectura y entrenamiento

No disponible. La model card no proporciona informacion sobre la arquitectura del modelo (transformer, MoE, hibrido u otra), el numero de parametros, el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica (decodificacion especulativa, atencion lineal, modos de razonamiento, etc.).

Lo unico que la model card indica es el estado administrativo del repositorio: era un espacio de staging heredado que ha sido retirado, y sus artefactos GGUF de terceros sin marca fueron eliminados durante la auditoria "Zen LM Pure Apache-2.0". El proyecto redirige a sus releases canonicas verificadas: `zenlm/zen5` (con `eval_report.json` verbatim), `zenlm/zen6-mlx`, `zenlm/zen6-nano`, y la generacion actual `zenlm/zen7-35b-a3b-GGUF` y `zenlm/zen7-35b-a3b`. El nombre de esta ultima sugiere una configuracion de 35B parametros totales con 3B activos (patron MoE), pero ese dato corresponde a Zen 7, no a Zen 5 Max, y no debe atribuirse a este repositorio.

## Capacidades

No disponible. Al haberse eliminado los artefactos y no existir model card tecnica, no es posible verificar capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling o function calling, soporte multi-turno o de agentes, cobertura multilingue ni modos especiales (vision, audio, etiquetas think).

Unico comportamiento verificable en el repositorio: redireccion a las releases canonicas del proyecto Zen LM.

## Casos de uso

- Auditoria de licencias en cadenas de suministro de modelos: el repositorio documenta la retirada de artefactos GGUF de terceros sin marca; un equipo legal o de plataforma puede usarlo como evidencia al revisar dependencias y fijar politicas de aprobacion de modelos Apache-2.0.
- Limpieza de mirrors y caches internas: si una organizacion replico `zenlm/zen5-max-gguf` (464,6 GB), este repositorio sirve como referencia para identificar y purgar copias deprecadas.
- Migracion de pipelines: scripts que apuntan a este ID pueden reescribirse hacia `zenlm/zen5` o `zenlm/zen7-35b-a3b-GGUF` segun la generacion aprobada por el equipo.
- Trazabilidad de versiones en proyectos de investigacion: permite justificar en una memoria tecnica por que una ejecucion concreta no reutiliza el artefacto original.
- Gestion de costes de almacenamiento: con 464,6 GB de repo, este caso ilustra el impacto de mantener copias de artefactos retirados en almacenamiento interno.
- Formacion de equipos de MLOps: caso didactico sobre buenas practicas de versionado de modelos, deprecacion y fichas de datos.

No se recomienda ningun caso de uso de inferencia: los pesos han sido retirados y no hay documentacion que permita operar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio no incluye tabla de evaluacion; menciona que la release canonica `zenlm/zen5` si incluye un `eval_report.json` verbatim, pero su contenido no esta en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No se conoce el numero de parametros ni las cuantizaciones, por lo que no puede derivarse una estimacion fiable.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. El repositorio se etiqueta como GGUF, lo que en principio apuntaria a llama.cpp u Ollama, pero al haberse retirado los artefactos no hay pesos que cargar.
- Latencia y throughput estimados: no disponible.
- Nota operativa: el tamano del repositorio (464,6 GB) es superior al de un unico archivo GGUF tipico de modelos de decenas de miles de millones de parametros, lo que sugiere multiples cuantizaciones o artefactos heterogeneos; no hay documentacion que lo confirme.

## Comparativa con modelos similares

| Aspecto | zenlm/zen5-max-gguf | zenlm/zen7-35b-a3b-GGUF | zenlm/zen5 |
|---|---|---|---|
| Estado | Deprecado, artefactos retirados | Generacion actual segun model card | Release canonica verificada |
| Parametros | no disponible | nombre delata 35B totales / 3B activos (no confirmado en la ficha) | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Licencia | Apache-2.0 | Apache-2.0 (segun model card) | Apache-2.0 (segun model card) |
| Formato | GGUF (retirado) | GGUF | no disponible |
| Disponibilidad | Solo metadata del repo | Activo | Activo |

No se dispone de especificaciones de modelos externos comparables en la informacion proporcionada, por lo que no se incluye comparativa frente a terceros.

## Limitaciones y advertencias

- Repositorio deprecado: la model card indica explicitamente "superseded" y que los artefactos GGUF han sido eliminados; descargar este repo no proporciona pesos utilizables.
- Sin especificaciones verificables: arquitectura, parametros, contexto, cuantizaciones e idiomas figuran como no disponibles; cualquier afirmacion sobre el modelo seria especulativa.
- Sin benchmarks: no hay datos que respalden calidad, razonamiento, codigo o multilingue.
- Riesgo de confusion de linaje: el proyecto publica Zen 5, Zen 6 (en formato MLX) y Zen 7; asignar caracteristicas de Zen 7 a este repositorio seria un error frecuente.
- Riesgo de licencias en artefactos heredados: la propia model card menciona "unbranded third-party GGUF artifacts" retirados durante la auditoria; si existian copias en mirrors, su procedencia y condiciones de redistribucion no estan verificadas.
- Licencia Apache-2.0: permite uso comercial y modificacion del material que se distribuya bajo ella, pero debe conservarse el aviso de copyright y de licencia; en este caso, al no haber artefactos, la aplicacion practica es la redistribucion de metadata.
- Para produccion, fijar siempre un commit concreto de las releases canonicas y no depender de repositorios de staging.
- Sesgos y tasas de alucinacion: no disponible, al no existir documentacion del modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zenlm/zen5-max-gguf
- Zen 5 (Verified Apache-2.0): https://huggingface.co/zenlm/zen5
- Zen 6 (MLX): https://huggingface.co/zenlm/zen6-mlx
- Zen 6 Nano: https://huggingface.co/zenlm/zen6-nano
- Zen 7 35B-A3B (GGUF): https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Zen 7 35B-A3B: https://huggingface.co/zenlm/zen7-35b-a3b
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
