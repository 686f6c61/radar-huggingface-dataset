# rizamohamed/kinetic-lidar

## Resumen

Kinetic LiDAR es un paquete de código publicado en Hugging Face por el autor rizamohamed bajo el identificador `rizamohamed/kinetic-lidar`. No se trata de un modelo neuronal con pesos entrenados: la model card lo describe explícitamente como un renderizador de CPU sin parámetros aprendidos ("There are no learned weights") que proyecta una imagen RGB junto con su mapa de profundidad hacia nuevas vistas siguiendo una trayectoria de cámara suministrada. El paquete se etiqueta como `image-to-video`, pero su función real es la síntesis de vistas (view synthesis) a partir de una nube de puntos reconstruida desde el primer fotograma.

El método es geométrico y determinista: reconstruye una nube de puntos desde el frame inicial, cada punto aporta color a los cuatro píxeles vecinos de cada imagen objetivo y los puntos más cercanos reciben mayor peso; una máscara de cobertura suave rellena los huecos con colores de la imagen original. Está orientado a robótica y a datos RGB-D/LiDAR capturados con iPhone (Record3D), y se distribuye con licencia MIT, scripts de demostración y dependencias para Python 3.12.

Su relevancia es acotada pero clara: sirve como línea base reproducible y ligera (ejecutable en CPU) para evaluar cuánto aporta la profundidad medida frente a controles triviales como repetir el frame o proyectar sobre un plano fijo. El repositorio ocupa 0.0 GB y no contiene grabaciones, solo código y métricas del piloto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Renderizador geométrico por proyección de nube de puntos (sin pesos aprendidos) |
| Parámetros totales | 0 (no hay parámetros entrenados) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | No disponible (no aplica) |
| Idiomas soportados | Inglés (documentación y etiquetas) |
| Licencia | MIT |
| Formato de pesos | No disponible (sin pesos); entradas/salidas en NumPy (.npz, .npy) |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un modelo generativo: es un pipeline de renderizado por splatting de puntos sobre CPU. A partir del primer fotograma (`first`, 128×128×3 RGB uint8) y su mapa de profundidad óptica en metros registrado al RGB (`depth`, 128×128), se reconstruye una nube de puntos. Para cada vista objetivo definida por la trayectoria de cámara (`cam`, T×4×4 de cámara a mundo en metros) y las intrínsecas de pinhole (`K`, 3×3 o T×3×3), cada punto contribuye color a los cuatro píxeles vecinos, ponderando por proximidad, y una máscara de cobertura suave rellena los huecos con colores del frame original. Las muestras de profundidad inválidas se sustituyen por la mediana de profundidad positiva finita. La salida es un array T×128×128×3 RGB uint8 que incluye la entrada en el índice cero.

No hay entrenamiento, ni RLHF, ni DPO, ni dataset de entrenamiento en el sentido habitual. El único dato de evaluación es el piloto con diez sesiones de iPhone 12 Pro del dataset público `CaryxAI/everyday-manipulation-3d-raw` (80 objetivos por clip, ~5.3 segundos por clip). La model card advierte que las poses ARKit pueden incorporar observaciones posteriores de cámara y que el renderizador asume un mundo estático.

## Capacidades

- Síntesis de vistas (view synthesis) a partir de una única imagen RGB y su mapa de profundidad.
- Proyección de nube de puntos con ponderación por proximidad y relleno de huecos mediante máscara de cobertura suave.
- Ejecución en CPU sin GPU ni pesos, con dependencias mínimas (NumPy y las listadas en `requirements.txt`).
- Soporte de trayectorias de cámara arbitrarias mediante matrices 4×4 de cámara a mundo e intrínsecas de pinhole.
- Compatibilidad con datos Record3D (con la corrección de rotación indicada: multiplicar por `diag(1, -1, -1)` y conservar la traslación).
- Modo demostración incluido (`python run.py --demo`) que mueve la cámara sobre una baldosa elevada en una rejilla.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, visión semántica ni capacidades multilingües.

## Casos de uso

