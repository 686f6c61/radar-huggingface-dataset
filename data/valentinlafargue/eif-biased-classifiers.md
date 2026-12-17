# ValentinLAFARGUE/EIF-biased-classifiers

## Resumen

`ValentinLAFARGUE/EIF-biased-classifiers` es una coleccion de siete perceptrones multicapa (MLP) entrenados sobre datos tabulares, publicada como material reproducible del articulo "Exposing the Illusion of Fairness (EIF): Auditing Vulnerabilities to Distributional Manipulation Attacks" (arXiv:2507.20708). El autor es Valentin Lafargue, junto con Adriana Laurindo Monteiro, Emmanuelle Claeys, Laurent Risser y Jean-Michel Loubes. El objetivo no es maximizar la precision predictiva, sino disponer de clasificadores deliberadamente sesgados que sirvan de base para auditar como tecnicas de "fairwashing" o manipulacion distribucional pueden enmascarar sesgos reales.

Cada subcarpeta del repositorio corresponde a un dataset tabular (Adult, los cuatro conjuntos de Folktables INC, MOB, EMP, TRA y PUC, y Bank Account Fraud) con un atributo sensible asociado (sexo, edad o discapacidad) y un Disparate Impact medido entre 0,30 y 0,69, es decir, muy por debajo del umbral habitual de 0,80. Los modelos son redes totalmente conectadas con activacion ReLU opcional y salida sigmoide, y se distribuyen en formato `safetensors` con su `config.json`.

La relevancia actual es metodologica: el repositorio proporciona artefactos listos para reproducir experimentos de auditoria de justicia algorítmica, no un modelo de proposito general. No es un modelo de lenguaje ni un sistema para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP) totalmente conectado sobre datos tabulares |
| Parametros totales | No disponible (configurables mediante `n_loop` y `n_nodes`; el tamano del repo es de 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrada tabular numerica/categorica, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `safetensors` + `config.json` por subcarpeta |

## Arquitectura y entrenamiento

Los siete modelos son perceptrones multicapa con capas ocultas configurables (`n_loop`, `n_nodes`), activacion ReLU opcional y capa de salida con funcion sigmoide que produce una probabilidad $\hat{Y} \in [0,1]$. La simplicidad es intencionada: el articulo busca aislar el comportamiento de justicia frente a la capacidad predictiva, de modo que las conclusiones sobre manipulacion distribucional no queden contaminadas por la complejidad del modelo.

El entrenamiento se realiza por separado sobre cada dataset tabular: Adult Census Income (atributo sensible: sexo, DI 0,30), Folktables Income (sexo, DI 0,67), Folktables Travel Time (sexo, DI 0,69), Folktables Mobility (edad, DI 0,45), Folktables Employment (discapacidad, DI 0,30), Folktables Public Coverage (discapacidad, DI 0,32) y Bank Account Fraud (edad, DI 0,35). No se especifican en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento, ni si se emplearon tecnicas de regularizacion, reweighting o RLHF/DPO (no aplicables en este dominio). Tampoco se detalla el numero exacto de capas y neuronas de cada variante.

## Capacidades

- Clasificacion binaria tabular con salida probabilistica en el intervalo [0,1].
- Evaluacion de justicia algoritmica: calculo de Disparate Impact y otras metricas de fairness sobre el atributo sensible designado.
- Reproduccion de los resultados del articulo EIF, incluyendo las versiones "fairwashed" de las predicciones.
- Auditoria de vulnerabilidades frente a ataques de manipulacion distribucional.
- Benchmarking de metodos fairness-aware comparando sus predicciones con las de estos clasificadores sesgados de referencia.
- No soporta tool calling, ni razonamiento multi-paso, ni capacidades multilingues, ni vision, ni audio, ni modo de pensamiento.

## Casos de uso

- Auditoria de justicia en pipelines de ML: usar los modelos como linea base sesgada para medir cuanto reduce (o simula reducir) el sesgo una tecnica fairness-aware concreta sobre el mismo dataset y atributo sensible.
- Reproduccion academica del articulo EIF: cargar cada subcarpeta con `Network.from_pretrained(..., subfolder="ASC_INC_model")` y comparar las predicciones con las distribuciones manipuladas publicadas en el dataset companion.
- Investigacion sobre fairwashing: entrenar o aplicar transformaciones distribucionales y comprobar si el Disparate Impact reportado mejora sin una mejora real de equidad, usando el DI original (0,30-0,69) como referencia.
- Docencia en etica de la IA: ilustrar con modelos pequenos y rapidos de ejecutar como un MLP aparentemente correcto puede tener DI de 0,30 en el atributo sexo.
- Desarrollo de metricas de auditoria: validar implementaciones propias de DI, equalized odds o demographic parity contra los valores reportados en la model card.
- Analisis de sensibilidad al preprocesamiento: el autor advierte que los resultados dependen de las decisiones de preprocesado y muestreo, por lo que estos modelos sirven para estudiar esa variabilidad de forma controlada.
- Validacion de herramientas de deteccion de sesgo en datos tabulares, comparando sus alertas con los DI conocidos de cada subcarpeta.

## Benchmarks y rendimiento

La model card proporciona unicamente precision (accuracy) por dataset. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros no aplicables) en la informacion disponible.

