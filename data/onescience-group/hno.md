# OneScience-Group/HNO

## Resumen

HNO (Hyperbolic Neural Operator) es un paquete de reproduccion del experimento de aprendizaje de operadores para flujo de Darcy a resolucion 85 x 85, descrito en el paper del mismo nombre. No es un modelo de lenguaje: es un operador neuronal entrenado para mapear coeficientes de permeabilidad de Darcy (campos de entrada) a la solucion de la ecuacion en derivadas parciales correspondiente (campos de salida). Lo publica el grupo OneScience-Group y se distribuye como repositorio PyTorch con codigo de modelo, scripts de entrenamiento, inferencia y visualizacion, configuracion, resultados registrados y un checkpoint seleccionado (`weight/best_model.pth`).

El modelo emplea una arquitectura de operador neuronal hiperbolico con anchura 96, profundidad 4 y cuatro cabezas de atencion. Los coeficientes de Darcy se submuestrean de 421 x 421 a 85 x 85 antes de la prediccion. El paquete esta pensado para reproducibilidad cientifica: permite repetir el entrenamiento (500 epocas con AdamW y planificador OneCycle) y verificar la metrica reportada en el paper.

Su relevancia es acotada al ambito de la simulacion cientifica con machine learning (operadores neuronales para EDPs). El checkpoint reporta un error relativo L2 medio de 0,00450221 frente a 0,0045 del paper (aproximadamente un 0,049 % superior), aunque el propio autor advierte que se trata de una unica ejecucion y que la seleccion del checkpoint se hizo sobre las mismas 200 muestras usadas para evaluar, sin conjunto de test independiente adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Operador neuronal hiperbolico (hyperbolic neural operator), transformer-like con atencion multi-cabeza |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; entrada = malla 85 x 85) |
| Tipos de cuantizacion | no disponible (checkpoint en precision de entrenamiento, `.pth`) |
| Idiomas soportados | no aplica (dominio cientifico; metadatos indican `en`) |
| Licencia | Apache 2.0 (codigo); terminos del dataset no especificados por separado |
| Formato de pesos | PyTorch `.pth` (`weight/best_model.pth`) |

Parametros adicionales de arquitectura y entrenamiento: anchura 96, profundidad 4, 4 cabezas de atencion; resolucion de entrada/salida 85 x 85 (coeficientes submuestreados desde 421 x 421); 500 epocas; optimizador AdamW; planificador OneCycle; mejor checkpoint en la epoca 488.

## Arquitectura y entrenamiento

HNO es un operador neuronal hiperbolico que aprende el mapeo entre el campo de coeficientes de Darcy y el campo de solucion de la EDP. La configuracion publicada usa anchura 96, profundidad 4 y cuatro cabezas de atencion. La entrada se prepara submuestreando los coeficientes de 421 x 421 a 85 x 85 antes de la prediccion, de modo que el modelo opera sobre mallas de 85 x 85.

El entrenamiento se realizo durante 500 epocas con AdamW y un planificador OneCycle, segun el presupuesto definido en `config/config.yaml`. El conjunto de datos consta de dos ficheros MAT con tensores `coeff` y `sol` de forma [1024, 421, 421] en doble precision MATLAB (float64): el primero aporta 1.000 casos de entrenamiento y el segundo 200 casos de evaluacion. El mejor checkpoint (epoca 488) se selecciono sobre esas mismas 200 muestras de evaluacion, por lo que no constituyen un conjunto de test independiente. No se documentan en la informacion disponible detalles sobre aumento de datos, funcion de perdida exacta ni tecnicas de regularizacion mas alla de lo indicado.

## Capacidades

