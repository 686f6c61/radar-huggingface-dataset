# XiajieGuo/vyutpatti-tangut-cursive-ocr

## Resumen

Vyutpatti-Tangut-OCR v3.0 es una suite de OCR especializada en filología tangut (escritura xixia, bloque Unicode 16.0), manuscritos históricos de Khara-Khoto y tablas interlineales academicas del CASS (metodo de cuatro lineas y tablas de dharani de tres lineas). La desarrolla el autor XiajieGuo dentro del proyecto Vyutpatti como una pila de modelos neuronales entrenados desde cero ("clean-room") y exportados a ONNX INT8, con un tamano total de aproximadamente 64,5 MB y ejecucion en CPU sin dependencia de PyTorch.

La suite combina cuatro componentes: un reconocedor de glifos individuales (ConvNeXt con atencion a radicales y ArcFace), un reconocedor de lineas SVTR-CTC unificado para siete modalidades filologicas (tangut, han clasico y moderno, IPA de Gong/Sofronov, codigos de rima de Sofronov, IAST sanscrito y glosas de Leipzig), un modelo de lenguaje enmascarado bidireccional para rescoring, y un motor geometrico de segmentacion y tablas. Opcionalmente se puede anadir un VLM de 3B en GPU ("XiajieGuo/vyutpatti-tangut-vlm-ocr-3b") para correccion en folios muy degradados.

Es relevante porque cubre un nicho practico poco atendido: digitalizacion de corpus tangut impresos y manuscritos con notacion filologica normalizada, con licencia MIT, despliegue ligero (~0,14 s de carga en CPU) y pipelines de exportacion a glosas de Leipzig, LaTeX (expex, gb4e) y HTML de auditoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pila híbrida: ConvNeXt con atención a radicales + ArcFace (glifos), SVTR-CTC (líneas), transformer enmascarado bidireccional de 4 capas + 5-grama Kneser-Ney (BiLM), y cabezales geométricos OpenCV para tablas |
| Parametros totales | No disponible (pesos totales ~64,5 MB en INT8 ONNX; el detalle por componente es Glyph 28,3 MB, Line 19,5 MB, BiLM 8,7 MB, clasificadores 8,0 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesamiento por línea o celda; la BiLM opera a nivel de secuencia de glifos) |
| Tipos de cuantizacion | INT8 (ONNX); el 5-grama y el léxico se distribuyen en NPZ/JSON |
| Idiomas soportados | Tangut (txg), chino (zh), sánscrito (sa), inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8), NPZ y JSON |
| Biblioteca de inferencia | ONNX Runtime (sin PyTorch) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La pila se organiza en cinco etapas. Primero, un motor de layout y tablas ("layout_v3.py", "cass_grid.py") segmenta páginas verticales (derecha a izquierda) o horizontales, reconoce rejillas con borde, de tres líneas o sin borde, y aplica extracción de tinta con iluminación local adaptativa para papel envejecido. Después, "Vyutpatti-Glyph-v3.1" (28,3 MB INT8) clasifica glifos individuales con una ConvNeXt sensible a radicales y ArcFace: cubre los 6.176 caracteres tangut de Unicode 16.0, 402 componentes IDS y un embedding de 512 dimensiones. Se entrenó con tipografías modernas e históricas (Wenhai, Yinchuan, Noto, N4694), muestras cursivas públicas de BabelStone y recortes de manuscritos de Khara-Khoto.

El tercer componente, "Vyutpatti-Line-v3" (19,5 MB INT8), es un reconocedor SVTR-CTC unificado de 11.867 tokens para siete modalidades (tangut horizontal y vertical, han clásico y moderno, IPA de Gong/Sofronov regular y cursiva, códigos de rima de Sofronov, IAST sánscrito regular y cursiva y glosas de Leipzig), con decodificación CTC por haz de prefijos restringida al tipo de escritura para evitar alucinaciones cruzadas. El cuarto, "Vyutpatti-BiLM-v3" (6,2 MB transformer enmascarado más 2,5 MB de 5-grama), hace rescoring cloze bidireccional y restaura lagunas ("□") en modo restore. La quinta etapa, "cass_phonology.py" y "cass_table_ocr.py", verifica conjuntamente tangut, IPA, rima y glosa, agrupa celdas con colspan y cose estrofas entre páginas. El número de tokens de entrenamiento, la composición exacta del dataset y si hubo RLHF/DPO no están disponibles en la información proporcionada.

