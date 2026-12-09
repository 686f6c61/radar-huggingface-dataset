# openadmet/lxr-tabpfn-monroe-v1

## Resumen

lxr-tabpfn-monroe-v1 es un modelo predictivo de quimioinformática desarrollado por OpenADMET, una organización centrada en herramientas abiertas para el descubrimiento de fármacos. El modelo estima la potencia de unión (pEC50) de compuestos químicos frente al receptor X hepático alfa (LXRα, identificador ChEMBL2808), un objetivo terapéutico relevante en el estudio de enfermedades metabólicas y del metabolismo lipídico.

Técnicamente no se trata de un modelo de lenguaje, sino de un pipeline de regresión tabular: combina embeddings de la química de compuestos generados por el modelo fundacional Monroe (720 características por molécula) con un regresor TabPFN v3.5, un transformer preentrenado para inferencia tabular de tipo prior-fitted. El resultado es un modelo específico de tarea, entrenado sobre datos agregados de EC50 de ChEMBL37, que predice un valor continuo de pEC50 a partir de la estructura molecular expresada como SMILES.

Su relevancia radica en que demuestra un flujo de trabajo reproducible y abierto (licencia Apache 2.0) para modelado de propiedades farmacológicas con pocos datos, usando pesos preentrenados de TabPFN y un featurizador de química fundacional. El repositorio ocupa 1,1 GB y está pensado para ejecutarse mediante el framework `openadmet-models` (Anvil), con soporte de CPU y GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresión tabular con TabPFN v3.5 (transformer prior-fitted) sobre embeddings Monroe |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 720 características) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (etiquetas de la model card; la tarea es numérica) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repo de 1,1 GB gestionado con git lfs) |

## Arquitectura y entrenamiento

El modelo es un regresor TabPFN (`TabPFNRegressorModel`) con pesos de TabPFN v3.5 (`tabpfn-v3.5-20260909`, versión por defecto de `tabpfn` 9.2.0). TabPFN es un transformer preentrenado con un prior sintético de tareas tabulares que realiza inferencia bayesiana aproximada en un solo paso, sin necesidad de ajuste de hiperparámetros. Se activa la opción `ignore_pretraining_limits: true` porque las 720 características de entrada superan el límite de 500 del preentrenamiento de TabPFN.

Las características provienen del featurizador `MonroeFeaturizer`, que genera embeddings de modelo fundacional químico (720 dimensiones por compuesto). El objetivo es `pchembl_value_mean`: la media por compuesto de los valores pChEMBL sobre registros de EC50 de ChEMBL37, agregados en los data-catalogs de OpenADMET. La partición de datos usa `ClusterSplitter` con scaffolds de Bemis-Murcko y semilla aleatoria 42, un esquema de validación estándar en quimioinformática para evitar fuga de información entre compuestos estructuralmente similares. El entrenamiento se realizó con `openadmet-models` en el commit `052a750` mediante la herramienta `openadmet anvil`. No se especifican en la información disponible el número de compuestos de entrenamiento ni detalles de composición del dataset.

## Capacidades

- Predicción de pEC50 (potencia de unión) para compuestos frente a LXRα a partir de SMILES.
- Featurización automática de moléculas mediante embeddings Monroe de 720 dimensiones.
- Regresión tabular con incertidumbre opcional: la desviación estándar solo se estima si se entrena un ensemble de modelos.
- Ejecución en CPU o GPU mediante el framework `openadmet-models` (Anvil).
- Despliegue reproducible mediante Docker (imagen `ghcr.io/openadmet/openadmet-models:main`).
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un modelo de regresión numérica específico de tarea.
- Capacidades multilingües: no aplica; la entrada es estructural (SMILES) y la salida numérica.

## Casos de uso

