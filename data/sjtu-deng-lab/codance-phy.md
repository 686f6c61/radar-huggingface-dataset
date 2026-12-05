# SJTU-DENG-Lab/CoDance-phy

## Resumen

CoDance-phy es un modelo de generación de vídeo imagen-a-vídeo desarrollado por SJTU-DENG-Lab (Shanghai Jiao Tong University) en colaboración con investigadores de la Huazhong University of Science and Technology, East China Normal University y The Hong Kong Polytechnic University. Se trata de un ajuste fino del modelo base nvidia/Cosmos3-Nano (aproximadamente 15.750 millones de parámetros) orientado específicamente a la generación de vídeo físicamente coherente: dado un fotograma inicial y una descripción breve, predice cómo evolucionará un evento físico y renderiza los siguientes cinco segundos.

La innovación principal es el método CoDanceRL, un esquema de aprendizaje por refuerzo acoplado que entrena conjuntamente un razonador visión-lenguaje y un generador de vídeo utilizando retroalimentación extraída de grabaciones reales de movimiento. El sistema muestrea varias descripciones de lo que podría ocurrir tras un fotograma dado, genera varios vídeos por descripción y compara cada uno con la continuación real mediante regiones de movimiento y trayectorias de puntos. Las diferencias entre vídeos de una misma descripción guían al generador, mientras que la recompensa media por descripción guía al razonador.

El modelo es relevante porque aborda uno de los fallos más persistentes de los generadores de vídeo: la incoherencia física. En el benchmark Physics-IQ Verified, CoDance-phy obtiene un IQ-Score de 48,3 frente al 34,8 del modelo base Cosmos3-Nano y el 37,6 de su checkpoint ajustado con supervisión (SFT), una mejora sustancial en fidelidad física medida sobre 198 vistas de 66 eventos físicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión (image-to-video) sobre base nvidia/Cosmos3-Nano; razonador visión-lenguaje acoplado |
| Parametros totales | 15.750.057.456 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors (librería diffusers) |
| Resolucion de salida | 1280 × 720 a 24 fps (perfil de evaluación) |
| Pasos de denoising | 35 (perfil de evaluación) |
| Duracion de generacion | 5 segundos |
| Tamano del repo | 34,9 GB |

## Arquitectura y entrenamiento

CoDance-phy parte de Cosmos3-Nano, un modelo de difusión para generación de vídeo, y lo ajusta mediante CoDanceRL, un bucle de aprendizaje por refuerzo que acopla dos componentes: un razonador visión-lenguaje que propone descripciones del desenlace físico y un generador de vídeo que las materializa. Para cada fotograma de entrada, el sistema muestrea varias descripciones candidatas y genera múltiples vídeos por descripción. La comparación con la grabación real de la continuación se realiza mediante dos señales: regiones de movimiento y trayectorias de puntos. La varianza entre vídeos generados bajo una misma descripción proporciona la señal relativa que actualiza el generador, mientras que la recompensa media por descripción actualiza el razonador. Este acoplamiento permite que ambos módulos mejoren de forma conjunta sin supervisión densa explícita sobre la física.

El entrenamiento se apoya en datos de movimiento filmado real, y la evaluación se realiza sobre el benchmark Physics-IQ Verified, que contiene 66 eventos físicos con 198 vistas. Cada evaluación parte del fotograma de conmutación del benchmark y compara la continuación generada con grabaciones reales de la misma cámara. No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre la composición detallada del dataset más allá de la referencia a grabaciones de movimiento físico.

## Capacidades

- Generación de vídeo imagen-a-vídeo: dado un fotograma inicial y una descripción breve, genera una continuación de cinco segundos a 1280 × 720 y 24 fps.
- Razonamiento físico: predice cómo se desarrollará un evento físico (caída de dominós, robots cocinando, manipulación de flores y tejidos, cuadrúpedos caminando, escenas de rampa y bola).
- Razonador visión-lenguaje acoplado: propone descripciones del desenlace físico que condicionan la generación.
- Coherencia de trayectorias: el entrenamiento con recompensas de trayectorias de puntos favorece el movimiento físicamente plausible de objetos.
- Interacción robot-humano y manipulación de objetos: la model card muestra ejemplos de robots cocinando y manipulando objetos.
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso ni capacidades multilingües.

## Casos de uso

