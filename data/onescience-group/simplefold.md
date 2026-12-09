# OneScience-Group/SimpleFold

## Resumen

SimpleFold es un modelo generativo de plegamiento de proteinas publicado por Apple y redistribuido en Hugging Face por OneScience-Group. Su funcion es predecir la estructura tridimensional de una proteina a partir de su secuencia en formato FASTA, devolviendo la conformacion resultante en mmCIF o PDB. Resuelve el problema clasico de prediccion de estructura proteica, un ambito dominado por AlphaFold y Boltz, pero lo hace con una propuesta arquitectonica mas sencilla.

A diferencia de aproximaciones con modulos especializados de atencion sobre pares de residuos, SimpleFold emplea capas Transformer estandar combinadas con un objetivo de flow matching, lo que simplifica el diseno y el entrenamiento. El paquete incluye dos checkpoints (SimpleFold-1B y SimpleFold-100M), pesos pLDDT, ficheros auxiliares CCD, pesos auxiliares de Boltz y pesos locales de ESM-2 3B, de modo que la inferencia puede ejecutarse de forma completamente offline.

La relevancia actual del modelo radica en su licencia MIT y en la disponibilidad de scripts de entrenamiento, ajuste fino y validacion de pipelines, algo poco habitual en modelos de estructura proteica de esta escala. El repositorio ocupa 37 GB e incluye todo el material necesario para reproducir la inferencia sin dependencias externas de descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estandar con objetivo de flow matching |
| Parametros totales | Dos variantes: SimpleFold-1B (1000 M) y SimpleFold-100M (100 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de la longitud de la secuencia FASTA de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh (documentacion y model card) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (.ckpt) en el directorio `weights/`; salidas en mmCIF y PDB |

## Arquitectura y entrenamiento

SimpleFold se construye sobre capas Transformer estandar y se entrena con un objetivo de flow matching, un paradigma generativo que aprende un campo de velocidades que transporta una distribucion simple (por ejemplo, ruido gaussiano) hacia la distribucion de estructuras proteicas reales. La prediccion se realiza condicionada por la secuencia FASTA de entrada, y el muestreo se controla mediante parametros como `--num_steps` (pasos de integracion) y `--tau` (temperatura del sampler), junto con `--nsample_per_protein` para generar varias conformaciones por proteina.

El paquete integra pesos auxiliares que complementan el modelo principal: pesos pLDDT para estimar la confianza por residuo, ficheros CCD (Chemical Component Dictionary) para el tratamiento de componentes quimicos, pesos auxiliares de Boltz y pesos locales de ESM-2 3B, presumiblemente usados como codificador de secuencia o para caracteristicas auxiliares. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO (no aplicables en este dominio). El repositorio incluye scripts de procesamiento (`process_data.py`), tokenizacion (`tokenize_data.py`) y entrenamiento (`train.py`, `train_fsdp.py`), lo que permite validar y reproducir el pipeline.

## Capacidades

- Prediccion de estructura proteica tridimensional a partir de secuencias FASTA, con salida en mmCIF o PDB.
- Generacion de multiples conformaciones por proteina mediante el parametro `nsample_per_protein`.
- Estimacion de confianza por residuo mediante pesos pLDDT integrados.
- Inferencia local completamente offline, sin dependencias de descarga externa una vez descargado el paquete.
- Soporte de entrenamiento y ajuste fino con checkpoints de partida (`load_ckpt_path`).
- Entrenamiento distribuido mediante FSDP (`train_fsdp.py`).
- Procesamiento de datos estructurales mmCIF y tokenizacion integrados en el paquete.
- Soporte de aceleracion en GPU NVIDIA y en DCU Hygon (con DTK 25.04.2 o superior).
- Ejecucion en CPU para comprobaciones de conectividad (rendimiento reducido).

## Casos de uso

- Prediccion de estructura para proteinas de interes en investigacion academica: dado un FASTA de una proteina diana, el modelo genera su estructura en mmCIF o PDB con confianza pLDDT por residuo, util para analisis estructural preliminar antes de cristalografia o cryo-EM.
- Pipeline de anotacion estructural a gran escala: procesando lotes de secuencias con SimpleFold-100M para obtener estructuras aproximadas rapidas, y reservando SimpleFold-1B para los casos que requieran mayor fidelidad.
- Validacion de modelos de plegamiento en entornos offline o con requisitos de privacidad: al incluir todos los pesos (incluido ESM-2 3B) en el repositorio, puede desplegarse en clusters aislados sin acceso a internet.
- Ajuste fino sobre familias proteicas especificas: partiendo del checkpoint `simplefold_100M.ckpt` y usando `train.py` con datos tokenizados, se puede especializar el modelo en un dominio concreto (por ejemplo, enzimas de una familia).
- Generacion de ensembles conformacionales: con `nsample_per_protein` mayor que uno se obtienen varias estructuras por secuencia, utiles para estudiar flexibilidad y estados alternativos.
- Integracion en flujos de descubrimiento de farmacos: las estructuras predichas pueden alimentar etapas posteriores de docking o analisis de sitios de union, aprovechando la salida estandar PDB/mmCIF.
- Despliegue en infraestructura Hygon DCU: el soporte explicito de DCU con DTK permite ejecutar el modelo en clusters nacionales que no dispongan de GPUs NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, el checkpoint de 1B parametros en precision completa requiere del orden de varios GB, y el paquete completo (incluido ESM-2 3B y pesos auxiliares) ocupa 37 GB en disco.
- GPU recomendadas: se indica GPU NVIDIA o DCU Hygon; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el modelo de 100M es el candidato mas viable para GPUs de consumo, mientras que el de 1B y ESM-2 3B probablemente requieran GPUs de mayor capacidad.
- Opciones de despliegue: scripts propios del repositorio (`scripts/run_inference.py`), backend `torch`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles; el numero de pasos de muestreo (`--num_steps`) y el tamano del modelo influyen directamente en el tiempo de inferencia.
- Requisitos de software: Python 3.11, paquete `onescience[bio]`, y para DCU Hygon, DTK 25.04.2 o superior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpleFold | 100M / 1B | No disponible | Transformer + flow matching | MIT | Hugging Face (OneScience-Group) |
| AlphaFold 2 | No disponible | No disponible | Evoformer + estructura module | No comercial (pesos) | GitHub DeepMind |
| AlphaFold 3 | No disponible | No disponible | Diffusion module sobre pares | No comercial | Servidor DeepMind |
| Boltz-1 / Boltz-2 | No disponible | No disponible | Pairformer + diffusion | MIT (Boltz-1) | GitHub / Hugging Face |

La comparativa se limita a categorias y licencias, ya que no se dispone de datos de rendimiento de SimpleFold en la informacion proporcionada. Su principal diferenciador frente a AlphaFold es la licencia MIT y la inclusion de scripts de entrenamiento y ajuste fino.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks en la informacion disponible, por lo que no es posible evaluar su precision frente a AlphaFold o Boltz sin pruebas propias.
- El repositorio no incluye un dataset de entrenamiento; para reentrenar o ajustar fino es necesario preparar datos mmCIF y tokenizarlos con los scripts proporcionados.
- La model card esta mayoritariamente en ingles y chino; no hay documentacion oficial en castellano.
- El modelo esta pensado para proteinas; no se documenta soporte para acidos nucleicos, ligandos complejos ni modificaciones postraduccionales mas alla de lo que cubran los ficheros CCD.
- El rendimiento en CPU es bajo y solo apto para comprobaciones de conectividad.
- Aunque la licencia es MIT, se recomienda citar el paper original de SimpleFold y los materiales de OneScience en uso cientifico.
- Riesgo de alucinacion estructural: como modelo generativo, puede producir conformaciones plausibles pero incorrectas; debe validarse con pLDDT y, cuando sea posible, con datos experimentales.
- No se documentan sesgos especificos, pero al ser un modelo entrenado sobre PDB puede heredar el sesgo hacia proteinas bien representadas en la base de datos.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/SimpleFold
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno online OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
