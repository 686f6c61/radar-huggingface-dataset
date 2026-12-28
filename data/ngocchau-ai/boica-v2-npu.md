# ngocchau-ai/BoiCa-v2-npu

## Resumen

BoiCa-v2-npu (del vietnamita *Chim Bói Cá*, martín pescador) es un modelo de visión por computador de tipo clasificador de imágenes, extremadamente compacto (2,25 millones de parámetros), desarrollado por ngocchau-ai. Resuelve la clasificación de documentos brutos en inglés mediante cuatro tareas simultáneas: detección de primitivas visuales (texto impreso, manuscrito, gráficos, diagramas, tablas, sellos, fotos), tipo de maquetación, orientación y calidad de la página. Su relevancia radica en ser un modelo nativo para la NPU AMD XDNA 2 (`AIE2P`) de los procesadores Ryzen AI, con pesos ONNX cuantizados a INT8 (U8S8, per_channel) de apenas 2,51 MB, lo que permite ejecutar clasificación documental en local sin saturar CPU ni GPU.

La arquitectura se basa en MobileNetV2 con entrada fija de 384×384 píxeles y cuatro cabezas lineales multitarea. El repositorio incluye tanto el modelo INT8 cuantizado como una referencia FP32 (8,58 MB), además de factores de calibración por temperatura y resultados de benchmark medidos en un Ryzen AI 5 340. Está publicado bajo licencia Apache-2.0 y su pipeline en Hugging Face es `image-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (CNN) + 4 cabezas lineales multitarea (primitives [8], layout [8], orientation [4], quality [4]) |
| Parametros totales | 2.254.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada fija 1×3×384×384) |
| Tipos de cuantizacion | INT8 U8S8 per_channel (QDQ), FP32 de referencia |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (boica_v2_u8s8_perch.onnx 2,51 MB; boica_v2_fp32.onnx 8,58 MB) |

## Arquitectura y entrenamiento

El modelo emplea MobileNetV2 como extractor de características visuales con una entrada estática de 1×3×384×384 y cuatro cabezas lineales que predicen de forma conjunta: 8 primitivas visuales (printed_text, handwriting, chart_plot, diagram_flowchart, symbol_math, badge_emblem_seal, table_grid, photo_illustration), 8 clases de layout, 4 orientaciones y 4 niveles de calidad. La cuantización se aplica en formato QDQ (Quantize-Dequantize) con esquema U8S8 y `per_channel=True`, calibrada sobre 150 imágenes reales de validación. El autor documenta que usar `per_channel=False` (MinMax por tensor) colapsó la precisión de layout del 95 % al 11,65 % en una ablación de la v1, por lo que recomienda siempre `per_channel=True`.

El conjunto de entrenamiento es pequeño (unas 2.045 imágenes) y está compuesto por fuentes con licencias limpias: DocLayNet v1.1 (325 páginas), invoices-donut-data-v1 (160 facturas MIT), Teklia/IAM-line (260 páginas manuscritas MIT), LaTeX_OCR (240 fórmulas Apache-2.0), AI2D (160 diagramas), más datos sintéticos: 300 gráficos procedimentales, 160 diagramas de flujo, 340 sellos/escudos/QR/códigos de barras sin PII y 100 páginas en blanco. No se menciona RLHF/DPO ni entrenamiento por refuerzo, al tratarse de un clasificador supervisado multitarea.

## Capacidades

- Clasificación de primitivas visuales en documentos: texto impreso, manuscrito, gráficos, diagramas/flowcharts, operadores matemáticos, sellos/emblemas, tablas y fotografías.
- Clasificación de tipo de maquetación (8 clases).
- Detección de orientación de página (4 clases).
- Estimación de calidad de la imagen (4 niveles, con F1).
- Calibración de confianza mediante temperature scaling (para reducir ECE).
- Ejecución nativa en NPU AMD XDNA 2, CPU (INT8/FP32) y GPU Radeon mediante DirectML.
- Sniffer de formato Layer-0 y DecisionCore Layer-2 implementados en el repositorio GitHub.
- No soporta tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni capacidades multilingües conversacionales.

## Casos de uso

- Enrutado de documentos en pipelines OCR: clasificar cada página según primitivas (texto, tabla, gráfico, sello) antes de enviar a un OCR especializado por tipo. Su 89 % de precisión en layout y ~90 % en orientación permiten descartar o derivar páginas sin coste de GPU.
- Detección de sellos y emblemas en facturas y documentos administrativos: la primitiva `badge_emblem_seal` obtiene F1 0,9725 en validación, útil para validar autenticidad o marcar páginas con anexos.
- Pre-procesado en dispositivos portátiles Ryzen AI: el modelo ocupa 2,51 MB en NPU y libera por completo CPU y GPU para el resto del pipeline (por ejemplo, un OCR grande o un LLM local).
- Clasificación de calidad de escaneos: la cabeza `quality` (F1 0,9915 en FP32) permite descartar digitalizaciones defectuosas antes de almacenar o procesar.
- Corrección de orientación previa a OCR: clasificación de rotación en 4 clases con ~89 % de exactitud en CPU/NPU.
- Triaje en archivos históricos: distinguir manuscrito frente a texto impreso y detectar diagramas para derivar a transcripción humana o automática.
- Control de flujos documentales en tiempo real: 267 páginas/s en CPU INT8 y 202 páginas/s en NPU son suficientes para ingesta masiva de miles de páginas por minuto.

## Benchmarks y rendimiento

Resultados medidos en AMD Ryzen AI 5 340 (XDNA 2 AIE2P), Windows ML 2.1000.81.0, n_test = 293:

| Backend | Tamano | p50 (ms) | Paginas/s | Prim F1 (8/8) | Layout Acc | ECE | Orient Acc | Quality F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU_FP32 | 8,58 MB | 6,329 | 158,0 | 0,9194 | 89,76 % | 0,0224 | 89,08 % | 0,9915 |
| CPU_INT8_U8S8 | 2,51 MB | 3,740 | 267,4 | 0,9153 | 89,08 % | 0,0398 | 88,40 % | 0,9274 |
| RADEON_840M_DML_FP32 | 8,58 MB | 13,074 | 76,5 | 0,9194 | 89,76 % | 0,0224 | 89,08 % | 0,9915 |
| XDNA2_NPU_U8S8 | 2,51 MB | 4,938 | 202,5 | 0,9165 | 89,08 % | 0,0400 | 88,40 % | 0,9432 |

F1 por primitiva en XDNA2_NPU_U8S8 (n = 293): printed_text 0,9835; handwriting 0,9677; chart_plot 0,9744; diagram_flowchart 0,9890; symbol_math 0,9333; badge_emblem_seal 0,9725; table_grid 0,8353; photo_illustration 0,6765.

Prueba de estrés OOD (n = 60, inclinación ±6,5°, sombras irregulares, JPEG q=32-55): printed_text 0,974; badge_emblem_seal 0,850; photo_illustration 0,808; chart_plot 0,710 (AP 0,973); table_grid 0,667; layout_acc 76,7 %; ECE 0,187.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma estricta; el modelo ocupa 2,51 MB en INT8 y 8,58 MB en FP32, por lo que cabe en cualquier dispositivo, incluso en memoria de NPU dedicada.
- GPU recomendadas: cualquiera con DirectML (Radeon integrada probada: Radeon 840M), aunque la GPU no es necesaria.
- Cabe en GPU consumer: sí, sobradamente; incluso en CPU o NPU integrada.
- Opciones de despliegue: Windows ML 2.1000.81.0 (usado en los benchmarks), runtime ONNX; NPU AMD XDNA 2 mediante el stack Ryzen AI; CPU con ONNX Runtime; GPU con DirectML.
- Latencia y throughput medidos: 3,74 ms/página (267,4 páginas/s) en CPU INT8, 4,94 ms/página (202,5 páginas/s) en NPU XDNA 2, 6,33 ms/página (158 páginas/s) en CPU FP32. La NPU es ligeramente más lenta que la CPU en batch 1 por el overhead de despacho, pero libera por completo CPU y GPU.
- No se recomienda ninguna configuración con per_channel=False para MobileNetV2 (colapso de precisión documentado).

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. Como referencia estructural, el propio MobileNetV2 de partida (2,25 M de parámetros) y clasificadores de documentos como LayoutLM, Donut o modelos de DocLayNet no están comparados numéricamente en la model card.

| Modelo | Parametros | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| BoiCa-v2-npu | 2,25 M | 1×3×384×384 | Apache-2.0 | ONNX en Hugging Face |
| MobileNetV2 base | 2,25 M | variable | Apache-2.0 | disponible y ampliamente usado |
| Modelos de layout documental (LayoutLM, Donut) | no disponible en esta ficha | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los gráficos, sellos/emblemas/QR, páginas en blanco y la mitad de los diagramas son datos sintéticos; en documentos fotografiados reales aparece un desplazamiento de calibración (ECE sube de 0,040 a 0,187 en la prueba OOD).
- Solo soporta inglés en la v2; el soporte vietnamita/bilingüe está planificado para versiones posteriores.
- La primitiva `photo_illustration` es la más débil: F1 0,6765 en validación y 0,808 en OOD; `table_grid` cae a 0,667 en OOD.
- El modelo es un clasificador, no un OCR: no extrae texto ni contiene un LLM, por lo que no responde a instrucciones ni genera contenido.
- En batch 1, la NPU tiene mayor latencia (4,94 ms) que la CPU INT8 (3,74 ms) por el overhead de despacho; el beneficio de la NPU es liberar CPU y GPU.
- Requiere cuantización `per_channel=True`; usar `per_channel=False` reduce drásticamente la precisión de layout.
- Licencia Apache-2.0 permite uso comercial con obligación de atribución y conservación del aviso de licencia.
- No se han publicado métricas para tamaños de lote mayores ni para otras plataformas distintas de Ryzen AI / Windows ML.

## Enlaces

- Hugging Face: https://huggingface.co/ngocchau-ai/BoiCa-v2-npu
- Repositorio GitHub (código, sniffer Layer-0 y DecisionCore Layer-2): https://github.com/ngocchau-ai/BoiCa
- Datasets citados: docling-project/DocLayNet-v1.1, katanaml-org/invoices-donut-data-v1, Teklia/IAM-line, linxy/LaTeX_OCR, lmms-lab/ai2d (disponibles en Hugging Face).
