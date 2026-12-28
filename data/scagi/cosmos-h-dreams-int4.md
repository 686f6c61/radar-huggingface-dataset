# ScAGI/Cosmos-H-Dreams-INT4

## Resumen

Cosmos-H-Dreams-INT4 es una conversion no oficial, creada por ScAGI, del modelo Cosmos-H-Dreams de NVIDIA cuantizado a INT4. Se trata de un modelo de simulacion (world model) orientado a robótica quirúrgica: recibe un unico fotograma RGB y una secuencia de acciones de robot, y genera un video corto de una tarea de sutura simulada sobre una superficie de mesa. El pipeline declarado es image-to-video.

El modelo parte de los pesos originales Cosmos-H-Dreams v1 en BF16 y aplica cuantizacion INT4 sin entrenamiento ni calibracion posterior, empaquetando 1.937.768.448 pesos en 448 matrices lineales repartidas en 28 bloques. El objetivo es reducir el consumo de memoria para ejecutar simulaciones offline en GPU de consumo (se probo en una RTX 2060 de 6 GiB con Windows). Es relevante ahora porque permite experimentar con un world model de NVIDIA en hardware modesto, aunque sea mediante un runner propio y con importantes advertencias de precision y uso.

Se distribuye bajo la licencia de NVIDIA Open Model License y el repositorio ocupa aproximadamente 1,5 GB. Las etiquetas del modelo indican que no esta pensado para inferencia con pipelines genericos, sino que requiere el runner Python incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (28 bloques, 448 matrices lineales cuantizadas); VAE desplazado en etapas y atencion PyTorch en slices |
| Parametros totales | 1.937.768.448 pesos cuantizados en 448 matrices lineales (mas 129 tensores no cuantizados); total no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (grupos de 32 features con escala FP16 con signo, dos codigos por byte, rango -8 a 7); el resto de tensores en BF16 en disco |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (licencia de modelos abierta de NVIDIA) |
| Formato de pesos | Checkpoint PyTorch propio (empaquetado INT4); no compatible con safetensors estandar ni GGUF |

## Arquitectura y entrenamiento

Cosmos-H-Dreams es un world model de NVIDIA construido sobre una arquitectura transformer con 28 bloques. La conversion de ScAGI parte del checkpoint BF16 original y aplica cuantizacion INT4 directa, sin entrenamiento ni calibracion: cada grupo de 32 features de entrada dispone de una escala FP16 con signo ajustada por minimos cuadrados, dos codigos se comparten por byte y cada nibble se desplaza restando 8 para recuperar enteros de -8 a 7. El resto de tensores (129) permanecen en BF16 en disco.

La inferencia se realiza expandiendo una matriz cada vez para operaciones lineales en FP16, por lo que el almacenamiento es INT4 pero el computo es FP16. El runner usa un desempaquetador CUDA y las librerias NVRTC incluidas en la build de PyTorch para Windows probada; no hay multiplicacion de matrices INT4 nativa. El procesamiento del VAE esta dividido en etapas, con atencion en slices y una cache acotada. No se dispone de informacion sobre los datos de entrenamiento originales (numero de tokens, composicion del dataset, RLHF/DPO) ni de innovaciones adicionales.

## Capacidades

