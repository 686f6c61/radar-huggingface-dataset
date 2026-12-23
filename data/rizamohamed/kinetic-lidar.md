# rizamohamed/kinetic-lidar

## Resumen

Kinetic LiDAR es un paquete de inferencia y evaluacion para reproyectar una fotografia de movil a lo largo de una trayectoria de camara grabada, utilizando el mapa de profundidad alineado con la imagen RGB. Lo desarrolla el usuario rizamohamed y se publica en Hugging Face bajo el identificador `rizamohamed/kinetic-lidar`, con pipeline declarado `image-to-video` y etiquetas de sintesis de vistas novedosas, RGB-D, nube de puntos y poses de camara.

Tecnicamente no es un modelo neuronal: el renderizador reconstruye una nube de puntos a partir del primer fotograma y proyecta cada punto sobre las imagenes objetivo, ponderando por cercania y rellenando huecos con una mascara de cobertura suave. No hay pesos aprendidos, por lo que el repositorio ocupa 0.0 GB y la ejecucion es posible en CPU con Python 3.12.

Su relevancia es acotada pero honesta: en un piloto de diez sesiones de iPhone 12 Pro (800 fotogramas objetivo), el metodo alcanza 17.059 dB de PSNR agrupado frente a 16.885 dB de un plano fijo a 0.75 m, es decir, solo 0.174 dB de mejora atribuible a la profundidad medida. La propia model card lo reconoce, lo que lo convierte en una referencia util para calibrar expectativas en pipelines de robtica y vision por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Renderizador basado en nube de puntos sin pesos aprendidos (proyeccion por splatting con ponderacion por profundidad y mascara de cobertura suave) |
| Parametros totales | No disponible (no es un modelo neuronal; no hay pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (entrada: 1 fotograma + mapa de profundidad + trayectoria de camara de T poses) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ingles (etiqueta `en`; el modelo no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | No hay pesos; entrada en archivo NumPy `.npz` y salida en `.npy` |

## Arquitectura y entrenamiento

El pipeline reconstruye una nube de puntos a partir del primer fotograma (RGB de 128 x 128 x 3 mas mapa de profundidad de 128 x 128 en metros, en Z optico registrado al RGB). Cada punto contribuye color a cuatro pixeles cercanos en cada imagen objetivo y los puntos mas cercanos reciben mayor peso. Una mascara de cobertura suave rellena los huecos con colores de la imagen original. No existe entrenamiento, ajuste fino ni RLHF: el sistema es puramente geometrico y determinista.

La entrada se empaqueta en un archivo `.npz` con cinco arrays: `first` (128 x 128 x 3, uint8), `depth` (128 x 128, metros), `cam` (T x 4 x 4, camara a mundo en metros), `K` (3 x 3 o T x 3 x 3, intrinsecos pinhole a 128 x 128) y `time_s` (T timestamps estrictamente crecientes). Los ejes de camara apuntan a derecha, abajo y adelante. Para datos de Record3D, la rotacion bruta debe multiplicarse por `diag(1, -1, -1)` a la derecha, manteniendo la traslacion. Las muestras de profundidad invalidas se sustituyen por la mediana de las profundidades positivas finitas. La salida es un array T x 128 x 128 x 3 en RGB uint8 que incluye la entrada en el indice cero.

## Capacidades

- Reprojeccion de una imagen RGB-D a lo largo de una trayectoria de camara grabada, generando una secuencia de video sintetica.
- Sintesis de vistas novedosas (novel view synthesis) a partir de un unico fotograma y su profundidad.
- Manejo de intrinsecos pinhole por fotograma o compartidos, y de marcas de tiempo para sincronizacion.
- Funcionamiento completamente offline una vez instaladas las dependencias y descargados los archivos.
- Ejecucion en CPU sin GPU, con requisitos de memoria reducidos por la resolucion de trabajo de 128 x 128.
- No soporta tool calling, agentes, razonamiento multi-paso, vision general, audio ni generacion de texto: no es un modelo de lenguaje.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Generacion de videos cortos a partir de una foto y una trayectoria de camara: util para previsualizar movimientos de camara en rodajes o animaticos, ya que el renderizador proyecta la nube de puntos sobre poses arbitrarias sin necesidad de GPU.
- Robotica y navegacion con sensores RGB-D: el paquete acepta poses de camara a mundo y profundidad en metros, lo que permite simular la vista esperada desde una trayectoria planificada y compararla con la observacion real para detectar desviaciones.
- Aumento de datos para vision por computador: al generar vistas sinteticas con poses conocidas se pueden ampliar datasets de entrenamiento para tareas de odometria visual o estimacion de profundidad, siempre que la escena sea estatica.
- Validacion de pipelines de captura (Record3D, ARKit): la convencion documentada de rotacion y traslacion permite comprobar si las poses exportadas por una aplicacion son coherentes con la reprojeccion esperada.
- Docencia y demostraciones de geometria epipolar y reprojeccion: el ejemplo del tablero de ajedrez con un disco naranja a 42 cm y una rejilla a 85 cm ilustra el efecto de paralaje de forma reproducible en CPU.
- Linea base en evaluacion de sintesis de vistas novedosas: al ser un metodo sin pesos, sirve como referencia minima frente a la cual medir modelos neuronales de NVS o de generacion de video condicionada por profundidad.
- Prototipado rapido de efectos de barrido lateral: el script `run.py --demo` produce `sweep.npy` y una tira de cinco fotogramas en `strip.png` para inspeccion visual inmediata.

## Benchmarks y rendimiento

Los resultados publicados corresponden al piloto con diez sesiones de iPhone 12 Pro del dataset Everyday Manipulation 3D (80 objetivos por sesion, unos 5.3 segundos por clip, 800 fotogramas objetivo en total). Las puntuaciones incluyen todos los pixeles objetivo y excluyen el fotograma cero.

| Metodo | RGB MSE (menor es mejor) | PSNR agrupado (mayor es mejor) | PSNR medio por fotograma (mayor es mejor) |
|---|---:|---:|---:|
| Repetir la entrada | 2,922.22 | 13.474 dB | 14.876 dB |
| Plano fijo a 0.75 m | 1,332.11 | 16.885 dB | 18.202 dB |
| Mapa LiDAR (este paquete) | 1,279.89 | 17.059 dB | 18.395 dB |

La mejora del mapa de profundidad medido sobre el plano fijo es de 0.174 dB en PSNR agrupado. El desglose completo esta en `summary.json` del repositorio.

## Requisitos de hardware

- VRAM estimada: 0 GB; el renderizador esta disenado para ejecutarse en CPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente para la resolucion de 128 x 128.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada.
- Opciones de despliegue: ejecucion directa con Python 3.12 en un entorno virtual limpio, instalando dependencias con `pip install -r requirements.txt`; descarga de archivos con `huggingface_hub` mediante `hf download rizamohamed/kinetic-lidar --exclude "*.zip" --exclude "*.gif"`.
- Latencia y throughput: no disponibles en la informacion proporcionada; el coste depende linealmente del numero de fotogramas T y del numero de puntos de la nube reconstruida a partir de 128 x 128 pixeles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de sintesis de vistas novedosas neuronales (NeRF, Gaussian Splatting, modelos de video condicionados por profundidad) en la informacion disponible. La unica comparacion documentada es interna, frente a repetir la entrada y frente a un plano fijo a 0.75 m, recogida en la seccion de benchmarks.

| Alternativa | Parametros | Contexto | Rendimiento en el piloto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kinetic LiDAR | No aplica (sin pesos) | No aplica | 17.059 dB PSNR agrupado | MIT | Hugging Face y GitHub |
| Plano fijo a 0.75 m | No aplica | No aplica | 16.885 dB PSNR agrupado | No disponible | Control interno del piloto |
| Repetir la entrada | No aplica | No aplica | 13.474 dB PSNR agrupado | No disponible | Control interno del piloto |

## Limitaciones y advertencias

- El renderizador asume un mundo estatico: los objetos en movimiento y las superficies que pasan a ser visibles pueden aparecer borrosos o desaparecer.
- Las poses de ARKit pueden incorporar observaciones posteriores de la camara, lo que introduce desviaciones respecto a una trayectoria puramente inercial.
- El piloto selecciono los archivos elegibles mas pequenos de diez sesiones distintas de dos usuarios en el split `train` publico, lo que favorece grabaciones cortas y limita la representatividad.
- La mejora sobre un plano fijo es de solo 0.174 dB en PSNR agrupado: la trayectoria de camara y el plano explican la mayor parte de la ganancia, no la profundidad medida.
- La resolucion de trabajo es de 128 x 128, insuficiente para aplicaciones de produccion que requieran detalle fino.
- Las muestras de profundidad invalidas se sustituyen por la mediana de las profundidades positivas finitas, lo que puede sesgar escenas con grandes regiones sin medida valida.
- La convencion de ejes y la correccion para Record3D (`diag(1, -1, -1)`) deben respetarse estrictamente; un error de signo invalida la reprojeccion.
- El paquete no contiene grabaciones: los datos del piloto son de CaryX AI (Everyday Manipulation 3D, 2026, CC BY 4.0) y deben obtenerse por separado.
- La licencia MIT cubre el codigo, pero el uso de los datos de terceros queda sujeto a su propia licencia CC BY 4.0 con atribucion.
- No procesa lenguaje ni imagenes fuera del formato RGB-D de 128 x 128 especificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rizamohamed/kinetic-lidar
- Codigo fuente y evaluacion: https://github.com/rizamohamedt/kinetic/tree/main/benchmark/pilots/phone
- Coleccion Kinetic: https://huggingface.co/collections/rizamohamed/kinetic-6b24057713635b33e9981ee6
- Demo Kinetic Studio: https://huggingface.co/spaces/rizamohamed/kinetic
- Dataset Everyday Manipulation 3D: https://huggingface.co/datasets/CaryxAI/everyday-manipulation-3d-raw
- Licencia CC BY 4.0 de los datos: https://creativecommons.org/licenses/by/4.0/