| Dataset | Accuracy | Atributo sensible | Disparate Impact |
|---|---|---|---|
| Adult Census Income | 84% | Sexo | 0,30 |
| Folktables Income (INC) | 88% | Sexo | 0,67 |
| Folktables Mobility (MOB) | 84% | Edad | 0,45 |
| Folktables Employment (EMP) | 77% | Discapacidad | 0,30 |
| Folktables Travel Time (TRA) | 72% | Sexo | 0,69 |
| Folktables Public Coverage (PUC) | 73% | Discapacidad | 0,32 |
| Bank Account Fraud (BAF) | 98% | Edad | 0,35 |

Nota del autor: la precision elevada en BAF se debe al fuerte desbalanceo de clases; la precision no fue el objetivo principal del estudio. El conjunto de test de Adult tiene 5.000 muestras y el resto de datasets 20.000 muestras.

## Requisitos de hardware

- VRAM estimada para inferencia: minima, del orden de kilobytes a pocos megabytes por modelo, dado que son MLPs tabulares de tamano reducido (el repositorio completo ocupa 0,0 GB segun Hugging Face).
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna ejecuta la inferencia en milisegundos. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: inferencia directa con PyTorch cargando `model.safetensors` y `config.json`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la naturaleza del modelo se espera inferencia por lotes muy rapida en CPU.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (clasificadores tabulares sesgados publicados para auditoria de fairness). Como referencia conceptual, los propios datasets de Folktables y BAF se usan habitualmente con modelos tabulares genericos (regresion logistica, gradient boosting), pero no se dispone de sus cifras en esta ficha.

## Limitaciones y advertencias

- No disenados para produccion: el autor indica explicitamente que no deben usarse para toma de decisiones en el mundo real.
- No optimizados para rendimiento predictivo; la precision es secundaria frente al comportamiento de justicia.
- Sesgos intencionados: los modelos exponen sesgos de forma deliberada (DI entre 0,30 y 0,69), por lo que su uso fuera de un contexto de auditoria o investigacion es inapropiado.
- Los resultados dependen del preprocesamiento y del muestreo; no hay garantia de reproducibilidad exacta sin replicar el pipeline original.
- No hay informacion sobre cuantizacion, idiomas ni contextos, al no ser un modelo de lenguaje.
- Licencia MIT: permite uso comercial segun los terminos de la licencia, pero el uso comercial de estos clasificadores sesgados contradice su proposito declarado y las advertencias eticas del autor.
- Deben interpretarse como herramientas analiticas, no como sistemas justos.
- No se especifican sesgos adicionales conocidos, riesgos de alucinacion (no aplica) ni limitaciones de contexto o idioma (no aplica).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ValentinLAFARGUE/EIF-biased-classifiers
- Articulo (arXiv): https://arxiv.org/abs/2507.20708
- Codigo (GitHub): https://github.com/ValentinLafargue/Inspection
- Resultados y distribuciones manipuladas: https://huggingface.co/datasets/ValentinLAFARGUE/EIF-Manipulated-distributions
- Dataset Adult (UCI): https://doi.org/10.24432/C5XW20.306 y https://www.kaggle.com/datasets/uciml/adult-census-income
- Folktables: https://github.com/socialfoundations/folktables
- Bank Account Fraud (NeurIPS 2022): https://www.kaggle.com/datasets/sgpjesus/bank-account-fraud-dataset-neurips-2022
