# omnidoc/PP-DocLayoutV4

## Resumen

PP-DocLayoutV4 es un modelo de detección de objetos especializado en análisis de maquetación de documentos (document layout analysis). Desarrollado originalmente por el equipo de PaddlePaddle, esta versión ha sido redistribuida por OmniDoc (至译) en formato ONNX (opset 17, FP32) y como modelo de inferencia PaddlePaddle 3. El modelo identifica 25 clases de regiones de página, devuelve cajas de cuatro puntos por región y calcula el orden de lectura de la página.

Con un grafo ONNX de 153 MB y pesos Paddle de 132 MB, el modelo está pensado para ejecutarse en CPU (Intel y AMD), GPU (NVIDIA, AMD e Intel) y NPU de Intel mediante ONNX Runtime, OpenVINO o PaddlePaddle. Su relevancia radica en que permite extraer estructura de documentos (títulos, párrafos, tablas, figuras, encabezados, etc.) de forma determinista y reproducible, con resultados verificados bit a bit frente a la inferencia oficial de Paddle.

El modelo se distribuye bajo la licencia del equipo PaddlePaddle (pp-doclayoutv4), mientras que el código del repositorio asociado es Apache-2.0. No es un modelo generativo: es un detector de regiones con orden de lectura, por lo que su uso se orienta a pipelines de OCR, extracción estructurada y traducción con preservación de maquetación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos para layout de documentos (exportado desde PaddlePaddle a ONNX, opset 17) |
| Parametros totales | No disponible (pesos Paddle: 132.771.206 bytes; grafo ONNX: 153.111.775 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión/detección, no de lenguaje) |
| Tipos de cuantizacion | No disponible (se distribuye en FP32) |
| Idiomas soportados | No disponible (el modelo detecta regiones, no texto; los idiomas dependen del OCR posterior) |
| Licencia | pp-doclayoutv4 (licencia del equipo PaddlePaddle; código del repo Apache-2.0) |
| Formato de pesos | ONNX (opset 17, FP32) y PaddlePaddle 3 (`inference.json` + `inference.pdiparams` + `inference.yml`) |

## Arquitectura y entrenamiento

PP-DocLayoutV4 es un modelo de detección de objetos orientado a maquetación de documentos, exportado desde el framework PaddlePaddle (PaddlePaddle 3) a ONNX mediante `paddle2onnx`. La exportación añade operadores que, según la model card, dejan las salidas sin cambios, verificado bit a bit con ONNX Runtime CPU, OpenVINO CPU y ONNX Runtime CUDA. El modelo devuelve, por página, un JSON con las regiones en orden de lectura: clase, score, caja y caja de cuatro puntos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; estos datos no están incluidos en la información proporcionada. La innovación técnica destacable es la portabilidad de la inferencia: el mismo grafo exportado funciona en ONNX Runtime, OpenVINO y PaddlePaddle, con resultados idénticos a la inferencia oficial de Paddle.

## Capacidades

- Análisis de maquetación de documentos con 25 clases de región.
- Detección de cajas de cuatro puntos por región (cuadriláteros, no solo rectángulos axis-aligned).
- Cálculo del orden de lectura de la página.
- Salida estructurada en JSON con clase, score, caja y caja de cuatro puntos.
- Ejecución multiplataforma: CPU (Intel y AMD), GPU (NVIDIA, AMD e Intel) y NPU de Intel.
- Compatibilidad con ONNX Runtime, OpenVINO y PaddlePaddle 3.
- Implementación en Python (ONNX Runtime, OpenVINO, PaddlePaddle) y en Rust (ONNX Runtime).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni agentes; es un detector de regiones.

## Casos de uso

