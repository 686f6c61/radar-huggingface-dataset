# openadmet/fxr-tabpfn-monroe-v1

## Resumen

`openadmet/fxr-tabpfn-monroe-v1` es un modelo predictivo de quimioinformática desarrollado por OpenADMET, una organización centrada en herramientas abiertas para el descubrimiento de fármacos. El modelo predice el valor pEC50 (potencia) de compuestos frente al receptor farnesoide X (FXR, identificador ChEMBL2047), un target nuclear relevante en enfermedades metabólicas y hepáticas como la colestasis y la esteatohepatitis no alcohólica.

No se trata de un modelo de lenguaje: es un pipeline de regresión tabular que combina embeddings de un modelo fundacional químico (Monroe, 720 features) con un regresor TabPFN v3.5, un transformer preentrenado para inferencia tabular bayesiana en contexto. Los datos de entrenamiento provienen de ChEMBL37, agregados por OpenADMET en su catálogo de datos abiertos.

Su relevancia radica en que demuestra un flujo reproducible y de código abierto (Apache 2.0) para construir modelos QSAR específicos de target con muy pocos datos, usando un split por scaffolds de Bemis-Murcko para evitar fugas de información. El repositorio ocupa 1,3 GB y está pensado para ejecutarse con el framework `openadmet-models` (Anvil), en local o vía Docker.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresor TabPFN v3.5 (transformer de inferencia tabular en contexto) sobre embeddings del modelo fundacional Monroe (720 features) |
| Parámetros totales | no disponible (los pesos corresponden a TabPFN v3.5, `tabpfn-v3.5-20260909`) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; límite de 500 features en pretraining de TabPFN, superado con `ignore_pretraining_limits: true`) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (metadatos y documentación); la entrada son cadenas SMILES |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 1,3 GB gestionado con Git LFS; artefactos del framework Anvil) |

## Arquitectura y entrenamiento

El modelo es un pipeline de dos etapas. Primero, cada compuesto se representa mediante `MonroeFeaturizer`, que genera 720 features a partir de embeddings de un modelo fundacional químico (Monroe). Después, esas features se introducen en un `TabPFNRegressorModel` con pesos TabPFN v3.5, que realiza regresión bayesiana en contexto sin necesidad de un ajuste de parámetros clásico. Dado que 720 features superan el límite de 500 del preentrenamiento de TabPFN, se activa la opción `ignore_pretraining_limits: true`.

El target es `pchembl_value_mean`, la media por compuesto de los valores pEC50 de los registros EC50 de ChEMBL37, obtenidos del catálogo de datos de OpenADMET. La partición train/test usa `ClusterSplitter` con scaffolds de Bemis-Murcko y semilla 42, lo que agrupa compuestos por esqueleto molecular para evaluar la generalización a quimiotipos nuevos. El entrenamiento se realizó con `openadmet-models` (commit `052a750`) mediante la herramienta `openadmet anvil`. No se documenta el número exacto de compuestos de entrenamiento ni si hubo ajuste fino adicional sobre TabPFN.

## Capacidades

- Predicción de pEC50 frente a FXR a partir de SMILES canónicos.
- Regresión tabular en contexto sin reentrenamiento de los pesos de TabPFN.
- Representación molecular mediante embeddings fundacionales (Monroe, 720 dimensiones).
- Ejecución en CPU o GPU mediante el framework `openadmet-models`.
- Salida en CSV con columnas de predicción (`OADMET_PRED_*`) y de desviación estándar (`OADMET_STD_*`), esta última vacía salvo que se entrene un ensemble.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un modelo predictivo de una sola tarea.

## Casos de uso

