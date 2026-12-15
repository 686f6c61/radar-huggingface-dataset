# SZLHOLDINGS/szl-scientific-ml-curriculum

## Resumen

SZLHOLDINGS/szl-scientific-ml-curriculum no es un modelo de lenguaje, sino un repositorio espejo de codigo y documentacion alojado en Hugging Face. Su fuente de verdad es el repositorio GitHub `szl-holdings/szl-scientific-ml-curriculum`, del que se toma una instantanea (snapshot) del 14 de diciembre de 2026 en el commit `431ab7c8a17f`. La model card declara explicitamente que no contiene pesos de modelo.

El contenido es un curriculo de notebooks de evidencia gobernada para machine learning cientifico y physics-informed ML, absorbido del estudio de `ktgster/physics-informed-ml` (DEC19). Incluye notebooks sobre SINDy, neural ODE, PINN forward/inverse y Kalman/EKF, junto con scripts deterministas en el directorio `rail/` que generan recibos (receipts) citables como evidencia auditable.

Su relevancia actual es metodologica: propone un marco de gobernanza donde los notebooks son evidencia admisible pero nunca gates, y donde los scripts deterministas con semilla fija y sin reloj de pared constituyen el rail de auditoria. Los veredictos PASS/FAIL/ABSTAIN/ERROR con gates fail-closed preregistrados permiten que datos de baja informacion produzcan ABSTAIN en lugar de una ecuacion incorrecta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es un repositorio de codigo y documentacion) |
| Parametros totales | no disponible (no contiene pesos de modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio declara explicitamente que no contiene pesos) |

## Arquitectura y entrenamiento

No aplica: el artefacto no es un modelo entrenado. El repositorio se organiza en tres directorios: `notebooks/`, con notebooks absorbidos de `ktgster/physics-informed-ml` en el commit `0d4af39` (03 SINDy, 04 neural ODE, 06/07 PINN forward/inverse, 10 Kalman/EKF), bajo licencia MIT y sin modificar; `rail/`, con scripts deterministas gobernados y sus recibos; y `docs/`, con documentos de doctrina.

Los scripts del rail son `governed_sindy.py` (identificador `szl.governed-sindy/v1`), que realiza descubrimiento de ecuaciones dispersas sobre Lorenz con abstencion por SNR y gate de prediccion fantasma; `governed_duffing.py` (`szl.governed-duffing/v1`), para el oscilador de Duffing forzado; y `governed_ekf.py` (`szl.governed-ekf/v1`), con abstencion filtro-teorica mediante gates de NIS y covarianza posterior. Los scripts usan solo la biblioteca estandar, semilla fija y no dependen del reloj de pared, de modo que regeneran sus recibos de forma byte-identica en cada ejecucion.

## Capacidades

- Descubrimiento de ecuaciones dispersas (SINDy) sobre sistemas dinamicos como Lorenz y Duffing forzado.
- Integracion de neural ODE y PINN en modo forward e inverse, a traves de los notebooks absorbidos.
- Filtrado de Kalman y EKF con gates de abstencion basados en NIS y covarianza posterior.
- Generacion de recibos deterministas y citables como evidencia auditable.
- Veredictos PASS/FAIL/ABSTAIN/ERROR con gates fail-closed preregistrados.
- Verificacion en CI de la suite de tests y de las tareas de ecuaciones descubiertas de `physics-bench-micro`.
- No dispone de generacion de texto, razonamiento conversacional, codigo generativo, vision, audio, tool calling ni capacidades de agente.

## Casos de uso

- Auditoria reproducible de descubrimiento de ecuaciones: ejecutar `governed_sindy.py` sobre Lorenz y comparar el recibo generado byte a byte con el recibido publicado, lo que permite verificar que una ecuacion descubierta no depende de estado oculto ni de reloj de pared.
- Validacion de pipelines de ML cientifico en CI: integrar los selfchecks del rail gobernado en un pipeline que ejecute en cada push la suite de tests y la verificacion cruzada de las tareas de `physics-bench-micro`.
- Formacion y docencia en physics-informed ML: usar los notebooks de SINDy, neural ODE, PINN y Kalman/EKF como material de estudio con procedencia documentada (NOTICE, PROVENANCE.md) y licencia MIT del upstream.
- Deteccion de datos de baja informacion: emplear los gates de abstencion por SNR y por NIS para que un sistema automatizado devuelva ABSTAIN en lugar de ajustar una ecuacion incorrecta sobre datos ruidosos.
- Diseno de marcos de gobernanza de evidencia: reutilizar la doctrina de notebooks como evidencia admisible pero nunca gates, y de scripts deterministas como rail de auditoria, en proyectos que requieran trazabilidad de resultados cientificos.
- Evaluacion de filtros de estado: ejecutar `governed_ekf.py` para comprobar el comportamiento de un EKF bajo gates de covarianza posterior en escenarios de seguimiento de estado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el repositorio no contiene pesos de modelo.
- GPU recomendadas: no disponible. La model card menciona una disciplina de "shared-GPU estate" para el hito de re-ejecucion de notebooks, sin especificar modelos de GPU.
- Cabe en consumer GPU: no aplica para inferencia; los scripts del rail usan solo la biblioteca estandar de Python y son deterministas, por lo que su coste computacional depende del problema (Lorenz, Duffing, EKF) y no de un modelo neuronal.
- Opciones de despliegue: ejecucion directa de scripts Python con la biblioteca estandar; los notebooks requieren un entorno con lock fijado y nbval/nbqa, aun pendientes del hito de re-ejecucion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de lenguaje y no se han identificado alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No contiene pesos de modelo: es un espejo de codigo y documentacion, por lo que no puede usarse para inferencia.
- El repositorio de Hugging Face es una instantanea del 14 de diciembre de 2026 y puede estar desactualizado respecto al repositorio GitHub, que es la fuente de verdad.
- Los notebooks absorbidos permanecen en el estado de salida del upstream `ktgster/physics-informed-ml @ 0d4af39` y no tienen estatus de evidencia gobernada hasta que se complete el hito de re-ejecucion con lock fijado y nbval.
- La model card declara que no se sabe si el repositorio es no clinico; las politicas sobre datos de pacientes, PHI y uso solo sintetico no estan declaradas.
- La licencia Apache 2.0 aplica al repositorio, pero los notebooks absorbidos son MIT y provienen de un upstream con su propia procedencia (NOTICE, PROVENANCE.md); conviene revisar ambas antes de uso comercial.
- Los veredictos ABSTAIN son intencionales y no deben interpretarse como fallos: indican que los datos no permiten una ecuacion fiable.
- No se dispone de informacion sobre sesgos, alucinacion o limitaciones de idioma porque el artefacto no es un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-scientific-ml-curriculum
- Repositorio GitHub (fuente de verdad): https://github.com/szl-holdings/szl-scientific-ml-curriculum
- Commit espejado: https://github.com/szl-holdings/szl-scientific-ml-curriculum/commit/431ab7c8a17f486a3591c8a42bf04b1345757c75
- Upstream de notebooks: https://github.com/ktgster/physics-informed-ml (commit `0d4af39`)
