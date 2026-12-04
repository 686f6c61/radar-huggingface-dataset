# vlatkostoj/mk-gazette-line-reader

## Resumen

mk-gazette line reader es un reconocedor de líneas de texto impreso basado en CTC, especializado en macedonio con alfabeto cirílico, aunque también cubre pasajes en albanés y latín. Lo desarrolla vlatkostoj como componente del proyecto mk-gazette y se obtiene por ajuste fino del modelo mjurukov/macedonian-ocr-v8, un reconocedor PP-OCRv5 mobile. Resuelve un problema muy concreto: leer con precisión las líneas de la Gaceta Oficial de Macedonia del Norte impresa entre 1945 y 2025, un corpus histórico con tipografías, calidades de impresión y épocas muy dispares.

El modelo procesa una sola línea recortada cada vez, escala la altura a 48 píxeles y devuelve el texto junto con una confianza por carácter. Está pensado para ejecutarse en CPU, lo que facilita su integración en pipelines de digitalización masiva sin depender de GPU. En el proyecto original se usa para leer las líneas de las 405.375 páginas de imagen del corpus.

Su relevancia actual reside en la mejora drástica frente a alternativas genéricas en texto histórico: reduce el error de caracteres del 6,54-11,91% del modelo base y del 3,68-20,56% de Tesseract 5 a un rango del 0,58-2,38% según la época de impresión. Es un modelo pequeño, de nicho y con licencia permisiva, orientado a un caso de uso muy específico pero bien documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PP-OCRv5 mobile recogniser: backbone PPLCNetV3, neck SVTR, cabeza CTC, altura de entrada 48 px |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (reconoce una línea de imagen por inferencia) |
| Tipos de cuantizacion | no disponible (pesos en formato PaddlePaddle, inferencia CPU con oneDNN) |
| Idiomas soportados | macedonio (mk), albanes (sq), con pasajes en latin |
| Licencia | CC BY 4.0 |
| Formato de pesos | model.json (grafo de inferencia) y model.pdiparams (pesos PaddlePaddle) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de líneas de texto de tipo CTC construido sobre la arquitectura PP-OCRv5 mobile: backbone PPLCNetV3, cuello SVTR y cabeza CTC, con imágenes de entrada normalizadas a 48 píxeles de altura. Se parte del modelo mjurukov/macedonian-ocr-v8 y se amplía la capa de salida de 173 a 205 clases para cubrir los caracteres adicionales del corpus; las letras nuevas se inicializaron a partir de caracteres visualmente similares. La red completa se reentrenó durante 110 minutos en una NVIDIA A10G, con 25.062 pasos.

El conjunto de entrenamiento consta de 1.891.291 líneas de imagen extraídas únicamente de las páginas de la mitad de desarrollo, sin tocar nunca páginas del conjunto de verdad ni los PDF de la década de 1970 ni los generados con Aspose, que quedan reservados. El etiquetado es semiautomático: se acepta una línea cuando dos o más lectores distintos de Tesseract coinciden carácter a carácter; 421.098 líneas son pares exactos procedentes de páginas mecanografiadas. Parte de las etiquetas provienen de otros modelos: Claude Haiku 5.5 figura entre los lectores coincidentes en el 54% de las líneas y el 16% solo están respaldadas por modelos. El entrenamiento no es reproducible bit a bit porque el calendario de learning rate siguió el reloj de pared. El 17,5% de las líneas (331.002) proceden de páginas de publicidad y la lista publicada de líneas de entrenamiento las excluye.

## Capacidades

- Reconocimiento óptico de líneas de texto impreso en macedonio cirílico, con cobertura de pasajes en albanés y latín.
- Salida de texto junto con una confianza por carácter, lo que permite filtrar líneas dudosas en producción.
- Inferencia en CPU con oneDNN y un solo hilo, sin necesidad de GPU.
- Procesamiento de una línea recortada por llamada, con escalado automático de la altura a 48 píxeles.
- Manejo de texto histórico con tipografías y calidades de impresión de distintas épocas (1945-2025).
- Integración con el pipeline mk-gazette para el corte de líneas de página completa (mkgazette.lines).
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking; es un modelo puramente image-to-text.

## Casos de uso

