# zhaoxinghua09/lgd-theory

## Resumen

lgd-theory no es un modelo de lenguaje, sino un repositorio documental que contiene un marco teorico denominado Lifecycle Governance Doctrine (LGD). Lo publica zhaoxinghua09 (Zhao Xinghua / Steven Zhao) bajo la marca doble MedXpert × SynomosAI, una colaboracion entre una linea de practica en dispositivos medicos regulados y una linea de pensamiento sobre gobernanza de IA y sistemas autonomos. El material se distribuye como texto en Markdown (README, paper principal y documentos de dominio), no como pesos de red neuronal.

El problema que aborda es la fragmentacion de las iniciativas de gobernanza de IA: segun el autor, la mayoria son "de punto unico" y resuelven por separado la identidad (registro), la evidencia (auditoria, explicabilidad) o las compuertas de cambio (control de versiones, revision de alineamiento), sin encadenarlas en un hilo de ciclo de vida. LGD propone tres leyes: LGD-I (Registered), LGD-II (Evidenced) y LGD-III (Gated), y toma la regulacion del ciclo de vida de dispositivos medicos (clasificacion, diseno, riesgo, registro, clinico, calidad, posmercado, retirada) como modelo de referencia estructural.

Es relevante ahora como propuesta conceptual de gobernanza, no como artefacto ejecutable: el propio autor declara que se trata de un marco de sociedad civil, no de asesoramiento legal ni regulatorio, y que la adopcion externa es cero hasta la fecha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio documental en Markdown; no contiene un modelo neuronal |
| Parametros totales | No disponible (no es un modelo de parametros) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | No disponible; el contenido son ficheros .md (README.md, llms.txt, CHANGELOG.md, docs/*.md) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento. El repositorio se organiza como un conjunto de documentos: README.md, un indice legible por maquinas (llms.txt), LICENSE, CHANGELOG.md y un directorio docs/ con el paper principal `LGD-Lifecycle-Governance-Doctrine-v1.0.md` y una serie de documentos por dominio (IA financiera, conduccion autonoma, activos de datos, etc.).

La innovacion tecnica declarada es conceptual: la doctrina encadena registro, evidencia y compuertas en un unico hilo de ciclo de vida, y define tres comprobaciones ("three checks") para someter cualquier entidad a LGD. El paper principal incluye resumen, las tres leyes, el modelo de referencia de dispositivos medicos y un apartado explicito de limites. No hay datos de entrenamiento, tokens, RLHF ni DPO porque no hay modelo entrenado.

## Capacidades

- Redaccion de doctrina de gobernanza en texto: las tres leyes (Registered, Evidenced, Gated) y su justificacion.
- Indice legible por maquinas (llms.txt) para rastreadores de IA.
- Paper principal v1.0 con estructura formal (resumen, leyes, modelo de referencia, limites).
- Serie de documentos por dominio planificada: IA financiera (TH-FIN-001), cadenas de evidencia electronica (LAW), confianza en gobierno digital (GOV), gobernanza de activos en cadena (CRYPT), conduccion autonoma y ciclo de vida de datos.
- No ofrece generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues: es documentacion estatica.

## Casos de uso

- Marco de referencia para disenar politicas internas de gobernanza de IA: el equipo de cumplimiento puede mapear sus procesos de registro, auditoria y control de cambios contra las tres leyes y detectar eslabones ausentes.
- Base para auditorias de ciclo de vida de sistemas autonomos: LGD-II exige registro de decisiones, riesgos, cambios, supervision humana e incidentes, util como lista de comprobacion de evidencias.
- Diseño de procesos de compuertas de evolucion: LGD-III define el flujo trigger → assessment → release → review, aplicable a aprobaciones de nuevas versiones de modelos o ampliaciones de permisos.
- Adaptacion a sectores regulados: el corolario toma la regulacion de dispositivos medicos como referencia y la generaliza a IA financiera, conduccion autonoma, robotica o sistemas de baja altitud.
- Material de discusion academica y de sociedad civil: el repositorio incluye DOI y citacion sugerida para trabajos sobre gobernanza de IA.
- Punto de partida para una taxonomia de evidencia: la propuesta de "source & signature" (trazabilidad) puede servir para especificar esquemas de logs de auditoria en pipelines propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El artefacto no es un modelo evaluable con MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- No requiere GPU ni VRAM: el contenido son ficheros de texto en Markdown.
- No hay inferencia ni despliegue con vLLM, llama.cpp, Ollama o TGI.
- Repositorio de descargas declaradas: 0; likes: 1.
- No aplica latencia ni throughput.
- Consumo de recursos: el de leer o clonar un repositorio de documentacion; no se proporcionan tamanos de fichero.

## Comparativa con modelos similares

No disponible: no se identifican modelos comparables en la informacion proporcionada, dado que el repositorio no es un modelo de lenguaje sino un marco documental. Como referencia estructural podria compararse con marcos de gobernanza de IA publicados (por ejemplo, NIST AI RMF o ISO/IEC 42001), pero no se dispone de datos en la busqueda para hacer una comparativa cifrada.

## Limitaciones y advertencias

- No es asesoramiento legal ni regulatorio: el propio autor lo declara marco de sociedad civil.
- La alineacion con la regulacion de dispositivos medicos es estructural, no una equivalencia ni una garantia de cumplimiento.
- Adopcion externa nula hasta la fecha; los recibos del LGD Lab no constituyen adopcion ni aval.
- Hay eslabones del ciclo de vida sin herramienta asociada; el autor los declara como huecos y afirma no reclamar completitud ficticia.
- Contenido solo en ingles; no hay version en castellano.
- Repositorio sin descargas (0) y con un unico like: no hay evidencia de uso en produccion.
- Licencia CC BY 4.0: permite uso comercial con atribucion; exige citar al autor al compartir, segun el aviso del propio repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/zhaoxinghua09/lgd-theory
- DOI del paper: https://doi.org/10.5281/zenodo.22456647
- Sitio del autor: medxpert.cn
- ORCID: 0009-0001-0512-1237
- Repositorio recomendado: llama.cpp (para ejecutar modelos GGUF; este repositorio no contiene pesos, por lo que no es aplicable directamente)
