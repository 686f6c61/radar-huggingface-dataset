# Nhazero/trocr-base-khmer-handwriting

## Resumen

Khmer handwriting OCR es un modelo de reconocimiento óptico de caracteres especializado en leer una línea de escritura manuscrita en jemer (khmer) a partir de una imagen. Lo desarrolla Deng Rithypanha (usuario Nhazero) en el marco de un proyecto de la asignatura de Computer Vision del Cambodia Academy of Digital Technology (CADT), publicado en diciembre de 2026. El problema que resuelve es la transcripción automática de texto manuscrito jemer, un idioma con escasos recursos y con una escritura sin espacios entre palabras.

Se trata de un fine-tuning en dos etapas de microsoft/trocr-base-handwritten, un modelo vision-encoder-decoder de aproximadamente 283 millones de parámetros. El autor sustituye el vocabulario del decoder por uno de 281 tokens a nivel de carácter (jemer, ASCII y puntuación común), lo que permite adaptar el modelo a un alfabeto distinto al latino.

El resultado es un modelo ligero, con licencia MIT y con un CER del 15,02% sobre 194 líneas de validación de escritores no vistos durante el entrenamiento. Es relevante como ejemplo de adaptación de un modelo OCR comercialmente abierto a una lengua de bajos recursos mediante preentrenamiento en texto impreso y ajuste posterior con datos manuscritos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR, transformer encoder-decoder con encoder de visión) |
| Parametros totales | 283.025.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la entrada es una imagen de una línea; el decoder genera texto de longitud variable, sin contexto de tokens de texto documentado) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión estándar; cuantizaciones no publicadas) |
| Idiomas soportados | Jemer (km) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de microsoft/trocr-base-handwritten, publicado junto al artículo TrOCR de Li et al. (2021), y mantiene el esquema encoder-decoder: un encoder de visión procesa la imagen de la línea y un decoder autoregresivo genera la secuencia de caracteres. La innovación principal es la sustitución de las capas de embedding y de salida del decoder por un vocabulario de 281 tokens, uno por carácter, cubriendo el alfabeto jemer, ASCII y puntuación habitual.

El entrenamiento se organizó en dos etapas. La primera (5 épocas) usó 39.424 líneas de texto impreso en jemer e inglés y alcanzó un 2,97% de CER sobre 500 líneas impresas retenidas. La segunda (20 épocas, mejor resultado en la época 15) empleó 3.917 líneas manuscritas: 1.606 del conjunto del curso y 2.311 del dataset público Thareah/khmer-handwriting. En esta fase se aplicó augmentación intensiva (inclinación, estiramiento, rotación, grosor de trazo, márgenes, desenfoque, contraste y brillo). Se usó AdamW con warmup y decaimiento coseno, con learning rate de 1e-4 (1e-3 para las capas nuevas) en la etapa 1 y 5e-5 en la etapa 2.

Los datos manuscritos propios proceden de una recolección de clase: estudiantes de Data Science de la Generación 10 fotografiaron sus páginas, dos estudiantes las transcribieron de forma independiente y solo se conservaron las líneas coincidentes (2.017 líneas de 48 escritores). No se documenta uso de RLHF ni DPO; el ajuste es puramente supervisado.

## Capacidades

- Reconocimiento de texto manuscrito jemer a nivel de línea (una imagen de una línea a texto en jemer).
- Generación de texto con decodificación greedy o beam search (el autor reporta mejores resultados con beam search de 4).
- Salida a nivel de carácter con normalización Unicode NFC recomendada en la evaluación.
- Soporte nominal de inglés, aunque el autor indica que la exactitud en inglés es desconocida al no haber líneas en inglés o mixtas en el conjunto de validación.
- No se declara soporte de tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo OCR específico, no instructivo.
- No dispone de modo de razonamiento, visión general ni audio; la única entrada es una imagen de línea manuscrita.

## Casos de uso

