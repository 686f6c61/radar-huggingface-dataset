# Yesianrohn/OpenOCRv2-CPU

## Resumen

OpenOCRv2-CPU es una distribucion cuantizada y optimizada para inferencia en CPU del modelo OpenOCRv2, un sistema OCR (reconocimiento optico de caracteres) que cubre deteccion de texto, reconocimiento, ordenacion de layout y deduplicacion en una sola llamada. Lo publica el usuario Yesianrohn en Hugging Face bajo licencia Apache 2.0, y su modelo base es Yesianrohn/OpenOCRv2.

El paquete se distribuye como un runtime Python (`openocrv2_cpu`) que ejecuta los grafos ONNX mediante dos motores de CPU: OpenVINO y ONNX Runtime. Ofrece dos modos de reconocimiento (CTC y autorregresivo, AR) y cuatro precisiones (FP32, FP16, INT8 e INT4), con perfiles de descarga que van desde 30,79 MiB hasta 176,04 MiB segun la combinacion elegida.

Su relevancia radica en que elimina la dependencia de PyTorch, Transformers, CUDA y del checkpoint original: todo el pipeline OCR se ejecuta en CPU con un consumo de disco minimo. En un Intel Xeon Gold 6326 con cuatro nucleos fisicos, el perfil CTC INT8 con OpenVINO promedia 949,33 ms por imagen sobre 340 imagenes y tres pasadas cronometradas, lo que supone 3,28 veces el rendimiento del estudio original en PyTorch FP32 sobre el mismo servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR con detector y reconocedor en grafos ONNX (detector con dos operadores DeformConv); reconocimiento en modo CTC o autorregresivo (AR) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32, FP16, INT8, INT4 (ambos modos, CTC y AR) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (compatible con OpenVINO y ONNX Runtime); runtime Python empaquetado como wheel |

## Arquitectura y entrenamiento

OpenOCRv2-CPU es una version cuantizada del modelo base Yesianrohn/OpenOCRv2. El pipeline integra deteccion de texto, reconocimiento, ordenacion de lectura por layout y deduplicacion en una unica llamada. El detector emplea dos operadores DeformConv, lo que impone requisitos de version en los motores: ONNX Runtime 1.25 o superior, u OpenVINO 2026.x. El reconocedor admite dos variantes: CTC (clasificacion por conexion temporal, no autorregresiva) y AR (autorregresiva).

Los grafos ONNX son compartidos entre OpenVINO y ONNX Runtime, de modo que el usuario puede cambiar de motor sin descargar pesos distintos. Cada perfil (combinacion de modo y precision) incluye el detector compartido, el grafo de reconocimiento, el vocabulario y datos auxiliares. El cargador lee `config.json`, descarga solo los componentes seleccionados y verifica sus digests SHA-256. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Deteccion de texto en imagenes y reconocimiento optico de caracteres en una sola llamada.
- Ordenacion de lectura basada en layout (`reading_order="layout"`) y deduplicacion de regiones (`deduplicate=True`).
- Dos modos de reconocimiento: CTC (rapido, no autorregresivo) y AR (autorregresivo).
- Salida estructurada por region: texto, puntuacion de reconocimiento (`rec_score`) y coordenadas cuadrilateras (`quad`).
- Umbral de descarte configurable: 0,60 por defecto para CTC y 0,55 para AR (`drop_score`).
- Procesamiento por lotes (`ocr_batch`) y reconocimiento de recortes de texto aislados (`ocr.recognize`).
- Acepta rutas de imagen, bytes codificados, imagenes PIL y arrays RGB uint8; arrays OpenCV con `color="bgr"`.
- Ejecucion offline con `local_files_only=True` y fijacion de versiones mediante `revision` (commit hash).
- Inferencia sin PyTorch, Transformers, CUDA ni checkpoint original.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento.

## Casos de uso