- Línea base reproducible para investigación en síntesis de vistas: el paquete permite comparar cualquier método nuevo frente a controles triviales (repetir el frame, plano fijo a 0.75 m) con métricas PSNR y MSE ya definidas en `summary.json`.
- Evaluación de la contribución real de la profundidad medida: el piloto cuantifica que la profundidad LiDAR añade 0.174 dB de PSNR agrupado sobre el control de plano fijo, útil para justificar o descartar sensores de profundidad en pipelines de captura.
- Prototipado rápido en robótica y manipulación: con datos RGB-D de manipulaciones cotidianas (dataset Everyday Manipulation 3D) se pueden generar vistas sintéticas intermedias para inspección o aumento de datos sin GPU.
- Validación de calibración de cámaras y poses: al exigir intrínsecas `K` y trayectorias `cam` en convenciones concretas, sirve para detectar errores de registro entre RGB y profundidad antes de entrenar modelos mayores.
- Despliegue en entornos sin acelerador: al ejecutarse íntegramente en CPU y ocupar 0.0 GB, es adecuado para estaciones de trabajo modestas, contenedores ligeros o pruebas en CI.
- Educación y divulgación en geometría de cámaras: el demo de la baldosa elevada ilustra de forma directa el paralaje y la dependencia de la profundidad respecto a la distancia al objetivo.
- Preprocesado de secuencias Record3D: el script `run.py` acepta archivos `.npz` con las cinco claves documentadas y devuelve predicciones en `.npy`, integrable en pipelines de datos existentes.

## Benchmarks y rendimiento

Resultados del piloto con diez sesiones de iPhone 12 Pro (80 objetivos por clip, ~5.3 s por clip; se excluye el frame cero):

| Método | RGB MSE ↓ | Pooled PSNR ↑ | Mean frame PSNR ↑ |
|---|---:|---:|---:|
| Repetir la entrada | 2,922.22 | 13.474 dB | 14.876 dB |
| Plano fijo a 0.75 m | 1,332.11 | 16.885 dB | 18.202 dB |
| Mapa LiDAR | 1,279.89 | 17.059 dB | 18.395 dB |

La model card señala que la trayectoria de cámara y el plano fijo ya explican la mayor parte de la mejora, y que la profundidad medida aporta 0.174 dB en PSNR agrupado sobre ese control. El desglose completo está en `summary.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el renderizador se ejecuta en CPU y no carga pesos.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en cualquier equipo consumer: sí, al ser CPU-only y operar sobre arrays de 128×128.
- Opciones de despliegue: ejecución directa con Python 3.12 (`pip install -r requirements.txt` y `python run.py`), sin servidores de inferencia tipo vLLM, llama.cpp, Ollama o TGI, que no aplican a este paquete.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo / método | Tipo | Parámetros | Contexto | Rendimiento (Pooled PSNR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kinetic LiDAR | Renderizador geométrico CPU | 0 | No aplica | 17.059 dB (piloto propio) | MIT | Hugging Face |
| Repetir la entrada (control) | Línea base trivial | 0 | No aplica | 13.474 dB | No aplica | Incluido en el piloto |
| Plano fijo a 0.75 m (control) | Línea base geométrica | 0 | No aplica | 16.885 dB | No aplica | Incluido en el piloto |

No se dispone de comparación con modelos neuronales de síntesis de vistas (por ejemplo, métodos de novel view synthesis basados en redes) en la información proporcionada; no disponible.

## Limitaciones y advertencias

- No es un modelo de IA con pesos: cualquier expectativa de generación semántica, razonamiento o generalización más allá de la proyección geométrica no se cumple.
- El renderizador asume un mundo estático; los objetos en movimiento y las superficies que se hacen visibles por primera vez pueden aparecer borrosos o desaparecer.
- Las poses ARKit pueden incorporar observaciones posteriores de cámara, lo que introduce una ventaja metodológica en la evaluación del piloto.
- El piloto utilizó los archivos elegibles más pequeños de diez sesiones distintas de dos usuarios del split `train` público, lo que favorece grabaciones pequeñas y limita la representatividad.
- La resolución de trabajo es fija en 128×128; no se documentan resultados a otras resoluciones.
- Las muestras de profundidad inválidas se sustituyen por la mediana de profundidad positiva finita, lo que puede ocultar errores de sensor.
- El paquete no contiene grabaciones; el dataset de evaluación es externo y se rige por CC BY 4.0 con atribución a Caryx AI.
- La licencia MIT permite uso comercial del código, pero la atribución de datos (CC BY 4.0) debe respetarse si se redistribuyen derivados del dataset.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción ni mantenimiento continuado.
- No se han publicado resultados de benchmarks externos ni comparativas independientes en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rizamohamed/kinetic-lidar
- Página de investigación: https://rizamohamed.com/kinetic/
- Space de demostración: https://huggingface.co/spaces/rizamohamed/kinetic
- Resultados del piloto: https://rizamohamed-kinetic.static.hf.space/results.html
- Colección Kinetic: https://huggingface.co/collections/rizamohamed/kinetic-6b24057713635b33e9981ee6
- Archivos del repositorio (código, demo y dependencias): https://huggingface.co/rizamohamed/kinetic-lidar/tree/main
- Dataset Everyday Manipulation 3D: https://huggingface.co/datasets/CaryxAI/everyday-manipulation-3d-raw
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
