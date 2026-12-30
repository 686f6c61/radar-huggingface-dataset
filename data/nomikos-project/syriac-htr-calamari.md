# nomikos-project/syriac-htr-calamari

## Resumen

syriac-htr-calamari es un modelo de reconocimiento de texto manuscrito (HTR) especializado en siríaco occidental (escritura Serto), desarrollado por el proyecto nomikos-project (BibOCR). Su tarea es transcribir líneas manuscritas ya segmentadas a texto Unicode, un problema de nicho para el que existen muy pocos modelos públicos y que resulta crítico para proyectos de digitalización de manuscritos y filología computacional.

La versión actual, v2 (publicada el 29 de diciembre de 2026), sustituye el checkpoint v1 y cambia el encoder por bloques ResNet con BatchNorm (variante slim), seguido de dos LSTM bidireccionales de 200 unidades con CTC. El modelo tiene 2,68 millones de parámetros y un tamaño de repositorio de aproximadamente 0,1 GB, por lo que es extremadamente ligero y desplegable en CPU.

Su relevancia inmediata radica en la corrección del orden de las etiquetas CTC (display order frente a logical order), que redujo el CER de 0,0899 a 0,0712 en el split de test actual. No es un modelo de lenguaje generativo: es un transcriber CTC puro de imagen de línea a texto, por lo que no soporta diálogo, código ni razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ResNet slim (stem conv 3x3 + 3 basic blocks, anchos 40/60/80, adaptador 1x1 a 60) + 2 LSTM bidireccionales de 200 unidades con dropout 0,3 y cabezal CTC |
| Parametros totales | 2,68 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada: imagen de línea con altura fija de 48 px y ancho dinámico; salida: secuencia CTC de caracteres, alfabeto de 43 símbolos) |
| Tipos de cuantizacion | No disponible (exportación ONNX float32, opset 17) |
| Idiomas soportados | Siríaco occidental (Serto), código `syr` |
| Licencia | No disponible |
| Formato de pesos | PyTorch `best.pt` en main (v1) y rama `v2` (v2); ONNX `best.onnx` con ancho dinámico `(1, time, 48, 1)` float32 |

## Arquitectura y entrenamiento

El modelo es un recognizer de línea clásico de la familia Calamari/BibOCR: un encoder convolucional seguido de una secuencia bidireccional y una capa CTC. En v2 el encoder incorpora bloques residuales básicos con BatchNorm y anchos reducidos (40/60/80 con adaptador 1x1 a 60); encima va una pila de dos LSTM bidireccionales de 200 unidades con dropout 0,3, y la salida es una distribución CTC sobre 43 símbolos (incluido el blank). La entrada debe ser una imagen de línea de altura 48 píxeles, normalizada por centro de tinta («center normalization», dewarping por centroide de columna), que es obligatoria en inferencia: sin ella el rendimiento degrada decenas de puntos de CER.

El entrenamiento de v2 es de una sola etapa, desde cero, sobre el split de finetuning de siríaco occidental: 2.018 líneas de entrenamiento, 280 de validación y 280 de test, procedentes de MS Jerusalem, Saint Mark's Monastery 36. Se usó batch 16, semilla 1, tasa de aprendizaje 1e-4 con 9 % de warmup, weight decay 0,01, EMA 0,99, hasta 100 épocas con parada temprana (paciencia 20) sobre CER de validación; el mejor CER de validación fue 0,0742 en la época 65. Se entrenó el 29 de diciembre de 2026 en una sola RTX A6000. Los datos se aumentaron con cinco copias por línea (dos fáciles, dos medias y una dura) más el original. La corrección clave respecto al checkpoint v2 anterior fue convertir los objetivos CTC a display order antes del entrenamiento (y reconvertir las predicciones a logical order), como hacen kraken y Calamari.

## Capacidades

- Transcripción de líneas manuscritas en siríaco occidental (Serto) a texto Unicode.
- Reconocimiento óptico de caracteres (OCR) sobre recortes de línea ya segmentados.
- Exportación a ONNX con ancho dinámico y metadatos (`charset`, `line_height`, `blank_index`, `text_order`), con decodificación CTC greedy que reproduce el resultado de PyTorch.
- Ejecución en CPU (CER 0,0707 en CPU con una línea por llamada, frente a 0,0701 en el evaluador PyTorch).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto libre.
- No es multilingüe: solo `syr` (y exclusivamente la variante occidental en v2; el siríaco oriental tiene su propio repositorio, east-syriac-htr-calamari).
- No procesa páginas completas ni folios sin segmentar: la entrada debe ser una imagen de línea.

## Casos de uso

- Digitalización de manuscritos siríacos: transcripción en lote de líneas previamente segmentadas por un detector de layout (por ejemplo, kraken o un detector propio), alimentando el modelo línea a línea y convirtiendo la salida a logical order antes de almacenarla.
- HTR con experto en el bucle (expert-in-the-loop): el modelo propone transcripciones de línea con CER ~0,07 y un filólogo revisa y corrige, reduciendo el esfuerzo manual frente a transcribir desde cero.
- Edición crítica y filología: generación de borradores de aparato crítico y búsqueda de variantes léxicas sobre corpus siríacos digitalizados, dado que la salida es Unicode y se puede indexar directamente.
- Integración en pipelines de investigación: el export ONNX con ancho dinámico permite incrustar el reconocedor en scripts Python o servicios ligeros, con una sola llamada por línea y sin GPU.
- Extracción de datos para entrenamiento de modelos mayores: producción de corpus paralelos imagen-texto para ajustar modelos de visión-lenguaje sobre escritura Serto.
- Museos y archivos con infraestructura limitada: el peso de 2,68 M de parámetros y 0,1 GB de repositorio permite desplegar en servidores modestos o máquinas sin GPU, procesando lotes de líneas en CPU.
- Control de calidad de digitalizaciones: uso del CER por línea como filtro para marcar las líneas de baja confianza y priorizar su revisión humana.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros, `verified: false`). Evaluación sobre el split de test de 280 líneas y 4.184 caracteres, comparando texto en logical order.