- Digitalización de archivos escaneados: el modelo segmenta cada página en regiones (títulos, párrafos, tablas, figuras, encabezados) y devuelve el orden de lectura, lo que permite alimentar un OCR posterior con la secuencia correcta de bloques.
- Traducción con preservación de maquetación: al conocer las cajas de cuatro puntos y el orden de lectura, se puede traducir cada bloque de texto y recolocarlo en su posición original, que es precisamente el caso de uso de la plataforma OmniDoc.
- Extracción estructurada de documentos: la salida JSON con clases y coordenadas sirve para construir pipelines de extracción de datos de facturas, contratos o informes.
- Procesamiento de PDFs y escaneos por lotes: el script `run.sh` acepta páginas PNG, directorios de escaneos y PDFs, lo que facilita el procesamiento masivo en CPU o GPU.
- Integración en aplicaciones de escritorio: la app de OmniDoc expone herramientas de documento mediante un servidor MCP local, y este modelo puede actuar como componente de análisis de página.
- Despliegue en hardware variado: al ejecutarse en ONNX Runtime y OpenVINO, puede desplegarse en servidores con CPU Intel o AMD, en GPUs NVIDIA, AMD o Intel, o en NPUs de Intel sin cambiar el modelo.
- Integración en pipelines en Rust: la implementación en Rust sobre ONNX Runtime permite incrustar el detector en servicios de alto rendimiento.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| mAP @ IoU 0.50:0.95 | 36,18 | Dataset de demo de layout de PaddleX, 110 páginas anotadas; mismo resultado que la inferencia oficial de Paddle |
| Consistencia de regiones | 9.845 regiones sin pérdidas, adiciones ni reclasificaciones; orden de lectura sin cambios | 470 páginas públicas; ONNX Runtime en CPU Intel y GPU NVIDIA, y OpenVINO en CPU, frente a Paddle oficial |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el grafo ONNX FP32 ocupa 153 MB y los pesos Paddle 132 MB, por lo que el consumo de memoria es del orden de cientos de MB en FP32.
- GPU recomendadas: NVIDIA (vía ONNX Runtime CUDA o Paddle GPU), AMD e Intel (vía ONNX Runtime/OpenVINO); también soporta NPU de Intel.
- Cabe en GPU consumer: sí, por el tamaño reducido de los pesos (aproximadamente 150 MB en FP32), aunque no se especifican modelos concretos de GPU consumer en la información disponible.
- Opciones de despliegue: ONNX Runtime (CPU y CUDA), OpenVINO (CPU), PaddlePaddle 3 (CPU y GPU NVIDIA), y Rust sobre ONNX Runtime.
- Latencia y throughput estimados: no disponibles; la model card remite al repositorio de GitHub para detalles de velocidad.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de análisis de maquetación (como variantes de PP-DocLayout, LayoutLM o Detectron2 adaptados a documentos) con los que establecer una comparativa cuantitativa. Los únicos datos de referencia son los de la propia inferencia oficial de Paddle, que el modelo reproduce de forma idéntica (mAP 36,18 en el dataset de demo de PaddleX).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-DocLayoutV4 (ONNX) | No disponible (~132 MB pesos) | No aplica | mAP 36,18 (IoU 0.50:0.95) | pp-doclayoutv4 | Hugging Face + GitHub |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un detector de regiones, no un modelo de lenguaje: no genera texto ni razona; requiere un OCR posterior para extraer contenido.
- No se dispone de información sobre sesgos del modelo ni sobre su comportamiento en idiomas o tipos de documento concretos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea de regiones o de orden de lectura incorrecto en maquetaciones complejas; no se aportan métricas de error por clase.
- La licencia es `pp-doclayoutv4` (licencia del equipo PaddlePaddle), distinta de Apache-2.0, que solo cubre el código del repositorio; es necesario revisar los términos del modelo antes de uso comercial.
- El modelo se distribuye en FP32; no se documentan versiones cuantizadas, lo que puede limitar el despliegue en entornos con restricciones de memoria muy estrictas.
- La información de velocidad y latencia no está incluida en la model card y debe consultarse en el repositorio de GitHub.
- Los resultados de benchmarks provienen de un dataset de demo de 110 páginas anotadas y de 470 páginas públicas; no hay evaluación en corpus más amplios en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/omnidoc/PP-DocLayoutV4
- Repositorio GitHub: https://github.com/omnidocai/PP-DocLayoutV4
- Licencia (NOTICE): https://github.com/omnidocai/PP-DocLayoutV4/blob/main/NOTICE
- Plataforma OmniDoc: https://omnidoc.top/
- Guía de la plataforma (inglés): https://omnidoc.top/guides/what-is-omnidoc/en/
- Guía de la plataforma (chino): https://omnidoc.top/guides/what-is-omnidoc/
- Ejemplo interactivo: https://download.omnidoc.top/stellar-lab/en/
