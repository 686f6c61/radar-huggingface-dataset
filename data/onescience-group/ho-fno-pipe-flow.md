# OneScience-Group/HO-FNO-Pipe-Flow

## Resumen

HO-FNO-Pipe-Flow es un paquete de reproduccion del experimento Pipe del articulo Higher-Order Fourier Neural Operator (HO-FNO), publicado por el grupo OneScience. No es un modelo de lenguaje: es un operador neuronal espectral entrenado para resolver un problema concreto de dinamica de fluidos computacional (CFD), la prediccion del campo de velocidad horizontal en el interior de una tuberia. El modelo mapea dos canales de coordenadas de la tuberia a un campo de velocidad sobre una malla de 129 x 129, mediante un operador espectral de ocho capas y segundo orden.

El interes del artefacto es de reproducibilidad: incluye los pesos entrenados (`weight/best_model.pth`, epoca 494), scripts de inferencia, evaluacion y entrenamiento, y los resultados registrados. El error relativo L2 medio en 200 casos de test es 0,004887735, practicamente identico al 0,0049 reportado en el articulo original, lo que convierte al repositorio en una referencia verificable para quien quiera comparar implementaciones de operadores neuronales en regimenes de flujo en tuberia.

El repositorio es pequeno (0,1 GB) y no incluye el dataset: el conjunto Pipe de 2310 muestras debe descargarse por separado desde el repositorio oficial del articulo o desde el dataset de OneScience en ModelScope. La licencia del codigo es Apache 2.0, mientras que los datos subyacentes tienen terminos de origen propios que deben consultarse antes de su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Operador neuronal de Fourier de orden superior (HO-FNO), 8 capas, operador espectral de segundo orden |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de secuencia; entrada 2 canales sobre malla 129 x 129) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo numerico); la documentacion esta en ingles y chino |
| Licencia | Apache 2.0 (codigo); datos Pipe con terminos de origen propios |
| Formato de pesos | PyTorch `.pth` (`weight/best_model.pth`) |

## Arquitectura y entrenamiento

La arquitectura es un operador neuronal de Fourier de orden superior con ocho capas y operador espectral de segundo orden. Toma como entrada dos canales correspondientes a las coordenadas de la tuberia y produce como salida el campo de velocidad horizontal discretizado en una malla de 129 x 129. El enfoque HO-FNO extiende el FNO clasico incorporando productos de orden superior en el dominio espectral, lo que permite representar interacciones no lineales que el FNO de primer orden aproxima con dificultad.

El entrenamiento se realizo durante 500 epocas sobre el dataset Pipe de 2310 muestras. El checkpoint incluido corresponde a la epoca 494 y su SHA256 es `9d71053c64b62a6fc6f867108c29d2cc0d277d667a3504dc073a6b56072981d4`. No se documentan en la informacion disponible detalles sobre composicion exacta del dataset, funcion de perdida, hiperparametros de optimizacion ni si hubo tecnicas de regularizacion adicionales. El script `scripts/train.py` permite repetir el entrenamiento en un entorno con acelerador GPU o DCU.

## Capacidades

- Prediccion de campos de velocidad horizontal en flujo de tuberia sobre mallas de 129 x 129 a partir de dos canales de coordenadas.
- Aproximacion de la solucion de un operador de EDP (ecuaciones de Navier-Stokes en regimen de tuberia) mediante aprendizaje, sin resolver numericamente el sistema en inferencia.
- Generalizacion a casos no vistos dentro de la distribucion del dataset Pipe: error relativo L2 medio de 0,004887735 en 200 casos de test.
- Inferencia y evaluacion reproducibles mediante `scripts/inference.py` y `scripts/result.py`.
- Reentrenamiento reproducible con `scripts/train.py` (500 epocas).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: es un modelo numerico de proposito especifico.

## Casos de uso

