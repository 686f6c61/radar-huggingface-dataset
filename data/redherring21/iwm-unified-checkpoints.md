# redherring21/IWM-Unified-Checkpoints

## Resumen

IWM-Unified-Checkpoints es un repositorio de pesos entrenados en PyTorch para el modelo Intuitive World Model (IWM), un modelo de mundo orientado a fisica intuitiva que aprende dinamica de objetos (colisiones, friccion de Coulomb, movimiento lineal) a partir de observaciones. Lo publica el usuario redherring21 en Hugging Face junto con el codigo de replicacion del repositorio GitHub `tqace/EXPHY`, rama `unified-iwm-replication`.

El paquete contiene checkpoints y configuraciones para tres semillas aleatorias independientes (101, 202 y 303), con modulos por etapas: percepcion y movimiento lineal en `shared/`, friccion en `stage_3c_friction/` y modelos de colision, Coulomb y Stage 4 conjunto en cada directorio de semilla. El tamano del repositorio es de 1,0 GB.

Es relevante como material de replicacion reproducible: incluye sumas de comprobacion SHA256, registros de entrenamiento y un pipeline de evaluacion documentado. No es un modelo de lenguaje generalista, sino un modelo de mundo fisico; no se publican datos de arquitectura, parametros ni contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de mundo fisico (world model) en PyTorch; tipo de red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoints de PyTorch (libreria `pytorch`), con `SHA256SUMS.txt` para verificacion |

## Arquitectura y entrenamiento

La model card describe un entrenamiento por etapas del Intuitive World Model: Stage 1 (percepcion), Stage 2 (movimiento lineal), Stage 3c (modulo de friccion, referenciado como Fig. S13) y Stage 4 (modelos de colision, Coulomb y modelo conjunto). El backbone de percepcion y movimiento lineal reside en `shared/` y es comun a las tres semillas; los modulos de Stage 3c y Stage 4 se distribuyen por semilla (`run_seed101/`, `run_seed202/`, `run_seed303/`).

Se entrenaron tres semillas aleatorias independientes para evaluar la variabilidad del proceso, y se incluyen registros de entrenamiento en el repositorio. No se especifican en la informacion disponible el numero de tokens o episodios de entrenamiento, la composicion del dataset, el tipo de red (transformer, CNN, SSM u otro), el uso de RLHF/DPO ni innovaciones tecnicas concretas. Los datos asociados se publican por separado en `redherring21/IWM-Unified-Datasets`.

## Capacidades

- Prediccion de dinamica fisica intuitiva: movimiento lineal (Stage 2), friccion (Stage 3c), colisiones y friccion de Coulomb (Stage 4).
- Modelo conjunto de Stage 4 que combina colision y Coulomb.
- Checkpoints de trayectoria asociados a la Fig. 3a del trabajo de referencia.
- Evaluacion reproducible en pipeline por etapas mediante `scripts/run_unified_iwm_pipeline.py`.
- Replicacion multi-semilla (101, 202, 303) para analisis de varianza.
- No disponible: generacion de texto, codigo, matematicas, vision general, tool calling, agentes, multilingue, modo thinking, audio.

## Casos de uso

- Replicacion de experimentos de fisica intuitiva: ejecutar el pipeline `run_unified_iwm_pipeline.py --stage eval --seeds 101 202 303` para reproducir las metricas publicadas y verificar la coherencia entre semillas.
- Estudio de variabilidad entre semillas: comparar los modelos de colision y Coulomb de las semillas 101, 202 y 303 para cuantificar la sensibilidad del entrenamiento a la inicializacion.
- Evaluacion aislada de modulos: cargar `stage_3c_friction/` para analizar exclusivamente la prediccion de friccion sin el resto del pipeline.
- Analisis de trayectorias: usar los checkpoints de trayectoria de la Fig. 3a para estudiar la precision de prediccion a lo largo del tiempo.
- Integracion en simuladores de robotica o fisica: emplear el modelo como predictor de dinamica dentro de un bucle de planificacion o de simulacion de contacto.
- Docencia e investigacion en modelos de mundo: material de partida con licencia MIT y checksums para cursos o trabajos que necesiten un modelo fisico reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (no se indican parametros ni precision de los checkpoints).
- GPU recomendadas: no disponible; el pipeline de evaluacion acepta el argumento `--gpus`.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante el script de PyTorch del repositorio `tqace/EXPHY`; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio de checkpoints ocupa 1,0 GB.

## Comparativa con modelos similares

No disponible: no se han proporcionado modelos comparables en la informacion.

## Limitaciones y advertencias

- Es un modelo de mundo fisico, no un modelo de lenguaje: no genera texto ni codigo y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- No se documentan la arquitectura, el numero de parametros ni el dominio exacto de los datos de entrenamiento, lo que dificulta juzgar su generalizacion fuera de las tareas de fisica evaluadas.
- Riesgo de alucinacion en el sentido de predicciones fisicas plausibles pero incorrectas fuera de la distribucion de entrenamiento; no hay datos publicados de error.
- No se especifican sesgos ni limitaciones de idioma (los idiomas figuran como no disponibles).
- La licencia MIT permite uso comercial, pero la ausencia de especificaciones tecnicas obliga a revisar el codigo del repositorio antes de llevarlo a produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validacion independiente.
- Conviene verificar la integridad de los pesos con `SHA256SUMS.txt` antes de usarlos.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/redherring21/IWM-Unified-Checkpoints
- Hugging Face (datasets): https://huggingface.co/datasets/redherring21/IWM-Unified-Datasets
- Repositorio de codigo: https://github.com/tqace/EXPHY/tree/unified-iwm-replication