- Aprendizaje de operadores para EDPs: aproxima el operador que mapea coeficientes de permeabilidad de Darcy a la solucion del flujo en mallas de 85 x 85.
- Inferencia sobre campos de entrada: acepta coeficientes submuestreados desde 421 x 421 y produce el campo de solucion correspondiente.
- Reproduccion de experimentos: incluye codigo de entrenamiento, inferencia y visualizacion, configuracion y resultados registrados.
- Evaluacion cuantitativa: calcula error relativo L2 medio sobre el conjunto de evaluacion de 200 muestras.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo generativo de texto.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Reproduccion de resultados cientificos: ejecutar `scripts/inference.py` y `scripts/result.py` para verificar el error relativo L2 reportado (0,00450221) frente al del paper (0,0045) y validar la implementacion del operador hiperbolico.
- Punto de partida para investigacion en operadores neuronales: reutilizar el codigo y la configuracion como base para experimentar con variantes de anchura, profundidad o numero de cabezas en problemas de EDPs.
- Simulacion acelerada de flujo en medios porosos: usar el operador entrenado como aproximador rapido del solver de Darcy en mallas 85 x 85, sustituyendo simulaciones numericas costosas por una pasada de inferencia.
- Generacion de datasets sinteticos: emplear el modelo para producir campos de solucion aproximados a partir de coeficientes de permeabilidad, utiles para preentrenar o aumentar otros modelos.
- Docencia y formacion: el paquete incluye scripts de visualizacion y resultados registrados, lo que facilita explicar el aprendizaje de operadores con un ejemplo reproducible de extremo a extremo.
- Benchmarking de metodos de operator learning: comparar nuevas arquitecturas contra la metrica de referencia del paper en el mismo dataset de Darcy a 85 x 85.
- Reentrenamiento en infraestructura propia: ejecutar `scripts/train.py` en nodos GPU/DCU con PyTorch compatible para adaptar el modelo a otros regimenes o resoluciones.

## Benchmarks y rendimiento

| Metrica | HNO (este paquete) | HNO (paper, tabla 2) | Diferencia |
|---|---|---|---|
| Error relativo L2 medio (200 muestras) | 0,00450221 | 0,0045 | +0,049 % |

Notas: el resultado del paquete corresponde a una unica ejecucion (mejor checkpoint en epoca 488), mientras que el paper reporta la media de tres ejecuciones. La seleccion del checkpoint se hizo sobre las mismas 200 muestras usadas para evaluar, por lo que la cifra no proviene de un test independiente. No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.), que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 0,0 GB y no se detalla el numero de parametros del checkpoint.
- GPU recomendadas: no se especifican modelos concretos; el autor indica el uso de nodos de computo GPU/DCU con una build de PyTorch compatible para el reentrenamiento.
- Cabe en GPU de consumo: no confirmado; al tratarse de un modelo de anchura 96 y profundidad 4, es plausible que quepa en GPU de consumo, pero no hay datos que lo verifiquen.
- Opciones de despliegue: ejecucion directa con PyTorch mediante los scripts incluidos (`scripts/inference.py`, `scripts/train.py`, `scripts/result.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Almacenamiento y datos: requiere descargar el dataset externo (dos ficheros MAT con tensores [1024, 421, 421] en float64) antes de la inferencia cuando esta lo necesite.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables (FNO, DeepONet u otros operadores neuronales) en terminos de parametros, contexto, rendimiento o licencia. La unica referencia cuantitativa es el propio paper de HNO, cuya tabla 2 reporta un error relativo L2 de 0,0045 para este mismo experimento. Comparativa con alternativas: no disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y las metricas tipo MMLU o HumanEval no aplican.
- Dominio muy especifico: entrenado exclusivamente para flujo de Darcy a resolucion 85 x 85; no se garantiza su validez en otras EDPs, resoluciones o regimenes fisicos.
- Riesgo de extrapolacion: al ser un operador aprendido, puede producir errores grandes fuera de la distribucion de los datos de entrenamiento (1.000 casos).
- Evaluacion no independiente: el mejor checkpoint se selecciono sobre las mismas 200 muestras usadas para reportar la metrica, lo que puede sobreestimar el rendimiento real.
- Variabilidad entre ejecuciones: el autor advierte que otra ejecucion puede diferir del resultado reportado; la cifra corresponde a una sola corrida.
- Licencia: el codigo es Apache 2.0, pero los terminos de redistribucion del dataset no se especifican por separado y no deben inferirse de la licencia del codigo.
- Preprocesado obligatorio: los coeficientes deben submuestrearse de 421 x 421 a 85 x 85; omitir este paso invalida la inferencia.
- Dependencia de infraestructura: los scripts Slurm, si existen, son especificos del cluster original y requieren adaptacion; la configuracion usa rutas relativas.
- Idiomas: los metadatos indican `en`; la documentacion incluye una seccion en chino, pero no hay soporte multilingue como capacidad del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/HNO
- Paper: https://guobapei.github.io/Hyperbolic-Neural-Operator/assets/paper.pdf
- Dataset en ModelScope: https://www.modelscope.cn/datasets/OneScience/HNO-Darcy
- Dataset original (Google Drive): https://drive.google.com/drive/folders/1UnbQh2WWc6knEHbLn-ZaXrKUZhp7pjt-
