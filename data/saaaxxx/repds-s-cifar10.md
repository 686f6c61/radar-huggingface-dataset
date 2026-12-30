# saaaxxx/repds-s-cifar10

## Resumen

RepDS-S sobre CIFAR-10 es una reproducción independiente y no oficial del metodo RepDS (Fast Randomized Smoothing via Representation Space Denoising) de Jeongjin Shin y Jongheon Jeong, presentado en ICLR 2027. El modelo clasifica imagenes de 32×32 en las diez clases de CIFAR-10 añadiendo ruido gaussiano repetido (N = 10.000 muestras, N0 = 100, alpha = 0.001) y emitiendo una votacion mayoritaria que aporta una garantia matematica de robustez frente a perturbaciones adversarias L2 acotadas.

Su novedad frente a la suavizacion aleatoria clasica es que entrena al codificador de imagenes (DINOv2 ViT-S/14) para producir directamente caracteristicas limpias a partir de la imagen ruidosa, evitando el costoso paso de limpieza con modelos de difusion que emplean los metodos previos. El resultado es un clasificador certificado mas rapido de evaluar. El repositorio tiene un tamano de 0,1 GB, 33.070.346 pesos y una licencia Apache 2.0.

Es relevante ahora porque reproduce, dentro del ruido de muestreo, las cifras del paper en CIFAR-10 con una unica semilla y un coste total de entrenamiento y certificacion de unos 16 dolares (3 horas en una H100), y publica scripts y certificados por imagen para permitir su verificacion independiente. No obstante, no es un modelo de proposito general: solo cubre diez clases y no debe usarse para decisiones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision DINOv2 ViT-S/14 (base facebook/dinov2-small) con bloques de refinamiento y cabeza de clasificacion de anchura 512 con GELU |
| Parametros totales | 33.070.346 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes de 32×32; sin ventana de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision sin capacidades de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo parte de **facebook/dinov2-small** (ViT-S/14) y lo adapta siguiendo RepDS: en lugar de limpiar la imagen ruidosa con un modelo de difusion antes de clasificarla, se entrena el propio codificador para recuperar caracteristicas limpias directamente desde la entrada con ruido. Sobre el codificador se anaden bloques de refinamiento y una cabeza de clasificacion (anchura 512, activacion GELU). Los pesos del patch embedding, las embeddings de clase y posicion permanecen congelados durante el entrenamiento.

El proceso de entrenamiento sigue el apendice E.2 del paper: 150.000 actualizaciones de recuperacion de caracteristicas (lote 256), 50.000 actualizaciones combinando perdidas de clasificacion y consistencia (lote 128, dos vistas ruidosas) y un ajuste final de la cabeza de 600 pasos. Se uso precision BF16, recorte de gradiente a 1.0 y frecuencias sinusoidales para el noise-embedder. La ejecucion completa duro unas 3 horas en una H100. Algunos detalles no especificados en el paper (como la forma exacta del noise-embedder o el ancho de la cabeza) fueron elegidos por el autor y estan marcados como `UNSTATED` en el codigo.

## Capacidades

- Clasificacion de imagenes de 32×32 en las diez clases de CIFAR-10 con certificado de robustez L2.
- Suavizacion aleatoria con garantia matematica: el modelo proporciona un radio certificado L2 por imagen usando los parametros N0 = 100, N = 10.000, alpha = 0.001.
- Uso con cualquier nivel de ruido gaussiano σ (0.25, 0.5, 1.0) pasando el valor de σ al invocar el modelo; el mismo modelo cubre todos los niveles.
- Salida per-imagen: clasificacion y certificado (radio, ACR), disponibles en la carpeta `results/`.
- Verificacion con el codigo de referencia de Cohen et al. (2019) mediante `check/check_app.py`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision de alta resolucion ni capacidades multilingues.

## Casos de uso

- **Investigacion en robustez adversaria**: replicar o comparar cifras de certificados de suavizacion aleatoria; el repositorio permite ejecutar `load.py` con distintos σ y verificar con `check/check_app.py` frente al codigo de Cohen et al.
- **Evaluacion de metodos RepDS**: servir como referencia publica para pruebas de reparacion de codigo o de implementaciones alternativas del metodo (por ejemplo, comprobar que perdidas, certificado o inicializacion funcionan con `test_repds.py`).
- **Benchmark de pipelines de certificacion**: el conjunto de scripts (`smooth.py`, `load.py`) permite medir tiempos de certificacion N = 100.000 o comparar el coste con metodos basados en difusion.
- **Estudios de reproducibilidad**: una unica semilla y una verificacion en otro subconjunto de 500 imagenes hacen de este modelo un punto de partida para experimentos de reproducibilidad y estimacion del ruido de muestreo (±4 puntos con 500 imagenes).
- **Depuracion de entornos de suavizacion aleatoria**: la implementacion escrita desde el paper (con ayuda de Claude) y los tests incluidos sirven para comprobar entornos de certificacion sobre CIFAR-10 antes de escalar a otros datasets.
- **Educacion**: ejemplo didactico de suavizacion aleatoria, garantia L2 y comparacion entre metodos de limpieza con difusion y RepDS, ejecutable en una H100 (o con paciencia en GPU de usuario, aunque se recomienda GPU).

## Benchmarks y rendimiento

Exactitud certificada: porcentaje de 500 imagenes de test clasificadas correctamente y garantizadas a un radio L2 dado (pixeles normalizados a 0-1). ACR es el radio certificado medio. Ambas partes usan N0 = 100, N = 10.000, alpha = 0.001. Porcentajes excepto ACR.