| Metrica | Valor (v2) | Nota |
|---|---|---|
| Test CER (v2) | 0,0712 | 7,12 % de error por carácter |
| Test WER (v2) | 0,2915 | 29,15 % de error por palabra |
| Exact match (v2) | 0,3893 | 38,93 % de líneas exactas |

Datos adicionales del informe del autor: CER 0,0707 en ONNX sobre CPU (greedy CTC + conversión a logical order) y CER 0,0701 en el evaluador PyTorch. El checkpoint v2 anterior (antes de corregir el orden de etiquetas) obtenía CER 0,0899. El v1 (checkpoint antiguo, en `main`) obtuvo CER 0,21, WER 0,577 y exact match 0,245 sobre el split mixto retirado (siríaco oriental y occidental), no comparable directamente con v2. No hay comparaciones con kraken ni otros sistemas en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación; con 2,68 M de parámetros, el modelo cabe holgadamente en cualquier GPU consumer (incluso menos de 1 GB) y funciona en CPU.
- GPU recomendadas: el autor entrenó en una RTX A6000; para inferencia basta cualquier GPU moderna (RTX 4090, RTX A100, H100) o incluso CPU.
- Cabe en GPU consumer: sí, en cualquier modelo con unos pocos cientos de MB libres (GTX 1660, RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: ONNX Runtime (formato `best.onnx`, opset 17, ancho dinámico) y el repositorio de entrenamiento `kkkamur07/nomikos` (rama `main`, commit `cd6b0082` o posterior) mediante `python -m src.evaluate.bibocr data=finetuning/west_syriac evaluation.checkpoint=best.pt`. No se documentan vLLM, Ollama, TGI ni llama.cpp (no son aplicables a este modelo).
- Latencia y throughput: no disponibles. El autor indica una línea por llamada en CPU para la evaluación ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | CER en siríaco occidental | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| syriac-htr-calamari v2 | 2,68 M | Línea de altura 48 px, ancho dinámico | 0,0712 (test propio) | No disponible | Hugging Face (rama `v2`) |
| east-syriac-htr-calamari | No disponible | Línea (script siríaco orienta) | No disponible | No disponible | Hugging Face (mismo autor) |
| kraken (modelos HTR genéricos) | No disponible | Línea | No disponible | No disponible | Repositorio kraken / Zenodo (no verificado en esta ficha) |
| Calamari (base) | No disponible | Línea | No disponible | No disponible | Repositorio Calamari (no verificado en esta ficha) |

No hay datos comparativos publicados en la información disponible que permitan contrastar CER de este checkpoint con kraken o Calamari sobre el mismo conjunto de test siríaco. La comparación con v1 del propio repositorio no es válida porque el split cambió.

## Limitaciones y advertencias

- Sesgos: no disponible información sobre sesgos; el dataset es muy pequeño (2.018 líneas de un solo manuscrito y monasterio), lo que probablemente limita la generalización a otras manos, épocas o estilos de Serto.
- Riesgo de alucinación: mínimo en el sentido generativo (es CTC sobre alfabeto cerrado), pero puede producir sustituciones, omisiones y errores de alineación en líneas de baja legibilidad (WER 29,15 %).
- Contexto y dominio: v2 cubre solo siríaco occidental (Serto); no transcribe siríaco oriental, otras escrituras ni páginas completas o folios sin segmentar. La salida está en display order y debe convertirse a logical order (por ejemplo, con `bidi.algorithm.get_display` o `textorder.py::to_logical_order`); sin esa conversión el texto sale invertido y el CER sube a ~80 %.
- `best.pt` en `main` sigue siendo el checkpoint v1 por compatibilidad; hay que cargar explícitamente `revision="v2"` o `hf://nomikos-project/syriac-htr-calamari@v2` para usar v2.
- La normalización por centro («center normalization») es obligatoria en inferencia; sin ella el CER degrada decenas de puntos.
- Licencia: no disponible. Antes de uso comercial o de redistribución es imprescindible verificar la licencia en el repositorio; su ausencia constituye un riesgo legal para producción.
- El checkpoint v2 se entrenó desde cero en un split reducido; el autor indica que un variante preentrenado en dos etapas lo sustituirá cuando termine su reentrenamiento con el orden corregido.
- Procesa una línea por llamada en el export ONNX evaluado; no se documentan mecanismos de paralelización o batching.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nomikos-project/syriac-htr-calamari
- Rama v2: https://huggingface.co/nomikos-project/syriac-htr-calamari/tree/v2
- Rama v1 archivada: https://huggingface.co/nomikos-project/syriac-htr-calamari/tree/v1-archived
- Repositorio de entrenamiento (nomikos): https://github.com/kkkamur07/nomikos
- Modelo de siríaco oriental (mismo autor): https://huggingface.co/nomikos-project/east-syriac-htr-calamari
- Perfil del autor: https://huggingface.co/nomikos-project
