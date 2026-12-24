# openEuler/pear_parameter_network

## Resumen

PEAR Parameter Network es la red de regresión de parámetros del sistema PEAR (Pixel-aligned Expressive humAn mesh Recovery), empaquetada por el proyecto openEuler para su uso dentro del framework de robótica IB-Robot. A partir de un recorte de persona (crop) en imagen, el modelo regresa los parámetros de SMPL-X, FLAME y cámara necesarios para la reconstrucción de malla humana 3D expresiva orientada a interacción persona-robot (HRI). El bundle incluye únicamente el encoder de imagen de PEAR y las cabezas de regresión de parámetros; el cálculo de LBS, la generación de malla y el renderizado permanecen en la CPU del host y no forman parte de los artefactos desplegados.

El modelo se distribuye en formatos compilados para hardware de borde de fabricantes asiáticos: un OM para Ascend 310P1 (backend ACL, conversión vía ONNX con ATC) y un módulo HMM para Houmo LQ50/M50 (xh2, runtime TCIM native 2.5.0). El checkpoint original de PyTorch (2.685.908.343 bytes) se incluye en `assets/pear_model.pt` sin modificar y procede del repositorio BestWJH/PEAR_models. Su interés actual radica en ser un ejemplo de despliegue de un modelo de visión 3D de aproximadamente 6,1 GB de repositorio sobre NPUs de borde con evidencia de validación numérica frente a la referencia en PyTorch.