| noise σ | | r = 0 | 0.25 | 0.5 | 0.75 | 1.0 | ACR |
|---|---|---|---|---|---|---|---|
| 0.25 | this model | 90.6 | 81.0 | 65.4 | 48.4 | 0.0 | 0.565 |
| 0.25 | paper | 90.8 | 80.6 | 68.0 | 46.8 | – | 0.569 |
| 0.5 | this model | 75.8 | 66.8 | 58.8 | 47.8 | 37.4 | 0.729 |
| 0.5 | paper | – | 68.0 | 58.2 | 49.0 | 37.0 | 0.739 |
| 1.0 | this model | 53.8 | 47.6 | 41.4 | 35.4 | 29.8 | 0.688 |

Las filas del paper proceden de sus tablas 5, 8 y 9; no publica resultado con N = 10.000 para σ = 1.0. En σ = 0.25, con N = 10.000 no puede certificarse un radio mayor que ~0.80, de ahi el 0.0.

Verificacion independiente con el codigo de referencia de Cohen et al. (2019), sobre 500 imagenes distintas (indices 10, 30, 50, ...):

| noise σ | r = 0 | 0.25 | 0.5 | 0.75 | 1.0 | ACR |
|---|---|---|---|---|---|---|
| 0.25 | 87.8 | 77.8 | 64.8 | 44.6 | 0.0 | 0.545 |
| 0.5 | 73.6 | 66.2 | 55.8 | 44.0 | 34.6 | 0.692 |

Estas cifras estan de 1 a 4 puntos por debajo del primer conjunto y del paper; cada diferencia cabe dentro del ruido de muestreo de 500 imagenes, pero todas apuntan en la misma direccion.

## Requisitos de hardware

- Una GPU es muy recomendada: la certificacion con N0 = 100 y N = 10.000 implica miles de pases por imagen; el entrenamiento completo tomo unas 3 horas en una H100.
- VRAM estimada: no disponible explicitamente en la informacion; los 33 millones de pesos en BF16 ocupan ~66 MB, pero el coste dominante es el numero de pases, no la memoria.
- GPU recomendadas: H100 (utilizada para el entrenamiento y certificacion de referencia); en consumer GPU la inferencia es posible pero los tiempos de certificacion seran altos porque no hay datos publicados de compatibilidad en RTX 4090 u otras.
- Despliegue: scripts propios del repositorio (`load.py`, `smooth.py`, `repds.py`, `train.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que no comparo la velocidad con el paper porque el hardware diferia.
- Coste total de entrenamiento y certificacion: aproximadamente 16 dolares. El entrenamiento se ejecuto en Modal (`modal_app.py`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RepDS-S (este) | 33.070.346 | no aplica (32×32) | exactitud certificada 90.6 (r=0, σ=0.25), 75.8 (σ=0.5), 53.8 (σ=1.0) | apache-2.0 | Hugging Face |
| Metodo original RepDS (paper) | no disponible | no aplica (32×32) | cifras de tabla 2 del paper: 83.2 / 70.0 / 52.2 / 38.4 a radios 0.25/0.5/0.75/1.0 (N=100.000) | no disponible | codigo publico no encontrado en diciembre de 2026 |
| Suavizacion aleatoria con difusion (metodos previos) | no disponible | no aplica (32×32) | no disponible | no disponible | referencia locuslab/smoothing (metodo clasico, no difusion) |

No se dispone de mas comparativas concretas: el autor no reejecuto metodos baseline ni abordo ImageNet u otros experimentos del paper.

## Limitaciones y advertencias

- **Solo CIFAR-10**: diez clases e imagenes de 32×32; no debe utilizarse para decisiones reales.
- **Ruido de muestreo**: con 500 imagenes, el margen es de ±4 puntos, por lo que las diferencias pequenas en cualquier direccion no son concluyentes. La tabla principal del paper (tabla 2, con N = 100.000) no se ejecuto y no debe compararse con las cifras de este repositorio.
- **Una unica semilla**: no se evaluo la variabilidad entre entrenamientos.
- **Cobertura de la garantia**: el certificado cubre solo pequenas alteraciones L2; no dice nada sobre rotaciones, recortes u otras imagenes.
- **Rendimiento ligeramente inferior**: en el reexamen independiente las cifras quedan de 1 a 4 puntos por debajo del paper, posiblemente porque el paper no especifica que 500 imagenes uso.
- **No cubre otros experimentos**: ImageNet y el resto de experimentos del paper no se intentaron; no se comparo velocidad ni baselines.
- **Detalles no especificados**: varios hiperparametros fueron elegidos por el autor y marcados como `UNSTATED` en el codigo (`train.py`), por lo que pequeñas diferencias con el paper pueden deberse a estas decisiones.
- **Licencia Apache 2.0**: permite uso comercial, pero dado el alcance limitado del modelo (clasificacion binaria/decenal de imagenes 32×32 sin garantia fuera de L2), su aplicacion practica en produccion es dudosa.
- **Sesgos**: no se documentan analisis de sesgo; CIFAR-10 tiene un dominio y composicion fijos que no reflejan entornos reales.

## Enlaces

- [Hugging Face: saaaxxx/repds-s-cifar10](https://huggingface.co/saaaxxx/repds-s-cifar10)
- [Paper RepDS (OpenReview)](https://openreview.net/forum?id=l69cFqdnt6)
- [Codigo de referencia de Cohen et al. (locuslab/smoothing)](https://github.com/locuslab/smoothing)
- [Modelo base facebook/dinov2-small](https://huggingface.co/facebook/dinov2-small)
- [Dataset uoft-cs/cifar10](https://huggingface.co/datasets/uoft-cs/cifar10)
