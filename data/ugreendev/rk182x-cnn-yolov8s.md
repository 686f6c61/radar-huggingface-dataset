# UGREENDEV/RK182X-CNN-YOLOv8s

## Resumen

RK182X-CNN-YOLOv8s (nombre interno `CNN-YOLOv8s-T20`) es una conversión a formato RKNN del detector de objetos YOLOv8s de la familia `rknn_model_zoo` de airockchip, publicada por el usuario UGREENDEV bajo la etiqueta de chip RK182X. El modelo es una CNN de detección de objetos en una sola etapa, orientada a la inferencia en la NPU de los SoC Rockchip RK1820 y RK1828, y no a su ejecución en GPU de propósito general.

Se distribuye como un paquete listo para desplegar con RKNN Runtime v1.1.0, cuantizado a 8 bits en pesos y activaciones (w8a8), con resolución de entrada de 640x640 y un único núcleo NPU configurado. La relevancia de esta ficha radica en que documenta el único artefacto publicado en el repositorio en el momento de la consulta (0 descargas y 0 likes), con un tamaño de repositorio de 0,0 GB, lo que sugiere que el propio modelo no está incluido en el espacio de Hugging Face o que el contenido es mínimo.

No se trata de un modelo de lenguaje: no tiene ventana de contexto, capacidades de generación de texto ni agentes. Las secciones siguientes adaptan por tanto el esquema habitual de ficha de modelo generativo a un detector de objetos embebido, indicando "no disponible" en todos los campos que no aplican o que no figuran en la información publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de detección de objetos en una etapa, basada en YOLOv8s |
| Parametros totales | no disponible (YOLOv8s no publica el recuento en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 640x640) |
| Tipos de cuantizacion | w8a8 (8 bits en pesos y activaciones) |
| Idiomas soportados | no disponible (etiquetas de clase no especificadas) |
| Licencia | other (el modelo fuente está bajo GNU Affero General Public License v3.0) |
| Formato de pesos | RKNN (runtime v1.1.0) |
| Núcleos NPU | 1 |
| Chips soportados | RK1820, RK1828 |
| Tarea (pipeline) | object-detection |
| Resolución de entrada | 640x640 |
| Modelo fuente | airockchip/rknn_model_zoo YOLOv8 RKNN3 ONNX |

## Arquitectura y entrenamiento

El artefacto es una CNN YOLOv8s convertida al formato RKNN mediante la cadena de herramientas de Rockchip. YOLOv8s pertenece a la familia YOLOv8 de Ultralytics y, en su variante "s" (small), equilibra precisión y coste computacional para escenarios de borde. La conversión se realizó a partir del ONNX publicado en el ejemplo de YOLOv8 de `rknn_model_zoo` y se empaquetó para RKNN Runtime v1.1.0 con cuantización w8a8 y una única configuración de despliegue: `YOLOv8s-640x640-w8a8-1`.

La model card no describe el conjunto de datos de entrenamiento, el número de imágenes ni si hubo etapas de ajuste posterior a la conversión. Tampoco documenta innovaciones técnicas adicionales más allá de la propia cuantización w8a8 y la asignación a un núcleo NPU. Cualquier información sobre el proceso de conversión, atribución y requisitos de uso debe consultarse en los ficheros `NOTICE` y `LICENSE` del repositorio, que no están transcritos en la información proporcionada.

## Capacidades

- Detección de objetos en una sola etapa sobre imágenes de 640x640 píxeles.
- Inferencia específica en NPU de Rockchip RK1820 y RK1828 mediante RKNN Runtime v1.1.0.
- Ejecución con cuantización w8a8 en un único núcleo NPU, pensada para dispositivos de borde con recursos limitados.
- Verificación de integridad mediante `SHA256SUMS` en el directorio de configuración.
- Descarga selectiva del paquete mediante `hf download` o `snapshot_download` con `allow_patterns`.
- No dispone de generación de texto, razonamiento, tool calling, capacidades de agente ni multilingüismo en el sentido de un modelo de lenguaje.

## Casos de uso

