# tahadhiab/yolo11-ncnn-mobile-suite

## Resumen

YOLO11n NCNN Mobile Suite es un paquete de pesos convertidos a NCNN de los cinco modelos de la familia YOLO11n (detección de objetos, segmentación de instancias, estimación de pose, clasificación de imagen y detección de objetos orientados, OBB), redistribuidos por Taha Mohammed Mohammed Saleh Dhiab (tahadhiab). No es un modelo entrenado desde cero: son conversiones de los pesos preentrenados de Ultralytics empaquetadas para inferencia en dispositivo (Vulkan y ARM NEON) sobre Android y Flutter, dentro de una arquitectura de aplicación y pipeline CI/CD propia del autor.

El interés práctico está en que agrupa en un único repositorio todos los ficheros `.param` y `.bin` necesarios para ejecutar las cinco tareas de visión con el motor NCNN de Tencent y los decodificadores de nihui, con tamaños de peso de entre 5,3 y 5,8 MB por tarea. Esto lo hace utilizable en terminales móviles con recursos limitados, sin depender de runtimes de Python ni de GPUs de servidor.

El repositorio está publicado bajo AGPL-3.0, con atribución explícita a Ultralytics y nihui, y no incluye documentación de entrenamiento, benchmarks propios ni especificaciones de latencia. La información disponible procede íntegramente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo YOLO11n (familia YOLO11 de Ultralytics), pesos convertidos a formato NCNN |
| Parametros totales | no disponible (los ficheros binarios de pesos ocupan entre 5.249.340 y 5.755.248 bytes según la tarea) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada por imagen; resolución de entrada no especificada) |
| Tipos de cuantizacion | no disponible (la model card no documenta cuantizaciones explícitas; los ficheros son `.bin` de pesos NCNN) |
| Idiomas soportados | en, ar (etiquetas de idioma declaradas en la metadata del repo) |
| Licencia | agpl-3.0 |
| Formato de pesos | NCNN (`.param` y `.bin`) |

Tareas incluidas en el paquete:

| Fichero | Tarea | Tamano (bytes) |
|---|---|---|
| `yolo11n.ncnn.bin` / `.param` | Detect (detección de objetos) | 5.249.340 / 21.413 |
| `yolo11n_seg.ncnn.bin` / `.param` | Segment (segmentación de instancias) | 5.755.248 / 23.975 |
| `yolo11n_pose.ncnn.bin` / `.param` | Pose (estimación de pose) | 5.749.984 / 23.306 |
| `yolo11n_cls.ncnn.bin` / `.param` | Classify (clasificación de imagen) | 5.626.368 / 9.864 |
| `yolo11n_obb.ncnn.bin` / `.param` | OBB (objetos orientados) | 5.329.696 / 23.295 |

La model card incluye además el SHA-256 de cada uno de los diez ficheros para verificación de integridad.

## Arquitectura y entrenamiento

Los modelos subyacentes son las variantes `n` (nano) de YOLO11n de Ultralytics, una arquitectura CNN de una sola etapa para detección, con cabeceras específicas por tarea (detección, segmentación, pose, clasificación y OBB). El autor no aporta detalles adicionales sobre la arquitectura interna ni sobre el entrenamiento: no se indica el número de tokens ni de imágenes empleadas, ni la composición del dataset, ni si hubo etapas de ajuste fino, RLHF o DPO. No consta ningún entrenamiento propio asociado al repositorio.

La aportación del paquete es la conversión de los pesos a NCNN y su empaquetado: los decodificadores multi-tarea, la conversión y la integración con cámara nativa Android (`NdkCamera`) proceden del proyecto `nihui/ncnn-android-yolo11`. El autor cita como componentes propios la arquitectura V2 Studio, una interfaz HUD en Flutter con UI bilingüe en cairo, un puente de feed nativo Media Studio y un pipeline CI/CD con empaquetado centralizado OTA ModelOps. No se documentan innovaciones técnicas en el propio modelo (no hay decodificación especulativa, attention linear ni mecanismos similares).

## Capacidades

- Detección de objetos en imágenes: cajas delimitadoras con clase y confianza a partir de `yolo11n.ncnn.*`.
- Segmentación de instancias: máscaras por objeto con `yolo11n_seg.ncnn.*`.
- Estimación de pose: puntos clave y esqueletos con `yolo11n_pose.ncnn.*`.
- Clasificación de imagen: etiquetado de imagen completa con `yolo11n_cls.ncnn.*`.
- Detección de objetos orientados (OBB): cajas rotadas con `yolo11n_obb.ncnn.*`.
- Inferencia en dispositivo: soporte declarado para Vulkan y ARM NEON, orientado a Android y Flutter.
- Bilingüe en interfaz: la suite declara soporte de inglés y árabe (UI bilingüe Cairo) y etiquetas de idioma `en` y `ar`.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, function calling, modo agente ni capacidades de audio.

## Casos de uso

