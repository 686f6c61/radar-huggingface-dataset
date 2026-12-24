# UGREENDEV/RK182X-CNN-YOLO26s-Pose

## Resumen

`UGREENDEV/RK182X-CNN-YOLO26s-Pose` es una conversión a formato RKNN del modelo de estimación de pose YOLO26s-Pose (variante T20) procedente de `ultralytics/ultralytics`, publicada por UGREENDEV para su ejecución en las NPU Rockchip RK1820 y RK1828. El modelo es una red convolucional (CNN) de detección de puntos clave sobre imágenes de 640x640 píxeles, cuantizada en 8 bits para pesos y activaciones (w8a8) y destinada a un único núcleo NPU.

Su relevancia es estrictamente de despliegue en borde: no se trata de un modelo de lenguaje ni de un checkpoint entrenable, sino de un artefacto binario listo para ejecutarse con RKNN Runtime v1.1.0 sobre hardware Rockchip concreto. El repositorio tiene 0 descargas, 0 «likes» y un tamaño declarado de 0,0 GB, por lo que la información disponible se limita a los metadatos de la model card.

La ficha se centra, por tanto, en las características verificables del artefacto: resolución, cuantización, chips soportados, runtime requerido y licencia heredada del modelo fuente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red convolucional, variante YOLO26s-Pose de Ultralytics) |
| Parametros totales | no disponible (la model card no indica recuento de parámetros) |
| Longitud de contexto | no disponible (modelo de visión, no de secuencia) |
| Resolución de entrada | 640x640 píxeles |
| Tipos de cuantizacion | w8a8 (8 bits en pesos y activaciones) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | other, heredada del modelo fuente: GNU Affero General Public License v3.0 |
| Formato de pesos | RKNN (runtime v1.1.0) |
| Núcleos NPU | 1 |
| Chips soportados | RK1820, RK1828 |
| Etiqueta de chip | RK182X |
| Directorio de configuración | `YOLO26s-Pose-640x640-w8a8-1` |

## Arquitectura y entrenamiento

El artefacto es una conversión a RKNN de un modelo YOLO26s-Pose de Ultralytics, es decir, una red convolucional de una etapa orientada a detección de puntos clave (pose estimation). La model card no documenta el número de capas, el backbone ni el número de puntos clave de la variante «s»; únicamente confirma el tipo de modelo (CNN), la resolución nominal (640x640) y que el directorio de configuración corresponde a un único núcleo NPU.

No se proporciona información sobre datos de entrenamiento, número de tokens o imágenes, composición del dataset ni sobre técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas del proceso de conversión más allá del esquema de cuantización w8a8 y la fijación de la versión de RKNN Runtime (v1.1.0), que debe coincidir con la del dispositivo. El autor enlaza la licencia y el fichero NOTICE con la atribución y los detalles de la conversión.

## Capacidades

- Estimación de pose: detección de puntos clave sobre personas u objetos según el esquema de YOLO26s-Pose de Ultralytics.
- Inferencia sobre entrada de imagen fija a 640x640 píxeles.
- Ejecución en NPU por hardware: un único núcleo NPU, cuantización w8a8.
- Compatibilidad restringida a los chips RK1820 y RK1828 con RKNN Runtime v1.1.0 y driver correspondiente.
- No dispone de generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo de visión puro.

## Casos de uso

- Análisis de postura en aplicaciones industriales: el modelo puede ejecutarse en un RK1820 o RK1828 para detectar puntos clave de operarios con entrada fija de 640x640, adecuado porque la cuantización w8a8 reduce el consumo y la NPU dedicada evita depender de una GPU.
- Videovigilancia y seguridad en entornos domésticos o de edificios: al ejecutarse íntegramente en el chip RK182X, permite procesar flujos de cámara en el propio dispositivo sin enviar imágenes a la nube.
- Monitorización ergonómica en puestos de trabajo: el modelo analiza las poses de forma local y continua, y al soportar un solo núcleo NPU cabe en dispositivos de borde con presupuesto térmico reducido.
- Sistemas de control de calidad basados en pose: en líneas de montaje, la detección de puntos clave permite comprobar la postura de un operario o un brazo robótico; la entrada de 640x640 fija facilita la integración con cámaras calibradas.
- Prototipado de aplicaciones de deportes y rehabilitación: con `YOLO26s-Pose-640x640-w8a8-1`, el desarrollador obtiene un binario RKNN listo para validar en hardware RK182X antes de plantear un modelo propio.
- Equipos de bajo consumo en robótica o domótica: al no necesitar GPU externa, el modelo se integra en placas Rockchip y se gestiona mediante el runtime RKNN v1.1.0 y la comprobación previa con `rknn-smi -v`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión (mAP, PCK), latencia ni throughput, ni datos del modelo fuente YOLO26s-Pose que permitan comparaciones.