## Capacidades

- Reconocimiento de glifos tangut en los 6.176 caracteres de Unicode 16.0, con logits de componentes IDS.
- Reconocimiento de líneas en siete modalidades filológicas: tangut (horizontal y vertical), han clásico y moderno, IPA de Gong y Sofronov (redonda y cursiva), códigos de rima de Sofronov, IAST sánscrito (redonda y cursiva) y etiquetas morfológicas de Leipzig.
- Segmentación automática de páginas y extracción de tinta adaptativa para papel envejecido.
- Análisis de tablas interlineales del CASS: con borde, de tres líneas y sin borde.
- Rescoring bidireccional de glifos y restauración de lagunas en manuscritos históricos.
- Verificación fonológica cruzada entre filas (tangut, IPA, rima y glosa) con preservación de variantes legítimas.
- Exportación a glosas de Leipzig, LaTeX (expex y gb4e), JSON estructurado y HTML de auditoría semáforo (rojo, amarillo, verde).
- Capacidad multiescritura con restricción por escritura para reducir confusiones entre alfabetos.
- Corrección opcional con un VLM de 3B en GPU (tier 2) para folios muy dañados.
- No incluye tool calling, agentes ni generación de texto libre.

## Casos de uso

- Digitalización de fondos tangut impresos: el clasificador de glifos cubre los 6.176 caracteres Unicode con precisión casi perfecta en impresos limpios, de modo que un catálogo de biblioteca puede volcarse a texto codificado sin revisión manual en tipografías conocidas.
- Edición de manuscritos de Khara-Khoto: el BiLM bidireccional aporta ganancias de más de 10 puntos de Top-1 en materiales reales, reduciendo el trabajo de transcripción de filólogos en folios degradados.
- Preparación de ediciones académicas del CASS: el parser de tablas reconoce rejillas interlineales y exporta directamente a LaTeX expex o gb4e, por lo que un editor puede regenerar láminas y glosas sin transcripción intermedia.
- Construcción de corpus paralelos tangut–sánscrito–chino: la verificación conjunta de IPA, rima y glosa mantiene alineadas las filas y marca las variantes para revisión humana.
- Control de calidad de digitalizaciones: el HTML de auditoría semáforo permite a un equipo priorizar las celdas dudosas y auditar un lote completo en lugar de revisar página a página.
- Restauración de lagunas textuales: el modo restore predice caracteres perdidos ("□") en pasajes dañados, útil para propuestas de reconstrucción en trabajos filológicos.
- Despliegue en entornos sin GPU: la pila completa (64,5 MB) carga en 0,14 s en CPU, así que puede integrarse en portátiles de investigadores o en servicios modestos de bibliotecas.
- OCR de material mixto tangut–chino–sánscrito: el reconocedor de líneas de siete modalidades evita mantener pipelines separados por tipo de texto en manuscritos bilingües o trilingües.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| Tangut impreso limpio (Noto Serif, Yinchuan, N4694; 6.176 caracteres) | Top-1 | 99,2 % – 100,0 % |
| Simulación de xilografía muy degradada (2.000 glifos) | Top-1 | 100,00 % |
| Cursiva BabelStone no vista (71 glifos) | Top-1 / Top-5 | 53,52 % / 67,61 % |
| Khara-Khoto "Tang. 5116" a ciegas (848 glifos reales, INT8 en CPU, salida visual bruta) | Top-1 / Top-5 / Top-24 | 51,77 % / 71,34 % / 86,20 % |
| Ganancia del rescoring BiLM-v3 ("Tang. 5116" / "Tang. 2892", 2,5–3,6 s en CPU) | Mejora de Top-1 | +10,85 pts / +14,11 pts |
| Línea unificada de siete modalidades (validación, 4 fuentes tangut, 4 han, 26 latinas/IPA/IAST) | CER / coincidencia exacta de línea | 4,87 % / 86,33 % |
| Velocidad del reconocedor de líneas en CPU | Por línea o celda | 8–32 ms |
| Carga en frío de la pila completa en CPU (Apple Silicon o x86) | Tiempo | 0,14 s |

