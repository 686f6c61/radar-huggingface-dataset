# tinylens/table-structure-detector-small

## Resumen

tinylens/table-structure-detector-small es un modelo de deteccion de objetos especializado en el reconocimiento de la estructura de tablas a partir de imagenes. Lo desarrolla el usuario tinylens y esta construido sobre la arquitectura D-FINE (en su variante nano), partiendo de los pesos de ustc-community/dfine-nano-coco. Resuelve un problema muy concreto del procesamiento documental: dado el recorte de una tabla, devolver las cajas delimitadoras de la tabla, sus filas, sus columnas, las cabeceras de columna, las cabeceras de fila proyectadas y las celdas con spanning, las mismas seis clases que los modelos de estructura de Table Transformer (TATR) de Microsoft.

Con solo 3,75 millones de parametros y 14 MB en formato int8 ONNX, el modelo ofrece un rendimiento competitivo frente a TATR (28,8M de parametros) en el conjunto de prueba de PubTables-1M, y supera ampliamente a TATR en PubTables-v2, un conjunto de tablas largas y anchas sobre el que TATR no fue entrenado. Esta pensado para pipelines de extraccion de tablas en los que se localiza primero la tabla en la pagina y despues se analiza su estructura, combinando la interseccion de filas y columnas para reconstruir la rejilla de celdas y aplicando OCR sobre cada celda.

Su relevancia actual radica en la eficiencia: permite ejecutar reconocimiento de estructura de tablas en CPU con una latencia de unos 46 ms por imagen, lo que lo hace apto para despliegues de alto volumen, entornos sin GPU o procesamiento en el navegador. La licencia Apache-2.0 y la disponibilidad de pesos en safetensors y ONNX facilitan su integracion en produccion sin las restricciones de otros modelos del mismo ambito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE nano (detector de objetos basado en transformer, `DFineForObjectDetection`) |
| Parametros totales | 3.751.337 (3,7M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto de texto; entrada de imagen redimensionada a 960x960) |
| Tipos de cuantizacion | fp32 (ONNX, 18 MB) e int8 (ONNX, 14 MB) |
| Idiomas soportados | no disponible (modelo de vision, independiente del idioma del texto de la tabla) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8), config.json, preprocessor_config.json |

## Arquitectura y entrenamiento

El modelo es un detector de objetos D-FINE en configuracion nano, inicializado a partir de ustc-community/dfine-nano-coco y afinado para la tarea de reconocimiento de estructura de tablas. D-FINE es un detector basado en transformer que refina las cajas de forma iterativa; en este caso devuelve hasta 300 consultas por imagen, cada una con seis puntuaciones sigmoideas (tabla, columna, fila, cabecera de columna, cabecera de fila proyectada y celda con spanning) y una caja en coordenadas normalizadas relativas a la imagen.

El entrenamiento se realizo unicamente sobre PubTables-1M (bsmock/pubtables-1m) y PubTables-v2 (kensho/PubTables-v2), ambos conjuntos con licencia CDLA-Permissive-2.0. La entrada es una imagen RGB normalizada a [0, 1] y redimensionada a 960x960 sin mantener la relacion de aspecto. El modelo espera el recorte de una sola tabla con un margen pequeno (de unos pocos pixeles a un pequeno porcentaje), no paginas completas. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO, que no aplican a un detector de objetos.

## Capacidades

- Deteccion de la caja delimitadora de la tabla completa en la imagen de entrada.
- Deteccion de filas y columnas individuales, lo que permite reconstruir la rejilla de celdas mediante su interseccion.
- Deteccion de cabeceras de columna.
- Deteccion de cabeceras de fila proyectadas (projected row headers).
- Deteccion de celdas con spanning (celdas que ocupan varias filas o columnas).
- Una misma consulta puede superar el umbral para varias clases a la vez (por ejemplo, una fila de cabecera suele ser tambien una fila), comportamiento intencionado.
- Inferencia en CPU y en navegador gracias a los pesos ONNX e int8.
- Integracion nativa con transformers mediante `DFineForObjectDetection`, sin codigo remoto.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un detector de objetos.

## Casos de uso

- Extraccion de tablas de articulos cientificos: el modelo localiza filas, columnas y cabeceras en recortes de tablas de PubMed Central (dominio de PubTables-1M), y tras intersectar filas y columnas se aplica OCR a cada celda para reconstruir la tabla en formato estructurado.
- Digitalizacion de facturas y albaranes: en un pipeline en el que primero se detecta la tabla en el documento y despues se analiza su estructura, el modelo permite mapear cada celda a su cabecera de columna y de fila, facilitando la extraccion de campos clave.
- Procesamiento masivo de documentos en CPU: con 46 ms por imagen en int8 sobre CPU, es adecuado para lotes de miles de tablas sin necesidad de GPU, por ejemplo en la ingesta de archivos historicos de una organizacion.
- Reconocimiento de estructura en el navegador: la demo oficial ejecuta el modelo en el cliente sin subir imagenes a un servidor, util para aplicaciones con requisitos de privacidad o para herramientas de revision manual de tablas.
- Tablas largas y anchas: el modelo mantiene un AP medio de 83,28 en PubTables-v2 (tablas de 30 o mas filas o 12 o mas columnas), lo que lo hace apropiado para informes financieros y anexos extensos donde TATR rinde mucho peor.
- Preprocesamiento para sistemas RAG sobre documentos: la estructura detectada permite trocear tablas por filas o celdas con su contexto de cabecera antes de indexarlas en un motor de busqueda vectorial.
- Control de calidad de digitalizaciones: comparar la rejilla detectada con la esperada para detectar tablas mal escaneadas o recortadas antes de pasarlas a OCR.

