# yuanhao-guo/DirectAct

## Resumen

DirectAct es un método y una colección de checkpoints para políticas robóticas de tipo *vision-language-action* (VLA) que sustituyen la decodificación iterativa típica de los modelos de *flow matching* por una única llamada a un experto de acción por cada fragmento de acciones (*action chunk*). Lo desarrolla el laboratorio iPPLab y se publica bajo el identificador `yuanhao-guo/DirectAct`, aunque los pesos y la documentación principal se alojan en `ipplab/DirectAct`. El problema que resuelve es el coste computacional de generar acciones: frente a las diez llamadas al experto que requiere un FlowMatching convencional, DirectAct necesita una sola, sin muestreo de ruido, sin integración numérica y sin destilación de profesor.

El modelo se construye sobre dos espaldos preentrenados distintos: Fast-WAM (derivado de Wan2.2-TI2V-5B) para los entornos RoboTwin y Franka, y una VLA de estilo π (derivada de PaliGemma 3B en JAX) para LIBERO. Sobre esos espaldos se insertan expertos de acción con dimensiones interpoladas, entrenados con pérdida de Huber o de error cuadrático medio según la variante. La inferencia se distribuye en checkpoints Orbax en BF16, con tamaños de 4,89 GiB (LIBERO) y 8,77 GiB (RoboTwin y Franka) por checkpoint, dentro de un repositorio total de 106,9 GB que agrupa todas las variantes.

Su relevancia actual está en la eficiencia de la capa de acción: al eliminar la denoising iterativa, reduce el número de pasos del experto en un orden de magnitud, algo crítico en control robótico en tiempo real (Franka opera a 30 Hz). El trabajo se acompaña de paper (arXiv:2612.29037), repositorio de código y un conjunto de datos multi-ruta publicado aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA con experto de acción sobre backbone transformer; dos variantes: Fast-WAM (derivada de Wan2.2-TI2V-5B) y VLA estilo π (derivada de PaliGemma 3B) |
| Parametros totales | No disponible de forma explícita; los checkpoints BF16 ocupan 4,89 GiB (LIBERO) y 8,77 GiB (RoboTwin y Franka) |
| Parametros activos | No aplica (no es un modelo MoE de mezcla dispersa); no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Checkpoints de inferencia en BF16 (Orbax); no se documentan variantes cuantizadas |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `other`, denominada `per-model-wan-and-gemma-terms`; los derivados de Wan y de PaliGemma tienen términos distintos |
| Formato de pesos | Orbax (checkpoints de inferencia JAX), con `config.json`, `params/` y `checksums.json` por carpeta |

## Arquitectura y entrenamiento

DirectAct parte de un backbone visual-lenguaje preentrenado y le añade un experto de acción. En RoboTwin y Franka el backbone es Fast-WAM, derivado de Wan2.2-TI2V-5B; en LIBERO es una VLA de estilo π derivada de PaliGemma 3B (`google/paligemma-3b-pt-224-jax`). En ambos casos los expertos de acción se inicializan con dimensiones interpoladas. La innovación central es que el experto predice directamente el *action chunk* completo en una sola pasada, en lugar de aproximar un campo de velocidades mediante pasos repetidos de flow matching. El artículo lo resume como "Action Experts Can Just Predict the Action Chunk without Denoising".

Las variantes comparadas en el repositorio son DirectAct, FlowMatching, MeanFlow y Endpoint FM, con dos funciones de pérdida para la regresión (Huber en la tabla principal y MSE en cuatro checkpoints adicionales). El repositorio no detalla el número de tokens de entrenamiento ni la composición del dataset, aunque sí enlaza un conjunto de datos multi-ruta (`ipplab/DirectAct-MultiRoute`). No consta el uso de RLHF ni DPO: el entrenamiento es de imitación supervisada sobre demostraciones, con la pérdida de regresión como objetivo. Los checkpoints de inferencia exportados omiten el estado del optimizador, del sampler y del generador aleatorio de entrenamiento.

## Capacidades

- Predicción de *action chunks* para control robótico: 32 acciones por chunk en RoboTwin (se ejecutan 24 antes de volver a observar), 10 en LIBERO (se ejecutan 5) y 32 en Franka (se ejecutan 16).
- Control de brazo y pinza en Franka: los siete primeros resultados del chunk son objetivos articulares absolutos y el último controla la pinza (0 abierta, 1 cerrada), con anchura de pinza observada continua y control a 30 Hz.
- Políticas guiadas por visión e instrucción en lenguaje natural (inglés) mediante el backbone VLM.
- Inferencia en una sola llamada al experto por chunk, sin muestreo de ruido ni integración numérica.
- Ejecución en JAX/Orbax con parámetros en BF16 y ficheros de normalización por benchmark.
- Compatibilidad con tres plataformas de evaluación: RoboTwin, LIBERO y Franka.
- Soporte de *tool calling*, agentes multi-paso, modo de razonamiento explícito, visión generativa o audio: no disponible; el modelo es una política de control, no un asistente conversacional.

## Casos de uso

