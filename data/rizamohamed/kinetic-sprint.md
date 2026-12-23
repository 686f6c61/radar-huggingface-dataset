# rizamohamed/kinetic-sprint

## Resumen

Kinetic Sprint es un modelo analítico de síntesis de vistas novedosas (novel-view synthesis) desarrollado por el usuario rizamohamed y publicado en Hugging Face bajo licencia MIT. A diferencia de los modelos generativos habituales, no contiene pesos aprendidos: combina una pila superficial de hipótesis de profundidad para movimiento de cámara en mano con un renderizador para escenas sintéticas con eje z hacia arriba. Su propósito es renderizar lotes de vistas de 128 × 128 píxeles a partir de una única imagen y una trayectoria de cámara conocida.

El modelo destaca por su rendimiento en CPU: con seis trabajadores en un Apple M5 Pro y las entradas en memoria, alcanza una mediana de 40.299 fotogramas por segundo en cinco pasadas (39.801 frames/s contando solo vistas nuevas), según el registro de tiempos del autor. Está implementado en C++17 con soporte vectorial de Clang o GCC y se invoca desde Python 3.12, lo que lo hace adecuado para entornos sin GPU.

Su relevancia actual radica en que ofrece una alternativa determinista y ligera para tareas de robótica y visión por computador donde se dispone de la pose de cámara, sin necesidad de infraestructura de inferencia neuronal. La evaluación publicada en MemoBench (164 clips reales y 196 sintéticos) reporta un SSIM en escala de grises de 0,55220 y un PSNR medio de 18,862 dB a 128 × 128 con 81 muestras por clip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo analítico sin pesos aprendidos; pila superficial de hipótesis de profundidad (modo handheld) y renderizador outdoor para movimiento sintético z-up |
| Parametros totales | 0 (sin pesos aprendidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; procesa secuencias de T fotogramas según la trayectoria de cámara) |
| Tipos de cuantizacion | No aplica (no hay pesos que cuantizar) |
| Idiomas soportados | Inglés (etiqueta `en` en la model card) |
| Licencia | MIT |
| Formato de pesos | No hay pesos; entradas y salidas en archivos NumPy (`.npz` de entrada, `.npy` de salida) |

## Arquitectura y entrenamiento

Kinetic Sprint no es una red neuronal entrenada. Según la model card, se trata de un modelo analítico que emplea una pila superficial de hipótesis de profundidad para el modo de movimiento de cámara en mano (handheld) y un renderizador específico para escenas exteriores con movimiento sintético en eje z hacia arriba (outdoor). No existen pesos aprendidos ni proceso de entrenamiento con datos, RLHF o DPO.

El flujo de ejecución compila dos bibliotecas locales de CPU en la primera ejecución y requiere Python 3.12 junto con un compilador C++17 con soporte vectorial de Clang o GCC. La entrada es un archivo NumPy con las claves `first` (imagen inicial de 128 × 128 × 3 en BGR uint8), `cam` (matriz de cámara a mundo de T × 4 × 4) y `K` (intrínsecos de T × 3 × 3 en coordenadas de píxel cuadradas). La pose inicial determina la familia de trayectoria según las convenciones de MemoBench: una transformación inicial dentro de 0,1 por entrada respecto a la identidad selecciona el modo handheld, y se puede forzar con `--scene handheld` o `--scene outdoor`. La salida incluye el fotograma cero en orden BGR.

## Capacidades

- Renderizado de lotes de vistas de 128 × 128 píxeles a partir de una sola imagen y una trayectoria de cámara.
- Soporte de dos modos de escena: handheld (movimiento de cámara en mano) y outdoor (movimiento sintético con eje z hacia arriba).
- Procesamiento íntegramente en CPU mediante bibliotecas C++ compiladas localmente.
- Entrada y salida en formato NumPy, integrable en pipelines de Python.
- Detección automática de la familia de trayectoria a partir de la pose inicial.
- No predice acciones, cambios independientes de la escena ni la trayectoria de cámara.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de agentes.
- No dispone de capacidades de visión más allá del renderizado de vistas novedosas.

## Casos de uso