- Generacion de video condicionada por imagen y acciones: a partir de un fotograma RGB y una secuencia de acciones de robot produce 12 nuevos fotogramas de 512 x 288, ademas de la imagen inicial.
- Simulacion de tareas de sutura sobre superficie de mesa en un entorno quirurgico simulado.
- Pipeline image-to-video con acondicionamiento por acciones de robot.
- Ejecucion offline con un runner Python propio que verifica los ficheros frente a SHA256SUMS.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible (el modelo es un world model de generacion de video, no un LLM).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en world models quirurgicos: permite reproducir una simulacion de sutura a partir de un fotograma y una trayectoria de acciones para estudiar la dinamica generada en un entorno de laboratorio.
- Prototipado de politicas de control en investigacion: el modelo puede generar predicciones visuales de la trayectoria de un instrumento antes de ejecutar una politica sobre un robot real, siempre con supervision humana y solo en simulacion.
- Generacion de datos sinteticos para investigacion offline: util para construir conjuntos de secuencias visuales de tareas quirurgicas simuladas donde no se dispone de grabaciones reales, siempre con datos autorizados y anonimizados.
- Experimentacion en GPU de consumo: al caber en una RTX 2060 de 6 GiB con picos muestreados de 3.841 MiB, sirve para validar pipelines de video generativo en portatiles o equipos de gama media.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye comparativas frente a INT8 y frente a la referencia FP16 (PSNR, error L2, similitud coseno latent) que pueden reutilizarse para estudiar el impacto de la cuantizacion en modelos de difusion de video.
- Pruebas de integracion en pipelines de investigacion: el runner hace verificacion de hashes del checkpoint y de los assets, lo que facilita comprobar la integridad de los pesos en entornos reproducibles.

## Benchmarks y rendimiento

Los datos disponibles son la comparativa medida por el autor entre INT4 e INT8 en una RTX 2060 de 6 GiB, Windows, una ejecucion por formato, mismo ejemplo, 12 filas de accion, semilla 1, VAE y computo FP16, dos bloques de dos latentes, dos pasos de denoising y cero bloques del transformer descargados a CPU.

| Metrica | INT4 | INT8 |
|---|---:|---:|
| Bytes del checkpoint | 1.472.954.312 | 2.381.284.168 |
| Tiempo de lanzamiento a salida | 79,39 s | 86,89 s |
| Fotogramas generados/s (lanzamiento a salida) | 0,151 | 0,138 |
| Rollout del transformer | 3,82 s | 3,32 s |
| Fotogramas generados/s (solo rollout) | 3,14 | 3,61 |
| Pico de memoria PyTorch | 1.975 MiB | 2.865 MiB |
| Pico de uso de dispositivo muestreado | 3.841 MiB | 4.727 MiB |
| Error L2 relativo de los pesos cuantizados | 7,58 % | 0,55 % |
| PSNR RGB frente a FP16 | 34,77 dB | 59,22 dB |
| Error absoluto medio RGB (escala 0-255) | 1,2574 | 0,0599 |
| Similitud coseno latent frente a FP16 | 0,998774 | 0,999997 |

El checkpoint INT4 es un 38,1 % mas pequeno que el INT8. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el proyecto original de NVIDIA especifica al menos 12 GB de VRAM para su stack; la conversion INT4 se ha probado en una RTX 2060 de 6 GiB con un pico muestreado de 3.841 MiB y una asignacion PyTorch de 1.975 MiB, con dos bloques de dos latentes y dos pasos de denoising.
- GPU recomendadas: NVIDIA con soporte CUDA; la prueba de referencia uso una GeForce RTX 2060 (compute capability 7.5). No se han probado otras GPU en la informacion disponible.
- GPU de consumo: si, cabe en una RTX 2060 de 6 GiB con las configuraciones del ejemplo; no se ha verificado en otras tarjetas.
- Opciones de despliegue: runner Python propio incluido en el repositorio (run.py y assets.py); los pipelines genericos no pueden cargar este layout directamente. No hay conversion a GGUF ni integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: commo referencia, 79,39 s de lanzamiento a salida para 12 fotogramas en la RTX 2060 (0,151 fotogramas/s); el rollout solo tarda 3,82 s (3,14 fotogramas/s). El autor advierte que un unico par de ejecuciones no establece una ventaja de velocidad repetible.
- Requiere Python con PyTorch CUDA (la prueba uso Python 3.13.17, PyTorch 2.14.1+cu130, driver 610.88) y descarga unos 611 MB de assets adicionales (embedding CR1, VAE Wan 2.1 y entradas de ejemplo).

