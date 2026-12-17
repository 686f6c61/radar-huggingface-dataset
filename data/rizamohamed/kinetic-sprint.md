# rizamohamed/kinetic-sprint

## Resumen

Kinetic Sprint es un modelo de síntesis de vistas (image-to-video) publicado por el usuario rizamohamed en Hugging Face, orientado a la predicción de barridos de cámara a partir de una única imagen fija y una trayectoria prescrita. A diferencia de los modelos generativos habituales, no contiene pesos aprendidos: es un modelo analítico que combina una pila superficial de hipótesis de profundidad para movimiento de cámara en mano (handheld) con un renderizador de exteriores para movimiento sintético con eje z hacia arriba.

El modelo resuelve el problema de la síntesis de vistas novedosas (novel view synthesis) en CPU, sin necesidad de GPU ni de entrenamiento, lo que lo hace relevante para aplicaciones de robótica, simulación y evaluación de trayectorias donde se requiere generar secuencias de vídeo consistentes geométricamente a partir de una sola imagen. Está etiquetado para inglés, con licencia MIT y asociado al conjunto de datos MemoBench (164 clips reales y 196 sintéticos).

Su relevancia actual radica en que ofrece una alternativa determinista y ligera a los modelos generativos de vídeo, con métricas publicadas (SSIM medio de 0,55220 y PSNR medio de 18,862 dB a 128×128 con 81 muestras por clip) y un rendimiento de renderizado de 40.299 fotogramas por segundo en un Apple M5 Pro con seis workers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo analítico sin pesos aprendidos; pila superficial de hipótesis de profundidad y renderizador de exteriores |
| Parametros totales | No disponible (sin pesos aprendidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica (sin pesos) |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | MIT |
| Formato de pesos | No disponible (sin pesos; código fuente y scripts en el repositorio) |

## Arquitectura y entrenamiento

Kinetic Sprint no emplea una arquitectura de transformer ni pesos entrenados. Según la model card, se trata de un modelo analítico que utiliza una pila superficial de hipótesis de profundidad para modelar movimiento de cámara en mano y un renderizador de exteriores para movimiento sintético con eje z hacia arriba. No predice acciones, cambios independientes de la escena ni la trayectoria de la cámara.

El modelo se ejecuta en CPU y requiere Python 3.12 junto con un compilador C++17 con soporte vectorial de Clang o GCC. En la primera ejecución compila dos bibliotecas locales de CPU. La entrada es un archivo NumPy con las claves `first` (128×128×3 BGR uint8), `cam` (T×4×4 cámara-a-mundo) y `K` (T×3×3 intrínsecos en coordenadas de píxel cuadrado). La pose inicial identifica la familia de trayectoria según las convenciones de MemoBench: una transformación inicial dentro de 0,1 por entrada de la identidad selecciona el modo handheld, y se puede forzar con `--scene handheld` o `--scene outdoor`. La salida usa orden BGR e incluye el fotograma cero. No se menciona entrenamiento con RLHF, DPO ni datos de entrenamiento propios; el conjunto de datos asociado es MemoBench.

## Capacidades

- Predicción de barridos de cámara (camera sweep) a partir de una imagen fija y una trayectoria prescrita.
- Síntesis de vistas novedosas (novel view synthesis) en CPU.
- Dos modos de escena: handheld (movimiento de cámara en mano) y outdoor (movimiento sintético con eje z hacia arriba).
- Generación de secuencias de vídeo con orden de color BGR e inclusión del fotograma inicial.
- Ejecución sin GPU, con compilación local de bibliotecas C++ en la primera ejecución.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües más allá del inglés etiquetado.
- No predice acciones, cambios independientes de la escena ni la trayectoria de la cámara.

## Casos de uso

- Simulación de trayectorias de cámara en robótica: el modelo permite generar vistas sintéticas a lo largo de una trayectoria prescrita a partir de una sola imagen, útil para validar convenciones de cámara y rangos de profundidad antes de desplegar un sistema robótico real.
- Evaluación de algoritmos de síntesis de vistas: al ser determinista y sin pesos, sirve como línea base reproducible en MemoBench para comparar con modelos generativos de image-to-video.
- Generación de datos sintéticos para entrenamiento: el renderizador de exteriores puede producir secuencias con eje z hacia arriba para aumentar conjuntos de datos de percepción en entornos controlados.
- Prototipado en CPU sin GPU: investigadores sin acceso a GPU pueden ejecutar el modelo en local con Python 3.12 y un compilador C++17, obteniendo barridos de cámara en formato NumPy.
- Validación de convenciones de cámara: la pose inicial y las convenciones de MemoBench permiten comprobar si una trayectoria dada se interpreta como handheld o outdoor, útil en pipelines de calibración.
- Análisis de rendimiento de renderizado: con 40.299 fotogramas por segundo en un Apple M5 Pro con seis workers, puede integrarse en bucles de evaluación que requieran generar muchas secuencias rápidamente.
- Docencia y demostraciones: el script `run.py --demo` genera un patrón de calibración, adecuado para explicar conceptos de geometría de cámara y síntesis de vistas sin dependencias pesadas.

## Benchmarks y rendimiento

Evaluación en MemoBench (164 clips reales y 196 sintéticos), a 128×128 con 81 muestras por clip:

| Metrica | Valor |
|---|---|
| SSIM medio en escala de grises (incluyendo fotograma inicial) | 0,55220 |
| PSNR medio de fotograma (incluyendo fotograma inicial) | 18,862 dB |
| SSIM medio excluyendo el fotograma inicial compartido | 0,54661 |
| PSNR medio excluyendo el fotograma inicial compartido | 17,861 dB |
| Repetición del fotograma cero (SSIM, incluyendo entrada) | 0,42679 |
| Repetición del fotograma cero (PSNR, incluyendo entrada) | 17,087 dB |
| PSNR de retorno real | 18,824 dB |
| Rendimiento de renderizado (6 workers, Apple M5 Pro, entradas precargadas) | 40.299 fotogramas/s (mediana) |

Un subconjunto de desarrollo de 24 clips informó las decisiones de diseño. El rendimiento de renderizado excluye E/S de medios, métricas y visualización. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU sin pesos.
- GPU recomendadas: no requiere GPU; se ejecuta en CPU.
- Cabe en cualquier CPU con soporte vectorial Clang o GCC y compilador C++17.
- Entorno probado: Apple M5 Pro con seis workers de renderizado (40.299 fotogramas/s de mediana).
- Opciones de despliegue: ejecución local mediante Python 3.12 y el script `run.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: throughput de renderizado de 40.299 fotogramas/s con entradas precargadas, excluyendo E/S de medios, métricas y visualización; la latencia no está disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo es analítico y sin pesos, por lo que no es directamente comparable con modelos generativos de image-to-video con parámetros entrenados. No disponible.

## Limitaciones y advertencias

- No predice acciones, cambios independientes de la escena ni la trayectoria de la cámara; solo genera vistas a lo largo de una trayectoria prescrita.
- El contenido oculto se aproxima a partir de colores existentes, lo que puede producir artefactos en regiones no visibles en la imagen de entrada.
- Las trayectorias reales registradas pueden contener información de fotogramas futuros, lo que introduce un sesgo optimista en la evaluación.
- El rendimiento depende de la convención de cámara, el rango de profundidad y la escena; se recomienda comprobar el rendimiento en el caso de uso concreto antes de usarlo.
- Solo etiquetado para inglés; no se documentan capacidades multilingües.
- La licencia MIT permite uso comercial, pero no se documentan garantías ni soporte.
- El repositorio tiene un tamaño de 0,0 GB y 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo reciente y poco validado por la comunidad.
- Requiere Python 3.12 y un compilador C++17 con soporte vectorial; la primera ejecución compila bibliotecas locales, lo que añade un paso de configuración.

## Enlaces

- Hugging Face: https://huggingface.co/rizamohamed/kinetic-sprint
- Página de investigación: https://rizamohamed.com/kinetic/
- Studio (Space): https://huggingface.co/spaces/rizamohamed/kinetic
- Resultados: https://rizamohamed-kinetic.static.hf.space/results.html
- Colección: https://huggingface.co/collections/rizamohamed/kinetic-6b24057713635b33e9981ee6
- Archivos del repositorio: https://huggingface.co/rizamohamed/kinetic-sprint/tree/main
- Conjunto de datos MemoBench: https://huggingface.co/datasets/tonyc54/MemoBench
