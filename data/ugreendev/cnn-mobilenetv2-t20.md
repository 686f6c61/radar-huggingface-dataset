# UGREENDEV/CNN-MobileNetV2-T20

## Resumen

CNN-MobileNetV2-T20 es un modelo de clasificación de imágenes de tipo red neuronal convolucional (CNN) publicado por UGREENDEV. Se trata de una conversión a formato RKNN del modelo MobileNetV2 validado de `onnx/models`, preparada específicamente para ejecutarse en la NPU de los chips Rockchip RK1820 y RK1828 mediante el runtime RKNN v1.1.0.

El repositorio no contiene pesos en formato estándar (safetensors, GGUF u ONNX), sino artefactos RKNN listos para despliegue en hardware embebido con aceleración NPU. La única configuración disponible es `MobileNetV2-224x224-w8a8-1`: entrada de 224x224 píxeles, cuantización de pesos y activaciones a 8 bits (w8a8) y un solo núcleo NPU.

Su relevancia es acotada pero práctica: cubre el caso de uso de clasificación de imágenes en el borde (edge) sobre silicio Rockchip, con licencia Apache 2.0 y verificación de integridad mediante SHA-256, aunque no aporta benchmarks ni métricas propias más allá de la herencia del modelo original de ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (MobileNetV2, derivado de `onnx/models`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | w8a8 (pesos y activaciones a 8 bits) |
| Idiomas soportados | no disponible (tarea de visión, sin texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (runtime v1.1.0); el modelo fuente es ONNX |

Especificaciones adicionales del despliegue:

| Parametro | Valor |
|---|---|
| Resolucion de entrada | 224x224 |
| Chips soportados | RK1820, RK1828 |
| Nucleos NPU | 1 |
| Runtime RKNN | v1.1.0 |
| Directorio de configuracion | `MobileNetV2-224x224-w8a8-1` |
| Tarea (pipeline) | image-classification |
| Verificacion de integridad | `SHA256SUMS` incluido |

## Arquitectura y entrenamiento

La arquitectura subyacente es MobileNetV2, una CNN con bloques residuales invertidos y convoluciones separables en profundidad, diseñada para inferencia eficiente en dispositivos con recursos limitados. El repositorio no entrena el modelo desde cero: parte del modelo validado de `onnx/models` y lo convierte al formato RKNN mediante el toolkit de Rockchip, aplicando cuantización w8a8 para ejecución en NPU.

No se dispone de información sobre el dataset de entrenamiento original, el número de tokens o imágenes, ni sobre técnicas de ajuste (RLHF, DPO u otras), ya que el modelo es de visión y la model card no documenta el proceso de entrenamiento. Tampoco se detalla el proceso de calibración empleado para la cuantización a 8 bits. La innovación destacable es exclusivamente de despliegue: compatibilidad con RK1820 y RK1828, runtime RKNN v1.1.0 y sumas SHA-256 para verificar los artefactos antes de ejecutarlos.

## Capacidades

- Clasificación de imágenes en 224x224 píxeles (pipeline `image-classification`).
- Inferencia acelerada por NPU en chips Rockchip RK1820 y RK1828.
- Ejecución con cuantización w8a8, orientada a bajo consumo y latencia reducida en dispositivos embebidos.
- Verificación de integridad de artefactos mediante `SHA256SUMS`.
- Soporte de descarga selectiva por configuración mediante `huggingface_hub` o la CLI `hf`.
- No dispone de generación de texto, razonamiento, tool calling, capacidades de agente ni multilingüismo, al ser un modelo puramente visual.

## Casos de uso

- Clasificación de imágenes en dispositivos IoT con NPU Rockchip: el modelo se despliega con el runtime RKNN v1.1.0 sobre RK1820 o RK1828 para etiquetar imágenes capturadas por cámaras locales sin depender de la nube.
- Control de calidad industrial en línea de producción: clasificación de piezas o defectos a 224x224 con cuantización w8a8, adecuada para latencia baja en hardware embebido.
- Sistemas de visión en robótica de bajo consumo: el uso de un único núcleo NPU y pesos de 8 bits permite integrar la clasificación en plataformas con presupuesto térmico y energético restringido.
- Filtrado previo en pipelines de visión: usar el modelo como primera etapa de clasificación para descartar imágenes irrelevantes antes de enviarlas a modelos más pesados.
- Prototipado de aplicaciones de borde: al estar empaquetado como RKNN con checksums y configuración documentada, facilita la validación rápida en placas con RK1820/RK1828.
- Clasificación de imágenes en entornos sin conectividad: al ejecutarse localmente en NPU, es apto para escenarios offline donde no se puede recurrir a servicios externos.
- Verificación de integridad en despliegues: el flujo documentado con `sha256sum -c SHA256SUMS` permite asegurar que los artefactos desplegados no han sido alterados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: no disponible; el modelo está pensado para ejecutarse en NPU de chips Rockchip, no en GPU convencional.
- GPU recomendadas: no aplica; el formato RKNN no es ejecutable en GPU NVIDIA/AMD.
- Cabe en hardware embebido: sí, en chips RK1820 y RK1828 con runtime RKNN v1.1.0.
- Opciones de despliegue: runtime RKNN v1.1.0 y driver correspondiente; verificar la versión en el dispositivo con `rknn-smi -v` antes de ejecutar.
- Latencia y throughput: no disponibles.
- Requisito de integridad: ejecutar `sha256sum -c SHA256SUMS` en el directorio de configuración y desplegar solo si todas las entradas devuelven `OK`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CNN-MobileNetV2-T20 (este) | no disponible | no aplica | RKNN | Apache 2.0 | Hugging Face (UGREENDEV) |
| MobileNetV2 (onnx/models) | no disponible | no aplica | ONNX | Apache 2.0 | Repositorio onnx/models |
| MobileNetV2 (PyTorch/torchvision) | no disponible | no aplica | PyTorch | BSD-3-Clause | torchvision |

La comparativa se limita al modelo fuente y a implementaciones estándar de MobileNetV2, ya que no se han proporcionado datos de benchmarks ni de modelos alternativos específicos para NPU Rockchip. El valor diferencial de este repositorio es el empaquetado RKNN con cuantización w8a8 y soporte explícito para RK1820/RK1828.

## Limitaciones y advertencias

- Solo es ejecutable en chips RK1820 y RK1828 con el runtime RKNN v1.1.0 y el driver correspondiente; no es portable a GPU ni a CPU convencional sin reconversión.
- Los artefactos son derivados convertidos a RKNN y siguen sujetos a la licencia Apache 2.0 del modelo fuente y a las restricciones de uso del toolkit y runtime RKNN de Rockchip.
- Las librerías del runtime RKNN no se incluyen en el repositorio; deben obtenerse por separado.
- Deben usarse conjuntamente todos los archivos del directorio de configuración seleccionado; mezclar versiones o ficheros de distintas configuraciones puede provocar fallos.
- La cuantización w8a8 puede introducir pérdida de precisión frente al modelo en punto flotante; no se publican métricas que cuantifiquen esa degradación.
- No se documentan sesgos, tasas de error ni comportamiento en dominios fuera de la distribución de entrenamiento original.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia pública de validación por terceros.
- No hay información sobre el proceso de calibración de la cuantización ni sobre el dataset empleado en el modelo fuente.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/CNN-MobileNetV2-T20
- Modelo fuente (onnx/models, MobileNet): https://github.com/onnx/models/tree/main/validated/vision/classification/mobilenet
- Documentación de configuración: `MobileNetV2-224x224-w8a8-1/README.md` y `MobileNetV2-224x224-w8a8-1/README_CN.md` dentro del repositorio
- Licencia: `LICENSE` y `NOTICE` en el repositorio
