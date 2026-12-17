# rizamohamed/kinetic-parallax

## Resumen

Kinetic Parallax es un método de renderizado geométrico para síntesis de vistas novedosas (novel view synthesis) y generación de vídeo a partir de una sola imagen, desarrollado por el usuario rizamohamed. No se trata de un modelo neuronal con pesos entrenados: es un pipeline determinista que, dada una imagen inicial y una trayectoria de cámara completa, genera un barrido de cámara (camera sweep) en CPU. Combina dos renderizadores geométricos, Real3 y FastSyn, orientados a escenas reales con movimiento de cámara manual y a escenas sintéticas con eje Z vertical, respectivamente.

El método es relevante porque propone una alternativa sin entrenamiento ni GPU para tareas de interpolación de cámara en robótica, evaluación de percepción geométrica y generación de vídeo controlada. Su evaluación se realiza sobre el conjunto MemoBench, con métricas de similitud de píxel (SSIM y PSNR), y el repositorio incluye código fuente, scripts de demostración y métricas agregadas por clip.

La ficha describe un artefacto de investigación empaquetado como repositorio de Hugging Face, no un modelo de lenguaje ni un modelo generativo con parámetros aprendidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Renderizado geométrico determinista con dos ramas: Real3 (proyecciones mezcladas en cinco planos de profundidad) y FastSyn (plano de suelo y superficies lejanas) |
| Parámetros totales | No disponible (no hay pesos aprendidos; el autor indica explícitamente "no learned weights or training steps") |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; acepta trayectorias de cámara de T entre 1 y 2048 fotogramas |
| Tipos de cuantización | No aplica (sin pesos) |
| Idiomas soportados | Inglés (documentación y metadatos) |
| Licencia | MIT |
| Formato de pesos | No disponible; el repositorio incluye código fuente, `run.py`, `requirements.txt` y ficheros de métricas (`summary.csv`, `clips.csv`, `outputs.csv`) |

## Arquitectura y entrenamiento

Kinetic Parallax no entrena ningún modelo. El pipeline recibe un archivo NPZ con tres claves: `first` (imagen inicial uint8 en orden BGR de OpenCV, 128 × 128 × 3), `cam` (matrices cámara-a-mundo de forma T × 4 × 4, con X a la derecha, Y hacia abajo y Z hacia delante en coordenadas de cámara) y `K` (intrínsecos de cámara estenopeica de forma T × 3 × 3 en píxeles). La salida es un array uint8 BGR de forma T × 128 × 128 × 3 que incluye la imagen inicial.

La rama Real3 suaviza el movimiento manual de cámara y mezcla proyecciones a través de cinco planos de profundidad; la rama FastSyn utiliza un plano de suelo y superficies lejanas para escenas sintéticas con eje Z vertical. Ambas rellenan las regiones no observadas con colores procedentes de la primera vista. La selección de rama es automática por defecto: si cada entrada de la primera pose está dentro de 0,1 de la identidad, se usa Real3; en caso contrario, FastSyn. También se puede forzar con `--scene handheld` o `--scene outdoor`. FastSyn se compila la primera vez con un compilador C++17 compatible con tipos vectoriales de Clang o GCC, y admite entre 1 y 6 hilos de CPU mediante `--workers`. El renderizador de cámara manual usa NumPy y OpenCV.

Las decisiones de diseño se basaron en 12 clips reales y 12 sintéticos, y los métodos previos ya se habían evaluado sobre la totalidad del conjunto de publicación. En los ficheros de métricas, el nombre `real3` cubre la combinación de Real3 y FastSyn, y la rama sintética produjo hashes de salida idénticos a Sprint en los 196 clips sintéticos.

## Capacidades

- Renderizado de barridos de cámara a partir de una sola imagen y una trayectoria de cámara proporcionada por el usuario.
- Soporte de dos convenciones de escena: movimiento manual de cámara (Real3) y escenas sintéticas con eje Z vertical (FastSyn).
- Ejecución en CPU sin GPU, con paralelización opcional de 1 a 6 hilos en FastSyn.
- Entrada de trayectorias de hasta 2048 fotogramas y resolución de trabajo de 128 × 128 píxeles.
- Relleno de regiones no vistas mediante colores de la primera vista.
- Evaluación local integrada con métricas SSIM (en escala de grises) y PSNR (en los tres canales), con remuestreo a 81 fotogramas y 128 × 128 píxeles.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes, capacidades multilingües, visión por lenguaje ni modo de pensamiento.

## Casos de uso