- Filtrado virtual de librerías químicas: dado un fichero de SMILES (por ejemplo, un deck ZINC de 10 000 compuestos), el modelo predice pEC50 para LXRα y permite priorizar compuestos con mayor probabilidad de actividad antes de ensayos experimentales.
- Enriquecimiento de cribados high-throughput: se puede aplicar sobre los resultados de un cribado primario para estimar la potencia de los hits y decidir qué compuestos pasar a curvas de dosis-respuesta.
- Modelado de relaciones estructura-actividad (SAR) tempranas: al predecir sobre análogos de una serie química, permite identificar tendencias de potencia y guiar el diseño de la siguiente iteración.
- Priorización en drug discovery de enfermedades metabólicas: LXRα es un objetivo en metabolismo lipídico; el modelo ayuda a seleccionar candidatos con perfil de potencia adecuado antes de estudios in vitro.
- Construcción de ensembles con incertidumbre: entrenando varias semillas o particiones se obtienen estimaciones de desviación estándar que permiten descartar predicciones de baja confianza en pipelines de selección.
- Integración en flujos de aprendizaje activo: el modelo puede incorporarse a ciclos de diseño-make-test-analyze, prediciendo compuestos nuevos y seleccionando los más informativos para el siguiente ensayo.
- Reproducibilidad y benchmarking metodológico: sirve como referencia abierta para comparar featurizadores (Monroe frente a descriptores clásicos) y regresores (TabPFN frente a gradient boosting) en tareas de quimioinformática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repo pesa 1,1 GB y la inferencia TabPFN sobre 720 características es ligera comparada con modelos de lenguaje.
- GPU recomendadas: no se especifican modelos concretos; el framework soporta aceleración CUDA (`--accelerator gpu`) y también ejecución en CPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del artefacto y la naturaleza tabular del modelo, aunque no hay cifras oficiales.
- Opciones de despliegue: `openadmet predict` (CLI del framework Anvil), entorno conda `openadmet-models` (CPU o GPU) y contenedor Docker `ghcr.io/openadmet/openadmet-models:main`.
- Latencia y throughput: no disponibles. El ejemplo de la model card ejecuta la inferencia en CPU sobre un subconjunto de un deck ZINC de 10 000 compuestos.

## Comparativa con modelos similares

| Modelo | Tipo | Objetivo | Featurizador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lxr-tabpfn-monroe-v1 | TabPFN v3.5 + embeddings Monroe | LXRα pEC50 | Monroe (720 dims) | Apache 2.0 | Hugging Face |
| Modelos ADMET de OpenADMET (otros endpoints) | Pipelines Anvil similares | Varios endpoints ADMET | Variable | Apache 2.0 | Hugging Face (organización openadmet) |
| Regresores clásicos (Random Forest, XGBoost) sobre descriptores RDKit | ML supervisado | Cualquier endpoint | Descriptores RDKit | Variable | Librerías estándar |
| Modelos fundacionales químicos (p. ej. ChemBERTa, MolFormer) | Transformer químico | Embeddings / fine-tuning | Propios | Variable | Hugging Face |

Comparativa detallada de rendimiento: no disponible, ya que no se han publicado métricas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de un único objetivo (LXRα) y un único endpoint (pEC50); no es generalizable a otras dianas sin reentrenamiento.
- La incertidumbre no está calibrada de serie: las columnas `OADMET_STD` aparecen vacías salvo que se entrene un ensemble.
- Se activa `ignore_pretraining_limits`, lo que implica operar fuera del régimen para el que TabPFN fue preentrenado (720 frente a 500 características); el comportamiento puede degradarse en distribuciones alejadas del entrenamiento.
- La agregación de EC50 en un único valor medio por compuesto puede ocultar variabilidad entre ensayos y fuentes.
- Riesgo de extrapolación: compuestos fuera del espacio químico cubierto por ChEMBL37 y por los scaffolds de entrenamiento pueden recibir predicciones poco fiables.
- Idioma: la model card está en inglés y la tarea no es lingüística; no aplica soporte multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía alguna sobre el rendimiento predictivo en producción.
- Requiere `git lfs` para descargar los pesos y el framework `openadmet-models` para un uso completo; no se documenta una API de inferencia directa sin dicho framework.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openadmet/lxr-tabpfn-monroe-v1
- Repositorio openadmet-models: https://github.com/OpenADMET/openadmet-models
- Data-catalogs de OpenADMET: https://github.com/OpenADMET/data-catalogs
- Documentación de instalación: https://docs.openadmet.org/en/latest/installation.html
- Demo de entrenamiento de ensembles: https://demos.openadmet.org/en/latest/demos/04_Ensemble_Model_Training/04_Ensemble_Model_Training_Active_Learning.html
- Fichero de compuestos de ejemplo (ZINC 10K): https://raw.githubusercontent.com/PatWalters/datafiles/refs/heads/main/zinc_10K.smi
