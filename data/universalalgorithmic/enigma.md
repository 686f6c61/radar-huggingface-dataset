# UniversalAlgorithmic/ENIGMA

## Resumen

ENIGMA (Equivalent but Non-Isomorphic Computational Graphs for Model Training Acceleration) es un proyecto de investigacion y un paquete de software publicado por UniversalAlgorithmic en Hugging Face, acompanado del preprint arXiv:2612.38482. No es un modelo de lenguaje entrenado, sino un conjunto de reescrituras de grafos computacionales que aceleran el paso de entrenamiento de modelos existentes (Qwen3-8B, Wan2.1-1.3B, DINOv2-B/14, DiT-XL/2 y otras familias) tratando la actualizacion completa como una unica expresion matematica.

El repositorio, de 12,4 GB, contiene 276 programas ejecutables repartidos en 85 casos de estudio y seis familias de modelos. Sobre una unica RTX A6000 por ejecucion, ENIGMA obtiene un tiempo de paso inferior al baseline compilado en 82 de 83 casos emparejados, con una aceleracion mediana de 1,386x, y reduce la asignacion pico de GPU en 64 casos (sin cambios en 0 y con aumento en 19).

Su relevancia actual radica en que permite a estudiantes e investigadores ejecutar experimentos de modelos grandes que de otro modo excederian el presupuesto de memoria o computo de su GPU, incluyendo una aplicacion Android que ejecuta actualizaciones LoRA de Qwen3-8B en un Pixel 8 con 1,48x de aceleracion y un 64,8% menos de PSS pico del entrenador en el emulador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal: es un conjunto de reescrituras de grafos computacionales (PyTorch + kernels Triton) aplicables a transformers, ViT y DiT |
| Parametros totales | No disponible (el repositorio ocupa 12,4 GB e incluye codigo, evidencias, graficos y un APK) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica; el repositorio distribuye codigo fuente, scripts de benchmark, artefactos de evidencia (SVG, PDF, CSV) y un APK de Android |

## Arquitectura y entrenamiento

ENIGMA no entrena un modelo propio: optimiza el grafo computacional del paso de entrenamiento de modelos ajenos. El enfoque consiste en reformular la actualizacion completa (desde el lote preprocesado y el estado actual hasta los pesos siguientes, los momentos del optimizador y el resto del estado persistente) como una unica expresion matematica y buscar reescrituras equivalentes pero no isomorfas del grafo. La tesis del trabajo es que un modelo puede aprender sin llegar a producir una prediccion y que realizar mas computo puede reducir el tiempo de paso, disminuir la memoria pico y mejorar la precision numerica.

La implementacion combina PyTorch con kernels Triton y se evalua frente a tres referencias: ejecucion eager (E), compilacion del update original (C) y compilacion con offload a CPU (H), comparandolas con la reescritura ENIGMA (R). El repositorio incluye 276 programas ejecutables en 85 casos, con validacion de acuerdo numerico documentada y graficos de tiempo y memoria. Los resultados abarcan familias como Qwen3-8B (update completo en batch 16 y LoRA), Wan2.1-1.3B, DINOv2-B/14 y DiT-XL/2 en FP32.

## Capacidades

- Aceleracion del paso de entrenamiento de modelos transformer, ViT y DiT mediante reescritura de grafos computacionales.
- Reduccion de la asignacion pico de memoria de GPU (hasta 6,990x de ratio en el caso DINOv2-B/14 Head mixed en 2048² con batch 2).
- Integracion con el compilador de PyTorch y con kernels Triton para operaciones de entrenamiento.
- Comparacion controlada contra baselines eager, compilado y con offload a CPU.
- Ejecucion de actualizaciones LoRA en dispositivos moviles: dos updates LoRA de Qwen3-8B en un Pixel 8 con 1,48x de aceleracion y 64,8% menos de PSS pico del entrenador en emulador Android.
- Validacion numerica del acuerdo entre la reescritura y el update original (documento VALIDATION.md).
- Soporte de benchmarking reproducible mediante 85 casos listados en matrix.csv y una guia de ejecucion (GUIDE.md).
- No dispone de capacidades de generacion de texto, vision, tool calling ni agentes: no es un modelo de inferencia.

## Casos de uso

