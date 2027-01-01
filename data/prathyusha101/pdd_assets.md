# Prathyusha101/pdd_assets

## Resumen

`Prathyusha101/pdd_assets` es un repositorio de Hugging Face publicado por el usuario Prathyusha101 que no contiene un modelo de lenguaje en sentido estricto, sino un paquete de datos y artefactos auxiliares para una tarea de triage de checkpoints asociada a Town12, un entorno de simulación de conducción autónoma. El repositorio ocupa 1,6 GB e incluye dos archivos comprimidos, `waypoints.tar` y `raw.tar`, que al extraerse generan parquets de waypoints, cajas de actores («actor boxes») y telemetría de métricas.

La model card indica que la configuración requiere, además de los datos extraídos, un mapa OpenDRIVE (`Town12.xodr`) con hash SHA-256 `26fa53d4902ac3397d35f948969f0c77c1bf023755ede2c67edf00bef817151f`, tres archivos sidecar por checkpoint (`run_settings.json`, `split.json` y `map.json`) y un manifiesto de split descargable para recrear y verificar el split efectivo. Es relevante ahora por su carácter instrumentado: los hashes y la verificación de splits apuntan a un flujo reproducible de evaluación de checkpoints de planificación en conducción autónoma, aunque la información disponible no describe ningún modelo entrenado ni pesos utilizables.

No se dispone de información sobre arquitectura de red, tamaño de modelo, longitud de contexto, idiomas o licencia. La única referencia técnica a la librería es `pytorch`, y el pipeline no está declarado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de artefactos de datos, no se declara arquitectura de modelo) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No se incluyen pesos de modelo; el contenido son archivos `waypoints.tar` y `raw.tar` con parquets y mapas OpenDRIVE |

## Arquitectura y entrenamiento

No hay información sobre arquitectura de red ni proceso de entrenamiento en los datos proporcionados. El repositorio se presenta como un conjunto de activos (`pdd_assets`) destinado a flush de triage de checkpoints sobre Town12: waypoints en formato parquet, cajas de actores y telemetría de métricas. Linea de librería declarada: `pytorch`.

La model card describe un procedimiento operativo, no de entrenamiento: extraer ambos archivos en un mismo directorio, definir las variables de entorno `PSM_WAYPOINT_ROOT`, `PSM_RAW_ROOT` y `PSM_TOWN12_MAP`, y preparar por checkpoint los sidecars `run_settings.json`, `split.json` y `map.json`, verificando el split efectivo frente al manifiesto descargable y el hash del mapa.

## Capacidades

- Empaquetado y distribución de waypoints en parquet para evaluación de planificación de trayectorias en simulador.
- Suministro de cajas de actores («actor boxes») y telemetría de métricas para triage de checkpoints.
- Verificación de integridad mediante hash SHA-256 del mapa `Town12.xodr`.
- Recreación y verificación de splits mediante manifiesto de split descargable.
- Integración con checkpoints que consumen sidecars JSON (`run_settings.json`, `split.json`, `map.json`).
- No se documentan capacidades de generación de texto, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Triage automatizado de checkpoints de planificación: utilizar los parquets de waypoints y la telemetría para puntuar y ordenar checkpoints de conducción en Town12 y decidir qué ejecuciones merecen inspección manual.
- Evaluación reproducible de splits: reconstruir el split efectivo con el manifiesto descargable y comprobar su hash antes de ejecutar métricas, para evitar comparaciones sesgadas entre checkpoints.
- Investigación en planificación de movimiento: emplear las cajas de actores y los waypoints como referencia para analizar desviaciones, colisiones y comportamiento en escenarios concretos del mapa Town12.
- Validación de integridad de entornos de simulación: usar el SHA-256 del archivo OpenDRIVE para asegurar que todos los experimentos se ejecutan contra la misma versión del mapa.
- Construcción de conjuntos de evaluación derivados: transformar los parquet en métricas propias (desviación lateral, error de waypoint, cumplimiento de consignas) para pipelines internos de investigación.
- Archivado de artefactos de experimentación: almacenar junto a los checkpoints los datos de entrada y los sidecars para reproducir exactamente un triage posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio no contiene un modelo inferible, por lo que no aplica VRAM de inferencia de pesos; se requiere espacio en disco para 1,6 GB de archivos comprimidos, más el espacio descomprimido de `waypoints.tar`, `raw.tar` y el mapa `Town12.xodr`.
- No se especifican GPU recomendadas ni requisito de acelerador en la información disponible.
- Opciones de despliegue: no aplica (no es un modelo servible con vLLM, llama.cpp, Ollama ni TGI); el flujo documentado es extracción local de tar y configuración de variables de entorno.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se describen modelos comparables de la misma categoría ni referencias a repositorios equivalentes.

## Limitaciones y advertencias

- La información disponible no identifica arquitectura, parametros ni función de un modelo entrenado; el repositorio es un paquete de datos y sidecars.
- Licencia no declarada: no puede asumirse uso comercial de los datos ni de los artefactos.
- El contenido incluye un mapa `Town12.xodr` cuya procedencia no se detalla; los términos de uso de mapas y escenarios de simulador pueden restringir su redistribución.
- La model card fija un procedimiento concreto de extracción y variables de entorno; desviarse de él puede invalidar la verificación del split efectivo.
- El hash del mapa debe comprobarse antes de ejecutar métricas: una versión distinta de `Town12.xodr` invalida la comparabilidad de los resultados.
- No hay información sobre sesgos, alucinación ni cobertura de idiomas porque no se trata de un modelo generativo de lenguaje.
- No se documentan métricas de referencia ni resultados esperados, por lo que no existe linea base publicada contra la que validar un triage.

## Enlaces

- Hugging Face: https://huggingface.co/Prathyusha101/pdd_assets
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
