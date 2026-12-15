# ThyaTechnology/blazepose-lite

## Resumen

BlazePose Lite es un modelo de estimación de pose humana (detección de keypoints) publicado por ThyaTechnology en Hugging Face bajo el identificador `ThyaTechnology/blazepose-lite`. No es un modelo de lenguaje, sino un bundle de visión por computador en formato MediaPipe Tasks (`.task`) que incluye un detector de pose y un modelo de landmarks capaz de devolver 33 puntos clave en espacio de imagen y 33 landmarks 3D estimados centrados en la cadera. El paquete corresponde byte a byte al modelo float16 oficial de Google MediaPipe `pose_landmarker_lite`, redistribuido junto con el runtime WASM de `@mediapipe/tasks-vision` 1.4.0 para permitir ejecución local y offline en navegador.

El modelo está pensado para aplicaciones de seguimiento de una sola persona en tiempo real, como la PWA de Thya, donde se ejecuta íntegramente en el dispositivo del usuario. Su relevancia radica en que permite análisis de movimiento, conteo de repeticiones y estimación de ángulos articulares sin enviar vídeo a la nube, con la licencia permisiva Apache-2.0 del original de Google.

Al tratarse de un artefacto derivado de MediaPipe, no dispone de parámetros de lenguaje, contexto, cuantizaciones GGUF ni capacidades generativas; la ficha se adapta a esa naturaleza y marca como "no disponible" los campos que no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline MediaPipe Pose Landmarker (detector de pose + modelo de landmarks, red neuronal convolucional ligera; arquitectura interna no detallada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | float16 (variante oficial MediaPipe `pose_landmarker_lite`, float16/1) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.task` (MediaPipe Task bundle) + runtime `vision_wasm_1_4_0.wasm` |
| Libreria | mediapipe (MediaPipe Tasks Vision) |
| Pipeline HF | keypoint-detection |
| Salida | 33 landmarks en imagen + 33 landmarks 3D centrados en la cadera |
| Tamano del repo | 0.0 GB (según metadatos de Hugging Face) |
| SHA-256 `pose_landmarker_lite.task` | `59929e1d1ee95287735ddd833b19cf4ac46d29bc7afddbbf6753c459690d574a` |
| SHA-256 `vision_wasm_1_4_0.wasm` | `f576c8eb51efd419e700b13c5802cfb9df1d150e1ada442a73eb1194bb2683e3` |

## Arquitectura y entrenamiento

El artefacto es un bundle de MediaPipe Tasks que contiene dos componentes encadenados: un detector de pose que localiza a la persona en la imagen y un modelo de landmarks que predice los 33 puntos clave sobre el recorte detectado. La variante "lite" es la más ligera de la familia Pose Landmarker de MediaPipe y está distribuida en precisión float16 para reducir el tamaño y acelerar la inferencia en dispositivos de borde. El repositorio no documenta la arquitectura interna (número de capas, canales o bloques convolucionales), el dataset de entrenamiento, el número de ejemplos ni si hubo fases de refinamiento o aumentación de datos; todos esos datos se consideran no disponibles.

La única innovación destacable respecto al original de Google es el empaquetado: ThyaTechnology redistribuye el `.task` oficial sin modificaciones (verificado por SHA-256 idéntico al de Google y al espejo de LiteRT community) y añade el archivo WASM de `@mediapipe/tasks-vision` 1.4.0 como recurso separado para habilitar ejecución offline en la PWA. No hay evidencia de reentrenamiento, ajuste fino ni cambios en los pesos.

## Capacidades

- Estimación de pose de una sola persona en imágenes y vídeo, devolviendo 33 landmarks en coordenadas de imagen.
- Estimación de 33 landmarks 3D aproximados centrados en la cadera, útiles para ángulos articulares y orientación del cuerpo.
- Detección automática de la persona dentro del fotograma mediante el detector incluido en el bundle.
- Ejecución local en navegador mediante MediaPipe Tasks Vision (WASM) y en otros entornos compatibles con MediaPipe (Python, Android, iOS, C++).
- Funcionamiento offline gracias al WASM empaquetado.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni visión general más allá de la pose.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Seguimiento de ejercicio en el navegador: la PWA puede procesar la webcam en local, contar repeticiones y calcular ángulos articulares con los 33 landmarks 3D, sin subir vídeo a un servidor.
- Análisis ergonómico en puestos de trabajo: detectar posturas mantenidas o ángulos de espalda y cuello a partir de los landmarks 3D centrados en la cadera para emitir avisos en tiempo real.
- Rehabilitación y fisioterapia remota: registrar rangos de movimiento articulares en sesiones guiadas, aprovechando que el modelo funciona offline y protege la privacidad del paciente.
- Animación y avatares en tiempo real: mapear los 33 keypoints a un esqueleto virtual para controlar avatares o filtros en aplicaciones web.
- Control gestual e interacción sin contacto: usar la posición de muñecas y codos como entrada para interfaces en quioscos o aplicaciones accesibles.
- Deporte y biomecánica amateur: estimar ángulos de rodilla o cadera en grabaciones de carrera o sentadillas para retroalimentación básica, siempre con vista completa del cuerpo.
- Educación y demostraciones técnicas: ejemplo reproducible de despliegue de MediaPipe Tasks Vision en WASM para enseñar inferencia en el borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión (PCK, OKS, mAP), latencia ni comparativas numéricas con otras variantes de Pose Landmarker.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo es float16 y de tamaño reducido, por lo que puede ejecutarse en CPU y en GPU integradas.
- GPU recomendadas: no se especifican; el caso de uso principal es ejecución en navegador vía WASM sobre CPU, y en entornos nativos funciona en CPU, GPU móvil o aceleradores LiteRT/GPU delegate.
- Cabe en cualquier dispositivo consumer: móviles, portátiles y navegadores de escritorio; no requiere GPU dedicada.
- Opciones de despliegue: MediaPipe Tasks Vision (Web/JS con WASM), MediaPipe Python, MediaPipe Android/iOS/C++, y LiteRT en el ecosistema de Google. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del dispositivo y del backend (CPU vs GPU delegate).

## Comparativa con modelos similares

| Modelo | Tipo | Salida | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BlazePose Lite (este repo) | Pose Landmarker MediaPipe (lite, float16) | 33 landmarks 2D + 33 3D | float16 | Apache-2.0 | Hugging Face + Google Storage + LiteRT mirror |
| MediaPipe Pose Landmarker Full | Pose Landmarker MediaPipe (variante full) | 33 landmarks 2D + 33 3D | float16 | Apache-2.0 | Google Storage |
| MediaPipe Pose Landmarker Heavy | Pose Landmarker MediaPipe (variante heavy) | 33 landmarks 2D + 33 3D | float16 | Apache-2.0 | Google Storage |
| LiteRT community MediaPipe-PoseLandmarker-Lite | Espejo del mismo bundle | 33 landmarks 2D + 33 3D | float16 | Apache-2.0 | Hugging Face |

La diferencia entre variantes lite, full y heavy de MediaPipe Pose Landmarker es el equilibrio entre precisión y coste computacional; este repositorio corresponde a la variante lite y es byte a byte idéntico al original de Google. No se dispone de métricas comparativas publicadas en la información proporcionada.

## Limitaciones y advertencias

- Diseñado para una sola persona por fotograma; con varias personas en escena la detección se limita a la principal y puede fallar.
- Requiere una vista clara del cuerpo completo; la oclusión y el ángulo de cámara degradan los ángulos articulares y los conteos de repeticiones, según advierte la propia model card.
- Los landmarks 3D son estimaciones aproximadas centradas en la cadera, no medidas métricas reales; no deben usarse para diagnóstico clínico ni aplicaciones médicas reguladas.
- No hay información sobre sesgos por tono de piel, complexión, ropa, género o edad; conviene validar en la población objetivo antes de producción.
- Riesgo de alucinación no aplica en el sentido de modelos generativos, pero sí existe riesgo de detecciones falsas o keypoints inestables en condiciones de baja luz o movimiento rápido.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio incluye avisos y licencia de MediaPipe que deben conservarse; conviene revisar `MediaPipe-LICENSE.txt` y `MediaPipe-NOTICE.txt`.
- El runtime WASM está fijado a la versión 1.4.0 de `@mediapipe/tasks-vision`; actualizaciones de la librería pueden requerir sustituir el archivo y verificar compatibilidad.
- No hay métricas de rendimiento publicadas, por lo que la latencia real debe medirse en el dispositivo objetivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un uso muy limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ThyaTechnology/blazepose-lite
- Bundle `.task` en el repo: https://huggingface.co/ThyaTechnology/blazepose-lite/blob/main/pose_landmarker_lite.task
- Runtime WASM en el repo: https://huggingface.co/ThyaTechnology/blazepose-lite/blob/main/vision_wasm_1_4_0.wasm
- Modelo oficial Google MediaPipe float16: https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/1/pose_landmarker_lite.task
- Espejo LiteRT community: https://huggingface.co/litert-community/MediaPipe-PoseLandmarker-Lite/blob/105f65fd3484e46a25fe517a3722932d4392083c/pose_landmarker_lite.task
- Paquete npm `@mediapipe/tasks-vision` 1.4.0: https://www.npmjs.com/package/@mediapipe/tasks-vision/v/1.4.0
- Guía web de Google para Pose Landmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker/web_js
- Demo PWA de Thya: https://demo.thya-technology.com/mobile/
