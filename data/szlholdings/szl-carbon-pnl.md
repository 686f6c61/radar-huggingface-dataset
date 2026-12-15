# SZLHOLDINGS/szl-carbon-pnl

## Resumen

`SZLHOLDINGS/szl-carbon-pnl` no es un modelo de IA: es un repositorio de codigo y documentacion publicado en Hugging Face como espejo de un repositorio de GitHub (`szl-holdings/szl-carbon-pnl`). Segun su propia model card, contiene una herramienta de linea de comandos llamada `szl-cpnl` que convierte horas de GPU en un registro de carbono: calcula kWh y kgCO2e a partir de horas de GPU, utilizacion, TDP, PUE y factor de red, y ademas realiza un censo de dependencias por repositorio para mapear la exposicion de carbono de un conjunto de proyectos.

El proyecto se presenta como la "capa de contabilidad" de un ecosistema interno de SZL Holdings, complementaria a `szl-energy-attest`, que seria la capa de medicion real (julios via NVML). La model card insiste en un "contrato de honestidad": TDP, PUE y factores de red se imprimen como estimaciones declaradas en cada recibo, y los datos de entrada son mediciones aportadas por el usuario o ficheros realmente contados.

Su relevancia actual es limitada para la comunidad de IA: no hay pesos, no hay arquitectura de red neuronal, no hay benchmarks ni pipeline declarado. Resulta relevante unicamente como ejemplo de contabilidad de huella de carbono en infraestructura de computo y como caso de publicacion de codigo en un hub de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de codigo y documentacion, sin pesos de modelo |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No contiene pesos; el repositorio incluye codigo Python instalable con `pip install .` |

Otros metadatos del repositorio en Hugging Face: autor `SZLHOLDINGS`, tags `szl-holdings`, `github-mirror`, `license:mit`, `region:us`, 0 descargas, 0 likes, creado el 2026-12-15 y actualizado el mismo dia.

## Arquitectura y entrenamiento

No existe arquitectura de modelo ni proceso de entrenamiento. El contenido es una herramienta CLI escrita en Python cuyo comando principal es `szl-cpnl`, con subcomandos `gpu`, `census` y `report`. El calculo documentado es:

`kWh = hours x utilization x TDP x PUE / 1000`, y a continuacion `kgCO2e = kWh x grid factor`.

Cada recibo generado incluye las constantes empleadas (TDP, PUE, factor de red) para que el resultado sea reproducible y auditable. El subcomando `census` recorre un arbol de clones de repositorios y elabora un censo de dependencias. El subcomando `report` combina un censo con un bloque de GPU medido.

El repositorio se declara como espejo de GitHub en el commit `cce9e36d1900` de la rama `main`, con snapshot tomado el 2026-12-14, y advierte de que el repositorio fuente puede ir por delante. En la seccion de integracion se menciona que la herramienta esta registrada en `szl_router` (fichero `szl_router.yaml`) con ruta de asistente `szl-nemotron` y revision de gobernanza por Kimi Pro, y que fue propuesta por Nemotron (`nemotron-3-ultra:cloud`, dt25 lap). Estos nombres aparecen como contexto organizativo, no como componentes del repositorio.

## Capacidades

- Calculo de consumo electrico (kWh) a partir de horas de GPU, utilizacion, TDP y PUE.
- Conversion de kWh a emisiones (kgCO2e) mediante un factor de red por region.
- Soporte de perfiles de GPU, con ejemplo explicito para H100 y region `us`.
- Censo de dependencias sobre un arbol de repositorios (`census --dir`).
- Generacion de un recibo combinado con censo y bloque de GPU (`report`).
- Trazabilidad: cada recibo imprime las constantes usadas para permitir su re-derivacion.
- Integracion prevista con `szl-energy-attest` para sustituir la estimacion por TDP con julios medidos via NVML cuando esten disponibles.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes, y no tiene capacidades multilingues en el sentido de un LLM.

## Casos de uso

