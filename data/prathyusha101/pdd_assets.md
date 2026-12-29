# Prathyusha101/pdd_assets

## Resumen

`Prathyusha101/pdd_assets` es un repositorio de Hugging Face publicado por el usuario Prathyusha101 el 29 de diciembre de 2026 que, segun su model card, no contiene un modelo de lenguaje entrenado sino los artefactos auxiliares necesarios para ejecutar un flujo de triaje de checkpoints asociado a un proyecto denominado PDD (aparentemente planificacion de conduccion autonoma sobre el simulador CARLA, con escenarios Town12).

La model card describe tres entradas externas obligatorias (`PSM_WAYPOINT_ROOT`, `PSM_RAW_ROOT` y `PSM_TOWN12_MAP`) con rutas de cluster originales, asi como la estructura esperada de los ficheros de datos: grabaciones `carla_pdd` en Parquet, ficheros `boxes/*.json.gz` y `metric_info.json`, y un mapa OpenDRIVE `Town12.xodr` con un SHA-256 concreto. Tambien documenta los sidecars (`run_settings.json`, `split.json`, `map.json`) que deben acompanar a cada checkpoint `.pt` para que el script `midi_triage.sh` y `triage_checkpoints.py` funcionen.

Es relevante ahora porque documenta las dependencias no portables de un pipeline de evaluacion: sin esas rutas o copias de los datos, el triaje de checkpoints no puede reproducirse. El repositorio no incluye pesos de un modelo generativo, ni arquitectura, ni datos de entrenamiento en el sentido habitual de una ficha de LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene checkpoints `.pt` y utilidades de triaje, no se describe arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch) segun la model card; sidecars en JSON |
| Entradas externas requeridas | `PSM_WAYPOINT_ROOT`, `PSM_RAW_ROOT`, `PSM_TOWN12_MAP` |
| Horizonte temporal | `horizon_s=4` |
| Modo conjunto futuro | `joint_future=True` |
| Split de evaluacion | `splits/pdd_human_5driver_eval_seed20261202.json` |
| SHA-256 del mapa Town12 | `26fa53d4902ac3397d35f948969f0c77c1bf023755ede2c67edf00bef817151f` |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La informacion disponible no describe arquitectura de red, tamano de parametros, regimen de entrenamiento ni proceso de alineacion. Lo que si se detalla es el contrato de datos del pipeline de evaluacion: `midi_triage.sh` y `src/psm_flow_planner_experiments/triage_checkpoints.py` requieren tres entradas externas. `PSM_WAYPOINT_ROOT` debe contener `train/*/data.parquet` y `val/*/data.parquet` con grabaciones `carla_pdd`; `PSM_RAW_ROOT` debe contener `<driver>/data/<scenario>/boxes/*.json.gz` y `<driver>/data/<scenario>/metric/metric_info.json`; y `PSM_TOWN12_MAP` debe apuntar al mapa OpenDRIVE `Town12.xodr` de CARLA con hash SHA-256 verificado.

Cada checkpoint `.pt` almacena su semilla, `horizon_s=4`, `joint_future=True`, `map_sha256` y `split_sha256`. El script de triaje espera junto a cada checkpoint los sidecars `run_settings.json`, `split.json` y `map.json`. El split efectivo proviene de `splits/pdd_human_5driver_eval_seed20261202.json`. Al reconstruir los sidecars hay que garantizar que los bytes de `split.json` producen el `split_sha256` del checkpoint y que las rutas apuntan a ubicaciones visibles en la maquina donde se ejecuta el triaje.

## Capacidades