- Simulación de eventos físicos para previsualización: dado un fotograma de una escena (por ejemplo, una bola en una rampa), el modelo genera la continuación física esperada, útil para validar hipótesis antes de rodar o simular.
- Prototipado en robótica: generación de secuencias de manipulación de objetos (cocina, tejidos, flores) para evaluar planes de agarre y movimiento antes de ejecutarlos en un robot real.
- Educación y divulgación científica: visualización de cómo se desarrollan fenómenos físicos a partir de una imagen inicial, con coherencia de trayectorias y regiones de movimiento.
- Previsualización en producción audiovisual: generación de continuaciones de cinco segundos a 720p y 24 fps para storyboards animados o pruebas de concepto.
- Evaluación de modelos generativos: el propio modelo y su pipeline de scoring permiten reproducir el benchmark Physics-IQ Verified y comparar la fidelidad física de distintos generadores.
- Investigación en aprendizaje por refuerzo acoplado: el método CoDanceRL sirve como referencia para entrenar conjuntamente razonadores y generadores con recompensas derivadas de datos reales.
- Generación de datos sintéticos de movimiento: creación de secuencias físicamente plausibles para aumentar datasets de entrenamiento en visión por computador.

## Benchmarks y rendimiento

| Benchmark | Metrica | CoDance-phy | Cosmos3-Nano (base) | Cosmos3-Nano SFT |
|---|---|---|---|---|
| Physics-IQ Verified | IQ-Score (198 vistas, 66 eventos) | 48,3 | 34,8 | 37,6 |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), dado que el modelo es un generador de vídeo y no un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 15.750 millones de parámetros en safetensors y un repo de 34,9 GB, la inferencia en precisión completa requiere GPUs de alta gama. La generación de vídeo a 1280 × 720 con 35 pasos de denoising añade requisitos de memoria para activaciones.
- GPU recomendadas: el ejemplo de la model card ejecuta la inferencia en una sola GPU (`CUDA_VISIBLE_DEVICES=0`), lo que sugiere que cabe en una GPU profesional única; no se especifica el modelo exacto. Por el tamaño, se recomiendan A100 (80 GB) o H100.
- Cabe en GPU de consumo: no confirmado; por el tamaño de parámetros y la resolución de salida, es poco probable en GPUs de consumo de 24 GB o menos sin cuantización, y no se documentan opciones de cuantización.
- Opciones de despliegue: librería diffusers y CLI propia (`codance infer`, `codance score`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / salida | Physics-IQ IQ-Score | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CoDance-phy | 15.750 M | Difusión image-to-video + razonador acoplado | 5 s, 1280 × 720, 24 fps | 48,3 | OpenMDW-1.1 | Hugging Face |
| Cosmos3-Nano (base) | no disponible | Difusión image-to-video | no disponible | 34,8 | no disponible | Hugging Face (nvidia) |
| Cosmos3-Nano SFT | no disponible | Difusión image-to-video ajustado con supervisión | no disponible | 37,6 | no disponible | no disponible |

No se dispone de información sobre otros generadores de vídeo comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en eventos físicos y escenas de movimiento; su rendimiento fuera de ese dominio no está documentado.
- Riesgo de alucinación física: aunque mejora la coherencia, sigue siendo un modelo generativo y puede producir continuaciones plausibles pero incorrectas.
- No se documentan sesgos conocidos, pero al entrenarse con grabaciones reales puede heredar sesgos de los datos de captura.
- Idiomas soportados no disponibles; las descripciones de entrada se expresan en lenguaje natural pero no se especifica cobertura multilingüe.
- Licencia OpenMDW-1.1: es una licencia "other" que debe revisarse antes de uso comercial; no se garantiza permiso comercial sin consultar el texto completo.
- El repositorio de código en GitHub figura con acceso restringido ("access required"), lo que puede limitar la reproducibilidad.
- Requiere descargar la configuración y el tokenizador de Cosmos3-Nano por separado y colocarlos junto a los pesos de CoDance-phy; el proceso de instalación no es trivial.
- No se documentan opciones de cuantización, lo que dificulta el despliegue en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SJTU-DENG-Lab/CoDance-phy
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Licencia: https://huggingface.co/SJTU-DENG-Lab/CoDance-phy/blob/main/LICENSE
- Paper (arXiv): https://arxiv.org/abs/2611.36916
- Colección CoDance: https://huggingface.co/collections/SJTU-DENG-Lab/codance
- Repositorio GitHub (acceso requerido): https://github.com/AlexHu-1215/CoDance
- Página del proyecto: https://alexhu-1215.github.io/CoDance-Page/
- Método en la página del proyecto: https://alexhu-1215.github.io/CoDance-Page/#method
