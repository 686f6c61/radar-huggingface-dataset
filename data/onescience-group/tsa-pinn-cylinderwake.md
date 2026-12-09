# OneScience-Group/TSA-PINN-CylinderWake

## Resumen

TSA-PINN-CylinderWake es un paquete de reproduccion de un experimento de dinámica de fluidos computacional (CFD) basado en redes neuronales informadas por la fisica (PINN, physics-informed neural networks). Lo publica la organizacion OneScience-Group en Hugging Face y reproduce el caso de referencia de estela de cilindro a numero de Reynolds Re=100 descrito en el articulo "Physics-informed neural networks with trainable sinusoidal activation functions" (Khademi, 2025). No es un modelo de lenguaje: es una red neuronal de 4 capas y 50 unidades por capa que predice los campos de velocidad y presion a partir de coordenadas espacio-temporales.

El modelo resuelve un problema clasico de validacion en CFD: reconstruir el flujo alrededor de un cilindro a bajo Reynolds a partir de datos dispersos, imponiendo las ecuaciones de Navier-Stokes como restriccion en la funcion de perdida. La innovacion del trabajo original es el uso de funciones de activacion sinusoidales entrenables (TSA, trainable sinusoidal activation), que mejoran la capacidad de la red para representar soluciones de alta frecuencia sin explotar el numero de parametros.

Su relevancia practica es acotada: sirve como referencia reproducible y como banco de pruebas para quien investigue PINN en mecanica de fluidos. El repositorio pesa 0,1 GB e incluye un checkpoint entrenado (`weight/best_model.pt`, actualizacion 3956) con errores relativos L2 medidos frente a DNS de 0,021981 para la componente u y 0,083490 para v en t=10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PINN feedforward, 4 capas de 50 unidades, activaciones sinusoidales entrenables (TSA) |
| Parametros totales | no disponible (red pequena; el repo completo ocupa 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: coordenadas espacio-temporales x, y, t) |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante, `best_model.pt`) |
| Idiomas soportados | en (documentacion en ingles y chino) |
| Licencia | other (terminos no especificados; los del dataset original deben verificarse aparte) |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La red es un perceptron multicapa de cuatro capas con 50 unidades cada una, que mapea las coordenadas de entrada (x, y, t) a las salidas (u, v, p). La particularidad es el uso de activaciones sinusoidales con frecuencia entrenable en lugar de las habituales tanh o ReLU, lo que permite a la red ajustar su banda de frecuencias durante el entrenamiento y capturar mejor las estructuras periodicas de la estela de von Karman. La funcion de perdida combina el residuo de las ecuaciones de Navier-Stokes con los datos de contorno y observaciones internas.

El entrenamiento configurado en el repositorio consta de 4000 actualizaciones (`scripts/train.py`), ejecutables en GPU o DCU. El checkpoint incluido corresponde a la actualizacion 3956. Los datos de referencia son el archivo `cylinder_nektar_wake.mat` del repositorio de los autores originales, que no se incluye en este repo de Hugging Face y debe descargarse por separado. No se documentan en la informacion disponible el numero de puntos de colocacion, la composicion exacta del dataset ni si hubo tecnicas de RLHF o ajuste fino adicional (no aplicables a este tipo de modelo).

## Capacidades

