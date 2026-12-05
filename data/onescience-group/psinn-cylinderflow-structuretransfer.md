# OneScience-Group/PsiNN-CylinderFlow-StructureTransfer

## Resumen

PsiNN-CylinderFlow-StructureTransfer es un paquete de investigacion publicado por OneScience-Group que reproduce el experimento de transferencia de estructura sobre el flujo estacionario bidimensional alrededor de un cilindro, descrito en un articulo publicado en Nature Communications. No es un modelo de lenguaje: es una red neuronal fisica (physics-informed neural network, PINN) denominada PsiNNFlow que aprende el mapeo desde coordenadas planas (x, y) hasta los campos de presion y velocidad (p, u, v) de un fluido.

El paquete incluye el codigo del modelo, el fichero de configuracion, los scripts de entrenamiento, inferencia y visualizacion, los resultados registrados y un checkpoint seleccionado (weight/best_model.pth). Ademas del entrenamiento del modelo profesor, incorpora destilacion hacia un modelo estudiante, extraccion de estructura y reconstruccion con estructura fija, lo que lo convierte en una referencia practica para quien quiera estudiar tecnicas de transferencia de estructura en operadores neuronales aplicados a mecanica de fluidos.

Su relevancia actual radica en que ofrece una reproduccion reproducible y empaquetada de un resultado cientifico reciente, con metricas registradas y comparacion explicita frente a los valores de referencia del articulo. El modelo esta implementado en PyTorch, se distribuye bajo licencia Apache 2.0 y su idioma de documentacion es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fisica (PsiNNFlow) que mapea coordenadas (x, y) a campos (p, u, v); incluye profesor, estudiante destilado y extraccion de estructura |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; entrada de 2 dimensiones espaciales) |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | en (documentacion y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (.pth) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal informada por la fisica que aproxima la solucion de las ecuaciones de Navier-Stokes para el flujo estacionario alrededor de un cilindro. La entrada son coordenadas espaciales bidimensionales y la salida son tres campos escalares: presion, velocidad horizontal y velocidad vertical. El paquete incorpora un esquema de dos etapas con un modelo profesor y un modelo estudiante obtenido por destilacion, seguido de extraccion de estructura y reconstruccion con estructura fija, que es el nucleo del experimento de transferencia de estructura del articulo.

El entrenamiento utilizo los 20.486 puntos de colocacion del conjunto de datos y completo 200.000 pasos de Adam, segun la configuracion incluida en config/config.yaml. El checkpoint seleccionado minimiza las perdidas de residuo fisico y de contorno; la verdad de referencia del campo interior no se empleo ni para entrenar ni para seleccionar el checkpoint. El autor advierte que el muestreo de las ecuaciones fuente y los detalles de transferencia de estructura difieren del protocolo del articulo, por lo que los resultados no deben interpretarse como una reproduccion exacta en condiciones identicas.

## Capacidades

- Prediccion de campos de flujo: dado un punto (x, y), devuelve presion y componentes de velocidad (p, u, v) para el flujo estacionario bidimensional alrededor de un cilindro.
- Entrenamiento de modelo profesor con perdidas fisicas y de contorno.
- Destilacion de conocimiento del profesor a un estudiante.
- Extraccion de estructura de la red entrenada.
- Reconstruccion con estructura fija a partir de la estructura extraida.
- Evaluacion mediante MSE de campo completo frente a la verdad de referencia interior.
- Generacion de visualizaciones de los resultados registrados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Reproduccion de resultados cientificos: ejecutar scripts/inference.py y scripts/result.py sobre el checkpoint incluido para verificar las metricas publicadas (MSE de 7.348e-5 en presion, 2.965e-5 en velocidad horizontal y 1.998e-5 en velocidad vertical) antes de extender el trabajo.
- Investigacion en transferencia de estructura: usar el pipeline de extraccion de estructura y reconstruccion fija para estudiar como se transfiere la estructura aprendida entre configuraciones del mismo problema fisico.
- Destilacion de modelos fisicos: emplear el par profesor-estudiante como banco de pruebas para comparar tecnicas de destilacion en operadores neuronales aplicados a PDE.
- Validacion de solvers de CFD: comparar los campos predichos por la red con simulaciones numericas convencionales en regimen estacionario y baja velocidad para detectar discrepancias.
- Docencia y formacion: el paquete incluye configuracion, scripts y resultados, lo que permite usarlo como ejemplo completo de PINN en cursos de aprendizaje automatico cientifico.
- Punto de partida para nuevos dominios: adaptar el codigo y el flujo de entrenamiento a otras geometrias o condiciones de contorno, reutilizando la infraestructura de perdidas fisicas y de contorno.
- Benchmark interno de infraestructura: al requerir GPU o DCU con PyTorch compatible y un presupuesto de 200.000 pasos, sirve para medir el rendimiento de nodos de computo en cargas de entrenamiento cientifico.

## Benchmarks y rendimiento

| Metrica (MSE de campo completo) | Resultado del paquete | Valor de referencia del articulo |
|---|---|---|
| Presion (p) | 7.348e-5 | 7.838e-4 |
| Velocidad horizontal (u) | 2.965e-5 | 1.854e-4 |
| Velocidad vertical (v) | 1.998e-5 | 1.765e-5 |

El autor senala que la componente vertical queda peor que la referencia del articulo y que las diferencias de protocolo impiden una comparacion equivalente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0.0 GB y no se detalla el tamano del checkpoint.
- GPU recomendadas: no disponible de forma especifica; el autor indica que el entrenamiento requiere un nodo de computo con GPU o DCU y una build de PyTorch compatible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el modelo es pequeno en terminos de datos de entrada, pero el entrenamiento completo de 200.000 pasos sugiere el uso de aceleradores dedicados.
- Opciones de despliegue: ejecucion directa con PyTorch mediante los scripts incluidos (scripts/inference.py, scripts/train.py, scripts/result.py); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Nota de infraestructura: los scripts Slurm especificos del cluster original requieren adaptacion fuera de el.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PsiNN-CylinderFlow-StructureTransfer | PINN para flujo alrededor de cilindro | no disponible | no aplica | Apache 2.0 | Hugging Face y ModelScope |
| Otros paquetes PINN para mecanica de fluidos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo resuelve un unico problema fisico: flujo estacionario bidimensional alrededor de un cilindro; no es generalizable a otras geometrias sin reentrenamiento.
- Los resultados no constituyen una reproduccion exacta del articulo: el muestreo de ecuaciones y los detalles de transferencia de estructura difieren del protocolo original.
- La componente de velocidad vertical obtiene un MSE peor que el valor de referencia del articulo (1.998e-5 frente a 1.765e-5).
- El checkpoint incluido proviene de una ejecucion concreta; otra ejecucion puede producir resultados distintos.
- La verdad de referencia del campo interior solo debe usarse para evaluacion; emplearla en entrenamiento invalidaria la metodologia.
- La licencia Apache 2.0 cubre el codigo del modelo, pero los terminos de redistribucion del conjunto de datos no deben inferirse de ella y deben verificarse por separado.
- La documentacion esta en ingles y chino; no hay soporte multilingue ni textos generados.
- No hay informacion publicada sobre sesgos, alucinacion o robustez fuera del dominio fisico de entrenamiento, ya que el modelo no genera lenguaje.
- Para produccion, es necesario adaptar los scripts de cluster y validar el checkpoint en el entorno destino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/PsiNN-CylinderFlow-StructureTransfer
- Articulo: https://doi.org/10.1038/s41467-025-64624-3
- Conjunto de datos en ModelScope: https://www.modelscope.cn/datasets/OneScience/PsiNN-CylinderFlow
- Dataset original en GitHub: https://github.com/ZitiLiu/Psi-NN/tree/main/Database/flow