- Contabilidad de carbono de un cluster de entrenamiento: ejecutando `szl-cpnl gpu --hours 10 --gpu h100 --utilization 0.8 --region us` se obtiene un recibo con kWh y kgCO2e para un bloque concreto de horas de GPU, util para informes internos de sostenibilidad.
- Auditoria reproducible de estimaciones: al imprimir TDP, PUE y factor de red en cada recibo, un revisor externo puede recalcular el resultado con la misma formula y cuestionar las constantes elegidas.
- Inventario de exposicion de carbono por repositorio: `szl-cpnl census --dir` recorre clones de repositorios y produce un censo de dependencias que permite identificar que proyectos concentran mayor huella indirecta.
- Informe combinado por unidad organizativa: `szl-cpnl report --census census.json --hours ...` fusiona el censo de dependencias con un bloque medido de GPU para emitir un unico recibo por equipo o proyecto.
- Integracion en pipelines de CI: el comando puede ejecutarse tras un job de entrenamiento o de inferencia para adjuntar un recibo de carbono al artefacto de build, siempre que se le pasen horas y utilizacion reales.
- Puente hacia medicion real: en entornos donde ya existe `szl-energy-attest`, el recibo basado en TDP sirve como estimacion provisional hasta disponer de julios medidos por NVML, momento en el que se sustituye.
- Documentacion de metodologia: el repositorio sirve como referencia de como declarar constantes de estimacion (TDP, PUE, factor de red) de forma explicita en lugar de ocultarlas en el codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No aplica: el repositorio no contiene un modelo evaluable.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos ni inferencia de red neuronal.
- GPU recomendadas: no aplica. La herramienta acepta perfiles de GPU (por ejemplo `h100`) como parametro de entrada para el calculo, no como requisito de ejecucion.
- Cabe en cualquier equipo: es una CLI de Python instalable con `pip install .`; el consumo de recursos depende del tamano del arbol recorrido en `census`.
- Opciones de despliegue: instalacion local via `pip`; no se documentan contenedores, servidores de inferencia (vLLM, TGI, llama.cpp, Ollama) ni endpoints.
- Latencia y throughput: no disponibles. El coste dominante sera el recorrido de ficheros del censo sobre el directorio indicado.

## Comparativa con modelos similares

No disponible en la informacion proporcionada. No se identifican modelos comparables porque el artefacto no es un modelo de IA, sino una utilidad de contabilidad de carbono. Como referencia conceptual, su funcion se solapa con herramientas de estimacion de huella de computo (por ejemplo, calculadoras de emisiones basadas en TDP y PUE), pero no se aportan datos de comparacion en la documentacion disponible.

## Limitaciones y advertencias

- No contiene pesos de modelo: cualquier expectativa de uso como LLM es incorrecta.
- El repositorio de Hugging Face es un espejo de GitHub tomado el 2026-12-14 y puede estar desactualizado respecto al repositorio fuente.
- Las cifras de TDP, PUE y factor de red son estimaciones declaradas, no mediciones; el propio autor indica que deben sustituirse por julios medidos de `szl-energy-attest` cuando esten disponibles.
- Los resultados dependen por completo de las entradas que aporte el usuario (horas, utilizacion); no hay validacion de que esas cifras correspondan a uso real.
- El estado no clinico del repositorio figura como UNKNOWN y no se declara una frontera sobre datos de pacientes, PHI ni datos sinteticos; relevante solo si se pretendiera integrar en entornos sanitarios.
- La licencia MIT permite uso comercial y modificacion con atribucion, pero no ofrece garantias; el autor no asume responsabilidad por decisiones tomadas a partir de las estimaciones.
- La integracion con `szl_router` y las referencias a `szl-nemotron` y Kimi Pro son contexto organizativo interno y no implican que esas capacidades esten disponibles en este repositorio.
- No hay idiomas, benchmarks, pipeline ni metricas de rendimiento declaradas en la ficha de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-carbon-pnl
- Repositorio fuente en GitHub: https://github.com/szl-holdings/szl-carbon-pnl
- Commit del espejo: https://github.com/szl-holdings/szl-carbon-pnl/commit/cce9e36d19001e12b71e55b20ad3980c2f88716a
- Repositorio relacionado (capa de medicion): https://github.com/szl-holdings/szl-energy-attest