- Investigacion academica con presupuesto limitado: un estudiante con una unica RTX A6000 puede ejecutar updates completos de Qwen3-8B en batch 16 que sin la reescritura consumen 42,3 GiB y con ENIGMA bajan a 38,2 GiB, ademas de reducir el tiempo de paso de 4.619 ms a 1.560 ms (2,961x).
- Ajuste fino con LoRA en entornos con poca VRAM: el caso LoRA R de Qwen3-8B pasa de 15,749 GiB de pico a 4,524 GiB y de 6.828 ms a 1.177 ms, lo que habilita el entrenamiento en GPUs de 8-16 GB.
- Entrenamiento sobre dispositivos moviles: la aplicacion Android permite ejecutar dos updates LoRA de Qwen3-8B en un Pixel 8, util para pruebas de campo, demostraciones y experimentacion sin servidor.
- Optimizacion de pipelines de vision por computador: en DINOv2-B/14 a 2048² con batch 2, el caso Head mixed reduce el pico de 14,823 GiB a 2,121 GiB (6,990x) y el tiempo de 5.611 ms a 1.282 ms (4,377x), lo que hace viable el ajuste de cabezas sobre resoluciones altas en GPUs de 24 GB.
- Reduccion de costes de computo en laboratorios: aplicar las reescrituras a los scripts de entrenamiento existentes rebaja el tiempo de paso sin cambiar el modelo ni los hiperparametros, con un efecto directo sobre las horas-GPU facturadas.
- Reproduccion de resultados de investigacion: los 276 programas y la matriz de 85 casos permiten replicar las mediciones en una A6000 y verificar el acuerdo numerico antes de adoptar la reescritura en un proyecto propio.
- Evaluacion comparativa de metodos de compilacion: el repositorio sirve como banco de pruebas para medir eager frente a compile, offload a CPU y reescritura de grafo en seis familias de modelos.

## Benchmarks y rendimiento

Mediciones sobre una unica RTX A6000 por ejecucion, en orden E (eager) / C (compilado) / H (compilado con offload a CPU) / R (ENIGMA). Los ratios C/R y H/R dividen la medicion sin redondear del baseline entre la de ENIGMA; un ratio de tiempo de 2x significa la mitad de tiempo y un ratio de pico de 2x la mitad de memoria.

| Modelo | Update | Entrada | Batch | Tiempo de paso (ms) | C/R tiempo | H/R tiempo | Pico GPU (GiB) | C/R pico | H/R pico |
|---|---|---|---:|---|---:|---:|---|---:|---:|
| Qwen3-8B | Full B | 795 a 1.142 tokens | 16 | 4.628,95 / 4.619,51 / 4.744,49 / 1.560,16 | 2,961x | 3,041x | 42,298 / 42,298 / 38,298 / 38,159 | 1,108x | 1,004x |
| Qwen3-8B | Full L | 22.140 a 29.037 tokens | 16 | 31.645,88 / 31.689,17 / 31.749,10 / 16.086,73 | 1,970x | 1,974x | 45,213 / 45,213 / 43,213 / 42,997 | 1,052x | 1,005x |
| Qwen3-8B | LoRA R | 699 a 699 tokens | 16 | 6.964,60 / 6.827,70 / 15.749,23 / 1.176,60 | 5,803x | 13,385x | 15,776 / 15,749 / 4,608 / 4,524 | 3,482x | 1,019x |
| DINOv2-B/14 | Head strict | 2048² | 2 | 5.769,17 / 5.602,60 / - / 2.445,86 | 2,291x | - | 14,823 / 14,823 / - / 2,492 | 5,947x | - |
| DINOv2-B/14 | Head mixed | 2048² | 2 | 5.815,70 / 5.610,61 / - / 1.281,86 | 4,377x | - | 14,823 / 14,823 / - / 2,121 | 6,990x | - |

Agregados publicados:

| Metrica | Resultado |
|---|---|
| Casos emparejados con menor tiempo de paso que el compilado | 82 de 83 |
| Aceleracion mediana | 1,386x |
| Casos con reduccion de pico de GPU | 64 |
| Casos con pico igual | 0 |
| Casos con aumento de pico | 19 |
| Casos con pico al menos reducido a la mitad y aceleracion de al menos 1,5x | 20 |
| Excepciones de rendimiento | Wan a 17 frames tardo un 3,5% mas; dos casos DiT-XL/2 FP32 a menos del 1% de paridad (256² con batch 8 y 512² con batch 2) |
| Offload a CPU en A6000 (Qwen3-8B y Wan2.1-1.3B) | ENIGMA mas rapido en los 21 casos, mediana de 1,705x; pico menor en 17 casos e igual en 4 |
| Movil (emulador Android, Pixel 8, dos updates LoRA de Qwen3-8B) | 1,48x de aceleracion y 64,8% menos de PSS pico del entrenador |

## Requisitos de hardware

- VRAM: depende del modelo base y del caso. En Qwen3-8B, el update completo en batch 16 alcanza 38,159 GiB con ENIGMA (frente a 42,298 GiB del compilado); en LoRA R baja a 4,524 GiB (frente a 15,749 GiB). En DINOv2-B/14 a 2048² con batch 2, el pico por encima del modelo base queda entre 2,121 y 2,492 GiB (frente a 14,823 GiB).
- GPU recomendadas: las mediciones se han realizado en una unica RTX A6000 (48 GB). Para casos de pico inferior a 16 GiB, como el LoRA R de Qwen3-8B, son adecuadas GPUs de gama alta para consumidor como la RTX 4090 (24 GB) o la RTX 5090 si se dispone de ella; para el update completo de Qwen3-8B en batch 16 se necesita una GPU de 48 GB o superior, como A6000, L40S o H100.
- Cabe en GPU de consumidor: si, en los casos con pico reducido (LoRA R de Qwen3-8B con 4,524 GiB y DINOv2-B/14 Head mixed con 2,121 GiB), en GPUs de 24 GB como la RTX 4090; no en el update completo de Qwen3-8B en batch 16.
- Despliegue: no aplica inferencia; el codigo se ejecuta como scripts de entrenamiento con PyTorch y kernels Triton, con soporte del compilador de PyTorch y una opcion de offload a CPU. No hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de inferencia.
- Latencia y throughput: los tiempos de paso medidos van de 1.176,60 ms (Qwen3-8B LoRA R) a 16.086,73 ms (Qwen3-8B Full L) con ENIGMA en una A6000; la aceleracion mediana agregada es de 1,386x y la mediana en el escenario con offload a CPU de 1,705x. En el emulador Android, la aceleracion es de 1,48x con un 64,8% menos de PSS pico.