## Requisitos de hardware

- Inferencia en CPU: pila completa de ~64,5 MB en ONNX INT8, sin PyTorch, con carga en frío de 0,14 s.
- VRAM: no aplica para la pila base; no disponible la estimación para el VLM opcional de 3B.
- GPU: la pila base no necesita GPU; el componente opcional "XiajieGuo/vyutpatti-tangut-vlm-ocr-3b" se ofrece como tier 2 en GPU, sin requisitos concretos publicados.
- Cabe en cualquier equipo con CPU: portátiles Apple Silicon y x86.
- Despliegue: paquete Python "vyutpatti-tangut-ocr" sobre ONNX Runtime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 8–32 ms por línea o celda en CPU; el rescoring BiLM tarda entre 2,5 y 3,6 s por documento en CPU.
- Almacenamiento: ~0,1 GB para el repositorio; los pesos se guardan en "~/.vyutpatti-ocr".

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura tangut | Licencia | Ejecución | Notas |
|---|---|---|---|---|---|
| Vyutpatti-Tangut-OCR v3.0 | OCR especializado multi-etapa (ONNX INT8) | 6.176 caracteres Unicode 16.0 + 402 IDS | MIT | CPU, 64,5 MB | Tablas CASS, exportación a Leipzig y LaTeX, BiLM de rescoring |
| Vyutpatti-Tangut-VLM-OCR-3B | VLM opcional para corrección | No disponible | No disponible | GPU recomendada | Mismo autor, tier 2 para folios muy dañados |
| OCR genéricos (Tesseract, PaddleOCR) | OCR de propósito general | No disponible | Variable | CPU/GPU | No incluyen notación filológica ni tangut por defecto |

No hay datos de benchmarks comparativos con otros modelos de OCR tangut en la información disponible.

## Limitaciones y advertencias

- Precisión limitada en material real: en "Tang. 5116" a ciegas el Top-1 bruto es del 51,77 %, por lo que hace falta revisión humana o el rescoring BiLM para uso filológico serio.
- Cursiva: en la prueba BabelStone no vista el Top-1 cae al 53,52 %, así que los manuscritos cursivos siguen siendo el punto débil.
- Dependencia de la tipografía: los resultados casi perfectos se obtienen en fuentes de entrenamiento; sobre tipografías desconocidas la precisión puede degradarse, pese a los resultados cero-shot verificados en algunas fuentes concretas (Times New Roman, Arial Unicode, TangutYinchuan, Songti).
- Alcance restringido: no es un modelo generativo ni un asistente; solo reconoce imagen a texto y no admite tool calling ni agentes.
- Idiomas: cubre txg, zh, sa y en; el resto de escrituras no está soportado.
- Licencia MIT: permite uso comercial sin restricciones documentadas, pero conviene citar el proyecto en publicaciones.
- Repositorio muy reciente y sin tracción (0 descargas, 0 likes en la fecha de consulta), con lo que no hay evidencia de uso en producción.
- El VLM opcional de 3B tiene requisitos de GPU y licencia propios no detallados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/XiajieGuo/vyutpatti-tangut-cursive-ocr
- Modelo relacionado en la model card: https://huggingface.co/XiajieGuo/vyutpatti-tangut-ocr
- VLM opcional tier 2: https://huggingface.co/XiajieGuo/vyutpatti-tangut-vlm-ocr-3b
- Paquete Python: vyutpatti-tangut-ocr (instalable con pip; repositorio no disponible en la información proporcionada)
