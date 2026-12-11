# nomikos-project/syriac-htr-calamari

## Resumen

syriac-htr-calamari es un modelo de reconocimiento de texto manuscrito (HTR) especializado en siríaco occidental (West Syriac), desarrollado por el proyecto nomikos-project. No es un modelo de lenguaje generativo, sino un sistema de visión por computador para image-to-text que transcribe recortes de líneas de manuscritos siríacos ya segmentados. Resuelve un problema muy concreto: la digitalización de fondos manuscritos en escritura siríaca, un dominio con escasez de herramientas OCR/HTR de calidad.

La versión actual es la v2, publicada en la rama `v2` del repositorio, con un checkpoint `best.pt` en formato PyTorch y una exportación ONNX equivalente (`best.onnx`). La arquitectura es de tipo BibOCR: un encoder ResNet "slim" seguido de dos capas LSTM bidireccionales, con un total de 2,68 millones de parámetros. El modelo trabaja sobre imágenes de línea de altura 48 píxeles y requiere normalización de centrado (center normalization) en la inferencia.

Es relevante para investigadores en humanidades digitales y proyectos de preservación documental que necesiten transcribir manuscritos siríacos occidentales con un CER de aproximadamente 0,09 en el split de test, un resultado notable para un modelo de este tamaño. La v2 excluye el siríaco oriental, que quedó fuera de esta release a la espera de un modelo dedicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BibOCR: encoder ResNet slim (stem conv 3x3 + 3 bloques basicos, anchos 40/60/80, adaptador 1x1 a 60) + 2 LSTM bidireccionales (200, dropout 0.3) |
| Parametros totales | 2,68 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de imagen de linea de altura 48 px y ancho dinamico) |
| Tipos de cuantizacion | no disponible (exportacion ONNX en float32) |
| Idiomas soportados | siríaco occidental (syr) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`, `bibocr-pytorch-v1`) y ONNX (`best.onnx`, opset 17, entrada `(1, time, 48, 1)` float32) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura hibrida convolutional-recurrente tipica de los sistemas HTR: un encoder ResNet "slim" que extrae caracteristicas de la imagen de linea y dos capas LSTM bidireccionales que modelan la secuencia de caracteres, decodificada mediante CTC con un charset de 66 simbolos. La altura de linea es fija en 48 píxeles y el ancho es dinamico. Respecto a la v1, la v2 sustituye los dos bloques convolucionales simples por bloques basicos ResNet con BatchNorm, e incorpora la normalizacion de centrado (dewarping por columna segun el centro de tinta) como parte obligatoria del pipeline de inferencia.

El entrenamiento es en dos etapas: preentrenamiento sobre el corpus de siríaco occidental y posterior finetuning sobre el split de finetuning. Se uso batch size 16, semilla 1, aumento de datos (5 copias por linea: 2 faciles, 2 moderadas, 1 dificil), EMA 0.99 y parada temprana sobre el CER de validacion. El modelo se entreno sobre los splits reconstruidos en noviembre de 2026. La evaluacion se realizo con `src.evaluate.bibocr` sobre el split de test retenido de 258 lineas.

## Capacidades

- Transcripcion de texto manuscrito en siríaco occidental a partir de recortes de linea ya segmentados.
- Reconocimiento de escritura manuscrita (no impresa) sobre imagenes de linea con normalizacion de centrado.
- Exportacion ONNX con ancho dinamico para despliegue ligero.
- Integracion en pipelines de humanidades digitales mediante la libreria calamari y el repositorio de entrenamiento nomikos.
- No soporta vision general, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues mas alla del siríaco occidental.
- No realiza segmentacion de pagina ni deteccion de layout.

## Casos de uso

- Digitalizacion de manuscritos siríacos occidentales: el modelo transcribe lineas ya segmentadas de folios manuscritos, permitiendo convertir imagenes en texto editable para catalogos y ediciones criticas. Es adecuado por su CER de 0,0899 en test y su naturaleza especializada.
- HTR asistido por expertos (expert-in-the-loop): un filologo revisa y corrige las transcripciones generadas, reduciendo el tiempo de transcripcion manual. El modelo esta disenado explicitamente para este flujo.
- Construccion de corpus linguisticos: generacion de texto transcrito para estudios de linguistica siríaca y analisis de variantes ortograficas.
- Indexacion y busqueda en archivos digitales: transcripcion masiva de lineas para habilitar busqueda full-text sobre fondos manuscritos previamente solo disponibles como imagen.
- Investigacion en HTR de escrituras de bajo recurso: el modelo sirve como linea base y punto de partida para experimentos de reconocimiento en escrituras historicas con pocos datos.
- Despliegue en entornos con recursos limitados: con 2,68 M de parametros y exportacion ONNX, puede ejecutarse en CPU o GPU modestas dentro de pipelines de digitalizacion por lotes.
- Preprocesamiento para traduccion o analisis posterior: las transcripciones alimentan etapas posteriores de traduccion o analisis filologico del siríaco.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de 258 lineas (v2, solo siríaco occidental):

| Metrica | Valor (v2 test) |
|---|---|
| CER | 0,0899 |
| WER | 0,3593 |
| Exact match | 0,2907 |

Para referencia, la v1 (legacy, en `main`) obtuvo CER 0,21, WER 0,577 y exact match 0,245, medidos sobre el split mixto retirado (siríaco oriental + occidental), por lo que no es directamente comparable con la cifra de la v2.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas o pocos cientos de MB, dado que el modelo tiene 2,68 M de parametros y opera sobre imagenes de linea de 48 px de alto.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama baja son mas que suficientes.
- Cabe holgadamente en GPU de consumo e incluso puede ejecutarse en CPU para lotes moderados.
- Opciones de despliegue: PyTorch (checkpoint `best.pt`), ONNX Runtime (`best.onnx`, opset 17) y la libreria calamari. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia interna, la propia v1 del modelo (encoder de dos convoluciones simples, sin normalizacion de centrado) obtuvo CER 0,21 frente al 0,0899 de la v2, aunque sobre splits no directamente comparables.

| Modelo | Parametros | Contexto | CER test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| syriac-htr-calamari v2 | 2,68 M | no aplica | 0,0899 | no disponible | Hugging Face (rama `v2`) |
| syriac-htr-calamari v1 (legacy) | no disponible | no aplica | 0,21 (split mixto retirado) | no disponible | Hugging Face (`main`) |
| Otros modelos HTR de siríaco | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo cubre siríaco occidental; el siríaco oriental queda excluido de la v2 a la espera de una release dedicada.
- Requiere normalizacion de centrado en la inferencia: sin ella el rendimiento se degrada en decenas de puntos de CER.
- Solo procesa lineas ya segmentadas; no realiza segmentacion de pagina, deteccion de layout ni tratamiento de folios sin segmentar.
- El checkpoint `best.pt` en `main` sigue siendo la v1 por compatibilidad; para usar la v2 hay que cargar con `revision="v2"`.
- El WER (0,3593) y el exact match (0,2907) indican que una fraccion considerable de lineas requiere correccion humana; no es apto para transcripcion totalmente automatica sin revision.
- Los resultados de benchmarks estan declarados por el autor y no estan verificados (`verified: false`).
- Licencia no disponible: debe aclararse antes de cualquier uso comercial o redistribucion.
- Riesgo de sesgo y alucinacion en caracteres ambiguos propio de los sistemas CTC en escrituras historicas; no se documentan analisis de sesgo.
- Modelo de vision especializado: no debe confundirse con un modelo de lenguaje ni usarse para tareas generativas o conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/nomikos-project/syriac-htr-calamari
- Rama v2: https://huggingface.co/nomikos-project/syriac-htr-calamari/tree/v2
- Repositorio de entrenamiento (nomikos, rama training-pipeline): https://github.com/kkkamur07/nomikos
- Registro W&B del entrenamiento: https://forge.coreweave.com/personal-space-astha/krrishu-mari/runs/runj7hal
- Perfil del autor: https://huggingface.co/nomikos-project
