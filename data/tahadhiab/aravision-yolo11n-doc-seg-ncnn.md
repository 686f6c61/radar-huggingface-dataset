# tahadhiab/aravision-yolo11n-doc-seg-ncnn

## Resumen

AraVision YOLO11n Document Segmentation es un modelo de segmentacion de instancias derivado de `ultralytics/yolo11n-seg`, convertido a NCNN en precision FP16 y disenado para la deteccion y segmentacion de documentos en dispositivos Android (`arm64-v8a`). Lo desarrolla Taha Mohammed Mohammed Saleh Dhiab como componente del proyecto AraVision AI, orientado a escaneo de documentos en el borde (edge AI).

El modelo resuelve un problema concreto: localizar y segmentar la silueta de un documento (paginas, portadas, recibos termicos, tarjetas de identidad) en fotografias tomadas en condiciones adversas, como superficies con patrones, iluminacion direccional, sombras proyectadas, desenfoque o dedos en el borde. La entrada es fija a 320x320 pixeles en RGB normalizado a [0, 1], lo que reduce el coste computacional para ejecucion en movil.

Su relevancia radica en el formato de despliegue: el repositorio incluye pesos NCNN (`param`/`bin`) de aproximadamente 5,7 MB, junto con ONNX y PyTorch, con metricas de validacion casi identicas a las del modelo original. Esta pensado para integrarse en pipelines de escaneo documental offline en Android sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n-seg (segmentacion de instancias, red convolucional de una sola etapa) |
| Parametros totales | no disponible (modelo base `yolo11n-seg`; el repositorio no declara el recuento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 320x320) |
| Tipos de cuantizacion | FP16 (NCNN FP16); pesos PyTorch y ONNX en el repositorio |
| Idiomas soportados | ar, en (texto presente en los documentos sinteticos de entrenamiento) |
| Licencia | AGPL-3.0 |
| Formato de pesos | NCNN (`param` + `bin`), ONNX, PyTorch (`pt`) |

## Arquitectura y entrenamiento

El modelo parte de `ultralytics/yolo11n-seg`, una red YOLO11 en su variante nano orientada a segmentacion de instancias, con una unica clase (`0: document`). La entrada se fija a 320x320 pixeles y la salida combina cajas y mascaras de la region del documento. La conversion a NCNN se realiza con FP16, lo que reduce el tamano del artefacto a unos 5,7 MB sin perdida apreciable de metricas (mAP50-95 pasa de 1,0000 en PyTorch a 0,9990 en NCNN FP16; el Mean Quad IoU pasa de 0,9825 a 0,9824).

El entrenamiento se realizo sobre el corpus sintetico `AraVision-HardDoc-Synth-2.4k`, generado programaticamente con OpenCV y NumPy, con particion estricta 80/10/10 (1920 train / 240 val / 240 test) y semillas disjuntas. Los escenarios incluyen paginas con texto en ingles y arabe, portadas ilustradas con divisiones de color internas, recibos termicos y tarjetas de identidad compuestas sobre telas estampadas, sabanas, mesas de madera y superficies oscuras, con homografia de perspectiva, gradientes de iluminacion direccional, sombras proyectadas, desenfoque y oclusiones de dedos en el borde. El corpus no contiene PII. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, al tratarse de un modelo de vision supervisado.

## Capacidades

- Segmentacion de instancias de documentos en imagenes RGB de 320x320.
- Deteccion de la silueta del documento (cuadrilatero) y mascara asociada, con Mean Quad IoU de 0,9824 en NCNN FP16.
- Robustez ante condiciones adversas: superficies con patrones, sombras, iluminacion direccional, desenfoque y oclusiones parciales por dedos.
- Manejo de documentos con texto en ingles y arabe, recibos termicos, tarjetas de identidad y portadas ilustradas.
- Inferencia en dispositivo Android (`arm64-v8a`) mediante NCNN, con opcion de FP16 en almacenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto; es exclusivamente un modelo de vision.

## Casos de uso

