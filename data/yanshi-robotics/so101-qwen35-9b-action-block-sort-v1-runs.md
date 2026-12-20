# yanshi-robotics/so101-qwen35-9b-action-block-sort-v1-runs

## Resumen

`so101-qwen35-9b-action-block-sort-v1-runs` es un repositorio de artefactos intermedios publicado por `yanshi-robotics` para el experimento canonico `RUA-ActionBlock-Sorting-V1-2026-12-21`, orientado a robotica y embodied AI sobre el brazo SO-101. No contiene un modelo entrenado listo para usar, sino checkpoints intermedios, ficheros de estado del entrenamiento (`stage_status.json`, `heartbeat.json`), curvas de desarrollo (dev U-curves) y un paquete de ejecucion saneado para Google Colab (`colab_code_bundle.tar.gz`, 115911 bytes, SHA-256 `ff414c9f65c4893c7946ea8afeb70ef1ce875c92f1e03bbc650268e284f78bba`).

El backbone fijado del experimento es `Qwen/Qwen3.5-9B` bajo licencia Apache-2.0, afinado sobre el dataset estandar `yanshi-robotics/so101-snack-sorting-action-blocks-v1@v1.0.0`. La tarea objetivo es la clasificacion y ordenacion de bloques de accion (action-block sorting) en un entorno de robotica de mesa.

Su relevancia es de trazabilidad y reproducibilidad: permite auditar el progreso del fine-tuning de un VLA (vision-language-action) basado en un LLM de 9B antes de la publicacion del release final en `yanshi-robotics/so101-qwen35-9b-action-block-sort-v1`. El tamano del repositorio es de 0.0 GB, lo que indica que los artefactos pesados no estan alojados aqui.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (fine-tuning sobre el backbone Qwen/Qwen3.5-9B; arquitectura del backbone no detallada en la informacion) |
| Parametros totales | No disponible (el backbone Qwen3.5-9B sugiere ~9B, no confirmado en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (modelo); el code bundle se distribuye bajo MITNC-1.0 |
| Formato de pesos | No disponible (el repo contiene checkpoints intermedios y JSON de estado, sin pesos publicados) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del backbone `Qwen/Qwen3.5-9B` ni del cabezal de accion empleado para el control del brazo SO-101. Lo que si se explicita es el pipeline de entrenamiento: un fine-tuning del backbone Qwen3.5-9B sobre el dataset `so101-snack-sorting-action-blocks-v1@v1.0.0`, con seguimiento mediante `stage_status.json` (estado por etapa), `heartbeat.json` (latido del proceso de entrenamiento) y curvas de desarrollo (dev U-curves) que permiten detectar sobreajuste o divergencia entre etapas.

No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). El paquete `colab_code_bundle.tar.gz` esta saneado y se distribuye bajo MITNC-1.0, presumiblemente para reproducir la ejecucion en Colab sin exponer rutas o credenciales internas.

## Capacidades

- El repositorio no publica un modelo inferible: contiene checkpoints intermedios y metadatos de entrenamiento, no pesos finales.
- La tarea objetivo del experimento es la ordenacion de bloques de accion (action-block sorting) con el brazo robotico SO-101, lo que implica percepcion visual y generacion de acciones de control.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo thinking en esta ficha.
- No se documentan capacidades multilingues ni de vision/audio mas alla de lo implicito en un pipeline VLA.
- El backbone Qwen3.5-9B subyacente podria aportar capacidades de lenguaje y razonamiento, pero no se detallan en la informacion disponible.

## Casos de uso

- Reproduccion de experimentos de robotica: el paquete `colab_code_bundle.tar.gz` permite relanzar el entrenamiento `RUA-ActionBlock-Sorting-V1-2026-12-21` en Google Colab con el dataset estandar fijado, facilitando la replicacion por terceros.
- Auditoria de fine-tuning: los ficheros `stage_status.json` y `heartbeat.json` permiten monitorizar el estado de cada etapa y detectar procesos interrumpidos en pipelines de entrenamiento largos.
- Analisis de curvas de desarrollo: las dev U-curves permiten estudiar el comportamiento del modelo por etapa y elegir el checkpoint intermedio optimo antes de la publicacion final.
- Integracion en pipelines de investigacion VLA: sirve como referencia de configuracion (backbone, dataset, versionado) para experimentos similares de embodied AI sobre SO-101.
- Control de calidad de releases: al separar los runs intermedios del release final (`so101-qwen35-9b-action-block-sort-v1`), se facilita la comparacion entre checkpoints antes de promover uno a produccion.
- Trazabilidad de licencias: el repositorio documenta explicitamente la licencia Apache-2.0 del backbone y la MITNC-1.0 del code bundle, util en revisiones de cumplimiento de proyectos de robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no publica pesos; el backbone Qwen3.5-9B requeriria, en estimacion habitual, entre 18 y 20 GB en FP16, pero no se confirma en la informacion).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.
- Para reproducir el entrenamiento en Colab, se requiere el entorno que describe el code bundle, sin especificaciones de GPU detalladas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `so101-qwen35-9b-action-block-sort-v1-runs` (este repo) | No disponible (backbone ~9B) | No disponible | No disponible (sin benchmarks) | Apache-2.0 (modelo), MITNC-1.0 (code bundle) | Publico en HF, 0 descargas |
| `Qwen/Qwen3.5-9B` (backbone) | ~9B (segun nombre) | No disponible | No disponible en esta ficha | Apache-2.0 | Publico en HF |
| `yanshi-robotics/so101-qwen35-9b-action-block-sort-v1` (release final) | No disponible | No disponible | No disponible | No disponible en esta ficha | Referenciado, no verificado |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria (VLA sobre SO-101).

## Limitaciones y advertencias

- El repositorio no contiene un modelo listo para inferencia: solo checkpoints intermedios y metadatos, por lo que no debe tratarse como un modelo desplegable.
- El tamano del repo es 0.0 GB, lo que sugiere que los pesos no estan incluidos; cualquier uso requiere descargar el backbone y reproducir el entrenamiento.
- No hay benchmarks publicados, por lo que no se puede evaluar el rendimiento real del fine-tuning.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto o idioma.
- La licencia Apache-2.0 permite uso comercial del modelo, pero el code bundle tiene licencia MITNC-1.0, cuyos terminos no se detallan en la informacion; conviene revisarlos antes de reutilizar el codigo.
- El experimento esta fechado en 2026-12-21 y el repo se creo el 2026-12-20; se trata de material muy reciente y posiblemente en evolucion.
- La busqueda web no devolvio informacion relevante sobre este repositorio ni sobre el proyecto; el unico resultado encontrado (bestdapps.com sobre MetaGovernance) no guarda relacion con el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yanshi-robotics/so101-qwen35-9b-action-block-sort-v1-runs
- Backbone: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset estandar: https://huggingface.co/datasets/yanshi-robotics/so101-snack-sorting-action-blocks-v1
- Release final referenciado: https://huggingface.co/yanshi-robotics/so101-qwen35-9b-action-block-sort-v1
- Resultado de busqueda web (no relacionado con el modelo): https://bestdapps.com/blogs/news/the-overlooked-importance-of-metagovernance-in-enhancing-decentralized-autonomous-organizations-unlocking-new-governance-paradigms-in-the-blockchain-ecosystem
