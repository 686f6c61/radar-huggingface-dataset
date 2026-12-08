# OneScience-Group/DiffDock

## Resumen

DiffDock es un modelo generativo de difusion para el acoplamiento molecular (docking) proteina-ligando, propuesto originalmente por Corso et al. y empaquetado en Hugging Face por OneScience-Group dentro de su ecosistema AI4S (inteligencia artificial para la ciencia). El modelo aborda el docking como un problema de modelado generativo: dada una proteina receptora y un ligando de molecula pequena, genera conformaciones de union candidatas modelando conjuntamente los grados de libertad traslacionales, rotacionales y torsionales del ligando mediante procesos de difusion sobre los grupos SO(3) y SE(3).

El repositorio publicado no contiene pesos preentrenados ni datasets en el momento de la consulta; la model card indica explicitamente que los pesos y datos se subiran proximamente. El paquete actual incluye codigo fuente, ficheros de configuracion y ficheros de entrada de ejemplo, lo que permite entrenar el modelo de score desde cero sobre PDBBind o MOAD y ejecutar el pipeline completo de muestreo y evaluacion.

La relevancia de este empaquetado radica en su integracion con el entorno OneScience, que facilita el despliegue sobre GPUs NVIDIA y DCUs Hygon mediante una unica instalacion (`onescience[bio]`). No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni el volumen de datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion generativa sobre SO(3)/SE(3) con red de score (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (interfaz y documentacion) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (`.pt`); no se publican pesos preentrenados en la actualidad |

## Arquitectura y entrenamiento

DiffDock formula el docking como generacion condicionada: el ligando se representa con sus coordenadas y angulos de torsion, y un proceso de difusion aprende a transformar ruido en conformaciones de union plausibles. La red de score opera sobre las simetrias SO(3) (rotaciones) y SE(3) (rotaciones mas traslaciones), usando capas equivariantes (dependencias `e3nn`, `torch-scatter`, `torch-cluster`). El pipeline incluye un modelo de score para el muestreo y un modelo de confianza opcional para reordenar las conformaciones generadas.

El entrenamiento se realiza sobre datos procesados de PDBBind o MOAD, configurables en `configs/training.yml` mediante las rutas `data.pdbbind_dir`, `data.moad_dir`, `data.split_train` y `data.split_val`. No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon etapas de RLHF o DPO (no aplicables en el contexto de docking). La evaluacion admite integracion opcional con GNINA para minimizacion de energia y calculo de metricas como RMSD.

## Capacidades

- Generacion de conformaciones de union proteina-ligando mediante muestreo por difusion.
- Docking de complejo unico a partir de un fichero PDB de proteina y un ligando en SMILES, SDF o MOL2, con salida en SDF.
- Docking por lotes a partir de un CSV con columnas `complex_name`, `protein_path`, `ligand_description` y `protein_sequence`.
- Reordenacion de conformaciones mediante un modelo de confianza adicional (confidence rerank).
- Evaluacion de resultados sobre conjuntos de validacion o test, con metricas como RMSD e integracion opcional con GNINA.
- Entrenamiento del modelo de score desde cero sobre PDBBind o MOAD.
- Ejecucion sobre GPU NVIDIA o DCU Hygon (DTK 25.04.2 o superior); CPU solo para comprobaciones de conectividad.

## Casos de uso

- Descubrimiento de farmacos temprano: dado un receptor diana y una biblioteca de ligandos en SMILES, generar conformaciones de union candidatas para priorizar compuestos antes de simulaciones de dinamica molecular costosas.
- Reposicionamiento de farmacos: ejecutar docking por lotes con un CSV de ligandos conocidos frente a una nueva diana, usando el modelo de confianza para ordenar los resultados.
- Filtrado virtual de bibliotecas quimicas: procesar grandes conjuntos de moleculas mediante el modo batch y conservar solo las conformaciones con mayor puntuacion de confianza para etapas posteriores.
- Validacion de poses en publicaciones: comparar las conformaciones generadas frente a estructuras cristalograficas y calcular RMSD para evaluar la calidad del muestreo.
- Entrenamiento especializado: reentrenar el modelo de score sobre un subconjunto de PDBBind o MOAD relevante para una familia proteica concreta.
- Integracion en pipelines AI4S: usar el entorno OneScience para encadenar docking, evaluacion con GNINA y analisis posterior dentro de un flujo reproducible en clusters con DCU Hygon.
- Docencia e investigacion metodologica: reproducir el pipeline completo de difusion sobre SO(3)/SE(3) con datos de ejemplo incluidos en el paquete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican pesos ni tamano del modelo).
- GPU recomendadas: NVIDIA GPU o DCU Hygon; se recomienda ejecucion en GPU/DCU frente a CPU, que resulta lenta.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: instalacion manual con `pip install onescience[bio]` (indice de OneScience) sobre Python 3.11; dependencias PyTorch, PyTorch Geometric, RDKit, OpenBabel, e3nn, torch-scatter, torch-cluster, NumPy, SciPy, tqdm y PyYAML. Para evaluacion con minimizacion de energia se requiere instalar `gnina` por separado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Pesos publicados |
|---|---|---|---|---|---|
| DiffDock (OneScience) | Difusion sobre SO(3)/SE(3) | no disponible | no disponible | MIT | No (anunciados como proximos) |
| Alternativas de docking generativo (p. ej. EquiBind, TankBind) | Modelos geometricos de docking | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye pesos preentrenados ni datasets; para muestrear o evaluar es necesario entrenar el modelo o aportar checkpoints externos con su `model_parameters.yml`.
- La model card advierte que los pesos y datos se subiran "proximamente", sin fecha concreta.
- El uso en CPU es posible pero lento; el diseno asume GPU o DCU.
- La evaluacion con GNINA requiere una instalacion externa adicional.
- La licencia MIT permite uso comercial, pero la ausencia de pesos publicados limita la explotacion inmediata.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de dominio especificas en la informacion disponible.
- Los resultados de docking generativo requieren validacion experimental; no deben interpretarse como predicciones definitivas de afinidad.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/DiffDock
- Entorno OneCode (AI4S): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
