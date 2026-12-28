# tinaunglin/parabaik

## Resumen

Parabaik es un adaptador LoRA de reconocimiento óptico de caracteres (OCR) para birmano (escritura de Myanmar), desarrollado por el usuario tinaunglin y publicado en Hugging Face. Se monta sobre MinerU2.5-Pro-2605-1.2B, un modelo visión-lenguaje de 1,2B parámetros de OpenDataLab que, según el autor, no sabía leer birmano. El adaptador añade esa capacidad sin necesidad de reentrenar el modelo base completo.

Técnicamente es un LoRA de rango 16 con 19 millones de parámetros entrenados (74 MB en safetensors), empaquetado con la librería PEFT y distribuido en varias versiones; la versión v3 es la principal. El modelo recibe un recorte (una línea o un párrafo) de una imagen y devuelve el texto transcrito en Unicode birmano. No procesa páginas completas ni mantiene el diseño.

Su relevancia es acotada pero clara: cubre un hueco de idioma poco representado en modelos visión-lenguaje generales, con una licencia permisiva (Apache 2.0) y un coste de entrenamiento bajo (unas 2 horas en una RTX 5080 para v3). Aun así, el propio autor advierte de que la escritura manuscrita no es utilizable y de que no se han probado documentos empresariales reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre un modelo visión-lenguaje Qwen2-VL de 1,2B parámetros (MinerU2.5-Pro-2605-1.2B) |
| Parametros totales | 19M parámetros entrenados en el adaptador (74 MB); el modelo base de 1,2B no se incluye en el repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo de uso carga el modelo base en bfloat16; no se documentan cuantizaciones) |
| Idiomas soportados | Birmano (código `my`); salida únicamente en Unicode, sin soporte de Zawgyi |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA); repositorio de 0,1 GB, con subcarpetas por versión (por ejemplo `v3`) |

## Arquitectura y entrenamiento

Parabaik no es un modelo autónomo, sino un adaptador PEFT que modifica el comportamiento de MinerU2.5-Pro-2605-1.2B, un modelo visión-lenguaje de 1,2B parámetros basado en Qwen2-VL (el código de ejemplo lo carga con `Qwen2VLForConditionalGeneration`). El adaptador tiene rango LoRA 16 y 19 millones de parámetros entrenados, lo que permite añadir la lectura de birmano sin reentrenar el modelo base, que no estaba entrenado para ese idioma. La carga requiere fijar la revisión concreta del modelo base (`bff20d4a...`), ya que el adaptador se entrenó contra esa instantánea.

El entrenamiento usó unos 98.000 recortes únicos: documentos sintéticos (facturas, recibos, cartas, prosa web y páginas de libro) con etiquetas exactas, más 6.087 líneas reales escaneadas. Las fuentes textuales incluyen Wikipedia en birmano, FineWeb-2 y el conjunto `burmese_ocr_data` de Alexander Beatson (escaneos de la Burma Library); los documentos sintéticos se renderizaron con las fuentes Noto Sans Myanmar, Noto Serif Myanmar y Padauk. La versión v3 continuó el entrenamiento de v2 durante 3.000 pasos con lotes de 16 recortes (unas 2 horas en una RTX 5080); las tres versiones suman unos 5 horas y 9.000 pasos. No se documenta el uso de RLHF o DPO.

## Capacidades

- Reconocimiento de texto birmano en recortes de línea o párrafo de imagen (OCR de imagen a texto), con salida en Unicode.
- Lectura de impresos escaneados, páginas de libros y documentos sintéticos (facturas, recibos, cartas).
- Procesamiento por recorte, no por página completa: el modelo devuelve la transcripción del fragmento recibido.
- Generación determinista en el ejemplo de uso (`do_sample=False`, `max_new_tokens=1024`).
- No se documenta soporte de tool calling, function calling, modo agente, razonamiento multi-paso, visión general, audio ni otras capacidades más allá del OCR birmano.
- Capacidad multilingüe limitada: la model card declara únicamente birmano (`my`) como idioma.

## Casos de uso

- Digitalización de libros y documentos impresos escaneados: el modelo lee recortes de línea o párrafo en birmano con un 1,38 % de tasa de error de caracteres en escaneos de biblioteca (v3 sobre 500 recortes), lo que lo hace apto para pipelines de digitalización con revisión humana posterior.
- Procesamiento por lotes de recortes previamente segmentados: combinado con un detector de líneas externo, puede transcribir colecciones enteras de escaneos; el modelo no asume detección de diseño, por lo que el recorte debe hacerse antes.
- Extracción de texto de facturas y recibos en birmano: se entrenó con facturas, recibos y cartas sintéticas, por lo que encaja en flujos de digitalización de documentos administrativos birmanos, siempre que se valide con muestras reales (el autor advierte de que no se ha probado en documentos empresariales reales).
- Anotación y ampliación de corpus en birmano: al ser un LoRA pequeño (74 MB) y con licencia Apache 2.0, puede desplegarse en un pipeline de creación de datasets OCR para idiomas o dominios cercanos.
- Investigación en adaptadores de bajo rango para modelos visión-lenguaje: sirve como caso reproducible (rango 16, entrenamiento de 2 horas en una GPU de consumo, instrucciones completas de inferencia con PEFT) para estudiar adaptación de idioma en modelos multimodales de 1,2B.
- Integración en herramientas de lectura asistida en escritura de Myanmar: el modelo puede responder a un recorte fotografiado con parámetros de generación deterministas, adecuado para prototipos de aplicación de lectura, no para manuscritos (42,09 % de CER en escritura a mano).

