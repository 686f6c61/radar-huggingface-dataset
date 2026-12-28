# XiajieGuo/vyutpatti-tangut-ocr

## Resumen
Vyutpatti-Tangut-OCR v4.3 es una suite de OCR histórico y filológico desarrollada por XiajieGuo (proyecto Vyutpatti), diseñada específicamente para tangut (西夏文), escritura logo-silábica del siglo XII, y para materiales relacionados como manuscritos de Khara-Khoto, ediciones bilingües tangut-han y tablas interlineales académicas. El paquete combina modelos neuronales propios entrenados desde cero y exportados a ONNX INT8 para ejecución en CPU pura, con modelos opcionales de visión-lenguaje en GPU.

El sistema cubre tres etapas: segmentación de página y tablas, reconocimiento de líneas con dos ramas (documentos históricos y monografías modernas) y verificación/reescorado de glifos con modelos de lenguaje n-grama y transformer enmascarado. La relevancia actual reside en que cubre una tarea sin alternativas comerciales o abiertas comparables: la digitalización de corpus tangut de investigación con precisión reportada en benchmark propio y sin dependencia de PyTorch en la ruta principal.

El despliegue principal ocupa unos 0,5 GB en el repositorio y se compone de modelos ONNX de entre 14,9 MB y 73,5 MB por componente, con una opción GPU de 7B parámetros para páginas completas.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Suite híbrida: segmentación de layout, SVTR-CTC para líneas, ConvNeXt + ArcFace para glifos, BiLSTM+Transformer para líneas históricas y transformer enmascarado de 6 capas para reescorado; opcional VLM de 7B en GPU |
| Parámetros totales | No disponible en la información proporcionada (la suite CPU suma 220,5 MB en INT8; el VLM opcional tiene 7B) |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 ONNX en todos los componentes CPU |
| Idiomas soportados | Tangut (txg), chino (zh) y inglés (en); además escrituras secundarias en la rama de monografías: IPA Gong/Sofronov, rima tangut, IAST y Leipzig |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
El pipeline v4.3 encadena cuatro bloques. Primero, un motor de layout con corrección de inclinación de ±6 grados, segmentación vertical (derecha a izquierda) y horizontal (arriba a abajo), supresión de reglas de marco y análisis de tablas interlineales CASS. Segundo, dos ramas de reconocimiento de líneas: `Vyutpatti-Line-Historical-V-v4.3`, de 48,7 MB en INT8 ONNX, con entrada a 96 píxeles, stride 4 y arquitectura de tres tiras BiLSTM+Transformer, orientada a bloques xilográficos y manuscritos; y `Vyutpatti-Line-v3.3`, de 19,5 MB, con SVTR-CTC unificado para siete modalidades en PDF modernos. Tercero, verificación de glifos individuales con dos modelos ConvNeXt + ArcFace: `Glyph-v4.2` (73,5 MB, 6.176 caracteres tangut y 402 IDS) y `HanGlyph-v4.3` (36,8 MB, 10.500 caracteres han tradicionales, simplificados y xilográficos), con rescate cruzado tangut-han y ensamblado morfológico de tres vistas para glifos de baja confianza. Cuarto, reescorado contextual dual con `BiLM-v4` (14,9 MB, transformer enmascarado de 6 capas, PPL 35,07, restauración de lagunas con el marcador `□`) y un modelo n-grama de chino clásico de 5-gramas de 7,15 MB.

Los datos de entrenamiento reportados incluyen 12.800 glifos tangut reales de xilografía del siglo XII para `Glyph-v4.2`, y 55.152 glifos han reales del Tripitaka MTHv2 junto a seis fuentes CJK para `HanGlyph-v4.3`. La rama histórica se calentó desde v4.2 sobre NVIDIA A100 con un 32% de entradas bilingües cortas de 1 a 5 caracteres, un 28% de manuscritos con deriva ondulante orgánica y un 0,00% de falsos positivos en bordes (0 de 200). La rama de líneas v3.3 se entrenó sobre PDF reales en siete modalidades. No se informa de RLHF ni DPO; el ajuste es supervisado y por datos sintéticos o aumentados. El modelo `DocVLM-7B-v3` emplea inyección experta de tangut y un ciclo de aprendizaje activo.

