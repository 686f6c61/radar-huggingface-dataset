# sailu4/moroccan-darija-ocr

## Resumen

Moroccan-darija-ocr es un modelo de reconocimiento óptico de caracteres (OCR) para líneas de texto impreso en árabe, desarrollado por el usuario sailu4 (con repositorio asociado en GitHub bajo BADR-JOULAlI). A pesar del nombre, el checkpoint publicado no está entrenado en darija (árabe marroquí dialectal), sino en texto árabe impreso procedente del Boletín Oficial de Marruecos. El autor lo presenta explícitamente como una línea base en árabe sobre la que construir una adaptación posterior a darija.

Técnicamente es un modelo pequeño (1.940.797 parámetros) con arquitectura CNN + BiLSTM + CTC, orientado a la transcripción de imágenes de líneas de texto ya recortadas. No es un modelo generativo ni un LLM: no tiene ventana de contexto en tokens ni capacidad conversacional, y su licencia no está declarada en la información disponible. Su interés actual reside en que ofrece métricas auditadas (CER 1,49 %, WER 6,94 % sobre 1.212 líneas de test) y un pipeline reproducible para quien quiera experimentar con OCR árabe en hardware de consumo.

El repositorio incluye además el checkpoint, el vocabulario, el estado del optimizador y la configuración de entrenamiento, lo que facilita la reproducción y el ajuste fino. El autor documenta también experimentos sintéticos preliminares de adaptación a darija, aunque advierte de que no constituyen una evaluación sobre documentos reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN en escala de grises + BiLSTM de dos capas + clasificador CTC |
| Parámetros totales | 1.940.797 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo OCR, no generativo; altura de entrada 64 px, anchura máxima 1600 px) |
| Tipos de cuantización | no disponible (checkpoint PyTorch en FP32/AMP) |
| Idiomas soportados | árabe impreso (entrenado en el Boletín Oficial de Marruecos); darija no soportada por entrenamiento |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`), más `vocab.json` y `metrics.json` |
| Clases de salida | 92 caracteres + índice en blanco CTC (índice 0) |
| Canales CNN | 32 |
| Tamaño oculto BiLSTM | 128 |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico de OCR de líneas: una red convolucional que extrae características de la imagen en escala de grises (altura fija de 64 píxeles, anchura máxima de 1600), seguida de una BiLSTM de dos capas con tamaño oculto 128 y una capa de clasificación CTC con 92 clases más el token en blanco en el índice 0. La decodificación es CTC voraz (greedy) sin modelo de lenguaje, lo que simplifica el despliegue pero limita la corrección contextual de errores.

El entrenamiento se realizó sobre imágenes de líneas de texto árabe impreso del Boletín Oficial de Marruecos, con un corpus publicado en Zenodo bajo licencia CC BY 4.0. El checkpoint incluye estado del optimizador, del scheduler y del scaler AMP, lo que indica entrenamiento con precisión mixta. El autor documenta una auditoría de experimentos históricos que detectó problemas de fuga de datos (párrafos de Atlas compartidos entre train y validación), cambios de composición en la validación entre ejecuciones de aumento de datos y omisión de signos vocálicos en el renderizado sintético; estas correcciones se aplican a corpus nuevos, pero ningún checkpoint existente fue reentrenado. Los experimentos sintéticos de adaptación a darija (5.000 frases DODa renderizadas, 4.500 líneas de train y 500 de validación) alcanzaron 2,21 % CER tras tres épocas en una RTX 5070, aunque el propio autor los califica de prueba de pipeline, no de benchmark real.

## Capacidades

- Reconocimiento de líneas de texto árabe impreso a partir de imágenes ya recortadas.
- Salida de transcripción carácter a carácter mediante decodificación CTC voraz.
- Procesamiento de imágenes en escala de grises con altura normalizada a 64 píxeles y anchura variable hasta 1600 píxeles.
- Integración con un reconocedor de línea y de página compartido en el repositorio complementario, con exportación a JSON y TXT.
- Interfaz local opcional en Gradio para pruebas de OCR de una sola columna.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la entrada de imagen.
- No soporta darija por entrenamiento; el autor lo desaconseja explícitamente como resultado de referencia para ese dialecto.

## Casos de uso

- Digitalización de boletines oficiales: el modelo transcribe líneas del Boletín Oficial de Marruecos con un CER del 1,49 %, adecuado para pipelines de preservación documental que ya dispongan de detección de líneas.
- Construcción de corpus de texto árabe impreso: al ser un checkpoint con estado de entrenamiento incluido, sirve como punto de partida para ajuste fino sobre nuevos dominios tipográficos o de maquetación.
- Docencia e investigación en OCR: el repositorio incluye un curso en francés de 32 páginas con ejercicios resueltos sobre CNN, BiLSTM, alineamiento CTC y renderizado árabe, usando el código real del proyecto.
- Prueba de concepto de OCR en hardware de consumo: con menos de 2 millones de parámetros, el modelo puede ejecutarse en CPU y en GPU domésticas (el autor cita una RTX 5070) para validar pipelines antes de escalar.
- Preentrenamiento sintético para darija: el pipeline de renderizado de frases DODa permite generar pares línea-transcripción y usarlos como etapa previa antes de afinar con datos reales anotados.
- Auditoría metodológica: los ficheros `metrics.json` y `verification.json`, junto con la auditoría de experimentos, sirven como ejemplo de evaluación reproducible y de detección de fugas de datos en proyectos de OCR.
- Extracción de campos en documentos administrativos: una vez integrado con detección de líneas y reconstrucción del orden de lectura, puede alimentar sistemas de indexación de texto legal.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el split de test oficial fijo de 1.212 líneas, con decodificación CTC voraz sin modelo de lenguaje:

| Métrica | Valor |
|---|---|
| CER (tasa de error por carácter) | 1,49 % |
| WER (tasa de error por palabra) | 6,94 % |
| Exactitud de línea exacta | 51,65 % |

Experimentos sintéticos de adaptación a darija (tres épocas en RTX 5070, no son evaluación sobre documentos reales):

| Conjunto | CER | WER | Exactitud de línea |
|---|---|---|---|
| DODa sintético (500 líneas de validación) | 2,21 % | 9,92 % | 61,4 % |
| Atlas filtrado (5.329 líneas renderizadas) | 6,63 % | 15,01 % | 15,20 % |

No se han publicado comparaciones con otros modelos de OCR árabe en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32, dado el tamaño de 1,94 millones de parámetros; no se han publicado mediciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el autor ha verificado inferencia en CPU y en una RTX 5070.
- Cabe holgadamente en GPU de consumo (GTX 1650, RTX 3060, RTX 4060, RTX 5070, entre otras) y en CPU para uso por lotes.
- Opciones de despliegue: PyTorch nativo cargando `best.pt`; el repositorio complementario ofrece un reconocedor compartido y una interfaz Gradio local. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta arquitectura.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos de OCR árabe en la información proporcionada. A modo de referencia estructural, se compara con alternativas genéricas de la misma categoría, sin cifras de rendimiento verificadas:

| Modelo | Parámetros | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moroccan-darija-ocr | 1,94 M | CNN + BiLSTM + CTC | árabe impreso | no disponible | Hugging Face (144 descargas) |
| Tesseract (árabe) | no disponible | OCR clásico con LSTM | múltiples, incluido árabe | Apache 2.0 | código abierto |
| EasyOCR (árabe) | no disponible | detección + reconocimiento | múltiples, incluido árabe | Apache 2.0 | código abierto |
| TrOCR (variantes) | ~334 M (base) | transformer encoder-decoder | principalmente latino | MIT | Hugging Face |

Las cifras de parámetros y licencias de los modelos alternativos corresponden a información pública general y no a una evaluación comparativa realizada sobre este corpus.

## Limitaciones y advertencias

- El modelo no está entrenado en darija; el autor advierte explícitamente que no debe presentarse como benchmark de ese dialecto.
- Requiere imágenes de línea ya recortadas; una página completa necesita detección de líneas y reconstrucción del orden de lectura antes del reconocimiento.
- La decodificación CTC voraz sin modelo de lenguaje deja sin corregir errores contextuales; la exactitud de línea exacta es solo del 51,65 %.
- La auditoría interna detectó fugas de datos históricas (párrafos compartidos entre train y validación) y cambios de composición de la validación; las métricas de experimentos antiguos son exploratorias.
- Los resultados sintéticos de darija proceden de datos renderizados, no de documentos reales, y no deben extrapolarse a producción.
- La licencia no está declarada, lo que impide confirmar si el uso comercial está permitido; el corpus de origen se anuncia bajo CC BY 4.0, pero la licencia del checkpoint no se especifica.
- No se documentan sesgos específicos ni tasas de alucinación medibles, aunque al ser un modelo discriminativo de transcripción el riesgo de alucinación se limita a sustituciones de caracteres.
- El vocabulario cubre 92 clases; la cobertura de signos vocálicos y variantes tipográficas no está detallada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sailu4/moroccan-darija-ocr
- Space de documentación (francés): https://huggingface.co/spaces/sailu4/moroccan-darija-ocr-docs
- Repositorio GitHub del proyecto: https://github.com/BADR-JOULAlI/moroccan-darija-ocr
- Guía de uso: https://github.com/BADR-JOULAlI/moroccan-darija-ocr/blob/main/arabic_ocr/docs/USAGE.md
- Auditoría de experimentos: https://github.com/BADR-JOULAlI/moroccan-darija-ocr/blob/main/arabic_ocr/docs/EXPERIMENT_AUDIT.md
- Curso teórico y práctico (francés): https://github.com/BADR-JOULAlI/moroccan-darija-ocr/blob/main/arabic_ocr/docs/COURS_OCR.md
- PDF del curso (32 páginas): docs/cours_moroccan_darija_ocr.pdf (en el repositorio GitHub)
- Corpus del Boletín Oficial de Marruecos (Zenodo): https://doi.org/10.5281/zenodo.21702529