- Evaluación de percepción geométrica en robótica: el método sigue las convenciones de cámara de MemoBench y permite generar barridos de referencia para medir la coherencia de trayectorias estimadas por sistemas de SLAM o de odometría visual, comparando SSIM y PSNR frente a la referencia.
- Generación de vídeo controlada por trayectoria en CPU: en entornos sin GPU, como estaciones de trabajo o servidores de bajo coste, se puede renderizar un barrido de cámara de hasta 2048 fotogramas a partir de una imagen y una ruta definida por el usuario.
- Prototipado de pipelines de síntesis de vistas novedosas: sirve como línea base determinista y reproducible frente a métodos neuronales, ya que no requiere entrenamiento ni pesos y su salida es estable entre ejecuciones.
- Docencia e investigación en geometría de cámaras: el código fuente y los scripts de demostración permiten ilustrar proyecciones en múltiples planos de profundidad, intrínsecos estenopeicos y convenciones de pose cámara-a-mundo.
- Validación de convenciones de datos: el modo automático de selección de rama (identidad de pose frente a pose arbitraria) ayuda a comprobar si un dataset de trayectorias sigue las convenciones esperadas antes de alimentar otros modelos.
- Generación de hojas de contacto para inspección visual: el ejemplo incluido en la model card carga `sweep.npy` y guarda una hoja de contacto con `cv2.imwrite`, útil para revisar rápidamente la calidad de un barrido.
- Análisis de retorno a la vista inicial (revisit): la métrica Revisit PSNR permite evaluar la consistencia del renderizado cuando la cámara vuelve a una pose ya observada, relevante en tareas de memoria espacial.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a la evaluación local sobre MemoBench, con clips remuestreados a 81 fotogramas y 128 × 128 píxeles, y cada clip ponderado por igual. La puntuación incluye la imagen inicial, que obtiene 1,0 de SSIM y 99 dB de PSNR en caso de coincidencia exacta.

| Grupo | Clips | SSIM | PSNR (dB) | Revisit PSNR (dB) |
|---|---:|---:|---:|---:|
| Todos | 360 | 0,55335 | 18,871 | — |
| Todos excluyendo el fotograma cero | 360 | 0,54777 | 17,869 | — |
| Todos excluyendo toda pose inicial y coincidencia de lente | 360 | 0,50603 | 16,667 | — |
| Reales | 164 | 0,64611 | 20,103 | 18,963 |
| Reales fuera de desarrollo | 152 | 0,63875 | 19,907 | 18,736 |
| Sintéticos | 196 | 0,47574 | 17,840 | — |
| Repetir la imagen inicial en todos los clips | 360 | 0,42679 | 17,087 | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no aplica; el método se ejecuta en CPU y no utiliza GPU.
- GPU recomendadas: no aplica; no se requiere GPU.
- Compatibilidad con GPU de consumo: no aplica, aunque puede ejecutarse en cualquier equipo con CPU.
- Software necesario: Python 3.12, NumPy y OpenCV para Real3; compilador C++17 con soporte de tipos vectoriales de Clang o GCC para compilar FastSyn en la primera ejecución sintética.
- Opciones de despliegue: ejecución directa mediante `python run.py` con los modos `--demo synthetic`, `--demo handheld` o `--input scene.npz`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el único parámetro de paralelismo documentado es `--workers` con 1 a 6 hilos de CPU en FastSyn.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kinetic Parallax | Renderizado geométrico determinista en CPU | Sin pesos aprendidos | Trayectoria de 1 a 2048 fotogramas, imagen 128 × 128 | MIT | Repositorio de Hugging Face con código y métricas |
| Sprint | Método de síntesis de vistas novedosas (referenciado en la model card) | No disponible | No disponible | No disponible | No disponible; la rama sintética de Kinetic Parallax produce hashes idénticos a Sprint en los 196 clips sintéticos |
| MemoBench | Conjunto de datos de evaluación (no es un modelo) | No aplica | 360 clips en la evaluación local | No disponible | Disponible en Hugging Face como `tonyc54/MemoBench` |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La trayectoria de cámara completa debe estar disponible antes del renderizado; no es un método causal ni en línea.
- Las trayectorias estimadas pueden arrastrar información de fotogramas posteriores, lo que introduce fuga de información en evaluaciones con poses estimadas.
- El método no puede predecir el movimiento independiente de objetos ni recuperar detalles ocultos.
- La incertidumbre de profundidad puede provocar bordes dobles y desenfoque.
- El filtro de cámara manual puede suprimir movimiento hacia delante genuino.
- Las poses de cámara repetidas pueden inflar la similitud de píxel, y las puntuaciones dependen del tamaño de imagen y del muestreo.
- Las métricas publicadas cubren solo las métricas de píxel del estudio de MemoBench; no establecen permanencia de objetos, precisión física ni rendimiento de control robótico.
- La resolución de trabajo documentada es de 128 × 128 píxeles; al redimensionar imágenes hay que escalar las dos primeras filas de las matrices de intrínsecos por las ratios de anchura y altura correspondientes.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB, lo que sugiere que el código y los ficheros de métricas son ligeros pero no se ha publicado un paquete de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/rizamohamed/kinetic-parallax
- Página de investigación: https://rizamohamed.com/kinetic/
- Studio (Space): https://huggingface.co/spaces/rizamohamed/kinetic
- Resultados: https://rizamohamed-kinetic.static.hf.space/results.html
- Colección: https://huggingface.co/collections/rizamohamed/kinetic-6b24057713635b33e9981ee6
- Ficheros del repositorio: https://huggingface.co/rizamohamed/kinetic-parallax/tree/main
- Dataset MemoBench: https://huggingface.co/datasets/tonyc54/MemoBench
- Estudio MemoBench (arXiv): https://arxiv.org/abs/2606.27537