- Prediccion de campos de velocidad (u, v) y presion (p) en el dominio espacio-temporal del caso de estela de cilindro a Re=100.
- Evaluacion de soluciones continuas en el espacio y el tiempo, sin malla, a partir de coordenadas arbitrarias.
- Reproduccion de un experimento cientifico con checkpoint verificado por SHA256 (`5fadc91405b4741288750c775c09d043c205a625e630d1ee2a9e8b5022712e0f`).
- Ejecucion de inferencia (`scripts/inference.py`), postprocesado (`scripts/result.py`) y reentrenamiento completo (`scripts/train.py`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues; no es un modelo generativo de texto.

## Casos de uso

- Validacion de metodologias PINN: el paquete sirve como referencia reproducible para comparar nuevas variantes de activacion o de funcion de perdida contra un resultado publicado con errores L2 conocidos.
- Docencia en CFD y aprendizaje automatico cientifico: el caso de estela de cilindro a Re=100 es un ejemplo canonico que se puede ejecutar de principio a fin en una sola GPU, incluido el reentrenamiento de 4000 actualizaciones.
- Benchmark interno de infraestructura: al ser un entrenamiento corto, es util para comprobar el correcto funcionamiento de entornos con GPU o DCU antes de lanzar experimentos mayores.
- Estudio de activaciones sinusoidales: permite aislar el efecto de las TSA frente a activaciones convencionales en un problema con solucion de referencia DNS.
- Reproducibilidad de publicaciones: el checkpoint con hash verificado y los errores medidos permiten auditar la reproducibilidad del articulo original.
- Prototipado de surrogate models en aerodinamica: sirve de plantilla para adaptar la misma arquitectura a otros dominios con ecuaciones en derivadas parciales similares.

## Benchmarks y rendimiento

| Metrica (t=10) | Este checkpoint | Articulo original |
|---|---|---|
| Error relativo L2 en u | 0,021981 | 0,01960 |
| Error relativo L2 en v | 0,083490 | 0,06630 |

El propio autor advierte que la convencion de evaluacion agregada del articulo no esta completamente especificada, por lo que la comparacion no es estrictamente equivalente. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; la red de 4x50 unidades y el entrenamiento de 4000 actualizaciones caben holgadamente en cualquier GPU consumer (menos de 1 GB en la mayoria de configuraciones).
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el autor menciona GPU y DCU como plataformas de entrenamiento.
- Cabe en GPU consumer: si, practicamente en cualquier modelo (GTX 10xx en adelante, RTX 20xx/30xx/40xx).
- Opciones de despliegue: scripts Python del propio repositorio (`inference.py`, `result.py`, `train.py`) con PyTorch; no se contemplan vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TSA-PINN-CylinderWake | 4x50 (MLP) | no aplica | L2 u=0,021981 / v=0,083490 (t=10) | other | Hugging Face, ModelScope |
| PINN con activaciones convencionales (tanh) | similar | no aplica | no disponible | no disponible | implementaciones multiples |
| PINN original del articulo (Khademi, 2025) | similar | no aplica | L2 u=0,01960 / v=0,06630 | no disponible | GitHub del autor |

No se dispone de datos suficientes para una comparativa cuantitativa con otras variantes de PINN en el mismo caso.

## Limitaciones y advertencias

- Modelo de proposito muy especifico: solo predice el caso de estela de cilindro a Re=100; no generaliza a otras geometrias, numeros de Reynolds o fluidos sin reentrenamiento.
- No es un modelo de lenguaje ni un asistente: carece de cualquier capacidad de generacion de texto, codigo o razonamiento simbolico.
- El dataset de referencia (`cylinder_nektar_wake.mat`) no se incluye en el repositorio y debe descargarse del GitHub de los autores o de ModelScope; sus terminos de uso deben verificarse por separado.
- La licencia "other" no especifica condiciones de uso comercial; se recomienda contactar con los autores antes de cualquier despliegue productivo.
- Riesgo de extrapolacion fuera del dominio de entrenamiento: las PINN pueden producir predicciones fisicamente inconsistentes fuera del rango espacio-temporal cubierto por los datos.
- La comparacion con el articulo original no es estrictamente equivalente por diferencias en la convencion de evaluacion agregada.
- El checkpoint incluido corresponde a la actualizacion 3956, no al final del entrenamiento configurado (4000); puede no ser el optimo absoluto.
- Documentacion bilingue (ingles y chino) pero sin guia detallada de parametros fisicos ni de configuracion avanzada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/TSA-PINN-CylinderWake
- Articulo original (PDF, Polytechnique Montreal): https://publications.polymtl.ca/65937/1/2025_Khademi_Physics-informed_neural_networks_trainable.pdf
- Repositorio de los autores en GitHub: https://github.com/AmirhosseinnnKhademi/TSA-PINN
- Dataset en ModelScope: https://www.modelscope.cn/datasets/OneScience/TSA-PINN-CylinderWake