## Capacidades
- Reconocimiento de texto tangut en xilografía, manuscritos a pincel y ediciones académicas bilingües.
- Reconocimiento simultáneo de caracteres han (tradicionales, simplificados y xilográficos) con rescate cruzado entre escrituras.
- Reconocimiento de transcripciones especializadas: IPA Gong/Sofronov, rima tangut, IAST y notación Leipzig en monografías modernas.
- Restauración de lagunas y reescorado contextual mediante modelo de lenguaje tangut y 5-gramas de han clásico.
- Análisis automático de tablas interlineales CASS (métodos de cuatro líneas y tablas trilingües de dharani).
- Auto-corrección de inclinación y layout de página.
- Exportación independiente a XeLaTeX.
- Ciclo de aprendizaje activo para mejora iterativa del corpus.
- Integración opcional con VLM de página completa (`DocVLM-7B-v3`) y corrector de líneas de 3B para GPU.
- No se informa de tool calling, function calling ni modo de razonamiento explícito.

## Casos de uso
- Digitalización de manuscritos de Khara-Khoto: el pipeline acepta escaneos con inclinación de hasta ±6 grados y separa líneas verticales u horizontales automáticamente, lo que permite procesar lotes de documentos sin preprocesado manual.
- Edición de tablas interlineales académicas: el analizador CASS extrae pares tangut-han y transcripciones de cuatro líneas o trilingües de dharani, útil para investigadores que preparan ediciones críticas.
- Construcción de corpus filológicos: la combinación de verificación de glifos con `Glyph-v4.2` y `HanGlyph-v4.3` reduce errores de confusión entre escrituras, algo crítico en corpus tangut donde la variante gráfica es informativa.
- Corrección de transcripciones existentes: el `BiLM-v4` con restauración de lagunas permite reescorar salidas de OCR y rellenar caracteres perdidos en bloques dañados.
- Despliegue en servidores sin GPU: los 220,5 MB de modelo ONNX INT8 arrancan en 0,26 s y funcionan solo con CPU, adecuado para archivos o bibliotecas que no disponen de aceleración hardware.
- Integración en pipelines de publicación: la exportación a XeLaTeX permite pasar directamente de OCR a documento tipografiado para monografías o catálogos de colección.
- Procesamiento de monografías modernas con notación lingüística: la rama `Line-v3.3` reconoce IPA, IAST y notación Leipzig, útil para corpus de investigación contemporáneos.
- Búsqueda y recuperación en catálogos: la salida estructurada por línea y por tabla facilita indexar catálogos de colecciones tangut.

## Benchmarks y rendimiento
Los resultados reportados en la model card corresponden a benchmarks y conjuntos internos o de validación del propio proyecto.

| Benchmark / conjunto | Métrica | Resultado |
|---|---|---|
| `HanGlyph-v4.3` sobre 2.500 glifos han reales MTHv2 (held-out) | Top-1 / Top-5 / Top-16 | 98,64% / 99,44% / 99,56% |
| `FlagRain/TangutOCR-Bench`, cascada de 3 etapas, tangut vertical | Macro / Micro | 86,98% / 87,22% |
| `FlagRain/TangutOCR-Bench`, han | Micro | 68,41% |
| `FlagRain/TangutOCR-Bench`, global | CER / coincidencia exacta de línea | 15,71% / 38,19% |
| `luo_preface` | Precisión / CER | 93,95% / 6,45% |
| `jinglu` | Precisión / CER | 93,36% / 6,94% |
| `luo_glossary` | Tangut / Han / exacta | 87,62% / 72,09% / 63,75% |
| `zzz_wb` | Tangut / Han / exacta | 88,24% / 58,97% / 56,25% |
| `zzz_typeset` | Tangut / Han | 100,0% / 69,67% |
| `suijin741` (manuscrito) | Precisión | 70,60% (+53,53 puntos frente a v3.3) |
| `BiLM-v4` | Perplejidad | 35,07 |

Las mejoras declaradas frente a v3.3 son de +44,59 puntos en macro tangut vertical, +28,57 puntos en han micro y una reducción de CER de 40,37 puntos. No se publican comparaciones con modelos externos.

