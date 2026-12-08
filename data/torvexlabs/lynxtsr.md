# Torvexlabs/lynxtsr

## Resumen

LynxTSR es un modelo especializado en reconocimiento de estructura de tablas (table structure recognition, TSR) publicado por Torvexlabs. No es un modelo de lenguaje: es un componente de visión por computador que, dada una imagen de una tabla, reconstruye su rejilla (filas, columnas y celdas combinadas) en una sola pasada. Con 11,88 millones de parámetros, su objetivo es resolver el problema del parseo de tablas en documentos escaneados o fotografías sin depender de servicios en la nube, ejecutándose en CPU o GPU de portátil.

El modelo se distribuye como un paquete de archivos ONNX que combina dos piezas: LynxTSR, que lee la estructura, y LynxOCR, que lee el texto de cada celda mediante los reconocedores de PP-OCRv6 de PaddlePaddle guiados por la rejilla detectada. El resultado es un lector de tablas completas que devuelve Markdown, HTML o diccionarios estructurados, con soporte de FP32 para CPU y FP16 para GPU.

Su relevancia radica en el rendimiento declarado: una puntuación TEDS media de 94,05 en cuatro benchmarks públicos (FinTabNet.c, OmniDocBench, PubTabNet y MUSTARD) con un modelo de 11,9 M de parámetros, y tiempos de 21,7 ms por tabla en una GPU de portátil y 111 ms en CPU. El repositorio de Hugging Face tiene un tamaño de 0,1 GB y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para reconocimiento de estructura de tablas (backbone y neck derivados de SLANet+, PaddleOCR); splitter y merger |
| Parametros totales | 11,88 M (LynxTSR) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | FP32 y FP16 (archivos ONNX separados) |
| Idiomas soportados | no disponible de forma explicita; el texto lo lee PP-OCRv6, limitado a los scripts con los que fue entrenado |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32 y FP16) |

Otros datos: tamano del repo 0,1 GB; libreria onnx; pipeline no disponible; descargas 0; likes 1.

## Arquitectura y entrenamiento

LynxTSR se compone de dos subredes que trabajan conjuntamente: un backbone y splitter (`eyes_splitter.onnx`) que procesa la imagen de la tabla en una sola pasada, y un merger (`head.onnx`) que reconstruye la rejilla final. El backbone y el neck derivan de SLANet+ (PaddleOCR, Baidu), mientras que la parte OCR reutiliza los pesos sin modificar de PP-OCRv6, con los grafos reconstruidos. La salida del merger coloca hasta 64 filas y 40 columnas; por encima de 2.560 celdas la rejilla se devuelve sin fusionar.

El entrenamiento se describe en el articulo *LynxTSR: An 11.9M-Parameter Split-and-Merge Table Structure Recognizer That Holds Up Away From Its Training Data* (B. Sibisrinivas, 2026). El autor indica que PubTabNet val y MUSTARD no se usaron en entrenamiento, lo que sirve como medida de generalizacion fuera de dominio. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Reconocimiento de estructura de tablas: detecta filas, columnas y celdas combinadas a partir de una imagen.
- Extraccion de texto por celda: LynxOCR lee el contenido de cada celda guiado por la rejilla detectada.
- Salida estructurada: exportacion a Markdown, HTML y diccionario (`to_markdown()`, `to_html()`, `to_dict()`).
- Ejecucion local: funciona en CPU de portatil o GPU sin enviar datos a ningun servicio externo.
- Variantes de precision: FP32 para CPU y FP16 para GPU, con verificacion de integridad por SHA-256.
- Integracion con Docling: existe un plugin para el pipeline de parseo de documentos Docling.
- Limites estructurales: hasta 64 filas y 40 columnas fusionadas; mas alla de 2.560 celdas no fusiona.

## Casos de uso

- Digitalizacion de facturas y albaranes: extraer la tabla de lineas de una factura escaneada a Markdown o HTML para volcarla en un ERP, aprovechando el rendimiento en CPU (570 ms por tabla completa) sin infraestructura GPU.
- Parseo de documentos financieros: procesar estados de cuenta y balances en PDF convertidos a imagen, donde la estructura de filas y columnas y las celdas combinadas son criticas; el modelo obtuvo 97,42 TEDS-S en FinTabNet.c.
- Pipelines de ingesta documental con Docling: integrar el plugin de LynxTSR en un flujo existente de Docling para enriquecer la extraccion de tablas en documentos tecnicos y cientificos.
- Procesamiento en dispositivos sin conectividad: ejecutar en un portatil o incluso en un movil de gama baja (1,1 s por tabla en un Redmi 13C 5G) para digitalizar tablas en campo, como inventarios o formularios en papel.
- Extraccion de datos de articulos cientificos: recuperar tablas de resultados de papers escaneados y convertirlas a estructuras manipulables para revisiones sistematicas o meta-analisis.
- Automatizacion de back-office: procesar lotes de imagenes de tablas en un servidor CPU con FP32, usando el rendimiento de 111 ms por tabla solo para estructura y 570 ms con texto, para tareas de transcripcion masiva.
- Preprocesado para otros modelos: generar representaciones Markdown de tablas que alimenten a un LLM posterior en un pipeline RAG documental.