## Comparativa con modelos similares

| Modelo | Formato / cuantizacion | Tamano del checkpoint | VRAM pico probada | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Cosmos-H-Dreams-INT4 (ScAGI) | INT4 almacenado, computo FP16 | 1.472.954.312 bytes | 3.841 MiB muestreados (RTX 2060) | nvidia-open-model-license | Hugging Face, runner propio |
| Cosmos-H-Dreams-INT8 (ScAGI) | INT8 almacenado, computo FP16 | 2.381.284.168 bytes | 4.727 MiB muestreados (RTX 2060) | nvidia-open-model-license | Hugging Face |
| nvidia/Cosmos-H-Dreams (original) | BF16 | no disponible | 12 GB de VRAM minimos segun el proyecto upstream | nvidia-open-model-license | Hugging Face y proyecto isaac-for-healthcare |

La precision frente a la referencia FP16 es notablemente peor en INT4 (PSNR 34,77 dB frente a 59,22 dB en INT8; error L2 de pesos de 7,58 % frente a 0,55 %), a cambio de un ahorro de memoria de 889 MiB de asignacion PyTorch y un checkpoint un 38,1 % menor. No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Puede producir movimiento de instrumentos, apariencia de tejidos e interacciones poco plausibles; no es una simulacion fisicamente fiable.
- Prohibido su uso para diagnostico, decisiones de tratamiento, guia intraoperatoria o control fisico de robots; no sustituye al juicio clinico ni a imagenes reales.
- La prueba citada no establece validez clinica ni rendimiento en tiempo real: cubre un ejemplo, una semilla y una secuencia corta, y no mide precision de acciones, secuencias largas ni generalizacion.
- NVIDIA no ha respaldado esta conversion no oficial.
- El layout empaquetado INT4 no lo cargan los pipelines genericos; requiere expandir matriz a matriz a FP16, lo que anade coste y reduce la precision.
- No hay multiplicacion INT4 nativa; el desempaquetado usa CUDA/NVRTC en la build de PyTorch probada. El desempacador alternativo de PyTorch no se ha evaluado.
- La licencia nvidia-open-model-license impone terminos adicionales sobre uso comercial; deben revisarse antes de cualquier despliegue, asi como los terminos del embedding CR1 y del VAE Wan 2.1, que se distribuyen por separado.
- Solo se han documentado pruebas en una RTX 2060 de 6 GiB con Windows; la adaptacion a otros sistemas no esta verificada.
- Requiere usar exclusivamente entradas autorizadas y anonimizadas.
- La cuantizacion se hizo sin entrenamiento ni calibracion, lo que explica la mayor desviacion de los pesos (7,58 % de error L2 relativo).
- El repositorio no incluye el servidor interactivo ni la interfaz VR del proyecto upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ScAGI/Cosmos-H-Dreams-INT4
- Modelo base nvidia/Cosmos-H-Dreams: https://huggingface.co/nvidia/Cosmos-H-Dreams
- Pesos originales Cosmos-H-Dreams v1: https://huggingface.co/nvidia/Cosmos-H-Dreams/tree/cd02fd05d56edf0470140a21420dffabef415309
- Conversion INT8 de ScAGI: https://huggingface.co/ScAGI/Cosmos-H-Dreams-INT8/tree/81b8eaf96b05123d90486f84b4b1806fd89f7f4c
- VAE Wan 2.1: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B/tree/37ec512624d61f7aa208f7ea8140a131f93afc9a
- Proyecto upstream en GitHub: https://github.com/isaac-for-healthcare/Cosmos-H-Dreams/tree/aef1804023f592e7bce0c116fa0a0b5e39af420b
- Datos de ejemplo offline: https://github.com/isaac-for-healthcare/Cosmos-H-Dreams/tree/aef1804023f592e7bce0c116fa0a0b5e39af420b/assets/example_data/offline
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
