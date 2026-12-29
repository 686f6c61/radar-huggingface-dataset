# tysirai/CenterFace-FaceDet

## Resumen

CenterFace-FaceDet es un modelo de detección de rostros y alineación facial publicado por TysirAI en Hugging Face bajo el identificador `tysirai/CenterFace-FaceDet`. Se trata de un envoltorio "hosted" sobre los pesos originales de CenterFace (Xu et al., arXiv:1911.03599), un detector de caras de tipo anchor-free que trata cada rostro como un punto central y devuelve simultáneamente cajas delimitadoras, cinco puntos de referencia faciales (landmarks) y puntuaciones de confianza.

El modelo resuelve la tarea conjunta de detección y alineación en una sola pasada, lo que resulta útil en pipelines de visión por computador que necesitan tanto localizar rostros como estimar su orientación o alimentar etapas posteriores de reconocimiento facial. La librería `tysirai` gestiona la carga del grafo y descarga los pesos ONNX desde el repositorio Star-Clouds/CenterFace en un commit fijado, verificándolos por SHA-256.

Su relevancia actual radica en que ofrece una interfaz estandarizada (entrada de imagen, salida de cajas, landmarks, scores y máscara de validez) con resultados declarados en WIDER FACE de 92,26 AP en fácil, 91,05 AP en medio y 79,05 AP en difícil, dentro del tablero TysirAI face-detection board 2026.1. El repositorio ocupa 0,0 GB porque los pesos no se copian, sino que se referencian externamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de rostros anchor-free basado en CenterFace (prediccion de punto central con mapas de calor y regresion de cajas y landmarks); detalles de backbone no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision) |
| Tipos de cuantizacion | No disponible (pesos distribuidos en formato ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de vision); idiomas no disponibles en la metadata |
| Licencia | MIT (pesos); codigo Apache-2.0; datos de entrenamiento CC-BY-NC-ND-4.0 |
| Formato de pesos | ONNX (referenciado externamente, no copiado en el repo); repo en safetensors por tag de Hugging Face |

## Arquitectura y entrenamiento

CenterFace, el modelo base sobre el que se construye esta ficha, es un detector de rostros anchor-free que representa cada cara mediante su punto central. Predice mapas de calor de centros, desplazamientos, escalas de caja y cinco landmarks faciales (ojos, nariz y comisuras de la boca) de forma conjunta. La entrada se redimensiona al siguiente múltiplo de 32 de su tamaño original; la inferencia aplica un umbral de puntuación de 0,05 y un umbral de NMS de 0,3.

El modelo fue entrenado sobre el split de entrenamiento de WIDER FACE (`CUHK-CSE/wider_face`, licencia CC-BY-NC-ND-4.0 según su model card). No se documenta en la información disponible el número de tokens, la composición detallada del dataset, ni si hubo etapas de RLHF o DPO (no aplica a un detector). Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal. El envoltorio de TysirAI añade una capa de fidelidad verificada: sobre un conjunto `fidelity` se garantizan tolerancias de 0,05 en cajas y landmarks, 0,001 en scores y exactitud total en la máscara `valid`.

## Capacidades

- Detección de rostros en imágenes: devuelve cajas `x, y, w, h` en píxeles de la imagen de entrada.
- Alineación facial: devuelve cinco landmarks por rostro (`Tensor(B, N, 5, 2)`).
- Puntuación de confianza por detección (`scores`) y máscara de validez (`valid`).
- Procesamiento por lotes: las salidas se rellenan al número máximo de caras del batch y se ordenan por puntuación.
- Detección de múltiples rostros en una misma imagen (el ejemplo de la model card muestra dos detecciones, una con score 0,90 y otra con 0,06).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling ni agentes; es exclusivamente un modelo de visión para detección.
- Capacidades multilingües: no aplica.

## Casos de uso

- Control de acceso y verificación biométrica: el modelo localiza el rostro y devuelve cinco landmarks que permiten alinear la cara antes de pasarla a un reconocedor facial, reduciendo la variabilidad de pose.
- Moderación de contenido en plataformas sociales: detectar automáticamente rostros en imágenes subidas para aplicar políticas de privacidad o etiquetado antes de su publicación.
- Anonimización de imágenes: usar las cajas devueltas para aplicar desenfoque o pixelado sobre los rostros detectados en conjuntos de datos o capturas.
- Análisis de aforo y presencia: procesar frames de vídeo o lotes de imágenes para contar personas en escenas controladas, aprovechando la detección de múltiples rostros por imagen.
- Preprocesado para pipelines de reconocimiento: integrar el modelo como primera etapa que recorta y alinea caras antes de un modelo de embeddings faciales, gracias a la salida conjunta de cajas y landmarks.
- Etiquetado y aumento de datos: generar automáticamente anotaciones de cajas y landmarks sobre imágenes nuevas para construir datasets de entrenamiento o validación.
- Aplicaciones de realidad aumentada: usar los landmarks para posicionar filtros o elementos gráficos sobre ojos, nariz y boca en tiempo de inferencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en el tablero TysirAI face-detection board 2026.1 (run `d00036f14b8c1c42`), no verificados (`verified: false`).

