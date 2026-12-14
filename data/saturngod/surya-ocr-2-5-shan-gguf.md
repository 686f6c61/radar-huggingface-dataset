# saturngod/surya-ocr-2.5-shan-gguf

## Resumen

Surya OCR 2.5 Shan (GGUF, Q8_0) es una cuantización en formato GGUF del modelo `saturngod/surya-ocr-2.5-shan`, que a su vez es un ajuste fino de `datalab-to/surya-ocr-2.5` (desarrollado por Datalab) especializado en reconocimiento óptico de caracteres (OCR) para texto en shan (ၽႃႇသႃႇတႆး), una lengua del grupo tai que emplea el alfabeto birmano. El autor de la cuantización y del ajuste fino es saturngod.

El modelo resuelve el problema de digitalizar texto en shan a partir de imágenes de páginas o líneas, un caso de bajos recursos para el que la mayoría de sistemas OCR comerciales no ofrece soporte fiable. Al estar empaquetado en GGUF con un codificador visual separado (`mmproj`), puede ejecutarse en CPU, Apple Silicon o GPUs modestas mediante llama.cpp, sin necesidad de hardware de datacenter.

Es relevante ahora porque democratiza el OCR de una lengua minoritaria en hardware de consumo: el modelo de texto Q8_0 ocupa 628 MB y el codificador visual f16 unos 205 MB, con un total de pesos de aproximadamente 589 millones de parámetros. La arquitectura subyacente es de tipo vision-language (image-text-to-text) con una familia declarada como `qwen3_5` en el soporte de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (image-text-to-text); familia declarada `qwen3_5` en llama.cpp |
| Parametros totales | 588.763.968 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (modelo de texto) + f16 (codificador visual/proyector) |
| Idiomas soportados | shan (shn) |
| Licencia | Surya OCR license (license: other, license_name: surya-ocr-license) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un sistema de dos componentes: un codificador visual con su proyector exportado en f16 (`mmproj-surya-ocr-2.5-shan-f16.gguf`, 205 MB) y un modelo de lenguaje de texto cuantizado a 8 bits (`surya-ocr-2.5-shan-Q8_0.gguf`, 628 MB). La conversión se realizó con `convert_hf_to_gguf.py` de llama.cpp usando `--outtype q8_0 --no-mtp`; el checkpoint de origen no dispone de cabeza de predicción multi-token (MTP). El codificador visual se exportó con `--mmproj --outtype f16`.

Un detalle técnico relevante es el tokenizador: Surya emplea tokenización a nivel de carácter sin fusiones BPE. Para que llama.cpp cargue el vocabulario, el archivo fija `tokenizer.ggml.pre = "default"` y añade una fusión de relleno (`"a a"`), igual que hace el GGUF oficial de Datalab; según el autor, esto no afecta a la tokenización real. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el ajuste fino al shan.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) de texto en shan a partir de imágenes de páginas, líneas o párrafos.
- Conversión de imagen a texto (pipeline image-text-to-text) con salida en el alfabeto birmano usado por el shan.
- Funcionamiento en modo conversacional a través de la API compatible con OpenAI de `llama-server`.
- Ejecución en CPU, Apple Silicon y GPU pequeñas gracias al formato GGUF y a la cuantización Q8_0.
- Recomendación de decodificación greedy (`--temp 0`) para maximizar la fidelidad del OCR.
- Soporte de recortes por línea o párrafo, que según el autor produce mejores resultados que páginas completas.
- No se documenta soporte de tool calling, agentes, visión general más allá del OCR ni audio.

## Casos de uso

- Digitalización de archivos históricos en shan: el modelo puede procesar recortes de líneas de manuscritos o impresos escaneados y devolver la transcripción en alfabeto birmano, lo que permite construir corpus textuales buscables a partir de colecciones físicas.
- Preservación lingüística y corpus para investigación: investigadores de lenguas tai pueden convertir páginas de publicaciones en shan a texto plano para análisis lingüístico, alineación o entrenamiento de modelos posteriores.
- Digitalización de prensa y boletines locales: recortando cada columna o párrafo de un escaneo, el modelo transcribe el contenido para su publicación en portales web o bases de datos.
- Accesibilidad y traducción asistida: la transcripción OCR sirve como primer paso de pipelines de traducción shan-castellano o shan-inglés, al alimentar un modelo de traducción con texto limpio.
- Procesamiento por lotes en servidor modesto: mediante `llama-server` con API compatible con OpenAI, se puede desplegar un servicio de OCR interno en una máquina sin GPU dedicada, procesando colas de imágenes con decodificación greedy.
- Integración en aplicaciones de escritorio o móviles: el tamaño reducido (menos de 1 GB en total) permite empaquetar el modelo en herramientas locales de digitalización que funcionen sin conexión.
- Enriquecimiento de metadatos documentales: extraer texto de portadas, encabezados y pies de página para generar índices y facilitar la búsqueda dentro de repositorios digitales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: en torno a 1 GB para cargar ambos archivos (628 MB del modelo de texto Q8_0 + 205 MB del `mmproj` f16), más el espacio de trabajo del contexto y de la imagen.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre; también funciona en CPU y Apple Silicon. No requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en tarjetas modestas (por ejemplo, GTX 1650, RTX 3050 o superiores) y en equipos con memoria unificada.
- Opciones de despliegue: `llama-mtmd-cli` (línea de comandos) y `llama-server` (API compatible con OpenAI) de llama.cpp. Se requiere una compilación reciente de llama.cpp con soporte de visión `qwen3_5`.
- Latencia y throughput: no disponible en la información proporcionada; dependerá del hardware y del tamaño de las imágenes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| saturngod/surya-ocr-2.5-shan-gguf | ~589 M | no disponible | shan | Surya OCR license | GGUF (Q8_0 + mmproj f16) |
| datalab-to/surya-ocr-2.5 | no disponible | no disponible | multilingüe (según modelo base) | Surya OCR license | safetensors |
| saturngod/surya-ocr-2.5-shan | ~589 M (según metadatos del cuantizado) | no disponible | shan | Surya OCR license | safetensors |

La comparación con otros sistemas OCR de código abierto (por ejemplo, Tesseract o PaddleOCR) no está disponible en la información proporcionada, y no se han publicado métricas que permitan contrastar su precisión frente a ellos.

## Limitaciones y advertencias

- Especializado exclusivamente en shan: no está pensado para otros idiomas y su rendimiento fuera de esa lengua no está documentado.
- El modelo de texto no puede leer imágenes sin el archivo `mmproj`; es obligatorio descargar ambos.
- Requiere una compilación reciente de llama.cpp con soporte de visión `qwen3_5`; versiones antiguas no cargarán el modelo.
- La tokenización es a nivel de carácter con una fusión de relleno añadida; aunque el autor indica que no afecta, conviene validar la salida en producción.
- Riesgo de alucinación y de errores de transcripción en imágenes de baja calidad, manuscritos o layouts complejos; se recomienda procesar recortes de línea o párrafo.
- Licencia "Surya OCR license" (license: other): es necesario revisar los términos del modelo base `datalab-to/surya-ocr-2.5` antes de cualquier uso comercial.
- Sin datos publicados de benchmarks, contexto máximo ni evaluación de sesgos; la validación corre a cargo del usuario.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saturngod/surya-ocr-2.5-shan-gguf
- Modelo base del ajuste fino: https://huggingface.co/saturngod/surya-ocr-2.5-shan
- Modelo original de Datalab: https://huggingface.co/datalab-to/surya-ocr-2.5
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