La entrada es un tensor float32 de forma [1, 3, 256, 256] en formato NCHW y espacio BGR normalizado con estadísticas de ImageNet; la salida son ocho tensores que codifican pose y forma de cuerpo, manos, cara y cámara. La licencia del código y de los pesos empaquetados es Apache-2.0, aunque el uso completo del pipeline de reconstrucción requiere modelos corporales SMPL-X, FLAME y MANO con licencia de investigación no redistribuibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de imagen + cabezas de regresión de parámetros (según el model card; no se detalla la topología interna del backbone) |
| Parametros totales | No disponible (checkpoint `pear_model.pt` de 2.685.908.343 bytes) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible (artefactos compilados en float32 para Ascend y float16 en runtime para Houmo) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`), ONNX con datos externos (`.onnx` + `.data`), OM para Ascend (`pear_parameter_network_bs1.om`), HMM para Houmo (`pear.hmm`) |

## Arquitectura y entrenamiento

El bundle expone la red de regresión de parámetros de PEAR, un modelo de reconstrucción humana expresiva alineada por píxel. La entrada es un recorte cuadrado de persona de 256×256 píxeles en BGR; tras recortar las bandas laterales (`[:, :, :, 32:-32]`), el backbone procesa un contenido efectivo de 256×192. La salida son ocho tensores de orden fijo: `smplx_pose_raw` [1,312], `smplx_scale` [1,6], `smplx_shape` [1,200], `smplx_expression` [1,50], `flame_pose` [1,14], `flame_shape` [1,300], `flame_expression` [1,50] y `camera_raw` [1,3]. El vector de pose SMPL-X se descompone en orientación global (0:6), pose del cuerpo (6:132, 21 rotaciones 6D), mano izquierda (132:222, 15×6D) y mano derecha (222:312, 15×6D). Los valores 6D no son ángulos de Euler: deben decodificarse primero a matrices de rotación y después a ángulos-eje si es necesario.

El checkpoint incluido corresponde a la versión inicial publicada por el autor upstream, no a la versión final del paper; el propio autor advierte de que puede rendir peor en poses complejas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no son aplicables a un modelo de regresión). El proceso de exportación a Ascend 310P1 se realizó desde ONNX con datos externos mediante ATC (`--soc_version=Ascend310P1`) y sin reentrenamiento posterior. La conversión a Houmo registra procedencia y digests en `assets/houmo_provenance.json`. El contrato de preprocesado (`pear-rgb-crop256-bgr-imagenet-v1`) exige recortar el bounding box en coordenadas del vídeo original, con lado `max(w, h) × 1.25`, muestreo por interpolación lineal y normalización ImageNet, y no en el espacio letterbox 640×640 de YOLOX.

## Capacidades

- Regresión de parámetros SMPL-X (pose global, pose corporal, pose de manos, escala y forma) y FLAME (pose, forma y expresión) a partir de un crop de persona.
- Predicción de parámetros de cámara (`camera_raw`, tres valores) para posicionar la malla reconstruida en la escena.
- Descomposición de rotaciones en representación 6D con decodificación a matrices de rotación ortonormales (tolerancia verificada de ~1e-7).
- Reconstrucción de mallas humanas expresivas al combinar las salidas con los modelos SMPL-X, FLAME y MANO en CPU del host (los modelos no se redistribuyen).
- Despliegue en hardware de borde: Ascend 310P1 vía ACL y Houmo LQ50/M50 vía runtime TCIM native 2.5.0.
- Integración con detección previa mediante el detector `openEuler/yolox_x_640`, que proporciona los crops de entrada.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, capacidades de agente ni multilingüismo en el sentido de un LLM.

## Casos de uso

- Reconstrucción 3D de personas en robótica de interacción (HRI): el modelo convierte crops de persona en parámetros SMPL-X/FLAME que el host usa para obtener malla y articulaciones; su latencia media de 26,3 ms (OM solo) y 28,5 ms (pipeline ACL completo) permite operar a 30 FPS en vídeo en directo sobre Ascend 310P1.
- Seguimiento de gestos y manos en tiempo real: la salida incluye 15 rotaciones 6D por mano; con la precisión verificada (error máximo de articulación de ~0,21° en ambas manos) es adecuada para aplicaciones de comunicación gestual en robótica.
- Captura de expresión facial: la cabeza FLAME (pose, forma de 300 dimensiones y expresión de 50 dimensiones) permite animar avatares o analizar emociones faciales en un robot que interactúa con personas.
- Despliegue en dispositivos de borde con NPU: los artefactos OM y HMM permiten ejecutar el modelo sin GPU en placas Ascend 310P1 o módulos Houmo xh2, útil en robots embarcados con presupuesto térmico y de consumo reducido.
- Análisis de vídeo de interacción persona-robot en producción: combinado con YOLOX-X para detección, el pipeline procesa un clip de 368 fotogramas a 30 FPS con validación numérica estricta frente a PyTorch (diferencia máxima de parámetros brutos de 0,036 frente a un umbral de 0,05).
- Sistemas de teleoperación y avatares: los parámetros de pose y forma pueden enviarse a un servidor para reconstruir la malla con SMPL-X/FLAME/MANO en CPU, usando el modelo como extractor de bajo coste en el dispositivo.
- Evaluación comparativa de despliegue: el bundle incluye manifiesto de inferencia (`inference_manifest.json`), digests y evidencia de placa real, lo que facilita reproducir la conversión y validar la paridad numérica en nuevos backends.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (tipo MMLU, HumanEval o GSM8K) en la información disponible. Sí se documentan métricas de alineación numérica y latencia sobre Ascend 310P1 con un clip de 368 fotogramas a 30 FPS:

| Metrica | Valor | Umbral |
|---|---|---|
| Diferencia máxima absoluta en parámetros brutos | 0,036261 | 0,05 |
| Peor P95 de rotación | 0,068421° | 1,0° |
| Error máximo de articulación corporal | 0,332952° | 5,0° |
| Error máximo de articulación mano izquierda | 0,211992° | 5,0° |
| Error máximo de articulación mano derecha | 0,211410° | 5,0° |
| Intercambio izquierda/derecha | ninguno (media directa 0,027°; media intercambiada 45,964°) | — |
| NaN/Inf | ninguno; matrices de rotación ortonormales a ~1e-7 | — |

| Modo de ejecución | Media | P95 | Maximo |
|---|---|---|---|
| OM solo | 26,298 ms | 27,559 ms | 31,641 ms |
| ACL completo | 27,784 ms | 29,602 ms | 33,094 ms |
| ACL + procesado de parámetros en CPU | 28,542 ms | 30,542 ms | 33,929 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el checkpoint PyTorch ocupa 2.685.908.343 bytes (~2,5 GiB) en disco y el repositorio completo 6,1 GB.
- GPU recomendadas: no se indican; los objetivos documentados son NPUs específicas: Ascend 310P1 (SoC validado; la model card indica que Ascend 310P3 no es objetivo válido para este dispositivo) y Houmo LQ50 / M50 (xh2).
- ¿Cabe en GPU de consumo? No disponible. El despliegue está pensado para NPUs de borde, no para GPU de consumo; no se proporcionan datos para RTX 4090 ni similares.
- Opciones de despliegue: backend ascend con ACL sobre Ascend 310P1 (`artifacts/ascend_310p/pear_parameter_network_bs1.om`), y backend hmm con runtime TCIM native 2.5.0 sobre Houmo xh2 (`artifacts/hmm/houmo_xh2/pear.hmm`). El checkpoint PyTorch original permite ejecutar la referencia en CPU/GPU con el código de Pixel-Talk/PEAR.
- Latencia y throughput estimados: 26,3–28,5 ms de media por fotograma en Ascend 310P1 según el modo (OM solo, ACL, ACL + CPU), compatible con 30 FPS. El throughput para Houmo xh2 no está documentado.
- Requisitos en CPU: la decodificación de rotaciones y el mantenimiento de parámetros requieren únicamente numpy; la reconstrucción de malla y articulaciones requiere además los modelos SMPL-X, FLAME y MANO.

## Comparativa con modelos similares

No se dispone en la información proporcionada de benchmarks ni fichas de modelos comparables de reconstrucción humana expresiva (por ejemplo, variantes de HMR o SMPL-X) con datos verificables, por lo que la comparativa cuantitativa no está disponible. A modo de encuadre cualitativo, los puntos diferenciales de este bundle son el empaquetado dual para NPUs Ascend y Houmo, la validación numérica frente a PyTorch sobre placa real y la licencia Apache-2.0 del código y pesos, frente a la necesidad de aceptar licencias de investigación separadas para SMPL-X, FLAME y MANO.

| Aspecto | PEAR Parameter Network (este bundle) | Alternativas |
|---|---|---|
| Parametros | No disponible (checkpoint 2,69 GB) | No disponible |
| Contexto | No aplica (visión) | No disponible |
| Rendimiento | 26–29 ms/fotograma en Ascend 310P1; error máximo de articulación ≤0,33° | No disponible |
| Licencia | Apache-2.0 (modelos corporales con licencia de investigación aparte) | No disponible |
| Disponibilidad | Hugging Face (openEuler/pear_parameter_network), código en GitHub (Pixel-Talk/PEAR) | No disponible |

## Limitaciones y advertencias

- El checkpoint corresponde a la versión inicial de PEAR, no a la final del paper; el autor advierte de que puede rendir peor en poses complejas.
- El bundle solo contiene el encoder y las cabezas de regresión; sin SMPL-X, FLAME y MANO no se puede reconstruir malla ni articulaciones, y esos modelos no se redistribuyen por restricciones de licencia.
- Los modelos corporales SMPL-X, FLAME y MANO tienen licencia de investigación y normalmente no son utilizables en despliegue comercial sin un acuerdo separado; revisar los términos en smpl-x.is.tue.mpg.de, flame.is.tue.mpg.de y mano.is.tue.mpg.de antes de producción.
- El preprocesado es estricto: el crop debe hacerse en coordenadas del vídeo original (no en el letterbox 640×640 de YOLOX) con lado `max(w, h) × 1.25`, interpolación lineal y normalización ImageNet; desviaciones degradan la precisión.
- Las salidas de pose usan representación 6D, no ángulos de Euler; decodificar a matrices de rotación antes de convertirlas a ángulos-eje.
- Los artefactos están compilados para Ascend 310P1 y Houmo xh2; Ascend 310P3 no es objetivo válido para este dispositivo según la model card.
- Se desconocen sesgos del modelo, cobertura demográfica del entrenamiento y comportamiento con oclusiones, multitudes o cuerpos parcialmente visibles, al no publicarse detalles del dataset.
- El repositorio no registra descargas ni valoraciones en el momento de la consulta, por lo que la madurez de la comunidad es baja.
- Riesgo de alucinación en el sentido de parámetros plausibles pero incorrectos en poses extremas o crops mal recortados; en producción conviene validar rangos de salida y matrices de rotación ortogonales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openEuler/pear_parameter_network
- Modelo base (checkpoint original): https://huggingface.co/BestWJH/PEAR_models
- Página del proyecto PEAR: https://wujh2001.github.io/PEAR/
- Código fuente (Apache-2.0): https://github.com/Pixel-Talk/PEAR (commit `230fa1534367c9f357c1c192a328cdc87ab4491c`)
- Framework IB-Robot: https://atomgit.com/openeuler/IB_Robot
- Detector de personas usado: https://huggingface.co/openEuler/yolox_x_640
- Paper referenciado en tags: arXiv:2601.22693
- SMPL-X: https://smpl-x.is.tue.mpg.de/
- FLAME 2020: https://flame.is.tue.mpg.de/
- MANO: https://mano.is.tue.mpg.de/