## Comparativa con modelos similares

No se dispone de una comparativa con herramientas equivalentes en la informacion proporcionada. La tabla siguiente compara ENIGMA con las tres referencias de ejecucion que el propio proyecto utiliza como baseline, ya que no hay otros motores de reescritura de grafos de entrenamiento documentados en la informacion disponible.

| Alternativa | Que hace | Rendimiento relativo a ENIGMA | Memoria pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eager (PyTorch) | Ejecucion sin compilacion | Inferior: 4.628,95 ms frente a 1.560,16 ms en Qwen3-8B Full B | 42,298 GiB frente a 38,159 GiB | MIT (PyTorch) | Disponible |
| Compilado (PyTorch compile) | Compila el update original | Inferior: 82 de 83 casos con mayor tiempo de paso; mediana de 1,386x a favor de ENIGMA | 42,298 GiB frente a 38,159 GiB | MIT (PyTorch) | Disponible |
| Compilado con offload a CPU | Compila el update y descarga tensores a CPU | Inferior: ENIGMA mas rapido en los 21 casos medidos, mediana de 1,705x | 38,298 GiB frente a 38,159 GiB en Qwen3-8B Full B; 4,608 frente a 4,524 GiB en LoRA R | MIT (PyTorch) | Disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de inferencia: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse como un checkpoint. El pipeline no esta disponible en la ficha de Hugging Face.
- Los resultados se han medido en una unica RTX A6000 por ejecucion; no hay datos publicados de escalado multi-GPU ni en otras arquitecturas de GPU, por lo que la extrapolacion a H100 o a clusters no esta verificada.
- Dos casos DiT-XL/2 en FP32 quedan a menos del 1% de paridad con el baseline compilado y el caso Wan a 17 frames es un 3,5% mas lento: la reescritura no garantiza mejora en todos los grafos.
- El pico de GPU aumento en 19 de los 83 casos emparejados; en escenarios con memoria muy ajustada hay que medir antes de adoptar la reescritura.
- El resultado movil se ha obtenido en un emulador Android, no en hardware fisico, y se limita a dos updates LoRA de Qwen3-8B.
- Al ser reescrituras de grafos equivalentes, el acuerdo numerico debe verificarse con la documentacion de validacion antes de usar el metodo en entrenamientos sensibles a la precision; cambios en el orden de las operaciones pueden alterar resultados en la ultima cifra.
- La licencia MIT permite uso comercial y modificacion sin restricciones, pero no se especifican garantias ni soporte; el proyecto tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion practicamente nula.
- No hay informacion sobre idiomas soportados, cuantizacion ni metadatos de sesgo, porque no aplican a una herramienta de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UniversalAlgorithmic/ENIGMA
- Preprint: https://arxiv.org/abs/2612.38482
- PDF del preprint: https://arxiv.org/pdf/2612.38482
- Repositorio en GitHub: https://github.com/LizhengMathAi/ENIGMA
- Guia de ejecucion: https://huggingface.co/UniversalAlgorithmic/ENIGMA/blob/main/GUIDE.md
- Matriz de casos: https://huggingface.co/UniversalAlgorithmic/ENIGMA/blob/main/matrix.csv
- Validacion numerica: https://huggingface.co/UniversalAlgorithmic/ENIGMA/blob/main/VALIDATION.md
- Graficos de tiempo y memoria: https://huggingface.co/UniversalAlgorithmic/ENIGMA/blob/main/evidence/px-time-memory.pdf
- Resultados de Qwen3-8B: https://huggingface.co/UniversalAlgorithmic/ENIGMA/blob/main/results/qwen3-8b/README.md
- Resultados de DINOv2: https://huggingface.co/UniversalAlgorithmic/ENIGMA/blob/main/results/dinov2/README.md
- APK para Android (Pixel 8): https://huggingface.co/UniversalAlgorithmic/ENIGMA/resolve/main/applications/qwen3-8b-android/ENIGMA-Pixel8.apk?download=true
- Suma SHA-256 del APK: https://huggingface.co/UniversalAlgorithmic/ENIGMA/resolve/main/applications/qwen3-8b-android/ENIGMA-Pixel8.apk.sha256?download=true
- Guia movil: https://github.com/LizhengMathAi/ENIGMA/blob/main/applications/qwen3-8b-android/README.md#run-on-your-pixel-8
