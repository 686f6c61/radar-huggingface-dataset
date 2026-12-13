# yunussgultekiin/ptbxl-ecg

## Resumen

PTB-XL ECG es un modelo de aprendizaje profundo para la deteccion multi-etiqueta de patologias cardiacas a partir de electrocardiogramas de 12 derivaciones, desarrollado por el usuario de Hugging Face yunussgultekiin. El modelo se entrena sobre el conjunto de datos publico PTB-XL (PhysioNet, version 1.0.3) y predice cinco superclases diagnosticas: NORM (ECG normal), MI (infarto de miocardio), STTC (cambios ST/T), CD (trastorno de conduccion) e HYP (hipertrofia). Se trata de un proyecto de investigacion, no de un dispositivo medico.

El repositorio no contiene un unico modelo final, sino un protocolo comparativo reproducible que entrena y evalua diez arquitecturas de cinco familias distintas (entre ellas `cnn1d`) bajo un mismo esquema determinista, con validacion cruzada de cinco folds, seleccion de umbral out-of-fold e intervalos de confianza a nivel de paciente. Posteriormente se estudian cinco metodos de aumento de datos y se anade una fase de IA explicable.

La relevancia actual del proyecto reside en su rigor metodologico: particion libre de fuga de pacientes mediante estratificacion iterativa sobre 20 objetivos, auditoria de duplicados y comparacion de tecnicas de atribucion (saliency, Integrated Gradients, Grad-CAM) con prueba de aleatorizacion de pesos y test de borrado. El mejor resultado reportado es `cnn1d__crop`, con un AUROC macro de test de 0,9412 (IC 0,9371-0,9456).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiples backbones (10 arquitecturas de 5 familias); mejor resultado con `cnn1d` (CNN 1D) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 12 x 1000 muestras (10 s a 100 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo sobre senales, no texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoints); repo de 0,4 GB |

## Arquitectura y entrenamiento

El proyecto compara diez arquitecturas representativas de distintas formas de modelar una senal ECG, agrupadas en cinco familias, bajo un protocolo comun determinista y totalmente trazado con MLflow. La arquitectura seleccionada para el estudio de aumento de datos es `cnn1d`, una red convolucional 1D que procesa las 12 derivaciones como series temporales de 1000 muestras (100 Hz). La entrada se acompana de la edad y el sexo del paciente como variables adicionales.

El entrenamiento utiliza el cohorte PTB-XL filtrado: 21.254 registros de 18.499 pacientes tras eliminar registros sin superclase diagnostica (-411), menores de 18 anos (-133) y un registro con derivacion plana (-1). La particion reserva un 20% para test (4.250 registros) y cinco folds de desarrollo del 16% cada uno, con estratificacion iterativa sobre 20 objetivos simultaneos (5 superclases, 9 grupos de dispositivo, incertidumbre de etiqueta, 4 grupos de edad y sexo). Se realizo una busqueda de 20 semillas candidatas. Cada pipeline pasa por cinco folds, seleccion de umbral out-of-fold, entrenamiento del modelo final, evaluacion en test, intervalos de confianza bootstrap a nivel de paciente y registro del modelo. Las senales se almacenan sin filtrar a 100 Hz en milivoltios como `float32`; se compararon filtros paso alto y paso banda en el cuaderno de preprocesado.

## Capacidades

- Clasificacion multi-etiqueta de cinco superclases diagnosticas (NORM, MI, STTC, CD, HYP) a partir de ECG de 12 derivaciones de 10 segundos.
- Prediccion simultanea de varias patologias por registro (una misma senal puede portar varios diagnosticos).
- Integracion de metadatos del paciente (edad y sexo) junto con la senal.
- Estudio comparativo de cinco metodos de aumento de datos sobre `cnn1d` con tests bootstrap pareados a nivel de paciente.
- IA explicable: saliency, Integrated Gradients y Grad-CAM, con verificacion de aleatorizacion de pesos y test de borrado para validar las atribuciones.
- Trazabilidad experimental mediante MLflow y protocolo reproducible con comandos (`prepare`, `all`, `augmentation`).
- Capacidades multilingues, tool calling o agentes: no disponibles (no es un modelo de lenguaje).

## Casos de uso