## Benchmarks y rendimiento

Tablas completas (estructura y texto) sobre las 665 imagenes de tablas de OmniDocBench, de la imagen al resultado:

| Configuracion | TEDS | TEDS-S | Tiempo por tabla (mediana) |
|---|---|---|---|
| LynxTSR + LynxOCR, GPU portatil (RTX 3070 Ti Laptop) | 91,71 | 95,19 | 44 ms |
| LynxTSR + LynxOCR, CPU portatil (Ryzen 9 6900HS), FP32 | 91,65 | 95,17 | 570 ms |

Solo estructura (TEDS-S con celdas combinadas contadas), sobre cuatro benchmarks publicos:

| FinTabNet.c test | OmniDocBench tables | PubTabNet val | MUSTARD | Media | Peor caso |
|---|---|---|---|---|---|
| 97,42 | 95,15 | 93,21 | 90,39 | 94,05 | 90,39 |

El lector publicado anade una regla de columna y obtiene 97,52 / 95,15 / 93,29 / 90,46 (FP16) y 97,51 / 95,13 / 93,28 / 90,46 (FP32). Segun el autor, son la mejor media y el mejor peor caso de los ocho modelos abiertos comparados en el articulo.

Tiempos solo de estructura:

| Plataforma | Tiempo por tabla |
|---|---|
| GPU portatil (RTX 3070 Ti Laptop), una a una | 21,7 ms |
| CPU portatil (Ryzen 9 6900HS) | 111 ms |
| Xiaomi Redmi 13C 5G (movil de gama baja) | 1,1 s |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 11,88 M de parametros y archivos ONNX de 0,1 GB en total, la huella es minima y cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; el autor reporta resultados en una RTX 3070 Ti Laptop. En GPU se usan los archivos FP16.
- CPU: funciona en CPU de portatil (Ryzen 9 6900HS reportado) y en un movil de gama baja (Redmi 13C 5G). En CPU se usan los archivos FP32.
- Cabe en GPU consumer: si, sin problema, dado el tamano del modelo.
- Opciones de despliegue: ONNX Runtime; paquete `lynxtsr` (`pip install "lynxtsr[cpu]"`) que descarga y verifica los archivos por SHA-256; plugin para Docling. No se mencionan vLLM, llama.cpp ni TGI (no aplicables).
- Latencia y throughput: 44 ms por tabla completa en GPU de portatil y 570 ms en CPU; solo estructura, 21,7 ms en GPU y 111 ms en CPU.

## Comparativa con modelos similares

No se dispone de la lista de los ocho modelos abiertos comparados en el articulo, por lo que no se puede construir una tabla comparativa con datos verificables. El autor afirma que LynxTSR obtiene la mejor media y el mejor peor caso de esa comparativa, pero los nombres y cifras de los competidores no estan en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LynxTSR | 11,88 M | no aplica | Apache 2.0 | Hugging Face (ONNX) |
| Alternativas de la comparativa del articulo | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Una linea de columna puede colocarse mal aunque el numero de columnas sea correcto: ocurre en el 1,0 % de las tablas de PubTabNet y el 0,6 % de FinTabNet.c.
- Solo procesa una tabla vertical por imagen; las fotografias son mas dificiles que los escaneos.
- El texto lo leen los reconocedores de PP-OCRv6 y hereda sus limitaciones: los scripts con los que no fueron entrenados no se leen.
- El merger fusiona como maximo 64 filas y 40 columnas; por encima de 2.560 celdas la rejilla se devuelve sin fusionar.
- El urdu es el idioma mas debil de los probados para la estructura (74,36).
- Riesgo de alucinacion: no aplica en el sentido de un LLM, pero si hay riesgo de errores de transcripcion de texto por parte del OCR.
- Licencia Apache 2.0, compatible con uso comercial; el backbone y neck derivan de SLANet+ y el OCR de PP-OCRv6, ambos de Baidu bajo Apache 2.0.

## Enlaces

- Hugging Face: https://huggingface.co/Torvexlabs/lynxtsr
- Codigo, uso y plugin de Docling: https://github.com/torvexlabs/lynxtsr
- Articulo: *LynxTSR: An 11.9M-Parameter Split-and-Merge Table Structure Recognizer That Holds Up Away From Its Training Data*, B. Sibisrinivas, 2026 (referenciado en la model card; sin URL disponible)
- PaddleOCR / PP-OCRv6 (dependencia): no disponible en la informacion proporcionada
- SLANet+ (origen del backbone): no disponible en la informacion proporcionada
