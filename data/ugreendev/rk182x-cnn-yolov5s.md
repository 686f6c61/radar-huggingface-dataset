# UGREENDEV/RK182X-CNN-YOLOv5s

## Resumen

UGREENDEV/RK182X-CNN-YOLOv5s es un paquete de pesos convertidos a formato RKNN del detector de objetos YOLOv5s de ultralytics, preparado por UGREENDEV para su ejecucion sobre los NPU de Rockchip etiquetados como RK182X. El repositorio publica la variante CNN-YOLOv5s-T20 con entrada de 640x640, cuantizacion en punto fijo w8a8 y ejecucion sobre un unico nucleo NPU, soportando los chips RK1820 y RK1828.

El modelo no es un modelo generativo ni un LLM: es un detector de objetos de tipo CNN orientado a despliegue en hardware de borde. Resuelve el problema de llevar una arquitectura YOLOv5s a un NPU de bajo consumo con un runtime concreto, la version v1.1.0 de RKNN Runtime, de modo que los desarrolladores no tengan que recompilar ni recuantizar el modelo por su cuenta.

Es relevante porque la conversion a RKNN con cuantizacion w8a8 y la verificacion por SHA-256 del repositorio facilitan el despliegue reproducible en dispositivos Rockchip, si bien el autor no publica datos de precision, latencia ni rendimiento en la model card disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN, derivada de ultralytics/yolov5 (YOLOv5s) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no texto) |
| Tipos de cuantizacion | w8a8 (pesos y activaciones en 8 bits), segun la configuracion YOLOv5s-640x640-w8a8-1 |
| Idiomas soportados | no disponible |
| Licencia | other; licencia del modelo origen: GNU Affero General Public License v3.0 |
| Formato de pesos | RKNN (runtime v1.1.0); no se indican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una conversion a RKNN del modelo de deteccion de objetos YOLOv5s del repositorio ultralytics/yolov5, incluido en la variante YOLOv5s-640x640-w8a8-1. Se trata de una CNN de deteccion de un solo estadio, con resolucion de entrada de 640x640, cuantizacion w8a8 y soporte para un nucleo NPU. El chip objetivo es la familia RK182X, con soporte declarado para RK1820 y RK1828.

La model card no detalla el proceso de entrenamiento del modelo original, el numero de tokens o imagenes empleados, la composicion del dataset ni si hubo fases de ajuste adicional. El repositorio incluye los ficheros LICENSE y NOTICE del modelo origen junto con la atribucion y los detalles de conversion, asi como config.json con el manifiesto de ficheros y SHA256SUMS para verificar la integridad.

## Capacidades

- Deteccion de objetos en imagenes de entrada de 640x640 mediante una CNN tipo YOLOv5s.
- Ejecucion acelerada en NPU de los chips Rockchip RK1820 y RK1828 con RKNN Runtime v1.1.0.
- Cuantizacion w8a8 para reducir el consumo de memoria y computo en hardware de borde.
- Disponibilidad de un identificador de configuracion y manifiesto verificable (SHA256SUMS).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, audio, tool calling, capacidad de agentes ni capacidades multilingues.
- No dispone de modo de pensamiento ni de otras capacidades especiales de los modelos conversacionales.

## Casos de uso