- Digitalización de documentos manuscritos jemeres: el modelo transcribe una línea por imagen, de modo que un pipeline previo de segmentación de líneas (detección y recorte) permitiría convertir páginas de formularios, cuadernos o archivos administrativos a texto indexable. Es adecuado porque está entrenado específicamente con escritura jemer de varios autores y maneja la ausencia de espacios entre palabras mediante un vocabulario a nivel de carácter.
- Archivo histórico y conservación: instituciones con fondos manuscritos en jemer pueden construir un corpus buscable a partir de fotografías de páginas, reduciendo la transcripción manual a una revisión posterior. La licencia MIT facilita su integración en herramientas internas.
- Sistemas de captura de formularios manuscritos: para formularios impresos que se rellenan a mano en jemer, combinado con un detector de campos, el modelo leería el contenido de cada línea recortada y alimentaría una base de datos.
- OCR de bajo coste en dispositivos modestos: con 283 millones de parámetros y pesos safetensors, el modelo puede ejecutarse en una GPU consumer y encaja en entornos educativos o de pymes sin infraestructura de aceleradores dedicados.
- Investigación en lenguas de bajos recursos: sirve como punto de partida reproducible (dos etapas: impreso y luego manuscrito) para adaptar TrOCR a otros alfabetos no latinos, o para comparar estrategias de preentrenamiento en texto impreso.
- Asistencia a la transcripción en proyectos comunitarios: con una interfaz sencilla que permita introducir o recortar líneas, voluntarios pueden transcribir documentos jemeres con menor esfuerzo, revisando manualmente el resultado. El modelo no está pensado para automatización sin supervisión.
- Educación y evaluación de estudiantes: como referencia documentada (CER, WER y metodología de anotación) para proyectos de Computer Vision que necesiten una base sólida de comparación.

## Benchmarks y rendimiento

Resultados reportados sobre el conjunto de validación del curso: 194 líneas manuscritas de 6 escritores no incluidos en el entrenamiento. Texto normalizado NFC antes de evaluar.

| Modelo | CER | WER | Líneas exactas |
|---|---:|---:|---:|
| Netra-OCR sin fine-tuning (baseline) | 51,75% | 163,89% | 0,00% |
| Este modelo, greedy | 15,86% | no disponible | no disponible |
| Este modelo, beam search (4) | 15,02% | 71,03% | 17,53% |

Notas del autor: son métricas de validación que se usaron para seleccionar la mejor época, por lo que cabe esperar resultados algo peores con escritores nuevos; el modelo no se ha evaluado en el conjunto de test del curso. Una segunda ejecución con los mismos ajustes alcanzó un 14,05% de CER con decodificación greedy, dentro de la variación entre entrenamientos; los pesos publicados corresponden a la ejecución del 15,86%. El WER alto se explica porque el jemer suele escribirse sin espacios, de modo que un solo carácter erróneo invalida una frase completa. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, etc.), algo esperable en un modelo OCR especializado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la documentación. Con 283 millones de parámetros, la inferencia en precisión de 32 bits ocuparía aproximadamente 1,1 GB solo en pesos, más la activación del encoder de visión; en 16 bits se situaría en torno a 0,6-0,8 GB. Estimanción orientativa, no publicada por el autor.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente.
- GPU consumer: cabe con holgura en tarjetas como RTX 3060 (12 GB), RTX 4060/4070, RTX 4090 o incluso GPUs integradas con memoria suficiente; el modelo también puede ejecutarse en CPU, aunque con mayor latencia dependiendo del número de líneas.
- Opciones de despliegue: la carga documentada se realiza con `huggingface_hub.snapshot_download` y el script `khmer_ocr.py` incluido en el repositorio, probado con transformers 5.27.1. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI; al tratarse de un vision-encoder-decoder con vocabulario propio, la vía práctica es la inferencia directa en Python.
- Latencia y throughput: no disponible. El autor no reporta tiempos de inferencia ni tasas de procesamiento por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nhazero/trocr-base-khmer-handwriting | ~283 M | OCR de línea manuscrita jemer | Imagen de una línea | CER 15,02% (beam 4), CER 15,86% (greedy) en validación propia de 194 líneas | MIT | Hugging Face, 0 descargas, 0 likes a la fecha de creación |
| microsoft/trocr-base-handwritten | ~334 M (base TrOCR estándar, dato orientativo no confirmado) | OCR de línea manuscrita en inglés | Imagen de una línea | No disponible en esta ficha | MIT | Hugging Face, ampliamente utilizado |
| Netra-OCR sin fine-tuning (baseline del autor) | no disponible | OCR de línea manuscrita jemer | Imagen de una línea | CER 51,75%, WER 163,89%, 0% líneas exactas | no disponible | no disponible |