- Videovigilancia en borde con SoC Rockchip: el detector se ejecuta en la NPU de un RK1820 o RK1828 con entrada de 640x640 y cuantización w8a8, adecuado para cámaras IP o grabadores que procesan fotogramas localmente sin enviar vídeo a la nube.
- Automatización industrial y control de calidad: detección de piezas, defectos o presencia/ausencia de componentes sobre imágenes de cámara en línea de producción, aprovechando el bajo consumo de la NPU integrada.
- Robótica y vehículos autónomos de pequeño tamaño: localización de obstáculos o marcadores visuales en tiempo real en plataformas embebidas con RK1820/RK1828, donde no cabe un modelo más pesado.
- Sistemas de conteo y analítica de afluencia: detección de personas u objetos en cámaras de comercio o transporte, ejecutando el modelo en el propio dispositivo para reducir ancho de banda y preservar la privacidad.
- Prototipado de pipelines de visión con RKNN: el paquete incluye configuración, manifiesto y sumas SHA-256, lo que facilita integrarlo en flujos de validación y despliegue reproducibles sobre hardware Rockchip.
- Evaluación comparativa de cuantización w8a8 frente al ONNX original: sirve como referencia para medir la pérdida de precisión al convertir YOLOv8s al formato RKNN en un solo núcleo NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión (mAP), latencia ni throughput para esta conversión concreta.

## Requisitos de hardware

- Hardware objetivo: NPU de los SoC Rockchip RK1820 y RK1828, no GPU de propósito general.
- VRAM estimada: no disponible; el despliegue es sobre memoria del sistema y NPU del SoC, no sobre VRAM dedicada.
- GPU recomendadas: no aplica; el formato RKNN no se ejecuta en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no; requiere el runtime RKNN y el driver correspondientes en el dispositivo Rockchip.
- Opciones de despliegue: RKNN Runtime v1.1.0 con el driver coincidente; verificar la versión en el dispositivo con `rknn-smi -v` antes de ejecutar.
- Latencia y throughput: no disponibles en la información proporcionada.
- Integridad del despliegue: ejecutar `sha256sum -c SHA256SUMS` dentro del directorio de configuración y desplegar solo si todas las entradas muestran `OK`.

## Comparativa con modelos similares

| Modelo | Familia | Entrada | Cuantización | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RK182X-CNN-YOLOv8s (este) | YOLOv8s | 640x640 | w8a8 | RK1820, RK1828 | other (fuente AGPL-3.0) | Hugging Face, repo de 0,0 GB |
| YOLOv8s original (Ultralytics) | YOLOv8s | configurable | FP32/FP16/INT8 | GPU, CPU | AGPL-3.0 | Ultralytics |
| rknn_model_zoo YOLOv8 RKNN3 ONNX (fuente) | YOLOv8 | 640x640 | según conversión | Rockchip | según repo airockchip | GitHub airockchip |

No se dispone en la información proporcionada de resultados de precisión ni de latencia que permitan comparar el rendimiento de esta conversión con las alternativas listadas.

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona en RK1820 y RK1828 con RKNN Runtime v1.1.0 y el driver correspondiente; no es portable a otras plataformas sin reconversión.
- Licencia: el modelo fuente está bajo GNU Affero General Public License v3.0, lo que impone obligaciones de copyleft y de publicación de código modificado en determinados escenarios; además aplican las licencias del RKNN Toolkit y del RKNN Runtime. Conviene revisar `LICENSE` y `NOTICE` antes de un uso comercial.
- Tamaño del repositorio de 0,0 GB: en la información disponible no consta que los pesos estén realmente alojados en el espacio de Hugging Face, por lo que la descarga puede no completarse.
- Sin métricas publicadas: no hay mAP, latencia ni throughput verificables para esta conversión; la cuantización w8a8 puede degradar la precisión respecto al modelo en punto flotante.
- Clases no especificadas: la model card no indica el conjunto de clases ni el dataset de entrenamiento, por lo que no se puede garantizar el comportamiento sobre categorías distintas de las de COCO.
- Uso de un solo núcleo NPU: la configuración publicada emplea un núcleo; no se documenta el rendimiento con varios núcleos.
- Riesgo de falsos positivos y negativos propio de un detector de talla "s" en escenas con objetos pequeños, oclusiones o condiciones de iluminación adversas.
- Sin soporte de texto ni de instrucciones: no es un modelo multimodal ni de lenguaje; no debe integrarse en flujos conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-CNN-YOLOv8s
- Repositorio fuente del ONNX: https://github.com/airockchip/rknn_model_zoo/tree/main/examples/yolov8
- Documentación de configuración incluida en el repo: `YOLOv8s-640x640-w8a8-1/README.md` y `YOLOv8s-640x640-w8a8-1/README_CN.md`
- Manifiesto y verificación de integridad: `YOLOv8s-640x640-w8a8-1/config.json` y `YOLOv8s-640x640-w8a8-1/SHA256SUMS`
- Licencia y atribución: `LICENSE` y `NOTICE` en la raíz del repositorio