## Benchmarks y rendimiento

Los datos publicados miden la tasa de error de caracteres (CER, contada por clúster de grafemas, con errores limitados al 100 % por recorte) sobre 1.034 recortes reales, comparando v2 con v3 (el modelo actual). Menor es mejor.

| Recortes reales | Recortes | v2 | v3 (este modelo) | v3 leídos sin error |
|---|---|---|---|---|
| Todos | 1.034 | 8,20 % | 5,25 % | 56,4 % |
| Libros | 434 | 7,27 % | 4,66 % | 39,2 % |
| Escaneos de biblioteca | 500 | 3,63 % | 1,38 % | 82,0 % |
| Escaneos de biblioteca, documentos no vistos | 97 | 4,75 % | 1,89 % | 79,4 % |
| Escritura a mano | 100 | 56,53 % | 42,09 % | 3,0 % |

La fila de "documentos no vistos" incluye solo documentos que no tienen ninguna línea en el entrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica una cifra; el ejemplo carga el modelo base de 1,2B en bfloat16 con `device_map="auto"`, lo que implica un consumo moderado, dentro del rango de una GPU de consumo.
- GPU recomendadas: el autor entrenó v3 en una RTX 5080 (2 horas para 3.000 pasos); para inferencia no se documentan requisitos concretos.
- Cabe en GPU de consumo: con 1,2B parámetros en bfloat16 y un adaptador de 74 MB, sí cabe en tarjetas de consumo modernas, aunque no se dan cifras exactas de VRAM.
- Opciones de despliegue: Transformers + PEFT (el flujo documentado); llama.cpp, Ollama, vLLM y TGI no se mencionan en la model card, y su compatibilidad con este adaptador no está documentada.
- Latencia y throughput: no disponibles; solo se conoce el tiempo de entrenamiento (2 horas en RTX 5080 para 3.000 pasos de 16 recortes).

## Comparativa con modelos similares

No hay benchmarks comparativos publicados frente a OCR específicos de birmano, y la model card solo compara v2 frente a v3 del propio adaptador. Como referencia de categoría, se puede señalar el modelo base sobre el que se construye: MinerU2.5-Pro-2605-1.2B, de 1,2B parámetros, licencia Apache 2.0, sin capacidad documentada para birmano; Parabaik añade esa capacidad mediante un LoRA de 19M parámetros entrenados. No se dispone de datos de benchmarks frente a alternativas OCR de birmano (por ejemplo, surya-ocr en versión birmana, mencionado solo como conjunto de pruebas), por lo que la comparativa cuantitativa figura como no disponible.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| parabaik (este) | 19M en adaptador sobre base de 1,2B | No disponible | Birmano | Apache 2.0 | LoRA rango 16, CER 5,25 % en 1.034 recortes |
| MinerU2.5-Pro-2605-1.2B | 1,2B | No disponible | No disponible (no lee birmano según el autor) | Apache 2.0 | Modelo base, no incluido en el repositorio |
| Alternativas OCR de birmano | No disponible | No disponible | No disponible | No disponible | No hay datos comparativos en la información disponible |

## Limitaciones y advertencias

- La escritura a mano no es utilizable: 42,09 % de CER y solo un 3,0 % de recortes leídos sin error.
- Opera sobre recortes, no sobre páginas completas; el diseño de página y las tablas completas no se han evaluado.
- No se ha probado en documentos empresariales reales, pese a que se entrenó con facturas y recibos sintéticos.
- Puede quedarse repitiendo texto, sobre todo en secuencias largas de un mismo símbolo.
- Salida únicamente en Unicode; no genera Zawgyi, lo que requiere conversión posterior si el destino usa esa codificación.
- Sesgos conocidos: no se documentan; los datos de entrenamiento proceden de Wikipedia birmana, FineWeb-2 y escaneos de la Burma Library, lo que puede sesgar el vocabulario hacia esos registros.
- Riesgo de alucinación: el autor documenta bucles de repetición, sin cuantificarlos ni describir mecanismos de mitigación; en OCR la alucinación puede traducirse en caracteres inventados no detectables por el CER si el texto es plausible.
- Licencia: el adaptador es Apache 2.0 y el modelo base también, pero las fuentes de datos mantienen sus propias licencias (CC BY-SA 4.0, ODC-By 1.0, CC BY-NC-SA 4.0 en testing, SIL OFL 1.1, CC BY 4.0); el conjunto surya-ocr-burmese-books es CC BY-NC-SA 4.0 y se usó solo para pruebas, nunca para entrenamiento.
- Caveat de producción: fijar la revisión del modelo base es obligatorio para cargar el adaptador; hay que validar el modelo en el dominio real antes de automatizar procesos, dado que la única evaluación publicada es sobre recortes de biblioteca y libros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinaunglin/parabaik
- Modelo base MinerU2.5-Pro-2605-1.2B: https://huggingface.co/opendatalab/MinerU2.5-Pro-2605-1.2B
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Burmese OCR data (Alexander Beatson): https://huggingface.co/datasets/alexbeatson/burmese_ocr_data
- Dataset surya-ocr-burmese-books (solo pruebas): https://huggingface.co/datasets/pndaza/surya-ocr-burmese-books
- Dataset Burmese Handwritten Sentence Dataset (solo pruebas): https://huggingface.co/datasets/DatarrX/Burmese-Handwritten-Sentence-Dataset
- Imagen de portada (Met Museum, CC0): https://www.metmuseum.org/art/collection/search/744940
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