## Benchmarks y rendimiento

Resultados de AP estilo COCO (IoU 0,50:0,95, hasta 300 detecciones por imagen) por clase y media de las seis clases, medidos por el autor sobre dos conjuntos de prueba. TATR se ejecuto con su codigo oficial de inferencia. Los tiempos de CPU corresponden al modelo int8 ONNX con ONNX Runtime (el modelo propio) o PyTorch (TATR) en la maquina del autor, por lo que son orientativos.

| Modelo | Parametros | Licencia | PubTables-1M test mean AP (AP50) | PubTables-v2 test mean AP (AP50) | ms CPU / imagen |
|---|---|---|---|---|---|
| tinylens/table-structure-detector-small (este modelo) | 3,7M | apache-2.0 | 90,45 (94,92) | 83,28 (91,41) | 46 |
| tinylens/table-structure-detector-base | 10,2M | apache-2.0 | 95,58 (97,56) | 90,93 (95,77) | 122 |
| TATR v1 | 28,8M | mit | 89,74 (96,94) | 38,85 (66,95) | 140 |
| TATR v1.1-all | 28,8M | mit | 84,09 (96,20) | 78,93 (92,78) | 143 |
| TATR v1.1-pub | 28,8M | mit | 83,67 (96,07) | 79,58 (92,94) | 143 |
| TATR v1.1-fin | 28,8M | mit | 58,24 (79,59) | 58,79 (78,50) | 143 |

El desglose de AP por clase en PubTables-v2 no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; el modelo int8 ONNX ocupa 14 MB y el fp32 18 MB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos unos pocos cientos de MB libres; no requiere A100 ni H100. Una RTX 4090 o una GPU integrada son igualmente validas.
- Cabe en GPU consumer: si, en todas las gamas actuales; tambien funciona en CPU y en el navegador.
- Opciones de despliegue: ONNX Runtime (via `onnx/model_quantized.onnx` o `onnx/model.onnx`), transformers con `DFineForObjectDetection` y `AutoImageProcessor`, y despliegue en el navegador mediante la demo de Hugging Face Spaces. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: 46 ms por imagen en CPU con int8 ONNX Runtime (medida del autor, orientativa). El modelo base tarda 122 ms y TATR 140-143 ms en las mismas condiciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (PubTables-v2 mean AP) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinylens/table-structure-detector-small | 3,7M | imagen 960x960 | 83,28 | apache-2.0 | Hugging Face, ONNX y safetensors |
| tinylens/table-structure-detector-base | 10,2M | imagen 960x960 | 90,93 | apache-2.0 | Hugging Face |
| TATR v1.1-all | 28,8M | imagen, lado mayor a 1000 px | 78,93 | mit | Hugging Face |
| TATR v1 | 28,8M | imagen, lado mayor a 1000 px | 38,85 | mit | Hugging Face |

Frente a TATR, el modelo de tinylens ofrece una precision claramente superior en tablas largas y anchas con una septima parte de los parametros y una latencia en CPU tres veces menor. Su hermano mayor, table-structure-detector-base, es mas preciso pero tambien mas lento y pesado.

## Limitaciones y advertencias

- Solo procesa el recorte de una unica tabla; no localiza tablas dentro de una pagina completa. Para paginas enteras hay que usar antes tinylens/table-detector-small o -base.
- La entrada se redimensiona a 960x960 sin mantener la relacion de aspecto, lo que puede deformar tablas con proporciones muy extremas.
- Entrenado exclusivamente con PubTables-1M y PubTables-v2, de dominio cientifico; el rendimiento puede degradarse en tablas de otros dominios (facturas, formularios, tablas manuscritas) no representados en esos conjuntos.
- Una misma consulta puede superar el umbral para varias clases; si aparecen cajas casi duplicadas, el autor recomienda descartar la de menor puntuacion cuando el IoU supere 0,5.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir detecciones falsas o cajas mal ajustadas en tablas con bordes poco definidos o celdas muy irregulares.
- No se dispone de informacion sobre sesgos especificos ni sobre el comportamiento multilingue, ya que el modelo opera sobre pixeles y no sobre texto.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas; los conjuntos de datos de entrenamiento tienen licencia CDLA-Permissive-2.0.
- El modelo no incluye OCR: la lectura del contenido de cada celda debe hacerse con un motor externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/table-structure-detector-small
- Modelo hermano (base): https://huggingface.co/tinylens/table-structure-detector-base
- Demo en el navegador: https://huggingface.co/spaces/tinylens/table-structure-detector
- Detector de tablas en pagina (small): https://huggingface.co/tinylens/table-detector-small
- Detector de tablas en pagina (base): https://huggingface.co/tinylens/table-detector-base
- Demo del detector de tablas: https://huggingface.co/spaces/tinylens/table-detector
- Modelo base D-FINE nano COCO: https://huggingface.co/ustc-community/dfine-nano-coco
- Dataset PubTables-1M: https://huggingface.co/datasets/bsmock/pubtables-1m
- Dataset PubTables-v2: https://huggingface.co/datasets/kensho/PubTables-v2
- TATR v1: https://huggingface.co/microsoft/table-transformer-structure-recognition
- TATR v1.1-all: https://huggingface.co/microsoft/table-transformer-structure-recognition-v1.1-all
- TATR v1.1-pub: https://huggingface.co/microsoft/table-transformer-structure-recognition-v1.1-pub
- TATR v1.1-fin: https://huggingface.co/microsoft/table-transformer-structure-recognition-v1.1-fin