- Investigacion en deteccion automatica de infarto de miocardio: el modelo puede clasificar registros de 12 derivaciones y servir de linea base reproducible para comparar nuevas arquitecturas sobre PTB-XL con particiones libres de fuga.
- Reproduccion de experimentos academicos: el protocolo determinista con cinco folds, umbrales out-of-fold e intervalos de confianza permite replicar resultados y auditar comparaciones entre familias de arquitecturas.
- Estudio de tecnicas de explicabilidad en senales biomedicas: la comparacion de saliency, Integrated Gradients y Grad-CAM con test de borrado sirve para evaluar que metodos de atribucion son fiables en ECG.
- Evaluacion de aumento de datos para series temporales medicas: los cinco metodos comparados con bootstrap pareado ofrecen evidencia cuantitativa sobre que aumentaciones mejoran el AUROC macro.
- Docencia y formacion en aprendizaje profundo aplicado a senales: el repositorio estructura tres etapas claras (normalizacion, arquitecturas, aumento) utiles como material didactico.
- Prototipado de pipelines MLOps en el ambito clinico: el uso de MLflow, registro de modelos y auditorias de fuga de pacientes ejemplifica buenas practicas para proyectos de salud reproducibles.
- Seleccion de arquitectura para clasificacion de ECG: la comparativa de diez backbones bajo un mismo protocolo ayuda a decidir que familia conviene para un despliegue posterior (siempre en contexto de investigacion).

## Benchmarks y rendimiento

El unico resultado numerico reportado en la informacion disponible es el del mejor modelo entre los 15 runs:

| Modelo | Metrica | Valor | Intervalo de confianza |
|---|---|---|---|
| `cnn1d__crop` | AUROC macro (test) | 0,9412 | 0,9371-0,9456 |

No se han publicado en la informacion disponible resultados desglosados por superclase (MI, STTC, CD, HYP, NORM), ni F1, ni comparaciones numericas con modelos externos. Las metricas declaradas en los tags son `roc_auc` y `f1`, pero solo se aporta el AUROC macro del mejor run.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de una CNN 1D sobre entradas de 12 x 1000 muestras, la huella es previsiblemente baja, pero no se aportan cifras.
- GPU recomendadas: no especificadas por el autor.
- Compatibilidad con GPU de consumo: no confirmada; el entrenamiento se realizo presumiblemente en GPU, pero no se detalla el hardware.
- Opciones de despliegue: checkpoints PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de senales).
- Latencia y throughput: no disponibles.
- Almacenamiento: repositorio de 0,4 GB.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparaciones con modelos externos. El propio proyecto compara internamente diez arquitecturas y cinco metodos de aumento, pero no se aportan datos de terceros (por ejemplo, otros modelos publicados sobre PTB-XL) que permitan una tabla comparativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PTB-XL ECG (`cnn1d__crop`) | no disponible | entrada 12 x 1000 | AUROC macro 0,9412 | MIT | Hugging Face |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: el autor declara explicitamente que no es un dispositivo medico, no ha sido validado clinicamente y no debe emplearse para diagnostico ni decisiones de tratamiento.
- Sesgos de cohorte: datos de un unico conjunto (PTB-XL), con edades de 18 a 90 anos (mediana 62) y posible sesgo de seleccion hospitalaria; el rendimiento en otras poblaciones o dispositivos no esta caracterizado.
- Calidad de etiquetas: el 30,2% de los registros tiene al menos una etiqueta incierta (likelihood inferior a 100); 37 registros combinan NORM con MI, STTC o HYP y se mantienen marcados.
- Ruido en senal: se documentan notas de ruido estatico (15,0%), deriva de linea base (7,4%), latidos extra (8,8%), ruido de rafaga (2,7%), problemas de electrodo (0,1%) y marcapasos (0,1%), conservadas como flags.
- Ambito limitado: solo cinco superclases diagnosticas; no cubre las 44 sentencias diagnosticas ni las subclases intermedias.
- Entrada fija: senales a 100 Hz (no se usa la version de 500 Hz), lo que puede limitar la deteccion de patrones de alta frecuencia.
- Riesgo de falsos positivos y negativos en uso real: no se aportan curvas ROC por clase ni umbrales clinicos validados.
- Licencia MIT permite uso comercial del codigo, pero ello no exime de las advertencias anteriores sobre ausencia de validacion clinica.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunussgultekiin/ptbxl-ecg
- Dataset PTB-XL en PhysioNet: https://physionet.org/content/ptb-xl/1.0.3/
- DOI del dataset: https://doi.org/10.13026/kfzx-aw45
