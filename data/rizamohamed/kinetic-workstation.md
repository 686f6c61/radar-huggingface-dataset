# rizamohamed/kinetic-workstation

## Resumen

Kinetic Workstation es un paquete de renderizado y evaluación para síntesis de vistas novedosas (novel-view synthesis) en visión egocéntrica de primera persona, publicado por el usuario rizamohamed en Hugging Face. No es un modelo neuronal con pesos entrenados: es un renderizador geométrico determinista que proyecta los píxeles de una única imagen de entrada sobre superficies horizontales situadas aproximadamente a 50 cm por debajo de la cámara inicial, usando únicamente poses de cámara alineadas con la gravedad y sin sensor de profundidad.

El paquete se distribuye con el pipeline `image-to-video` y está orientado a robótica y cámaras montadas en cabeza (head-mounted). Su relevancia radica en que ofrece una línea base reproducible y ejecutable en CPU, sin pesos aprendidos, para predecir cómo se desplaza una superficie de trabajo a través del campo de visión de una cámara. En el piloto EMG-1 de 30 clips alcanza 17,750 dB de PSNR medio por fotograma frente a 17,123 dB de una línea base de cinco planos de profundidad.

El repositorio tiene un tamaño de 0,0 GB, 24 descargas y 0 likes en el momento de la consulta, con licencia MIT e idioma inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Renderizador geométrico determinista (proyección de píxeles sobre superficies horizontales); sin pesos neuronales aprendidos |
| Parametros totales | No aplica (0 parámetros aprendidos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Inglés (documentación y metadatos) |
| Licencia | MIT |
| Formato de pesos | No hay pesos; entrada en archivo NumPy `.npz` y salida en `.npy` (RGB uint8) |

## Arquitectura y entrenamiento

La arquitectura es un renderizador geométrico implementado en `workstation.py`. Proyecta los píxeles de una imagen rectificada de 128 × 128 × 3 sobre superficies horizontales situadas alrededor de 50 cm por debajo de la cámara inicial, y añade una capa de primer plano elevada que aproxima manos y objetos cercanos a la parte inferior central de la vista. La entrada es un archivo NumPy con cuatro arrays: `first` (imagen RGB rectificada, uint8, 128 × 128 × 3), `cam` (matriz de cámara a mundo de T × 4 × 4 en metros, con eje +Y hacia abajo), `K` (intrínsecos de cámara pinhole de 3 × 3 tras redimensionar a 128 × 128) y `time_s` (marcas de tiempo crecientes en segundos). La salida es un array de T × 128 × 128 × 3 RGB uint8, donde el índice cero contiene la imagen de entrada.

No hay entrenamiento con datos ni optimización de parámetros: los priors geométricos están diseñados a mano y seis clips informaron ese diseño. El piloto EMG-1 3-channel v1.0.1 cubre 30 clips rectificados head-left procedentes de diez station-days, con 80 imágenes futuras por clip a lo largo de unos 2,67 segundos (2.400 objetivos en total). La evaluación usa los datos de EMG-1 de Encord (2026, CC BY 4.0); el paquete no contiene grabaciones.

## Capacidades

- Síntesis de vistas novedosas a partir de una única imagen y una trayectoria de cámara conocida.
- Predicción de secuencias de vídeo (image-to-video) de 80 fotogramas sobre unos 2,67 segundos.
- Funcionamiento en CPU sin pesos aprendidos ni sensor de profundidad.
- Uso de poses de cámara alineadas con la gravedad para colocar la superficie de trabajo.
- Incorporación de odometría posterior mediante observaciones de cámara adicionales.
- Aproximación de una capa de primer plano para manos y objetos cercanos.
- Ejecución offline una vez instaladas las dependencias.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Evaluación de líneas base en investigación de visión egocéntrica: sirve como referencia reproducible y sin aprendizaje para comparar métodos de síntesis de vistas novedosas en cámaras montadas en cabeza, con métricas de PSNR y MSE sobre 2.400 objetivos.
- Prototipado rápido de robótica de escritorio: permite previsualizar cómo una superficie de trabajo entra y sale del campo de visión de una cámara descendente antes de desplegar un modelo neuronal o un sensor de profundidad.
- Generación de datos sintéticos de entrenamiento: al proyectar una imagen sobre superficies horizontales con una trayectoria de cámara arbitraria, se pueden producir secuencias etiquetadas para preentrenar modelos de odometría o de predicción de movimiento.
- Validación de pipelines de odometría: el renderizador acepta poses de cámara a mundo en metros con eje +Y hacia abajo, por lo que se puede usar para comprobar la coherencia de convenciones de gravedad y ejes en un sistema de seguimiento.
- Demostración educativa de geometría de cámara pinhole: el código y el demo sintético de mesa con disco naranja ilustran la relación entre intrínsecos `K`, poses `cam` y proyección sobre planos horizontales.
- Análisis de sensibilidad geométrica: permite medir cómo degradan el error variaciones de altura de escritorio, vistas laterales o gravedad incorrecta, útil para definir requisitos de calibración en un producto.
- Generación de tiras de comparación visual: el script de demo produce `strip.png` con cinco fotogramas muestreados de `sweep.npy` para inspección cualitativa rápida.

## Benchmarks y rendimiento

Resultados del piloto EMG-1 (30 clips, 80 imágenes futuras por clip, todos los píxeles de 2.400 objetivos, excluyendo el fotograma cero):

| Metodo | RGB MSE ↓ | Pooled PSNR ↑ | Mean frame PSNR ↑ |
|---|---:|---:|---:|
| Repetir la entrada | 3.409,07 | 12,804 dB | 14,312 dB |
| Cinco planos de profundidad | 1.748,39 | 15,704 dB | 17,123 dB |
| Workstation | 1.558,91 | 16,203 dB | 17,750 dB |

En los 24 clips reservados para la revisión, el PSNR medio por fotograma alcanzó 17,603 dB frente a 14,157 dB de la repetición de la entrada. Todos los clips habían aparecido en una evaluación previa de la línea base. El desglose de puntuaciones está en `summary.json`.

## Requisitos de hardware

- VRAM: no aplica; el renderizador no usa GPU ni pesos.
- CPU: suficiente; el demo y la inferencia se ejecutan en CPU.
- GPU recomendadas: no aplica (no requiere GPU).
- Compatibilidad con GPU de consumo: irrelevante, funciona sin GPU.
- Despliegue: Python 3.12 en un entorno virtual limpio, con `huggingface_hub` para descargar el repositorio y las dependencias de `requirements.txt`; ejecución mediante `python run.py --demo` o `python run.py --input clip.npz --output predicted.npy`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: el repositorio ocupa 0,0 GB (se excluyen `*.zip` y `*.gif` en la descarga recomendada).

## Comparativa con modelos similares

| Metodo | Tipo | Pesos aprendidos | Entrada | Mean frame PSNR (EMG-1) | Licencia |
|---|---|---|---|---|---|
| Workstation | Renderizador geométrico | No | Imagen + poses de cámara | 17,750 dB | MIT |
| Cinco planos de profundidad | Línea base geométrica | No | Imagen + poses de cámara | 17,123 dB | No disponible |
| Repetir la entrada | Línea base trivial | No | Imagen | 14,312 dB | No disponible |

No se dispone de comparación con modelos neuronales de síntesis de vistas novedosas o de image-to-video en la información proporcionada.

## Limitaciones y advertencias

- El renderizador asume movimiento conocido: no puede predecir cómo una persona manipula tela u objetos deformables.
- El suavizado puede reducir el error a costa de perder detalle.
- Las vistas laterales, una gravedad incorrecta y alturas de escritorio inusuales degradan la geometría.
- La capa de primer plano es una aproximación para manos y objetos cerca de la parte inferior central; no modela geometría 3D real de esos elementos.
- Requiere poses de cámara a mundo en metros con eje +Y hacia abajo y cámara pinhole con intrínsecos fijos tras redimensionar a 128 × 128; una convención de ejes incorrecta invalida la salida.
- Resolución de trabajo fija de 128 × 128 píxeles.
- Los seis clips que informaron los priors y los 24 de revisión ya habían aparecido en una evaluación previa de la línea base, por lo que la evaluación no es completamente independiente.
- Licencia MIT en el paquete; los datos EMG-1 de Encord se distribuyen bajo CC BY 4.0 y el paquete no incluye grabaciones.
- No es un modelo de lenguaje: no genera texto, código ni razonamiento, y no soporta tool calling ni agentes.
- Riesgo de sesgo: no aplica en el sentido habitual de modelos entrenados; el sesgo es geométrico (suposición de superficies horizontales a ~50 cm).

## Enlaces

- Hugging Face: https://huggingface.co/rizamohamed/kinetic-workstation
- Código y evaluación: https://github.com/rizamohamedt/kinetic/tree/main/benchmark/pilots/emg_v2
- Colección Kinetic: https://huggingface.co/collections/rizamohamed/kinetic-6b24057713635b33e9981ee6
- Demo Kinetic Studio: https://huggingface.co/spaces/rizamohamed/kinetic
- Dataset EMG-1 (Encord): https://github.com/encord-team/EMG-1
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