| Dataset | Metrica | Valor |
|---|---|---|
| WIDER-FACE (val, v1) | AP@easy | 92,26 |
| WIDER-FACE (val, v1) | AP@medium | 91,05 |
| WIDER-FACE (val, v1) | AP@hard | 79,05 |
| face/wider@v1 average (2026.1) | AP@easy (media) | 92,26 |
| face/wider@v1 average (2026.1) | AP@medium (media) | 91,05 |
| face/wider@v1 average (2026.1) | AP@hard (media) | 79,05 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al ser un detector ONNX de tamano modesto (el repo ocupa 0,0 GB porque los pesos se referencian externamente), es previsible que quepa en GPUs de consumo, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible. El ejemplo de la model card se ejecutó en CPU con `tysirai 0.1.8` el 2026-12-29, lo que indica que la inferencia es viable sin GPU.
- ¿Cabe en consumer GPU?: previsiblemente sí por el tipo de modelo, aunque no se especifica una lista de GPUs compatibles.
- Opciones de despliegue: librería `tysirai` (carga vía `tysirai.load("hf://tysirai/CenterFace-FaceDet@v1")`); pesos en ONNX, por lo que son compatibles con runtimes ONNX estándar (ONNX Runtime) aunque no se documenta explícitamente. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de visión).
- Latencia y throughput: no disponibles. El ejemplo de inferencia en CPU devuelve resultados para una imagen con dos rostros, pero no se reportan tiempos.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La model card únicamente referencia el propio CenterFace original (Star-Clouds/CenterFace, MIT) como origen de los pesos, sin ofrecer métricas de alternativas como RetinaFace, MTCNN o SCRFD.

| Modelo | Parametros | Contexto | Rendimiento (WIDER FACE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/CenterFace-FaceDet | No disponible | No aplica | AP easy 92,26 / medium 91,05 / hard 79,05 (declarado) | MIT (pesos) | Hugging Face |
| Star-Clouds/CenterFace | No disponible | No aplica | No disponible | MIT | GitHub / Hugging Face |
| Alternativas (RetinaFace, SCRFD, etc.) | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks están marcados como `verified: false`: son datos declarados por el autor y no han sido verificados de forma independiente.
- La licencia de los datos de entrenamiento es CC-BY-NC-ND-4.0, lo que puede restringir el uso comercial derivado del entrenamiento aunque los pesos sean MIT; conviene revisar la compatibilidad legal antes de desplegar en producción comercial.
- Los pesos no se incluyen en el repositorio: se descargan externamente desde Star-Clouds/CenterFace en un commit fijado y se verifican por SHA-256; cualquier cambio en ese repositorio externo o fallo de red afecta a la carga.
- Riesgo de falsos positivos: el ejemplo de la model card muestra una segunda detección con score 0,06 sobre una imagen con un solo rostro, lo que indica que el umbral de 0,05 puede producir detecciones espurias si no se filtra por `scores` o `valid`.
- No se documentan sesgos conocidos, limitaciones de idioma (no aplica) ni comportamiento en condiciones de oclusión extrema, iluminación adversa o rostros de baja resolución más allá de lo que reflejan las métricas AP@hard.
- El modelo no dispone de parámetros, arquitectura de backbone ni requisitos de hardware documentados, lo que dificulta la planificación de recursos en producción.
- Las salidas se rellenan al número máximo de caras del batch, por lo que en lotes con imágenes de distinto número de rostros es imprescindible usar la máscara `valid`.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/CenterFace-FaceDet
- Paper: Xu, Yan, Sun, Yang y Luo, CenterFace: Joint Face Detection and Alignment Using Face as Point, arXiv:1911.03599, 2019 (https://arxiv.org/abs/1911.03599)
- Codigo original: https://github.com/Star-Clouds/CenterFace
- Pesos originales ONNX: https://github.com/Star-Clouds/CenterFace/tree/b82ec0c4844e89fd5a0305986aed9bdf33c72585/models/onnx
- Repositorio externo de pesos: https://huggingface.co/Star-Clouds/CenterFace (commit `b82ec0c4844e89fd5a0305986aed9bdf33c72585`, MIT)
- Dataset de entrenamiento: CUHK-CSE/wider_face
- Tablero de resultados: https://huggingface.co/datasets/tysirai/Face-Detection-Leaderboard-results/tree/2026.1
- Ejemplo de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/face/portrait.jpg
- Repositorio de ejemplos: https://github.com/tysirai/examples