- Triaje y evaluacion de checkpoints `.pt` de un pipeline de planificacion de conduccion (PDD) mediante `midi_triage.sh` y `triage_checkpoints.py`.
- Verificacion de integridad de datos mediante hash SHA-256 del mapa Town12 y `split_sha256` de los checkpoints.
- Lectura de grabaciones CARLA PDD en Parquet (`carla_pdd`).
- Procesamiento de observaciones en `boxes/*.json.gz` y metricas en `metric_info.json`.
- Reconstruccion de sidecars (`run_settings.json`, `split.json`, `map.json`) a partir de los metadatos embebidos en los checkpoints.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling, agentes, multilingue ni modo thinking.

## Casos de uso

- Reproduccion de evaluaciones de checkpoints: montar o copiar `PSM_WAYPOINT_ROOT`, `PSM_RAW_ROOT` y `PSM_TOWN12_MAP` para que el triaje produzca resultados comparables a las ejecuciones originales en cluster.
- Auditoria de integridad de un checkpoint: comprobar que el `map_sha256` y el `split_sha256` almacenados coinciden con el mapa Town12 y con `splits/pdd_human_5driver_eval_seed20261202.json` antes de aceptar metricas.
- Reconstruccion de sidecars tras mover checkpoints: generar `run_settings.json`, `split.json` y `map.json` con rutas validas en la nueva maquina y verificar que el hash de `split.json` coincide con el checkpoint.
- Migracion de entorno de evaluacion (por ejemplo, de un cluster con rutas `/datastor1` y `/datastor2` a una maquina GB200): sustituir las rutas por copias locales o URLs de descarga de los tres inputs.
- Depuracion de fallos de triaje: aislar si el fallo proviene de la ausencia de `data.parquet`, de `boxes/*.json.gz`, de `metric_info.json` o de un `Town12.xodr` con hash incorrecto.
- Control de versiones de datos de evaluacion: fijar un split concreto mediante su semilla (`seed20261202`) y su hash para garantizar comparabilidad entre ejecuciones.
- Documentacion de dependencias para terceros: usar la tabla de entradas externas de la model card como checklist de provisionamiento de datos antes de lanzar `midi_triage.sh`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la informacion no describe el modelo ni sus checkpoints en terminos de parametros o memoria.
- GPU recomendadas: no disponibles; la model card menciona un entorno cluster GB200 como posible destino de ejecucion, sin especificar requisitos.
- Ejecucion en GPU de consumo: no disponible.
- Opciones de despliegue: scripts propios (`midi_triage.sh`, `src/psm_flow_planner_experiments/triage_checkpoints.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Requisitos de almacenamiento y rutas: acceso a `PSM_WAYPOINT_ROOT`, `PSM_RAW_ROOT` y `PSM_TOWN12_MAP`, con copias o URLs de descarga si los montajes originales no estan disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no describe un modelo de lenguaje ni un modelo generativo comparable; contiene artefactos y utilidades de un pipeline de evaluacion de planificadores de conduccion.

## Limitaciones y advertencias

- El repositorio no es un modelo: no se debe esperar inferencia generativa ni capacidades tipo LLM.
- Dependencia fuerte de rutas de cluster no portables (`/datastor1/piti/TRI/PDD_midi_waypoints`, `/datastor1/piti/TRI/PDD_git`, `/datastor2/piti/TRI/maps/Town12.xodr`); sin copias o URLs, el triaje no es ejecutable en otra maquina.
- El mapa `Town12.xodr` debe coincidir exactamente con el SHA-256 indicado; un mapa distinto invalida la comparabilidad.
- Los sidecars deben reconstruirse con cuidado: si los bytes de `split.json` no producen el `split_sha256` del checkpoint, el triaje fallara o producira resultados inconsistentes.
- Licencia no disponible: no puede asumirse uso comercial.
- No se dispone de informacion sobre sesgos, alucinacion o rendimiento del sistema subyacente.
- Datos de procedencia y composicion del dataset no disponibles (solo se indica que son grabaciones `carla_pdd` y datos de 5 drivers en el split de evaluacion).

## Enlaces

- [Hugging Face - Prathyusha101/pdd_assets](https://huggingface.co/Prathyusha101/pdd_assets)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
