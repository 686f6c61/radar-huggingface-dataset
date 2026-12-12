# nvidia/Kumo-Anomaly

## Resumen

Kumo-Anomaly es un modelo de NVIDIA especializado en deteccion de anomalias sobre series temporales multivariantes. A diferencia de los enfoques basados unicamente en transformers, combina un modelado de difusion estabilizado mediante curriculum learning con metodos de umbralizacion adaptativa, disenado especificamente para senales ruidosas y de alta dimension que derivan con el tiempo y contienen eventos raros e irregulares. Con solo 8 millones de parametros, es un modelo compacto orientado a un problema concreto y no a proposito general.

El modelo se publica bajo licencia Apache 2.0 y esta pensado para empresas, organizaciones y centros de investigacion que necesiten detectar anomalias en datos temporales. Se distribuye a traves de Hugging Face con la libreria Kumo-TS y esta optimizado para ejecutarse en hardware NVIDIA (Ampere y Hopper) mediante PyTorch y CUDA.

Su relevancia actual radica en que aborda uno de los problemas mas dificiles del campo: la deteccion sobre series no estacionarias con alta dimensionalidad, algo habitual en manufactura, redes, sensores industriales y edificios inteligentes. La combinacion de difusion condicional, curriculum learning y umbralizacion adaptativa multiescala es la innovacion central del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en difusion (ResNet34 como red neuronal) |
| Parametros totales | 8 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

Kumo-Anomaly es un modelo de difusion basado en transformer para imputacion de series temporales y deteccion de anomalias. La arquitectura declarada es un transformer de difusion con ResNet34 como red neuronal, con 8 millones de parametros. La innovacion tecnica principal es el uso de difusion condicional enriquecida con curriculum learning, que estabiliza el entrenamiento del proceso de difusion, combinada con metodos de umbralizacion adaptativa multiescala (segmented confidence sequences y multi-scale adaptive confidence segments) para la deteccion en series no estacionarias.

El entrenamiento utiliza un split 80/20 por dataset y un volumen de 3 millones de puntos de datos de tipo serie temporal numerica. El benchmark de entrenamiento principal es TSB-AD-M, que agrupa 17 datasets publicos multivariantes con 198 series temporales curadas, incluyendo anomalias de punto y de secuencia con distintas dimensionalidades, ratios y longitudes. No se especifica en la informacion disponible si hubo RLHF, DPO u otras fases de alineacion, ni el numero exacto de tokens de entrenamiento.

## Capacidades

- Deteccion de anomalias en series temporales multivariantes, tanto de punto como de secuencia.
- Imputacion de series temporales mediante modelado de difusion.
- Manejo de senales ruidosas y de alta dimension que derivan con el tiempo (no estacionarias).
- Umbralizacion adaptativa multiescala para decidir que puntos son anomalos.
- Entrada en formato tabular: Pandas DataFrame o ficheros CSV/JSON con columna de timestamp y una o mas columnas numericas.
- Salida tabular con columnas de timestamp, valor y etiqueta de anomalia.
- Capacidades multilingues: no disponibles (modelo orientado a datos numericos, idioma declarado en).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: modo de difusion condicional con curriculum learning; no se declaran vision, audio ni modo de razonamiento.

## Casos de uso

- Monitorizacion de manufactura de semiconductores: el modelo puede analizar las 1.558 caracteristicas anonimizadas de proceso por oblea y etiquetar produccion normal o anomala, como se evalua en el dataset de deteccion de anomalias en fabricacion de obleas.
- Deteccion de intrusiones en red: entrenado y evaluado sobre trafico de red etiquetado, puede distinguir trafico normal de malicioso a partir de multiples caracteristicas de red, util para sistemas de deteccion de intrusiones.
- Analisis de ocupacion en edificios inteligentes: con series de conteo de personas registradas cada 30 minutos, el modelo puede detectar picos o caidas anomalas de ocupacion en infraestructuras como el edificio CalIt2.
- Mantenimiento predictivo industrial: sobre series temporales multivariantes de sensores en lineas de produccion (como el Genesis Demonstrator), el modelo puede detectar desviaciones en el comportamiento de la maquinaria antes de que se produzca un fallo.
- Monitorizacion de sensores IoT: al trabajar con datos tabulares de sensores automaticos, puede procesar flujos de telemetria y marcar eventos raros en tiempo casi real.
- Investigacion en deteccion de anomalias: util como baseline reproducible sobre el benchmark TSB-AD-M (198 series multivariantes) para comparar metodos de umbralizacion adaptativa y difusion.
- Analisis de datos financieros o de consumo: series temporales numericas con drift y eventos irregulares pueden procesarse para detectar picos, caidas o patrones anomalos en metricas de negocio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona los datasets de evaluacion (Wafer Manufacturing, CalIt2 Building People Counts, Network Traffic, Genesis Demonstrator y TSB-AD-M) pero no incluye cifras de rendimiento (F1, AUC, precision, recall) ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 8 millones de parametros el modelo es muy compacto y cabe holgadamente en cualquier GPU consumer moderna, aunque no se publican cifras oficiales.
- GPU recomendadas: NVIDIA Ampere y NVIDIA Hopper son las microarquitecturas declaradas como compatibles; el modelo esta optimizado para GPU NVIDIA con CUDA.
- Cabe en GPU consumer: si, por tamano (8M de parametros), aunque la compatibilidad oficial se limita a Ampere y Hopper.
- Opciones de despliegue: PyTorch como runtime engine; libreria Kumo-TS; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Sistema operativo: Linux.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (deteccion de anomalias en series temporales) ni sus especificaciones, por lo que no es posible establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en deteccion de anomalias e imputacion de series temporales; no es un modelo de proposito general ni de generacion de texto.
- Idioma declarado: solo ingles; los datos de entrada son numericos, pero la documentacion y el soporte se limitan a ese idioma.
- Requiere preprocesamiento de la entrada (columna de timestamp y columnas numericas) y postprocesamiento de la salida.
- Entrenado con 3 millones de puntos de datos y un split 80/20; el rendimiento puede degradarse en dominios muy distintos a los del benchmark TSB-AD-M.
- Riesgo de falsos positivos y negativos inherente a la deteccion de anomalias con umbralizacion adaptativa; no se publican metricas que permitan acotarlo.
- Dependencia de hardware NVIDIA (Ampere/Hopper) y Linux; no se declara soporte para CPU ni otras plataformas.
- Licencia Apache 2.0 permite uso comercial, pero NVIDIA recomienda pruebas adicionales especificas del caso de uso (metodologia V-model) antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos, calibracion ni comportamiento en series con estacionalidad fuerte o cambios de regimen extremos.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Kumo-Anomaly
- Paper (ACM): https://dl.acm.org/doi/full/10.1145/3787120.3787130
- Paper (arXiv): https://arxiv.org/abs/2610.12754
- Benchmark TSB-AD: https://thedatumorg.github.io/TSB-AD/
- Dataset Wafer Manufacturing: https://www.kaggle.com/datasets/arbazkhan971/anomaly-detection
- Dataset CalIt2 Building People Counts: https://archive.ics.uci.edu/dataset/156/calit2+building+people+counts
- Dataset Network Traffic: https://www.kaggle.com/datasets/ziya07/network-traffic-anomaly-detection-dataset
- Dataset Genesis Demonstrator: https://www.kaggle.com/datasets/inIT-OWL/genesis-demonstrator-data-for-machine-learning
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.html
