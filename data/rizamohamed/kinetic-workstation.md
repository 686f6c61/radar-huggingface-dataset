# rizamohamed/kinetic-workstation

## Resumen

Kinetic Workstation es un paquete para la síntesis de vistas y la generación de vídeo a partir de una única imagen RGB, desarrollado por rizamohamed. Dado un fotograma inicial de una escena de escritorio y una trayectoria de cámara conocida, el sistema renderiza la secuencia de imágenes que vería una cámara de cabeza en movimiento. El problema que resuelve es la predicción de vistas futuras en escenarios egocéntricos de robótica, sin necesidad de sensores de profundidad ni de pesos aprendidos.

Su relevancia radica en que propone un enfoque puramente geométrico y determinista: proyecta los píxeles sobre superficies horizontales situadas aproximadamente 50 cm por debajo de la cámara inicial y aproxima manos y objetos cercanos mediante una capa elevada en primer plano. El renderizador se ejecuta en CPU con Python 3.12, lo que lo hace desplegable en entornos sin GPU. El repositorio de Hugging Face tiene un tamaño de 0,0 GB, lo que indica que no contiene pesos del modelo, sino código fuente, un script de demostración y las dependencias.

La ficha corresponde al paquete `rizamohamed/kinetic-workstation`, con pipeline `image-to-video`, licencia MIT e idioma inglés. El autor lo presenta como un piloto de estación de trabajo validado sobre el conjunto EMG-1 de Encord.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Renderizador geométrico determinista (proyección de píxeles sobre planos horizontales y capa de primer plano); sin red neuronal ni pesos aprendidos |
| Parametros totales | No disponible (no hay pesos aprendidos) |
| Parametros activos | No disponible (no aplica, no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la entrada es una imagen de 128 × 128 × 3 y una trayectoria de cámara de T poses) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | Inglés (etiqueta `en` en la model card) |
| Licencia | MIT (código); los datos de crédito EMG-1 de Encord son CC BY 4.0 |
| Formato de pesos | No disponible (no hay pesos; la salida es un array NumPy `.npy` de forma T × 128 × 128 × 3 RGB uint8) |

## Arquitectura y entrenamiento

Kinetic Workstation no es un modelo neuronal: es un renderizador geométrico escrito en Python. La entrada es un archivo NumPy `.npz` con cuatro arrays: `first` (imagen RGB rectificada de 128 × 128 × 3, uint8), `cam` (matrices de transformación cámara-mundo de forma T × 4 × 4 en metros, con convención de mundo +Y hacia abajo), `K` (intrínsecos pinhole fijos de 3 × 3 tras redimensionar a 128 × 128) y `time_s` (marcas de tiempo crecientes en segundos). El renderizador proyecta los píxeles sobre superficies horizontales situadas aproximadamente 50 cm por debajo de la cámara inicial y añade una capa elevada en primer plano que aproxima manos y objetos cercanos a la parte inferior central de la vista.

No hay entrenamiento con datos ni ajuste de pesos. Los priors son hechos a mano y se informaron con seis clips del piloto. El renderizador asume movimiento de cámara conocido y no predice cómo una persona manipula telas. La odometría suministrada puede incorporar observaciones posteriores de la cámara. La salida es un array de forma T × 128 × 128 × 3 RGB uint8 donde el índice cero contiene la entrada; las predicciones se inspeccionan con `np.load("sweep.npy")[1:]`.

## Capacidades

- Generación de vídeo a partir de una sola imagen RGB (image-to-video) con trayectoria de cámara conocida.
- Síntesis de vistas (view synthesis) para escenas de escritorio en primera persona (egocéntricas).
- Ejecución en CPU sin GPU, sin sensores de profundidad y sin pesos aprendidos.
- Proyección geométrica de píxeles sobre planos horizontales a unos 50 cm bajo la cámara inicial.
- Capa de primer plano elevada para aproximar manos y objetos cercanos.
- Entrada con intrínsecos pinhole fijos y poses cámara-mundo en metros con gravedad +Y hacia abajo.
- Salida determinista en NumPy (`.npy`) con T fotogramas de 128 × 128 × 3 en uint8.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, modo thinking, audio ni capacidades multilingües más allá del inglés de la documentación.

## Casos de uso

- Simulación de cámara de cabeza en robótica: dado un fotograma inicial de un escritorio y una trayectoria de cámara conocida, el renderizador genera la secuencia de vistas que vería un robot con cámara egocéntrica, útil para planificación de movimiento y validación de políticas en CPU.
- Aumento de datos para percepción egocéntrica: se pueden sintetizar vistas futuras de clips existentes para entrenar o evaluar modelos de percepción sin necesidad de grabar nuevas secuencias ni de disponer de sensores de profundidad.
- Evaluación de odometría y trayectorias: al aceptar poses cámara-mundo y marcas de tiempo, el paquete sirve para comprobar visualmente si una trayectoria estimada produce vistas coherentes con la escena inicial.
- Prototipado rápido en estaciones sin GPU: al ejecutarse en CPU con Python 3.12 y dependencias mínimas, permite iterar sobre trayectorias de cámara en portátiles o entornos de CI sin aprovisionar aceleradores.
- Docencia y demostraciones de geometría de cámaras: el script `run.py --demo` crea una rejilla y una cámara en movimiento, lo que facilita explicar proyección pinhole, convenciones de ejes y gravedad en un entorno reproducible.
- Línea base para investigación en síntesis de vistas: el piloto sobre EMG-1 proporciona métricas RGB MSE y PSNR frente a repetir la entrada y a un método de cinco planos de profundidad, útil como referencia para comparar métodos aprendidos.
- Validación de pipelines de vídeo: la salida `.npy` de forma T × 128 × 128 × 3 se integra fácilmente en scripts de análisis numérico para medir errores por fotograma o por región.

