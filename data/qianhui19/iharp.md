# Qianhui19/iHARP

## Resumen

iHARP (Intelligent Hybrid Risk Prioritization Skill) es un paquete de "Agent Skill" publicado por el usuario Qianhui19 en Hugging Face, no un modelo de lenguaje con pesos. Segun la propia model card, el repositorio no contiene pesos de ningun tipo: se trata de una especificacion de reglas en Markdown, scripts Python autocontenidos y datos de referencia empaquetados (CSV de ToxCast AC50 y tablas de calibracion). Su funcion es automatizar la capa de anotacion quimica y calculo semiquantitativo dentro de un flujo de cribado no dirigido (non-target screening, NTS) de espectrometria de masas de alta resolucion.

El problema que aborda es la dispersion de informacion quimica entre bases de datos incompatibles (identidad, exposicion, peligro y uso), que obliga a curar manualmente registro a registro una lista de compuestos cribados. iHARP cubre dos vias toxicas concretas: el receptor de arilo hidrocarburo (AhR) y el receptor de estrogeno (ER), calculando valores de potencia relativa (REP) y equivalentes biologicos quimicos (BEQchem) a partir de datos de ToxCast.

Es relevante por su enfoque de trazabilidad: todos los numeros deterministas los producen los scripts, nunca el modelo de lenguaje, y cada informe conserva avisos, estados de fuente de datos, version de reglas y recuentos de registros. Es un componente (v1.0.0) de un sistema multiagente mayor descrito en un manuscrito acompanante, no el sistema completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; es un Agent Skill con especificacion de reglas, scripts Python y datos de referencia |
| Parametros totales | No disponible (el repositorio no contiene pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | Ingles (documentacion; model card en ingles y chino simplificado) |
| Licencia | MIT |
| Formato de pesos | No disponible (sin pesos; scripts Python y CSV) |
| Tamano del repositorio | 0.0 GB segun Hugging Face |
| Descargas | 0 |
| Likes | 0 |
| Fecha de creacion | 2026-10-21 |
| Ultima actualizacion | 2026-12-24 |

## Arquitectura y entrenamiento

No hay entrenamiento ni arquitectura de red neuronal implicada. iHARP se organiza como una skill de agente con tres capas: una especificacion de flujo y reglas (`SKILL.md`), documentacion de referencia (`references/tool-routing.md`, `result-interpretation.md`, `field-mapping.md`, `audit-checklist.md`) y scripts de calculo determinista (`scripts/query_toxcast.py`, `scripts/run_rqmodified.py`, `scripts/batch_annotate.py`).

El enrutado de datos combina fuentes locales empaquetadas con servicios MCP externos opcionales: campos fisicoquimicos y de clasificacion (`XLogP`, `BioPathway`, `ToxicityInfo`, `KnownUse`, `DisorderDisease`) se consultan via MCP `mysql_pubchemlite`; la lista de endpoints y CASRN via MCP `mysql_invitrodb`; las categorias de uso via MCP `fastgpt`. Los endpoints de ToxCast (`Endpoint`, `AC50`, `HitCall`) se obtienen localmente contra 1.674 CSV empaquetados en `assets/ToxCast_AC50/`. Los servicios MCP externos no se distribuyen: si no estan disponibles, los campos de anotacion correspondientes se degradan a vacio y el informe debe declararlo.

Las reglas de calculo son explicitas: `REP = reference_AC50 / chemical_AC50`, agregacion por media armonica `n / Σ(1/xᵢ)`, compuestos de referencia 17beta-Estradiol (agonista) y 4-Hydroxytamoxifen (antagonista) para ER, y Ketoconazole para AhR. Los endpoints ch1, ch2 y de viabilidad participan solo en control de calidad. Las formulas finales son `BEQchem_ag = Concentration(ng/L)_adjusted × REP_ag` y `BEQchem_ant = Concentration(ng/L)_adjusted × REP_ant` (en AhR el antagonista no aplica y se exporta vacio), con ajuste de concentracion mediante el parametro `--coefficient` (por defecto `1.0`).

## Capacidades

- Anotacion quimica: enrutado de campos fisicoquimicos y de clasificacion a `mysql_pubchemlite`, listas de endpoints a `mysql_invitrodb` y categorias de uso principal y secundario a `fastgpt`.
- Consulta de endpoints ToxCast: emparejamiento de nombre de compuesto o CASRN contra 1.674 CSV empaquetados para obtener `Endpoint`, `AC50` y `HitCall`.
- Semiquantificacion por lotes: a partir de un listado xlsx de compuestos, realiza el emparejamiento ToxCast y la estimacion de concentracion calibrada en una sola pasada.
- Calculo de riesgo ER y AhR para un solo compuesto: obtencion de `REP` y `BEQchem` desde un CSV de detalles de endpoints.
- Interpretacion y auditoria de resultados: conserva avisos, valores de estado, estado de las fuentes de datos, version de reglas, recuentos de registros y rutas de salida en cada informe.
- Visualizacion: graficos de barras top-N de la magnitud de BEQchem, presentada explicitamente como visualizacion de magnitud y no como grado de riesgo.

## Casos de uso

- Cribado no dirigido en plantas de tratamiento: convertir una lista de compuestos detectados por espectrometria de masas de alta resolucion en valores `BEQchem` para AhR y ER, con auditoria completa de las fuentes consultadas y las reglas aplicadas.
- Priorizacion preliminar de contaminantes con actividad efecto-asociada: ordenar un listado por magnitud de BEQchem para decidir que compuestos pasan a caracterizacion experimental, sabiendo que no se emite una clasificacion regulatoria de riesgo.
- Investigacion sobre disrupcion endocrina: cuantificar contribuciones agonistas y antagonistas sobre ER usando los compuestos de referencia y la media armonica definida en las reglas, de forma reproducible entre ejecuciones.
- Flujos asistidos por agentes con MCP: integrar la skill como herramienta en un agente que enruta anotaciones a servicios MCP externos, aceptando la degradacion controlada de campos cuando esos servicios no esten disponibles.
- Auditoria y trazabilidad de informes ambientales: cada salida conserva version de reglas, recuentos de registros y rutas, lo que facilita reproducir un resultado semanas despues sin depender del modelo de lenguaje.
- Docencia y evaluacion de metodologias: el paquete es autocontenido y ejecutable sin conexion para el calculo numerico, lo que permite ensenar el encadenamiento REP / BEQchem sobre datos ToxCast reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona cifras recogidas en un manuscrito acompanante, pero indica explicitamente que esos numeros no son reproducibles a partir de este repositorio y que no deben presentarse como si lo fueran.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el repositorio no contiene pesos ni requiere GPU para sus calculos.
- GPU recomendadas: no disponibles; el calculo numerico corre en CPU.
- Encaje en GPU de consumo: no aplica.
- Opciones de despliegue: ejecucion directa de los scripts Python (`query_toxcast.py`, `run_rqmodified.py`, `batch_annotate.py`) dentro de un entorno de agente con soporte de Agent Skills y, opcionalmente, servidores MCP (`mysql_pubchemlite`, `mysql_invitrodb`, `fastgpt`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No es un modelo de lenguaje y no se han facilitado alternativas comparables dentro de la informacion disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo; cualquier expectativa de inferencia de lenguaje es incorrecta.
- Este paquete es la skill de calculo y anotacion (v1.0.0), no el sistema multiagente completo descrito en el articulo acompanante.
- No produce gradacion de riesgo: no genera `EAR`, `EAR_Rank`, `RQmodified`, `SUM_RQmodified` ni `Risk_Level`. No debe describirse como un modelo de clasificacion regulatoria de riesgo.
- Solo cubre las vias AhR y ER; AR, GR y TR se mencionan como extensiones futuras.
- Los datos de ejemplo, los bioensayos y los servicios MCP activos no se distribuyen en el repositorio, por lo que el caso de estudio de la planta A²/O no es reproducible aqui.
- Los servicios MCP externos son opcionales y no estan empaquetados: si faltan, los campos de anotacion asociados quedan vacios y los informes deben declararlo explicitamente.
- Riesgo de alucinacion: la propia skill exige que ningun numero determinista lo estime un modelo de lenguaje; cualquier uso que permita al LLM reportar valores fuera del script invalida la trazabilidad.
- Licencia MIT: permisiva para uso comercial, sin garantia de idoneidad para decisiones regulatorias.
- Sesgos: dependen del sesgo de cobertura de ToxCast y PubChemLite, y de la calidad de las tablas de calibracion incluidas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Qianhui19/iHARP
- Documentacion en chino simplificado: README_zh.md dentro del repositorio
- Manuscrito acompanante (sistema iHARP completo): referenciado en la model card, no se proporciona URL en la informacion disponible