- Validacion de implementaciones de HO-FNO: sirve como referencia reproducible con pesos y metricas publicadas para comprobar que una reimplementacion del operador alcanza el mismo error L2 (0,0049) en el benchmark Pipe.
- Prototipado de sustitutos (surrogates) de CFD en diseno de tuberias: el modelo predice el campo de velocidad sin ejecutar un solver, lo que permite explorar configuraciones geometricas en segundos en lugar de minutos u horas.
- Generacion de datos sinteticos para entrenamiento: los campos de velocidad predichos pueden aumentar conjuntos de datos CFD pequenos, como el Pipe de 2310 muestras, en fases de preentrenamiento de otros modelos.
- Estudio comparativo de operadores neuronales: al ser un artefacto aislado con metricas claras, es util para comparar FNO clasico, HO-FNO y alternativas sobre el mismo dataset.
- Docencia e investigacion en aprendizaje de operadores: el paquete incluye scripts de entrenamiento e inferencia que permiten reproducir el experimento completo en un curso o laboratorio.
- Integracion en pipelines de simulacion inversa: combinado con un optimizador externo, el subrogado rapido permite buscar condiciones de contorno que produzcan un perfil de velocidad objetivo en la tuberia.
- Verificacion de infraestructura GPU/DCU: el script de entrenamiento de 500 epocas sirve como carga de trabajo de referencia para validar entornos de aceleracion.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Error relativo L2 medio (200 casos de test) | 0,004887735 |
| Error relativo L2 reportado en el articulo (configuracion Pipe) | 0,0049 |
| Epoca del checkpoint incluido | 494 (de 500) |
| Tamano del dataset Pipe | 2310 muestras |

No se han publicado en la informacion disponible resultados comparativos frente a otros operadores neuronales ni curvas de error por regimen de flujo.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repositorio ocupa 0,1 GB y la malla de salida es de 129 x 129, por lo que la huella de inferencia es reducida, pero no se documenta una cifra concreta.
- GPU recomendadas: el autor indica un entorno GPU/DCU compatible con PyTorch; no especifica modelos concretos.
- GPU de consumo: no confirmado; por el tamano del artefacto es plausible que quepa en GPUs de consumo, pero no hay dato oficial.
- Despliegue: scripts Python propios (`scripts/inference.py`, `scripts/result.py`, `scripts/train.py`) sobre PyTorch, NumPy, PyYAML y Matplotlib. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / malla | Rendimiento | Licencia |
|---|---|---|---|---|---|
| HO-FNO-Pipe-Flow | HO-FNO, 8 capas, 2.º orden | no disponible | malla 129 x 129 | L2 rel. 0,004887735 (test) | Apache 2.0 |
| FNO clasico (referencia del articulo) | FNO de primer orden | no disponible | no disponible | no disponible en la informacion | no disponible |
| Otras reproducciones de HO-FNO | HO-FNO | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo de proposito especifico: solo predice velocidad horizontal en flujo de tuberia sobre malla 129 x 129; no es un modelo de lenguaje ni admite otras tareas.
- El dataset no esta incluido en el repositorio; sin `Pipe_X.npy`, `Pipe_Y.npy` y `Pipe_Q.npy` en `data/` los scripts no se pueden ejecutar.
- El error de 0,0049 esta medido sobre la distribucion del dataset Pipe; el comportamiento fuera de esa distribucion (otras geometrias, numeros de Reynolds o regimenes) no esta documentado.
- Los datos Pipe tienen terminos de origen propios distintos de la licencia Apache 2.0 del codigo; es necesario consultar el proyecto original antes de reutilizarlos.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma en el sentido habitual, al no tratarse de un modelo generativo de texto.
- El checkpoint corresponde a la epoca 494, no a la 500; pequenas diferencias frente a un reentrenamiento completo son esperables.
- No se publican estimaciones de latencia, throughput ni requisitos de VRAM, lo que dificulta planificar el despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/HO-FNO-Pipe-Flow
- Articulo HO-FNO: https://arxiv.org/abs/2606.28122
- Repositorio oficial del articulo: https://github.com/AlexColagrande/HO-FNO
- Dataset Pipe en ModelScope: https://www.modelscope.cn/datasets/OneScience/HO-FNO-Pipe