## Benchmarks y rendimiento

El piloto de estación de trabajo se evaluó sobre el conjunto EMG-1 3-channel v1.0.1 de Encord: 30 clips rectificados de cabeza hacia la izquierda procedentes de diez jornadas de estación. Cada clip aporta 80 imágenes futuras durante unos 2,67 segundos. Las puntuaciones cubren todos los píxeles de los 2.400 objetivos y excluyen el fotograma cero.

| Método | RGB MSE ↓ | PSNR agrupado ↑ | PSNR medio por fotograma ↑ |
|---|---:|---:|---:|
| Repetir la entrada | 3.409,07 | 12,804 dB | 14,312 dB |
| Cinco planos de profundidad | 1.748,39 | 15,704 dB | 17,123 dB |
| Workstation | **1.558,91** | **16,203 dB** | **17,750 dB** |

El PSNR agrupado convierte el error RGB global a dB una sola vez; el PSNR medio por fotograma promedia las puntuaciones individuales. Seis clips informaron los priors hechos a mano. En los 24 clips reservados para la revisión, el PSNR medio por fotograma alcanzó 17,603 dB frente a 14,157 dB de la repetición. Todos los clips habían aparecido en una evaluación previa de línea base. El desglose de puntuaciones está en `summary.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el renderizador se ejecuta en CPU y no carga pesos.
- GPU recomendadas: no aplica; no requiere GPU. Cualquier CPU capaz de ejecutar Python 3.12 y NumPy es suficiente.
- Cabe en GPU de consumo: sí, aunque no es necesario; el cuello de botella es la CPU y el tamaño de la secuencia T.
- Opciones de despliegue: ejecución local con Python 3.12 (`python -m pip install -r requirements.txt` y `python run.py --input clip.npz --output predicted.npy`), además de los enlaces de investigación, Studio en Hugging Face Spaces y página de resultados.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La resolución de trabajo es de 128 × 128 píxeles por fotograma, lo que mantiene el coste por fotograma bajo en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kinetic Workstation (rizamohamed) | Renderizador geométrico determinista | 0 (sin pesos) | Imagen 128 × 128 × 3 + trayectoria T × 4 × 4 | MIT | Hugging Face, CPU |
| Cinco planos de profundidad (línea base del piloto) | Método geométrico por planos | No disponible | Misma entrada del piloto | No disponible | Referencia en el piloto EMG-1 |
| Repetir la entrada (línea base trivial) | Copia del fotograma inicial | No aplica | Misma entrada del piloto | No aplica | Referencia en el piloto EMG-1 |

No se dispone de comparación con modelos aprendidos de image-to-video o de síntesis de vistas en la información proporcionada; los únicos puntos de comparación son las dos líneas base del piloto EMG-1.

## Limitaciones y advertencias

- El renderizador asume movimiento de cámara conocido; no puede predecir cómo una persona manipula telas u objetos deformables.
- Las vistas laterales, una gravedad incorrecta y alturas de escritorio inusuales debilitan la geometría y degradan la calidad de la síntesis.
- El suavizado puede reducir el error numérico a costa de perder detalle.
- La resolución de entrada y salida está fijada en 128 × 128 píxeles, insuficiente para aplicaciones que requieran detalle fino.
- No hay pesos aprendidos ni modelo de lenguaje: no ofrece generación de texto, razonamiento, tool calling ni capacidades de agente.
- La licencia MIT cubre el código; los datos de crédito EMG-1 de Encord (Vineeth Velmurugan y Encord, 2026) están bajo CC BY 4.0 y el paquete no contiene grabaciones.
- El piloto es pequeño (30 clips, 2.400 objetivos) y los priors se informaron con solo seis clips, por lo que la generalización a otras escenas y estaciones no está demostrada.
- Todos los clips del piloto habían aparecido en una evaluación previa de línea base, lo que introduce un sesgo de selección en las métricas publicadas.
- El idioma de la documentación es únicamente inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rizamohamed/kinetic-workstation
- Página de investigación: https://rizamohamed.com/kinetic/
- Studio (Space): https://huggingface.co/spaces/rizamohamed/kinetic
- Resultados: https://rizamohamed-kinetic.static.hf.space/results.html
- Colección Kinetic: https://huggingface.co/collections/rizamohamed/kinetic-6b24057713635b33e9981ee6
- Archivos del repositorio: https://huggingface.co/rizamohamed/kinetic-workstation/tree/main
- EMG-1 de Encord: https://github.com/encord-team/EMG-1
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