- Inspección visual en Android sin conexión: ejecución de los cinco decodificadores sobre la cámara del dispositivo mediante NCNN más Vulkan/NEON, sin depender de un servidor, en escenarios de campo con conectividad intermitente.
- Aplicaciones Flutter de conteo de objetos en tiempo real: integración del fichero `yolo11n.ncnn` en el HUD de Flutter del proyecto del autor para mostrar detecciones superpuestas sobre el feed de cámara.
- Control de calidad industrial con OBB: uso de `yolo11n_obb` para localizar piezas rotadas o inclinadas en una línea de montaje, donde las cajas axis-aligned no son precisas.
- Análisis de pose para ergonomía o gimnasia física: `yolo11n_pose` sobre vídeo de cámara para obtener esqueletos en dispositivos de bajo coste, útil en aplicaciones de rehabilitación o monitorización de posturas.
- Segmentación para recorte y edición fotográfica móvil: `yolo11n_seg` permite generar máscaras por objeto para selección o recorte dentro de una app de edición.
- Clasificación de imagen en el borde: `yolo11n_cls` como filtro previo para descartar o etiquetar lotes de imágenes antes de enviarlas a una etapa posterior en la nube.
- Pipeline OTA de modelos en borde: distribución y versionado de los pesos mediante el registro edge-modelops-registry y el pipeline CI/CD del autor, con verificación por SHA-256 de cada fichero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas de precisión (mAP, mIoU, OKS, top-1) ni mediciones de latencia o吞吐 para los ficheros NCNN. Tampoco se han encontrado datos en los resultados de la búsqueda web realizada, que no contienen información relevante sobre el modelo.

## Requisitos de hardware

- VRAM estimada: no disponible. Como referencia indirecta, los pesos de cada variante ocupan entre 5,3 y 5,8 MB en disco, lo que sitúa las necesidades de memoria en el orden de megabytes hasta decenas de megabytes según resolución de entrada.
- GPU recomendadas: no especificadas por el autor. La librería NCNN soporta Vulkan; la model card menciona optimización para Vulkan y ARM NEON, sin listar modelos concretos de GPU.
- Compatibilidad con GPU de consumidor: el paquete está orientado a dispositivos Android y a aceleración móvil (Vulkan, ARM NEON), no a GPU de escritorio; no se documenta compatibilidad con A100, H100 ni RTX 4090.
- Opciones de despliegue: inferencia NCNN en Android mediante `ncnn-android-yolo11` (nihui) y `opencv-mobile`; integración en aplicaciones Flutter; descarga de los ficheros mediante `huggingface_hub` (`hf_hub_download`). No se documenta soporte para vLLM, llama.cpp u Ollama, que no aplican a este tipo de modelo de visión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han facilitado datos de benchmarks ni especificaciones de modelos comparables en la información disponible. Como referencia estructural, los paquetes de conversión NCNN de YOLO11 publicados por nihui en `nihui/ncnn-android-yolo11` son el origen declarado de estos pesos y comparten arquitectura y tamaño; no se dispone de cifras comparativas de rendimiento entre ambos.

| Modelo | Tarea | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|---|
| tahadhiab/yolo11-ncnn-mobile-suite | Detección, segmentación, pose, clasificación, OBB | no disponible (~5,3-5,8 MB por variante) | no disponible | AGPL-3.0 | NCNN | no disponible |
| nihui/ncnn-android-yolo11 (origen citado) | Detección y decodificación YOLO11 en Android | no disponible | no disponible | no disponible en la información | NCNN | no disponible |
| Ultralytics YOLO11n (pesos originales) | Detección, segmentación, pose, clasificación, OBB | no disponible | no disponible | no disponible en la información | PyTorch / safetensors | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: es licencia copyleft de red; el uso en servicios o aplicaciones que se distribuyan o se ofrezcan por red puede exigir la publicación del código fuente de la aplicación. Es el principal caveat para uso comercial en producción.
- Atribución obligatoria: la redistribución debe mantener la atribución a Ultralytics, Tencent/NCNN y nihui, además de lo que exija la licencia de los pesos originales de Ultralytics.
- Riesgo de alucinación no aplicable en el sentido de generación de texto, pero sí existen riesgos de falsos positivos y falsos negativos propios de los detectores de una etapa; el autor no documenta umbrales de confianza recomendados ni métricas de error.
- Cobertura de idiomas limitada a las etiquetas declaradas `en` y `ar`; no se especifica la cobertura de clases del dataset de entrenamiento subyacente ni la calidad de las etiquetas para cada clase.
- No hay datos de rendimiento publicados: la ausencia de mAP, latencia y throughput impide validar la adecuación del paquete frente a alternativas antes de desplegarlo.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta: proyecto de un único autor, sin evidencia de adopción ni de mantenimiento continuado más allá de la última actualización de la model card.
- Los identificadores SHA-256 de los ficheros figuran en la model card; conviene verificarlos antes de integrar los pesos en un pipeline de producción, dado el mecanismo de distribución OTA hacia dispositivos.
- La entrada es exclusivamente de imagen; no debe usarse para inferencia de texto, razonamiento ni tareas de lenguaje.
- No se documenta cuantización (int8, fp16) ni el impacto de Vulkan frente a NEON en precisión o velocidad, por lo que el comportamiento numérico en diferentes dispositivos no está caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahadhiab/yolo11-ncnn-mobile-suite
- Repositorio fuente: https://github.com/tahadeab-ai/yolo11-vision-studio
- Bundle de pesos (release v1.0.0): https://github.com/tahadeab-ai/yolo11-vision-studio/releases/tag/weights-v1.0.0
- Registro OTA ModelOps: https://github.com/tahadeab-ai/edge-modelops-registry
- Perfil GitHub del autor: https://github.com/tahadeab-ai
- Perfil LinkedIn del autor: https://www.linkedin.com/in/taha-dhiab
- Contacto: tahadeab60@gmail.com
- ncnn-android-yolo11 (nihui): https://github.com/nihui/ncnn-android-yolo11
- Tencent NCNN: https://github.com/Tencent/ncnn
- nihui/opencv-mobile: https://github.com/nihui/opencv-mobile
- Ultralytics: https://github.com/ultralytics/ultralytics
