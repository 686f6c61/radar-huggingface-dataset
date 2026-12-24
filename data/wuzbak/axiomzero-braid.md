# Wuzbak/axiomzero-braid

## Resumen

AxiomZero braid es un artefacto de gobernanza publicado en Hugging Face por el usuario Wuzbak bajo el identificador `Wuzbak/axiomzero-braid`. No es un modelo de lenguaje con pesos entrenados, sino un conjunto de ficheros de configuracion y reglas de reduccion (en TypeScript) que definen un sistema de evaluacion de afirmaciones basado en cinco "hebras" o roles con autoridad deliberadamente asimetrica. El repositorio incluye `braidedCognitionConfig.ts`, `pentadBraid.ts` y un `MANIFEST.json` con hashes SHA-256.

El diseno propone que cinco roles (PsiCat, PhiCat, Jiminie, ECLIPSA y un Observer externo) lean una afirmacion y emitan recibos, y que un motor determinista reduzca esos recibos a uno de cinco estados: `HARDGATE`, `DERIVED`, `INTERPRETIVE`, `OPEN_GAP` o `REFUSED`. La asimetria clave es que la hebra que fundamenta no puede bloquear y la que bloquea no puede fundamentar; el acuerdo entre hebras se cuenta pero no se acredita como evidencia.

Es relevante por su enfoque de gobernanza determinista y trazabilidad (recibos encadenados por hash), pero conviene subrayar que el repositorio no contiene pesos, tokenizador ni model card de un modelo de lenguaje: es un esqueleto de reglas y configuracion que requiere modelos subyacentes distintos para cada hebra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de lenguaje; es un sistema de reglas y configuracion de gobernanza) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (etiquetada como `other` en Hugging Face) |
| Formato de pesos | no disponible (el repositorio contiene ficheros `.ts` y `MANIFEST.json`, no pesos) |

## Arquitectura y entrenamiento

El artefacto no describe una arquitectura de red neuronal ni un proceso de entrenamiento. Lo que define es un esquema de "braid" de cinco hebras con responsabilidades separadas: PsiCat fundamenta la afirmacion en lo verificable pero no puede bloquearla; PhiCat propone la sintesis pero no puede fundamentarla; Jiminie objeta y registra la objecion falsable sin poder fundamentar; ECLIPSA restringe frente a las compuertas de seguridad de la plataforma sin poder fundamentar; y Observer es un modelo externo de linaje distinto que no puede votar dos veces.

La reduccion es determinista: un motor fijo (`pentadBraid.ts`) asigna el estado a partir de los recibos de las hebras. `REFUSED` bloquea la publicacion. Cada ejecucion genera un recibo encadenado por hash. El propio autor advierte que el sistema degrada de forma honesta sin ningun modelo: la braid sigue produciendo una lectura etiquetada, pero no alcanza los estados superiores. No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO).

## Capacidades

- Evaluacion estructurada de afirmaciones mediante cinco roles con permisos diferenciados (fundamentar, sintetizar, objetar, restringir, observar).
- Reduccion determinista de recibos a estados etiquetados (`HARDGATE`, `DERIVED`, `INTERPRETIVE`, `OPEN_GAP`, `REFUSED`).
- Trazabilidad mediante recibos encadenados por hash en cada ejecucion.
- Verificacion de integridad de los ficheros de configuracion y reglas mediante SHA-256 en `MANIFEST.json`.
- Degradacion controlada cuando falta alguna hebra: reduce el techo de estado en lugar de interpretarse como consenso.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes, porque el artefacto no incluye un modelo con pesos.

## Casos de uso

- Auditoria de afirmaciones en pipelines de publicacion: el sistema puede etiquetar cada afirmacion con un estado y bloquear la publicacion cuando el motor determinista devuelve `REFUSED`, dejando un recibo encadenado por hash como evidencia.
- Gobernanza de contenidos generados por IA: usar las cinco hebras para separar la fundamentacion de la capacidad de bloqueo, de modo que ningun rol acumule ambas funciones.
- Verificacion de integridad de configuraciones: el `MANIFEST.json` con SHA-256 permite comprobar que `braidedCognitionConfig.ts` y `pentadBraid.ts` no han sido alterados antes de desplegarlos.
- Diseno de sistemas multi-modelo con roles asimetricos: el esquema sirve como referencia para orquestar modelos de distinto linaje donde el acuerdo no se trate como evidencia.
- Registro de objeciones falsables: Jiminie puede archivar objeciones verificables sin capacidad de fundamentar, util en revisiones tecnicas o cientificas.
- Restricciones de seguridad de plataforma: ECLIPSA aplica compuertas de seguridad sin poder fundamentar la afirmacion, lo que evita que un filtro de seguridad actue como fuente de verdad.
- Evaluacion en modo degradado: sin modelos disponibles, la braid produce una lectura etiquetada de menor nivel, util para pruebas de integracion y validacion del motor de reduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no contiene pesos ni modelo ejecutable).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible para el artefacto en si; los ficheros `.ts` requeririan un entorno de ejecucion de TypeScript/JavaScript y modelos subyacentes distintos para cada hebra, que no se especifican.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de lenguaje con pesos comparables a otros modelos de su categoria; no se identifican alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos, tokenizador ni pipeline de inferencia: no puede usarse como modelo generativo sin aportar modelos subyacentes.
- El propio autor advierte de que asignar roles distintos a los mismos pesos equivaldria a "una hebra con cinco sombreros"; la braid exige modelos subyacentes genuinamente distintos, lo que es un requisito, no una preferencia.
- La licencia `defensive-public-commons` esta etiquetada como `other` en Hugging Face; no se detallan en la informacion disponible los terminos exactos para uso comercial.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso ni validacion externa.
- La fecha de creacion y actualizacion registrada es 2026-12-24, sin informacion adicional sobre versionado o mantenimiento.
- No hay evidencia publicada de rendimiento, pruebas ni evaluaciones independientes del sistema de reduccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/axiomzero-braid
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