- Robótica con pose conocida: dado un fotograma inicial y la trayectoria de cámara registrada por odometría o SLAM, el modelo genera vistas intermedias de 128 × 128 para aumentar datos de entrenamiento de políticas o validar estimaciones de pose, aprovechando su ejecución en CPU sin GPU.
- Aumento de datos para visión por computador: a partir de una imagen y una ruta de cámara sintética, se generan secuencias de vistas para entrenar modelos de detección o segmentación con diversidad de puntos de vista.
- Prototipado rápido en portátiles: con seis trabajadores en un Apple M5 Pro y las entradas en memoria, el modelo alcanza una mediana de 40.299 frames/s, lo que permite iterar sobre convenciones de cámara y rangos de profundidad sin infraestructura de GPU.
- Evaluación de trayectorias en MemoBench: el modelo sirve como referencia determinista para comparar métodos de síntesis de vistas novedosas sobre los 164 clips reales y 196 sintéticos del conjunto, con métricas SSIM y PSNR publicadas.
- Generación de vídeo sintético controlado: en modo outdoor, el renderizador z-up produce secuencias de una cuadrícula sintética con desplazamiento de cámara, útil para pruebas de regresión de pipelines de vídeo.
- Integración en pipelines de CI/CD: al no requerir pesos ni GPU, puede ejecutarse en entornos de integración continua para verificar que los cambios en convenciones de cámara o intrínsecos no degradan las métricas de reconstrucción.

## Benchmarks y rendimiento

Evaluación publicada en MemoBench (164 clips reales y 196 sintéticos, 128 × 128, 81 muestras por clip):

| Metrica | Valor |
|---|---|
| SSIM en escala de grises (media, incluyendo fotograma inicial) | 0,55220 |
| PSNR medio de fotograma (incluyendo fotograma inicial) | 18,862 dB |
| SSIM en escala de grises (excluyendo fotograma inicial compartido) | 0,54661 |
| PSNR medio de fotograma (excluyendo fotograma inicial compartido) | 17,861 dB |
| Repetición del fotograma cero (SSIM) | 0,42679 |
| Repetición del fotograma cero (PSNR) | 17,087 dB |
| PSNR de retorno en clips reales | 18,824 dB |

Rendimiento de inferencia (Apple M5 Pro, seis trabajadores CPU, entradas en memoria, mediana de cinco pasadas):

| Metrica | Valor |
|---|---|
| Throughput incluyendo fotogramas de entrada (29.160 fotogramas por pasada) | 40.299 frames/s |
| Throughput contando solo vistas nuevas (28.800 por pasada) | 39.801 frames/s |

Un subconjunto de desarrollo de 24 clips orientó las decisiones de diseño. Los registros completos están en `summary.csv`, `sprint_sha256.csv` y `speed.json` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo se ejecuta íntegramente en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier CPU consumer con soporte vectorial Clang o GCC; el autor midió en un Apple M5 Pro con seis trabajadores.
- Opciones de despliegue: ejecución directa con Python 3.12 y `run.py` tras compilar dos bibliotecas locales de CPU; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: mediana de 40.299 frames/s (39.801 contando solo vistas nuevas) en Apple M5 Pro con seis trabajadores y entradas en memoria; el tiempo excluye carga, puntuación y visualización.
- Requisitos de software: Python 3.12, compilador C++17 con soporte vectorial de Clang o GCC, y dependencias de `requirements.txt` (incluye OpenCV y NumPy según el ejemplo de la model card).

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. Kinetic Sprint no tiene pesos aprendidos y su enfoque analítico no es directamente comparable con modelos neuronales de síntesis de vistas novedosas como NeRF, Gaussian Splatting o modelos de difusión de vídeo, que requieren entrenamiento y GPU. Tampoco se dispone de datos de rendimiento de alternativas analíticas en la información proporcionada.

## Limitaciones y advertencias

- No predice acciones, cambios independientes de la escena ni la trayectoria de cámara; requiere que la trayectoria se proporcione como entrada.
- El contenido oculto se aproxima a partir de los colores existentes, lo que limita la fidelidad en regiones no visibles en la imagen inicial.
- Las trayectorias reales registradas pueden contener información de fotogramas futuros, lo que puede inflar las métricas de evaluación.
- El rendimiento depende de la convención de cámara, el rango de profundidad y la escena; el autor recomienda verificar el comportamiento en el caso propio antes de usarlo.
- La resolución está fijada en 128 × 128 píxeles, insuficiente para aplicaciones que requieran detalle fino.
- Solo se declara soporte de inglés en los metadatos, aunque el modelo no procesa lenguaje natural.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero no existe garantía de idoneidad para producción.
- El repositorio tiene un tamaño de 0,0 GB y solo 24 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación externa.
- La primera ejecución requiere compilar bibliotecas C++ locales, lo que añade dependencia de la cadena de herramientas del sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rizamohamed/kinetic-sprint
- Código fuente y evaluación: https://github.com/rizamohamedt/kinetic/tree/main/benchmark
- Colección Kinetic: https://huggingface.co/collections/rizamohamed/kinetic-6b24057713635b33e9981ee6
- Demo Kinetic Studio: https://huggingface.co/spaces/rizamohamed/kinetic
- Dataset MemoBench: https://huggingface.co/datasets/tonyc54/MemoBench
