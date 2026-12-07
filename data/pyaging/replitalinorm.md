# pyaging/replitalinorm

## Resumen

replitalinorm es un modelo de normalizacion previa ("starting-PD normalization") utilizado durante la construccion del reloj epigenetico RepliTali. Lo desarrolla el equipo de pyaging a partir del trabajo de Endicott, Nolte, Shen y Laird publicado en Nature Communications en 2022, y se distribuye como parte del catalogo de relojes de la libreria pyaging. No es un modelo de lenguaje ni un transformer: es una regresion elastic net entrenada sobre datos de metilacion de ADN para estimar el historial replicativo celular no observado antes del cultivo.

Su proposito concreto es corregir el sesgo de historia replicativa en la linea de fibroblastos fetales mas joven cronologicamente (AG06561), de modo que el modelo final RepliTali de 87 CpG pueda calibrarse correctamente. Es, por tanto, un componente auxiliar de un pipeline bioinformatico, no un modelo de proposito general, y no debe confundirse con el modelo RepliTali definitivo.

Su relevancia actual es acotada pero real: los relojes epigeneticos basados en metilacion de ADN son herramientas establecidas en investigacion del envejecimiento, y la normalizacion de la historia replicativa es un paso critico para separar el efecto del numero de divisiones celulares del envejecimiento cronologico. El modelo tiene 62 descargas y ningun "like" en Hugging Face, lo que refleja su caracter de utilidad tecnica dentro de un ecosistema especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion elastic net (no neuronal) |
| Parametros totales | no disponible (coeficientes de regresion; numero no publicado) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (entrada tabular de metilacion de ADN) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no aplica (datos biologicos, no texto) |
| Licencia | MIT (software pyaging); los pesos retienen los terminos de los autores originales |
| Formato de pesos | no disponible (repo de 0.0 GB; gestionado por la libreria pyaging) |

## Arquitectura y entrenamiento

El modelo es una regresion elastic net, es decir, una regresion lineal regularizada con penalizacion combinada L1 y L2. La entrada son valores de metilacion de ADN y la salida es una estimacion del historial replicativo (offset de pre-cultivo). No emplea atencion, capas convolucionales ni mecanismos de decodificacion; su complejidad computacional es trivial en comparacion con modelos neuronales.

El entrenamiento se realizo exclusivamente en la linea de fibroblastos de piel fetal AG06561, la mas joven cronologicamente del conjunto, con el objetivo de estimar el desplazamiento de historia replicativa no observado antes del cultivo. El modelo forma parte de la construccion del reloj RepliTali y se apoya en los hallazgos del paper de Endicott et al. (2022) sobre la perdida de metilacion en dominios de replicacion tardia impulsada por la division celular. No se dispone de informacion sobre el numero de muestras, la composicion exacta del dataset ni los hiperparametros de la elastic net.

## Capacidades

- Prediccion de historial replicativo a partir de perfiles de metilacion de ADN en fibroblastos humanos cultivados.
- Normalizacion de la senal de metilacion para corregir el sesgo de historia replicativa previo al cultivo.
- Integracion directa con la libreria pyaging mediante la funcion `predict_age` con el identificador `replitalinorm`.
- Especifica para Homo sapiens y tejido de fibroblastos cultivados; no generaliza a otros tejidos ni especies segun la informacion disponible.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.
- No tiene capacidades multilingues en el sentido convencional: opera sobre datos numericos de metilacion.

## Casos de uso

- Normalizacion previa en la construccion de relojes epigeneticos: se usa como paso intermedio para estimar el offset de historia replicativa antes de aplicar el modelo RepliTali de 87 CpG, evitando que el numero de divisiones celulares contamine la prediccion de edad.
- Analisis de datasets de metilacion de fibroblastos: permite corregir muestras con historial de pases de cultivo desconocido o variable, mejorando la comparabilidad entre experimentos.
- Control de calidad en estudios longitudinales de cultivo celular: al estimar la historia replicativa, ayuda a detectar muestras con derivas de pase que podrian sesgar resultados de envejecimiento.
- Reproducibilidad de pipelines publicados: integrado en pyaging, facilita replicar el flujo de Endicott et al. (2022) sin reimplementar la normalizacion.
- Investigacion sobre perdida de metilacion en dominios de replicacion tardia: sirve como componente para aislar el efecto de la division celular en estudios de metilacion diferencial.
- Docencia y formacion en bioinformatica epigenetica: al ser un modelo ligero y de codigo abierto, es adecuado para ilustrar el preprocesado de relojes epigeneticos en cursos practicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; es una regresion elastic net que se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleracion por hardware.
- Cabe en cualquier consumer GPU y en cualquier CPU moderna; el cuello de botella es la carga de los datos de metilacion, no el modelo.
- Opciones de despliegue: libreria pyaging (Python); no es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles de forma publicada; por la naturaleza del modelo, la inferencia sobre un conjunto de muestras es del orden de milisegundos a segundos, dominada por el preprocesado de datos.

## Comparativa con modelos similares

| Modelo | Tipo | Predictor | Tejido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| replitalinorm | Elastic net | Historial replicativo | Fibroblastos cultivados | MIT (pesos con terminos de los autores) | Hugging Face / pyaging |
| RepliTali (modelo final) | Reloj epigenetico de 87 CpG | Historial replicativo | Fibroblastos | no disponible en esta ficha | pyaging |
| Otros relojes de pyaging | Regresion / elastic net | Edad cronologica o biologica | Variable | Variable por modelo | Catalogo pyaging |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado unicamente en la linea AG06561 (fibroblastos fetales de piel); su validez fuera de ese contexto no esta documentada.
- No es el modelo final RepliTali de 87 CpG: usarlo como sustituto produciria predicciones incorrectas.
- Los pesos retienen los terminos de los autores originales; la licencia MIT de pyaging no relicencia los pesos, por lo que el uso comercial requiere revisar las condiciones originales.
- No es un modelo de lenguaje: no genera texto, no razona y no admite prompts; cualquier uso fuera de datos de metilacion es inapropiado.
- Riesgo de extrapolacion: al ser una regresion lineal regularizada, su comportamiento fuera del rango de metilacion de entrenamiento puede degradarse sin aviso.
- Sin datos publicados de benchmarks, validacion externa ni intervalos de confianza en la informacion disponible.
- La fecha de creacion del repositorio (2026) y la de actualizacion (2026) no aportan informacion sobre versionado; conviene fijar la version concreta en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/replitalinorm
- Catalogo de relojes pyaging: https://pyaging.readthedocs.io
- Paper de referencia: https://doi.org/10.1038/s41467-022-34268-8
- Publicacion: Endicott, J.L., Nolte, P.A., Shen, H. & Laird, P.W. Cell division drives DNA methylation loss in late-replicating domains in primary human cells. Nature Communications 13, 6659 (2022).