- Escaneo documental en Android: la aplicacion captura una foto, ejecuta el modelo NCNN para obtener la mascara del documento y aplica una transformacion de perspectiva para enderezarlo antes de exportar a PDF. El tamano de 5,7 MB y la entrada 320x320 permiten inferencia offline en movil.
- Digitalizacion de recibos termicos: el modelo esta entrenado especificamente con recibos termicos sobre superficies oscuras y con sombras, por lo que es adecuado para capturar tickets en mostradores y mesas de madera.
- Lectura de tarjetas de identidad: la segmentacion de tarjetas compuestas sobre telas y sabanas permite recortar el documento antes de aplicar OCR, reduciendo errores de reconocimiento.
- Pipeline de preprocesado para OCR: la mascara de documento se usa para recortar y normalizar la region de interes antes de pasar la imagen a un motor de OCR en ingles o arabe.
- Clasificacion y archivado de documentos en campo: en aplicaciones de inventario o auditoria, el modelo localiza el documento en la escena y permite decidir si la captura es valida (documento completo, sin oclusion excesiva) antes de subirla.
- Procesado en el borde sin conectividad: en entornos sin red, el modelo NCNN se ejecuta en el dispositivo y evita enviar imagenes potencialmente sensibles a servidores externos.
- Prototipado con ONNX o PyTorch: los artefactos `yolo11n_doc_seg.onnx` y `yolo11n_doc_seg.pt` permiten integrar el modelo en servidores o en pipelines de investigacion antes de portarlo a NCNN.

## Benchmarks y rendimiento

Metricas de validacion declaradas por el autor con `imgsz=320`:

| Runtime | mAP50(M) | mAP50-95(M) | Mean Quad IoU |
|---|---:|---:|---:|
| PyTorch (`yolo11n_doc_seg.pt`) | 1,0000 | 1,0000 | 0,9825 |
| NCNN FP16 (`yolo11n_doc_seg.param/.bin`) | 1,0000 | 0,9990 | 0,9824 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, latencia o throughput en dispositivo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto NCNN FP16 ocupa unos 5,7 MB y la entrada es 320x320, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: el modelo esta pensado para CPU/GPU integrada en Android (`arm64-v8a`) con NCNN; no se especifican GPU de escritorio.
- Cabe en GPU de consumo: si, en cualquier GPU moderna, dado el tamano del modelo y la resolucion de entrada; no se han publicado mediciones concretas.
- Opciones de despliegue: NCNN (Android, C++), ONNX Runtime y PyTorch para escritorio o servidor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AraVision YOLO11n Document Segmentation (NCNN FP16) | no disponible (base `yolo11n-seg`) | 320x320 | AGPL-3.0 | NCNN, ONNX, PyTorch | Especializado en documentos, entrenado con corpus sintetico ar/en |
| `ultralytics/yolo11n-seg` | no disponible | configurable | AGPL-3.0 | PyTorch | Modelo base generico de segmentacion, sin especializacion documental |
| Otros modelos de segmentacion documental | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparativa con alternativas especificas de segmentacion documental no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas de validacion (mAP50 de 1,0000 y Mean Quad IoU de 0,9824) se obtuvieron sobre un corpus sintetico; el rendimiento en fotografias reales fuera de esa distribucion no esta documentado.
- El modelo esta entrenado con una unica clase (`document`) y entrada fija de 320x320; no detecta otros objetos ni admite resoluciones arbitrarias sin reescalado.
- Los idiomas declarados (ar, en) se refieren al texto presente en los documentos sinteticos, no a capacidades linguisticas del modelo.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribucion; es necesario revisar su compatibilidad con productos comerciales cerrados.
- El modelo hereda la licencia y las condiciones de Ultralytics YOLO11; conviene verificar los terminos de uso comercial del modelo base.
- No se han publicado datos de latencia, consumo energetico ni rendimiento en dispositivos Android concretos.
- Riesgo de falsos positivos en escenas con superficies rectangulares que no sean documentos, dado el entrenamiento sintetico y la ausencia de clases negativas documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/tahadhiab/aravision-yolo11n-doc-seg-ncnn
- GitHub del autor: https://github.com/tahadeab-ai
- Edge ModelOps Registry: https://github.com/tahadeab-ai/edge-modelops-registry
- LinkedIn del autor: https://www.linkedin.com/in/taha-dhiab
- Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
- Tencent NCNN: https://github.com/Tencent/ncnn
- nihui/ncnn-android-yolo11: https://github.com/nihui/ncnn-android-yolo11
- Dataset: https://huggingface.co/datasets/tahadhiab/aravision-harddoc-synth-2.4k