- Vigilancia y analitica de video en dispositivos de borde: el modelo se ejecutaria sobre el NPU RK1820 o RK1828 para detectar objetos en fotogramas de 640x640, aprovechando la cuantizacion w8a8 para reducir el consumo y permitir despliegue en camaras o gateways con recursos limitados.
- Sistemas de conteo de personas o vehiculos en entornos de aforo: la resolucion de 640x640 y la deteccion en un solo estadio permiten integrar el modelo en pipelines de video en tiempo real sobre hardware Rockchip, con verificacion de integridad de pesos mediante SHA256SUMS.
- Automatizacion industrial para inspeccion visual de piezas: el modelo puede ejecutarse en placas RK182X embebidas para localizar componentes o defectos visibles, reduciendo la dependencia de servidores GPU.
- Robotica movil de bajo consumo: la deteccion de obstaculos o marcas visuales se realizaria en el propio robot sobre NPU RKNN v1.1.0, al no requerir un modelo de gran tamano ni memoria de GPU dedicada.
- Prototipado y evaluacion de modelos convertidos: los desarrolladores pueden usar el repositorio como referencia de conversion de YOLOv5s a RKNN con cuantizacion w8a8, comparando resultados frente al modelo original de ultralytics.
- Deteccion en dispositivos IoT con conectividad intermitente: al ejecutarse de forma local sobre RK1820/RK1828, el modelo permite procesar imagenes sin enviar datos a la nube, con los controles de manifest y checksum que incluye el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware de ejecucion: chips Rockchip RK1820 y RK1828 (familia RK182X), con RKNN Runtime v1.1.0 y driver compatible; comprobar la version del dispositivo con `rknn-smi -v` antes de ejecutar.
- NPU: la configuracion disponible (YOLOv5s-640x640-w8a8-1) esta definida para 1 nucleo NPU.
- VRAM estimada: no disponible. El modelo esta pensado para memoria de sistema del dispositivo Rockchip, no para GPU NVIDIA o consumer.
- GPU recomendadas: no aplica. No se indican opciones para A100, H100 ni RTX 4090.
- Compatibilidad con consumer GPU: no disponible. El artefacto es RKNN, no un formato ejecutable en GPU convencionales.
- Opciones de despliegue: RKNN Runtime v1.1.0 con la configuracion YOLOv5s-640x640-w8a8-1; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Cuantizacion | Hardware | Licencia |
|---|---|---|---|---|---|
| UGREENDEV/RK182X-CNN-YOLOv5s | CNN YOLOv5s convertida a RKNN | 640x640 | w8a8 | RK1820, RK1828 | AGPL v3.0 / other |
| ultralytics/yolov5s (origen) | CNN YOLOv5s | Configurable (habitualmente 640) | Segun conversion | GPU, CPU | AGPL v3.0 |
| Otros convertidos RKNN de YOLOv5s para Rockchip | CNN YOLOv5s en RKNN | 640x640 | Segun configuracion | Segun chip Rockchip | no disponible |

No se han publicado resultados comparativos de precision ni latencia en la informacion disponible, por lo que la comparativa se limita a aspectos de formato, hardware y licencia.

## Limitaciones y advertencias

- Licencia: el modelo origen es AGPL v3.0 y los artefactos del repositorio son derivados convertidos sujetos a esa licencia y sus restricciones de uso; revisar LICENSE y NOTICE antes de uso comercial o distribucion.
- Tambien aplican las licencias del RKNN Toolkit y del RKNN Runtime; las librerias de runtime no se incluyen en el repositorio.
- Compatibilidad limitada a los chips RK1820 y RK1828 y al RKNN Runtime v1.1.0; es necesario usar drivers compatibles y verificar la version del dispositivo.
- Los ficheros de la configuracion seleccionada deben utilizarse de forma conjunta; hay que comprobar los checksums con `sha256sum -c SHA256SUMS` y desplegar solo si todas las entradas aparecen como OK.
- La ausencia de datos de precision y latencia impide validar el impacto de la cuantizacion w8a8; la calidad de deteccion puede degradarse respecto al modelo FP32 original.
- Riesgo de alucinacion: no aplica como modelo generativo, pero si existen limitaciones de dominio y de deteccion de objetos pequenos o inusuales propias de YOLOv5s y de la resolucion fija de 640x640.
- No se han publicado datos sobre sesgos, cobertura de clases ni datasets de entrenamiento.
- El repositorio indica un tamano de 0.0 GB y cero descargas, por lo que la informacion disponible es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UGREENDEV/RK182X-CNN-YOLOv5s
- Repositorio origen (ultralytics/yolov5): https://github.com/ultralytics/yolov5