El modelo no dispone de benchmarks comparativos frente a otros sistemas OCR en jemer (por ejemplo, Tesseract u otros modelos entrenados con jemer). El autor solo ofrece la comparación con Netra-OCR sin ajuste y la variante rápida del proyecto con TrOCR-small que dio un CER de 23,6% con preentrenamiento en impreso y un 82,2% sin él.

## Limitaciones y advertencias

- Entrada limitada a una sola línea por imagen: es necesario segmentar las páginas en líneas antes de usar el modelo; no realiza detección de línea ni OCR de página completa.
- Precisión dependiente de la fuente: el autor señala que la exactitud varía mucho entre fuentes y que otras escrituras pueden obtener resultados bastante peores que la tabla reportada. Nombres propios, palabras raras y estilos de escritura muy distintos son los casos más difíciles.
- Métricas de validación: el conjunto de validación se usó para elegir la mejor época, lo que introduce cierto sesgo optimista; además no hay evaluación en test. La variación entre ejecuciones es de uno o dos puntos de CER.
- Idiomas: la validación no contiene líneas en inglés ni mixtas, por lo que la exactitud en inglés es desconocida aunque figure como idioma soportado.
- Prototipo académico: la versión 1.0 corresponde a un proyecto de curso; la versión 2.0 es un trabajo futuro no publicado. No hay evidencia de uso en producción ni de pruebas a gran escala.
- Riesgo de alucinación y errores de sustitución de caracteres: como todo modelo generativo de OCR, puede producir texto plausible pero incorrecto; el autor recomienda revisar manualmente la salida antes de cualquier uso importante.
- WER elevado por la naturaleza del jemer: la ausencia de espacios hace que un solo error de carácter cuente como error de palabra o frase, penalizando métricas por palabra.
- Licencia y uso comercial: los pesos están bajo licencia MIT, lo que permite uso comercial, pero el conjunto de datos del curso es privado y no se comparte; quienes quieran reproducir o ampliar el entrenamiento deberán gestionar sus propios datos y respetar las licencias de los datasets públicos utilizados (MIT para Thareah y KimkosalYon, CC BY 4.0 para Chanrith123333).
- Integración técnica: `TrOCRProcessor` no funciona con este modelo porque utiliza un vocabulario propio de caracteres; es obligatorio cargar el modelo con el script `khmer_ocr.py` y el procedimiento descrito por el autor.
- Adopción: con 0 descargas y 0 likes en el momento de la consulta, no hay evidencia de comunidad que valide el funcionamiento en condiciones ajenas al entorno del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nhazero/trocr-base-khmer-handwriting
- Modelo base: https://huggingface.co/microsoft/trocr-base-handwritten
- Artículo TrOCR (Li et al., 2021): https://arxiv.org/abs/2109.10282
- Dataset Thareah/khmer-handwriting: https://huggingface.co/datasets/Thareah/khmer-handwriting
- Dataset Chanrith123333/khmer_english_ocr_image_line: https://huggingface.co/datasets/Chanrith123333/khmer_english_ocr_image_line
- Dataset KimkosalYon/khmer-ocr-200k-siemreap-arial: https://huggingface.co/datasets/KimkosalYon/khmer-ocr-200k-siemreap-arial
