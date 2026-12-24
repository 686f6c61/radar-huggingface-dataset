# UGREENDEV/RK182X-CNN-ResNet50V2

## Resumen

`UGREENDEV/RK182X-CNN-ResNet50V2` es un paquete de artefactos de despliegue para RKNN de una red convolucional ResNet50V2 de 50 capas, originalmente entrenada para clasificacion de imagenes en ImageNet con 1.000 clases de salida. El repositorio no contiene un modelo nuevo: es una conversion y cuantizacion del modelo ONNX validado de ResNet50V2 (`resnet50-v2-7.onnx`) procedente del repositorio oficial de modelos ONNX, preparada por el usuario UGREENDEV para ejecutarse sobre las NPU de los chips Rockchip RK1820 y RK1828.

La relevancia de esta publicacion es de tipo operativo, no de investigacion: ofrece pesos ya cuantizados en formato W8A8 con una unica configuracion documentada, `ResNet50V2-224x224-w8a8-1`, con resolucion de entrada de 224x224 y un nucleo NPU asignado. El repositorio ocupa aproximadamente 0,1 GB e incluye documentacion en ingles y chino, licencia Apache 2.0 y sumas SHA-256 para verificar la integridad de los ficheros antes del despliegue.

Al tratarse de un artefacto de despliegue de un modelo de vision clasico, su utilidad principal es la inferencia de clasificacion de imagenes en placas Rockchip con aceleracion NPU; no es un modelo generativo y no dispone de ventana de contexto, capacidades de lenguaje ni tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN, red residual ResNet50V2 de 50 capas |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; no aplica) |
| Tipos de cuantizacion | W8A8 (8 bits en pesos y activaciones) |
| Idiomas soportados | no disponible (clasificacion de imagenes en ImageNet; la documentacion del repo está en ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos RKNN (configuracion `ResNet50V2-224x224-w8a8-1`) |
| Clases de salida | 1.000 (ImageNet) |
| Resolucion de entrada | 224x224 |
| Nucleos NPU | 1 |
| Chips soportados | RK1820, RK1828 |
| Version de RKNN Runtime | no disponible (aparece como "-" en la tabla de configuraciones) |
| Tamano del repositorio | ~0,1 GB |
| Revision de descarga documentada | v1.2.0 |

## Arquitectura y entrenamiento

El modelo subyacente es ResNet50V2, una red convolucional residual de 50 capas con 1.000 clases de salida para clasificacion de ImageNet. Se corresponde con el modelo `resnet50-v2-7.onnx` del directorio `validated/vision/classification/resnet` del repositorio de modelos ONNX. La model card no aporta detalles sobre el dataset de entrenamiento (numero de imagenes, aumentos, esquema de optimizacion) ni sobre tecnicas de regularizacion, mas alla de la identificacion del modelo fuente.

La aportacion concreta del repositorio es la conversion a RKNN y la cuantizacion a W8A8 (pesos y activaciones de 8 bits) para ejecucion en NPU Rockchip. La model card especifica que los artefactos se convirtieron desde `resnet50-v2-7.onnx` y se cuantizaron a W8A8, con una configuracion unica documentada (`ResNet50V2-224x224-w8a8-1`) destinada a RK1820 y RK1828 con un nucleo NPU y resolucion de entrada fija de 224x224. No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal ni entrenamiento con RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet a resolucion 224x224.
- Inferencia acelerada en NPU mediante RKNN Runtime sobre chips RK1820 y RK1828.
- Cuantizacion W8A8 con un unico nucleo NPU asignado.
- Distintos idiomas de documentacion de solo lectura / vision no aplica a la salida del modelo.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni capacidades multilingues.
- No soporta tool calling, function calling ni flujos de agentes.
- No dispone de modo de razonamiento ni capacidades de audio.

## Casos de uso

- Clasificacion de imagenes en dispositivos empotrados con NPU Rockchip: el modelo se integra en el runtime RKNN de placas RK1820/RK1828 para etiquetar imagenes de 224x224 en 1.000 categorias de ImageNet, aprovechando la cuantizacion W8A8 para reducir consumo de memoria y mejorar la latencia frente a la ejecucion en CPU.
- Filtrado previo en camaras o sensores conectados: uso como clasificador de primera etapa para decidir si un fotograma contiene una categoria de interes antes de invocar un modelo mas pesado o enviar la imagen a la nube.
- Componente de referencia en pipelines de validacion de compilacion RKNN: sirve como caso de prueba conocido para verificar que el toolchain de conversion y cuantizacion W8A8 produce artefactos funcionales en un chip RK1820 o RK1828 antes de portar modelos propios.
- Prototipado de clasificacion en perifericos de bajo consumo: escenarios como electrodomesticos, dispositivos industriales o terminales de inspeccion visual donde se requiere un clasificador compacto y determinista sin dependencias de red.
- Benchmark de rendimiento de NPU: al tratarse de un modelo ampliamente conocido, puede emplearse para medir throughput y latencia del RKNN Runtime en una configuracion de hardware concreta y comparar entre versiones del SDK.
- Integracion en aplicaciones de organizacion de imagen local: clasificacion automatica basica de fotografias en un dispositivo empotrado sin enviar datos a servidores externos.
- Verificacion de integridad en despliegues: el repositorio incluye `SHA256SUMS`, lo que permite validar los artefactos antes de instalarlos en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU integrada en los chips Rockchip RK1820 y RK1828, con un nucleo NPU por instancia segun la configuracion documentada.
- VRAM/GPU convencional: no disponible; el artefacto esta orientado a NPU Rockchip con RKNN Runtime, no a GPUs de proposito general.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el formato de despliegue es RKNN, por lo que no se ejecuta directamente en GPUs NVIDIA o AMD.
- Opciones de despliegue: RKNN Runtime sobre RK1820/RK1828 con el artefacto `ResNet50V2-224x224-w8a8-1`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Version de RKNN Runtime requerida: no disponible (aparece sin especificar en la tabla de configuraciones).
- Latencia y throughput estimados: no disponibles.
- Verificacion de integridad: ejecutar `sha256sum -c SHA256SUMS` en el directorio de la configuracion; todas las entradas deben devolver `OK` antes del despliegue.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Resolucion / clases | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| UGREENDEV/RK182X-CNN-ResNet50V2 | CNN ResNet50V2 empaquetada para RKNN | no disponible | 224x224 / 1.000 clases | W8A8 | Apache 2.0 | Hugging Face y ModelScope |
| ResNet50V2 ONNX validado (`resnet50-v2-7.onnx`) | CNN ResNet50V2 en ONNX | no disponible | 224x224 / 1.000 clases | FP32 (ONNX) | Apache 2.0 | GitHub onnx/models |
| Otros clasificadores ImageNet compactos (p. ej. MobileNetV2) | CNN ligera | no disponible | 224x224 / 1.000 clases | no disponible | Apache 2.0 en el catalogo de ONNX | GitHub onnx/models |

La comparativa principal relevante es con el modelo ONNX original `resnet50-v2-7.onnx`: arquitectura y precision nominal equivalentes, pero el artefacto de UGREENDEV añade cuantizacion W8A8 y empaquetado RKNN específico para NPU Rockchip. Para ejecucion en GPU o CPU conviene acudir al ONNX original o a implementaciones en PyTorch/TensorFlow.

## Limitaciones y advertencias

- Es un artefacto de despliegue, no un modelo nuevo: hereda las limitaciones del clasificador ImageNet de 1.000 clases; no reconoce categorias fuera de ese vocabulario.
- Resolucion de entrada fijada en 224x224; no se documenta soporte para otras resoluciones.
- Cuantizacion W8A8: introduce una perdida de precision frente al modelo en punto flotante que no se cuantifica en la model card.
- Hardware soportado restringido a RK1820 y RK1828 con un nucleo NPU; no se documenta compatibilidad con otras plataformas.
- Version de RKNN Runtime requerida sin especificar, lo que puede complicar la reproducibilidad del despliegue.
- No hay datos publicados de precision, latencia ni throughput.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso o validacion por parte de la comunidad.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero debe conservarse el aviso de licencia del modelo ONNX original.
- Debe verificarse la integridad de los ficheros con `SHA256SUMS` antes del despliegue; se recomienda usar ficheros de una misma configuracion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/RK182X-CNN-ResNet50V2
- Modelo fuente (ONNX validado, ResNet): https://github.com/onnx/models/tree/main/validated/vision/classification/resnet
- Documentacion y licencia del modelo ONNX upstream: https://github.com/onnx/models/blob/main/validated/vision/classification/resnet/README.md#license