## Requisitos de hardware
- Ruta principal CPU: 220,5 MB de modelos ONNX INT8; carga en frío de 0,26 s; no requiere PyTorch.
- Memoria RAM: no se especifica cifra concreta; el tamaño de pesos (0,5 GB de repositorio, 220,5 MB de pesos activos) permite ejecución en equipos de escritorio convencionales.
- GPU opcional para `DocVLM-7B-v3`: se entrenó en NVIDIA A100; no se detalla la VRAM mínima de inferencia. Un modelo de 7B en cuantización de 16 bits requiere aproximadamente 14-16 GB de VRAM como referencia general, aunque no está confirmado por el autor.
- GPU opcional para el corrector de líneas de 3B: no se especifica VRAM.
- Cabe en GPU de consumo en el caso de los modelos ONNX, que corren en CPU; el VLM opcional probablemente requiere GPU de gama alta o cuantización, dato no disponible.
- Opciones de despliegue: runtime ONNX en Python 3.10+ para la ruta CPU; despliegue con GPU para los modelos VLM, sin framework especificado en la información disponible.
- Latencia y throughput: no disponibles, salvo el tiempo de carga en frío de 0,26 s para la suite CPU.

## Comparativa con modelos similares

| Modelo | Enfoque | Escrituras | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vyutpatti-Tangut-OCR v4.3 | OCR especializado en tangut y han histórico, pipeline de 3 etapas en CPU | Tangut, han, IPA, IAST, rima, Leipzig | MIT | Hugging Face, ONNX |
| PaddleOCR / Tesseract | OCR genérico de texto moderno | Múltiples escrituras modernas; tangut no soportado | Apache 2.0 / Apache 2.0 | Amplia |
| DocVLM genéricos (7B) | VLM de documentos sin especialización tangut | Chino e inglés mayoritarios | Variable | Hugging Face |
| Vyutpatti-Tangut-DocVLM-7B-v3 | Componente opcional del mismo autor para páginas completas | Tangut y han | No disponble en la información proporcionada | Hugging Face |

No se conocen modelos abiertos directamente comparables para OCR de tangut; la comparación con OCR genéricos no es equitativa porque estos no cubren la escritura. Los datos de rendimiento de alternativas no están disponibles en la información propuesta.

## Limitaciones y advertencias
- El benchmark de referencia (`FlagRain/TangutOCR-Bench`) parece ser interno o del propio ecosistema del autor; no se dispone de validación independiente.
- El CER de 15,71% y la coincidencia exacta de línea del 38,19% indican que la transcripción automática requiere revisión humana en producción, especialmente en han (68,41% micro).
- El conjunto de evaluación es pequeño y filológico; los resultados pueden no generalizar a otros estilos caligráficos, soportes o épocas.
- La ruta CPU está limitada a 220,5 MB de pesos, por lo que la precisión está acotada por la cuantización INT8 y por modelos de tamaño reducido.
- El idioma tangut es una escritura muerta sin hablantes nativos; los sesgos lingüísticos del modelo dependen de los corpus históricos empleados (Tripitaka, Khara-Khoto), lo que puede introducir sesgo temático hacia textos budistas y administrativos.
- Riesgo de confusión cruzada tangut-han en glifos de baja confianza, mitigado con rescate cruzado, pero no eliminado.
- La licencia MIT permite uso comercial, pero el conjunto de datos de entrenamiento puede tener condiciones propias del repositorio original (no detalladas).
- El VLM opcional de 7B y el corrector de 3B no tienen licencia explicitada en la información disponible.
- La documentación está mayoritariamente en chino tradicional e inglés; la comunidad hispanohablante encontrará menos recursos de soporte.

## Enlaces
- Repositorio principal: https://huggingface.co/XiajieGuo/vyutpatti-tangut-ocr
- Modelo VLM de página completa: https://huggingface.co/XiajieGuo/vyutpatti-tangut-docvlm-7b-v3
- Corrector de líneas VLM 3B: https://huggingface.co/XiajieGuo/vyutpatti-tangut-vlm-ocr-3b
- Benchmark de referencia: `FlagRain/TangutOCR-Bench` (mencionado en la model card; no se proporciona URL directa)