- Filtrado virtual de librerías químicas: procesar un deck de compuestos (por ejemplo, el subconjunto ZINC de 10 000 SMILES incluido en el repo) y priorizar los candidatos con mayor pEC50 predicho antes de sintetizarlos.
- Priorización en hit-to-lead: ordenar los hits de un cribado primario frente a FXR según la potencia estimada, reduciendo el número de ensayos EC50 necesarios.
- Diseño de análogos: evaluar variantes estructurales de un compuesto líder y estimar cómo afecta cada modificación al pEC50 antes de recurrir a la química médica experimental.
- Enriquecimiento de datasets internos: complementar datos propios de FXR con predicciones para compuestos sin ensayar, siempre con validación experimental posterior.
- Reproducción metodológica: servir como referencia de pipeline QSAR abierto (featurizer fundacional + TabPFN + split por scaffolds) para otros targets.
- Docencia y formación: ilustrar en cursos de quimioinformática el flujo completo desde SMILES hasta predicción con Docker y el CLI de OpenADMET.
- Benchmarking interno: comparar nuevas representaciones moleculares o regresores contra esta línea base en el mismo split de Bemis-Murcko.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de test (R², RMSE, MAE, Spearman) ni comparaciones cuantitativas con otras líneas base.

## Requisitos de hardware

- VRAM estimada: no disponible. El repo pesa 1,3 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo; el consumo exacto depende del backend de TabPFN y de Monroe.
- GPU recomendadas: cualquier GPU con CUDA compatible; no se especifican modelos concretos. Para lotes grandes se recomienda una GPU dedicada, pero el flujo de ejemplo está pensado para CPU.
- GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más, aunque el dato no está confirmado en la documentación.
- Despliegue: framework `openadmet-models` (Anvil) en entorno conda (`openadmet-models.yaml` para CPU, `openadmet-models-gpu.yaml` para GPU) o imagen Docker `ghcr.io/openadmet/openadmet-models:main`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Target | Features | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fxr-tabpfn-monroe-v1 | TabPFN v3.5 + Monroe | FXR (ChEMBL2047) | 720 | Apache 2.0 | Hugging Face |
| Otros modelos OpenADMET | Pipelines Anvil con distintos featurizers/regresores | Distintos targets | Variable | Apache 2.0 (según repo) | Hugging Face / GitHub |
| Modelos QSAR clásicos (p. ej. Random Forest + Morgan) | Regresión supervisada | Específico por target | 2048 bits típicos | Variable | No disponible como referencia concreta |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo target (FXR); no es reutilizable para otras dianas sin reentrenar el pipeline.
- Las predicciones son estimaciones in silico y requieren validación experimental; el riesgo de error aumenta fuera del dominio químico cubierto por ChEMBL37.
- El split por scaffolds de Bemis-Murcko evalúa generalización a esqueletos nuevos, pero no se publican métricas que permitan juzgar la fiabilidad real.
- La desviación estándar de las predicciones solo está disponible si se entrena un ensemble; por defecto la columna `OADMET_STD` queda vacía.
- Dependencia de la reproducibilidad de Monroe y TabPFN v3.5: cambios de versión en estas dependencias pueden alterar los resultados.
- La superación del límite de 500 features de TabPFN (`ignore_pretraining_limits: true`) es una decisión del autor no validada de forma independiente.
- Idioma de documentación en inglés; la entrada debe ser SMILES canónicos en el formato esperado (`OPENADMET_CANONICAL_SMILES`).
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía alguna sobre el rendimiento en producción.
- Sesgos conocidos: no documentados; cabe esperar el sesgo de cobertura de ChEMBL (sobrerrepresentación de ciertos quimiotipos y de datos publicados).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openadmet/fxr-tabpfn-monroe-v1
- Repositorio OpenADMET data-catalogs: https://github.com/OpenADMET/data-catalogs
- Repositorio openadmet-models: https://github.com/OpenADMET/openadmet-models
- Documentación de instalación: https://docs.openadmet.org/en/latest/installation.html
- Documentación de demos (ensembles y uncertainty): https://demos.openadmet.org/en/latest/demos/04_Ensemble_Model_Training/04_Ensemble_Model_Training_Active_Learning.html
- Imagen Docker: ghcr.io/openadmet/openadmet-models:main
- Datos de ejemplo (ZINC 10K): https://raw.githubusercontent.com/PatWalters/datafiles/refs/heads/main/zinc_10K.smi