- Manipulación bimanual en simulación con RoboTwin: usar el checkpoint `robotwin/directact/huber` con la estadística de normalización `normalization/robotwin.json` y ejecutar 24 de las 32 acciones predichas por chunk, reobservando cada 24 pasos para mantener el bucle de control.
- Evaluación comparativa de métodos de generación de acciones: el repositorio incluye FlowMatching, MeanFlow y Endpoint FM con los mismos backbones y tamaños, lo que permite medir el efecto de reducir de diez llamadas al experto a una sin cambiar el resto del pipeline.
- Control de robot real Franka a 30 Hz: el chunk de 32 acciones con objetivos articulares absolutos y control de pinza permite reducir la frecuencia de inferencia a la mitad (se ejecutan 16 acciones por observación) y mantener el lazo de control en tiempo real.
- Investigación en políticas VLA sobre LIBERO: la variante de estilo π sobre PaliGemma 3B, con chunk de 10 acciones y 7 dimensiones de acción sobre 8 de estado, sirve como base para estudiar la transferencia de expertos de acción sobre backbones VLM.
- Integración en entornos JAX/Tunix: al distribuirse como checkpoints Orbax en BF16 con `config.json` y `checksums.json`, se puede cargar en pipelines JAX existentes y verificar la integridad de los parámetros antes de desplegar.
- Estudio de inicialización de expertos: la estrategia de expertos con dimensiones interpoladas entre los dos backbones (Wan2.2-TI2V-5B y PaliGemma 3B) es un punto de partida para experimentos de adaptación de modelos generativos preentrenados a control motor.
- Reproducción de resultados del paper: cada carpeta incluye los parámetros, la configuración y el fichero de normalización del benchmark correspondiente, lo que permite repetir las tablas de RoboTwin y LIBERO con la misma convención de acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card únicamente presenta el tamaño de cada checkpoint por método y benchmark y afirma que DirectAct emplea una llamada al experto por chunk frente a diez de FlowMatching, sin cifras de tasa de éxito ni de latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4,89 GiB de pesos en BF16 para LIBERO y 8,77 GiB para RoboTwin y Franka; hay que sumar la memoria del VAE y del codificador de texto o tokenizador del backbone, que se descargan por separado y no se cuantifican en la información disponible.
- GPU recomendadas: no disponible de forma explícita; por tamaño de pesos, caben en GPU de 16 GB o superiores, como RTX 4090 o A100/H100 para mayor margen y paralelismo.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) y en tarjetas de 16 GB para la variante LIBERO, siempre que el backbone asociado (Wan2.2-TI2V-5B o PaliGemma 3B) quepa junto al experto.
- Opciones de despliegue: los checkpoints son Orbax para JAX; no se documentan exportaciones a GGUF, ni soporte de vLLM, llama.cpp, Ollama o TGI, que no son aplicables a una pila JAX de este tipo.
- Latencia y throughput: no disponible. La model card advierte explícitamente de que la animación comparativa de llamadas al experto "no mide latencia". El único dato de ritmo es la frecuencia de control de 30 Hz en Franka.

## Comparativa con modelos similares

| Modelo | Enfoque de generación de acciones | Backbone | Checkpoint | Plataformas | Licencia |
|---|---|---|---|---|---|
| DirectAct | Una llamada al experto por chunk, sin denoising | Fast-WAM y VLA estilo π | 4,89–8,77 GiB (BF16) | RoboTwin, LIBERO, Franka | per-model-wan-and-gemma-terms |
| FlowMatching | Diez llamadas al experto por chunk | Mismos backbones | 4,89–8,77 GiB (BF16) | RoboTwin, LIBERO, Franka | per-model-wan-and-gemma-terms |
| MeanFlow | Generación en menos pasos con destilación | Mismos backbones | 4,89–8,90 GiB (BF16) | RoboTwin, LIBERO | per-model-wan-and-gemma-terms |
| Endpoint FM | Regresión del punto final del flujo | Mismos backbones | 4,89–8,77 GiB (BF16) | RoboTwin, LIBERO | per-model-wan-and-gemma-terms |

Las tres alternativas son variantes del propio repositorio, por lo que comparten backbones, tamaños y licencia. No se dispone de comparación con políticas VLA externas (por ejemplo, familias π o RT) en la información proporcionada.

## Limitaciones y advertencias

- La model card no publica métricas de éxito ni de latencia; la única ventaja cuantificada es el número de llamadas al experto por chunk (una frente a diez).
- Idiomas: solo inglés en las instrucciones de lenguaje natural.
- El repositorio completo ocupa 106,9 GB y agrupa todas las variantes; hay que descargar selectivamente un único checkpoint con `snapshot_download` y `allow_patterns`, incluyendo el fichero de normalización y las licencias.
- Licencia `other` con términos distintos para los derivados de Wan y de PaliGemma: es obligatorio revisar ambos antes de cualquier uso comercial o de redistribución.
- Los checkpoints no incluyen VAE, codificador de texto ni tokenizador; deben obtenerse por separado para el backbone elegido, lo que añade requisitos de licencia y de descarga.
- Las acciones predichas deben convertirse a FP32 antes de desnormalizarlas; obviarlo introduce error numérico en el control.
- Cada checkpoint está atado a un benchmark y a su convención de acciones, estado y preprocesado de cámara; mezclarlos produce comportamientos incorrectos.
- Los checkpoints de inferencia omiten el estado del optimizador, del sampler y del generador aleatorio de entrenamiento, por lo que no sirven para reanudar entrenamiento.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al tratarse de una política de imitación, hereda los sesgos de las demostraciones de entrenamiento y puede generalizar mal fuera de la distribución de las tareas de cada benchmark.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuanhao-guo/DirectAct
- Organización con los pesos y la documentación completos: https://huggingface.co/ipplab/DirectAct/tree/main
- Índice de modelos: https://huggingface.co/ipplab/DirectAct/blob/main/manifest.json
- Términos del modelo: https://huggingface.co/ipplab/DirectAct/blob/main/LICENSE.md
- Estadísticas de normalización: https://huggingface.co/ipplab/DirectAct/tree/main/normalization
- Paper: https://arxiv.org/abs/2612.29037
- Repositorio de código: https://github.com/iPPLab/DirectAct
- Conjunto de datos multi-ruta: https://huggingface.co/datasets/ipplab/DirectAct-MultiRoute
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Modelo base PaliGemma 3B (JAX): https://huggingface.co/google/paligemma-3b-pt-224-jax