- Digitalizacion de documentos en servidores sin GPU: el pipeline completo (deteccion, reconocimiento, ordenacion y deduplicacion) se ejecuta en CPU con OpenVINO u ONNX Runtime, lo que permite desplegar OCR en infraestructura existente sin aceleradores.
- Procesamiento por lotes de archivos escaneados: `ocr_batch` procesa paginas en orden y el perfil CTC INT8 (37,04 MiB) ofrece el mejor equilibrio entre descarga y rendimiento, con 949,33 ms por imagen en un Xeon Gold 6326 de cuatro nucleos.
- Extraccion de texto en entornos air-gapped: `download_model` permite preparar el snapshot en una maquina conectada y moverlo a un sistema offline con `local_files_only=True`, sin dependencias de red en produccion.
- Servicios de OCR con requisitos de despliegue minimos: el perfil CTC INT4 ocupa 30,79 MiB, adecuado para contenedores pequenos o dispositivos con almacenamiento limitado donde el modelo base en FP32 no cabe.
- Digitalizacion de formularios y recibos con coordenadas: la salida incluye `quad` y `rec_score` por region, lo que permite mapear cada texto a su posicion en la pagina y filtrar por confianza con `drop_score`.
- Reconocimiento de recortes de texto ya localizados: `ocr.recognize(crops)` evita ejecutar el detector cuando las regiones de texto ya se conocen, por ejemplo en pipelines con deteccion propia.
- Integracion en linea de comandos y automatizacion: `python -m openocrv2_cpu images/ --kind ar --precision int8 --backend ort > results.jsonl` permite encadenar el OCR en scripts de procesamiento masivo con salida JSONL.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Hardware de prueba | Intel Xeon Gold 6326, cuatro nucleos fisicos |
| Perfil | CTC INT8 con OpenVINO |
| Tiempo medio por imagen | 949,33 ms |
| Muestra | 340 imagenes, tres pasadas cronometradas |
| Comparacion con PyTorch FP32 original | 3,28 veces el throughput |
| Tamano de descarga por defecto | 37,04 MiB |

No se han publicado resultados de benchmarks de precision (por ejemplo, tasas de error de reconocimiento) en la informacion disponible.

## Requisitos de hardware

- Inferencia exclusivamente en CPU; no requiere CUDA ni GPU.
- Tamano de descarga por perfil (incluye detector compartido, grafo de reconocimiento, vocabulario y datos auxiliares):
  - CTC: FP32 120,03 MiB, FP16 65,90 MiB, INT8 37,04 MiB, INT4 30,79 MiB.
  - AR: FP32 176,04 MiB, FP16 108,33 MiB, INT8 e INT4 no disponibles en la informacion proporcionada.
- Memoria de trabajo adicional y dependencias Python no estan incluidas en esas cifras.
- Entorno probado: Python 3.12 sobre Linux x86-64; se recomienda Python 3.11 o superior en un entorno limpio.
- Motores: OpenVINO 2026.x (recomendado en el Xeon probado) u ONNX Runtime 1.25 o superior con CPUExecutionProvider.
- Hilos de inferencia: cuatro por defecto (`num_threads=4`), configurables.
- Para peticiones concurrentes, cada worker debe tener su propia instancia y repartir el presupuesto de hilos.
- No se dispone de datos de latencia o throughput para otras CPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo ni sobre su comportamiento en idiomas distintos de los no especificados.
- No se han publicado metricas de precision del OCR (tasas de error), por lo que el rendimiento en calidad de reconocimiento no puede evaluarse con los datos disponibles.
- El detector usa dos operadores DeformConv: versiones anteriores de ONNX Runtime (1.25) u OpenVINO (2026.x) pueden no soportarlos.
- El perfil AR limita temporalmente los hilos de BLAS en el proceso, lo que puede afectar a otras cargas concurrentes en el mismo proceso.
- Para reutilizar grafos compilados, las instancias deben usarse de forma serial; el uso concurrente exige instancias separadas.
- Los tamanos indicados no incluyen dependencias Python ni memoria de trabajo.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin historial de adopcion publica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yesianrohn/OpenOCRv2-CPU
- Modelo base: https://huggingface.co/Yesianrohn/OpenOCRv2
- README en chino: https://huggingface.co/Yesianrohn/OpenOCRv2-CPU/blob/main/README.zh-CN.md
- Configuracion: https://huggingface.co/Yesianrohn/OpenOCRv2-CPU/blob/main/config.json
- Wheel del runtime: https://huggingface.co/Yesianrohn/OpenOCRv2-CPU/resolve/main/wheels/openocrv2_cpu-0.1.0-py3-none-any.whl
- Directorio del detector: https://huggingface.co/Yesianrohn/OpenOCRv2-CPU/tree/main/detector
- Perfil CTC FP32: https://huggingface.co/Yesianrohn/OpenOCRv2-CPU/tree/main/ctc/fp32
- Perfil CTC FP16: https://huggingface.co/Yesianrohn/OpenOCRv2-CPU/tree/main/ctc/fp16
- Perfil CTC INT8: https://huggingface.co/Yesianrohn/OpenOCRv2-CPU/tree/main/ctc/int8
- Perfil CTC INT4: https://huggingface.co/Yesianrohn/OpenOCRv2-CPU/tree/main/ctc/int4
- Perfil AR FP32: https://huggingface.co/Yesianrohn/OpenOCRv2-CPU/tree/main/ar/fp32
- Perfil AR FP16: https://huggingface.co/Yesianrohn/OpenOCRv2-CPU/tree/main/ar/fp16
- Tabla de operadores de ONNX Runtime: https://raw.githubusercontent.com/microsoft/onnxruntime/v1.25.0/docs/OperatorKernels.md
- Requisitos de CPU de OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/running-inference/inference-devices-and-modes/cpu-device.html