- Digitalización masiva de la Gaceta Oficial de Macedonia del Norte: el modelo lee línea a línea las 405.375 páginas de imagen del corpus, integrándose en el pipeline mk-gazette que corta las líneas y pasa cada una al reconocedor en CPU.
- Creación de corpus jurídicos históricos consultables: al convertir texto impreso de 1945-2025 en texto plano con confianza por carácter, se pueden construir índices de búsqueda sobre legislación histórica y filtrar las líneas de baja confianza para revisión manual.
- Investigación en humanidades digitales: investigadores que necesiten analizar la evolución del lenguaje legal macedonio disponen de transcripciones con métricas de error conocidas por época, lo que permite acotar el sesgo del OCR en cada periodo.
- Procesamiento de documentos bilingües macedonio-albanés: la cobertura de ambos idiomas permite digitalizar publicaciones oficiales que alternan secciones en las dos lenguas sin cambiar de modelo.
- Pipelines de bajo coste en CPU: al ejecutarse en x86-64 Linux con paddlepaddle en CPU, encaja en servidores sin GPU para digitalización por lotes de archivos completos.
- Control de calidad con umbral de confianza: las líneas con confianza mínima por carácter inferior a unos 600 por mil se marcan para revisión, lo que permite automatizar el 90% del volumen y reservar el esfuerzo humano a los casos dudosos.
- Extracción de tablas y datos de la gaceta: aunque el modelo tiene debilidades documentadas con tablas modernas, puede usarse para extraer filas de texto en combinación con heurísticas de post-procesado.

## Benchmarks y rendimiento

Errores de caracteres sobre las líneas de verdad del conjunto de test (páginas nunca usadas en entrenamiento), por época de impresión. Se excluyen 39 palabras de verdad sin respuesta única correcta.

| Lector | 1945-89 | 1990-2001 | 2002 en adelante |
|---|---|---|---|
| este modelo | 0,58% | 1,40% | 2,38% |
| modelo base mjurukov/macedonian-ocr-v8 | 6,54% | 7,20% | 11,91% |
| Tesseract 5 estándar (mkd, una línea) | 3,68% | 6,39% | 20,56% |

Las líneas de verdad y el script de evaluación están en el repositorio del proyecto (results/bench/line_readers.*). El autor advierte que la verdad se recortó de las mismas cajas de línea que lee el modelo, lo que lo favorece frente a lectores de página completa. No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, ya que no aplican a un modelo OCR.

## Requisitos de hardware

- Inferencia en CPU x86-64 Linux con paddlepaddle 3.3.1, oneDNN y un solo hilo; requiere libgomp1 (OpenMP).
- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU sin GPU.
- GPU recomendadas: no necesarias para inferencia; el entrenamiento se realizó en una NVIDIA A10G.
- Cabe en cualquier equipo de consumo: al ser un reconocedor mobile de altura 48 px, el coste computacional por línea es bajo.
- Opciones de despliegue: la librería del proyecto mk-gazette (pip install -e ".[lines]"), con el módulo mkgazette.line_reader.LineReader; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Error (1945-89 / 1990-2001 / 2002+) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mk-gazette line reader | OCR CTC (PP-OCRv5 mobile) | mk, sq | 0,58% / 1,40% / 2,38% | CC BY 4.0 | Hugging Face |
| mjurukov/macedonian-ocr-v8 | OCR CTC (PP-OCRv5 mobile) | mk | 6,54% / 7,20% / 11,91% | CC BY 4.0 | Hugging Face |
| Tesseract 5 (mkd) | OCR clásico | mk | 3,68% / 6,39% / 20,56% | Apache 2.0 | Software libre |

## Limitaciones y advertencias

- Puntos débiles documentados: dígitos en tablas modernas, filas de tabla leídas como una sola línea, dos filas impresas en una misma caja y palabras unidas al final de línea.
- Las líneas con confianza mínima por carácter inferior a aproximadamente 600 por mil deben tratarse como poco fiables.
- El benchmark se realizó sobre líneas recortadas con las mismas cajas que usa el modelo, lo que puede sobreestimar su rendimiento frente a lectores de página completa.
- El etiquetado de entrenamiento es semiautomático y depende de la coincidencia entre lectores; el 16% de las líneas solo están respaldadas por modelos, lo que puede introducir errores sistemáticos.
- El 17,5% de las líneas de entrenamiento proceden de páginas de publicidad que pueden nombrar personas privadas; la lista publicada de líneas de entrenamiento las excluye, pero conviene revisar el uso de datos personales.
- El entrenamiento no es reproducible bit a bit por el calendario de learning rate basado en reloj de pared.
- Licencia CC BY 4.0: permite uso comercial con atribución; es una versión modificada de Macedonian OCR V8 de mjurukov, que debe acreditarse.
- Solo procesa una línea por llamada; requiere un paso previo de segmentación de líneas (mkgazette.lines) para páginas completas.
- Cobertura limitada a macedonio y albanés; no debe usarse con otros alfabetos o idiomas sin reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vlatkostoj/mk-gazette-line-reader
- Repositorio del proyecto mk-gazette: https://github.com/VlatkoStojkoski/mk-gazette
- Modelo base mjurukov/macedonian-ocr-v8: https://huggingface.co/mjurukov/macedonian-ocr-v8