## Requisitos de hardware

- VRAM/uso de memoria: no disponible; la inferencia se ejecuta en NPU (RK1820 o RK1828), no en memoria de GPU.
- Hardware obligatorio: chips Rockchip RK1820 o RK1828, con un núcleo NPU asignado.
- Runtime: RKNN Runtime v1.1.0 y driver compatible; comprobación previa con `rknn-smi -v`.
- No es ejecutable en GPUs consumer (RTX, A100, H100) de forma nativa con este formato RKNN.
- Opciones de despliegue: solo runtime RKNN; vLLM, llama.cpp, Ollama y TGI no aplican a este formato.
- Latencia y throughput: no disponibles.
- Descarga recomendada: `hf download UGREENDEV/CNN-YOLO26s-Pose-T20 --revision v1.1.0 --local-dir ./CNN-YOLO26s-Pose-T20`, o descarga selectiva con `snapshot_download` y `allow_patterns`.

## Comparativa con modelos similares

No se dispone de información sobre otros modelos RKNN comparables dentro del material proporcionado. La única referencia directa es el modelo fuente `ultralytics/ultralytics`.

| Modelo | Formato | Cuantización | Resolución | Hardware | Licencia |
|---|---|---|---|---|---|
| `UGREENDEV/RK182X-CNN-YOLO26s-Pose` | RKNN v1.1.0 | w8a8 | 640x640 | RK1820, RK1828 | AGPL-3.0 (hereda del origen) |
| `ultralytics/ultralytics` (YOLO26s-Pose) | pesos PyTorch, no disponible en detalle | no disponible | no disponible | GPU/CPU general | AGPL-3.0 |

## Limitaciones y advertencias

- El modelo está ligado a chips RK1820 y RK1828; no se puede ejecutar en otro hardware sin reconversión.
- Requiere RKNN Runtime v1.1.0 y el driver correspondiente; versiones desalineadas pueden impedir la ejecución.
- Licencia AGPL-3.0 heredada del modelo fuente: impone obligaciones de copyleft, de apertura de código derivado y de atribución; es relevante revisar `LICENSE` y `NOTICE` antes de un uso en producción o comercial.
- La cuantización w8a8 puede introducir pérdida de precisión frente al modelo original en puntos clave, algo no cuantificado en la model card.
- La model card no especifica número de puntos clave, esqueleto soportado ni dataset de entrenamiento; hay que verificarlo antes de integrar.
- Riesgo de alucinación inaplicable en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos en detección de pose con imágenes de baja calidad; no se publican métricas.
- El repositorio tiene 0 descargas y 0 «likes», sin señales de validación de la comunidad; la última actualización es del 17 de diciembre de 2026.
- El tamaño del repositorio se muestra como 0,0 GB, por lo que conviene verificar los ficheros y sus sumas SHA-256 (`sha256sum -c SHA256SUMS`) antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UGREENDEV/RK182X-CNN-YOLO26s-Pose
- Repositorio fuente (Ultralytics): https://github.com/ultralytics/ultralytics
- Directorio de configuración: https://huggingface.co/UGREENDEV/RK182X-CNN-YOLO26s-Pose/tree/main/YOLO26s-Pose-640x640-w8a8-1
- README en inglés: https://huggingface.co/UGREENDEV/RK182X-CNN-YOLO26s-Pose/blob/main/README.md
- README en chino: https://huggingface.co/UGREENDEV/RK182X-CNN-YOLO26s-Pose/blob/main/README_CN.md
- Licencia (modelo fuente): https://huggingface.co/UGREENDEV/RK182X-CNN-YOLO26s-Pose/blob/main/LICENSE
- Atribución y condiciones de conversión: https://huggingface.co/UGREENDEV/RK182X-CNN-YOLO26s-Pose/blob/main/NOTICE
