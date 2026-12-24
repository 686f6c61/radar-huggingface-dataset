# QuincySx/pp-ocrv6-small-coreml

## Resumen

PP-OCRv6 small coreml es una conversión nativa a Core ML del par detector y reconocedor de texto PP-OCRv6 Small de PaddleOCR. El proyecto lo mantiene el usuario QuincySx y su objetivo es llevar el pipeline OCR de dos etapas (detección de cajas de texto y reconocimiento CTC) a Apple Neural Engine y Metal GPU sin dependencias de runtime C++ de terceros. La transformación parte directamente de los pesos ONNX oficiales de PaddlePaddle y genera programas MIL con `EnumeratedShapes` estáticas para fijar las formas de entrada más frecuentes.

El interés actual de esta ficha radica en que ofrece una alternativa totalmente local para iOS 17+ y macOS 14+, con variantes precompiladas en FP16 y en cuantización simétrica de pesos INT8 (W8A16). El paquete completo de detección y reconocimiento ocupa 14,9 MB sin comprimir en FP16 y 7,9 MB en INT8, por lo que encaja en aplicaciones móviles sin añadir binarios pesados.

Las entradas se restringen a tres idiomas declarados (chino, inglés y japonés) y un vocabulario de 18.708 caracteres. El autor publica además un benchmark propio sobre 40 fotografías reales de menús y envases, así como una regla de post-procesado DB para detección y CTC greedy para reconocimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline OCR de dos modelos: detector DB (convnet con cabeza de segmentación) y reconocedor secuencial con CTC; ambos como programas Core ML MIL (`MLProgram`) con `EnumeratedShapes` estáticas |
| Parámetros totales | No disponible (solo se publican tamaños en disco: 14,9 MB FP16 y 7,9 MB INT8 para `det` + `rec`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No es un modelo de lenguaje; el reconocedor admite anchos de entrada de 160, 320, 640, 960 y 1536 píxeles con altura fija de 48 |
| Tipos de cuantización | FP16 y INT8 simétrico por canal solo en pesos (W8A16; activaciones en FP16) |
| Idiomas soportados | Chino (`zh`), inglés (`en`) y japonés (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mlmodelc` precompilado (Core ML), `characters.json`, script de conversión Python y `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

Los pesos originales provienen de PaddlePaddle PP-OCRv6 Small en ONNX (`PP-OCRv6_small_det_onnx` y `PP-OCRv6_small_rec_onnx`), bajo licencia Apache 2.0. La conversión a Core ML la realiza el script `convert-ppocr-coreml.py`, que traduce el protobuf ONNX a MIL sin pasar por PyTorch y genera binarios `.mlmodelc` con formas enumeradas para evitar recompilaciones en tiempo de ejecución.

El detector recibe una imagen BGR normalizada de `(1, 3, H, W)` con `mean=[0.485, 0.456, 0.406]` y `std=[0.229, 0.224, 0.225]` y devuelve un `prob_map` de `(1, 1, H, W)`. Las formas fijas son 1152×864 (vertical), 864×1152 (horizontal) y 960×960 (cuadrada). El reconocedor recibe `(1, 3, 48, W)` con BGR escalado a `[-1, 1]` y devuelve logits de `(1, T, 18710)`. El post-procesado DB usa umbral 0,2, puntuación media de caja 0,45 y unclip ratio 1,4; el CTC aplica argmax greedy, colapsa duplicados y elimina el índice 0 (blank) antes de mirar el vocabulario. No se publican detalles sobre la composición del dataset de entrenamiento original, número de tokens de texto, ni si hubo ajuste con RLHF o DPO.

## Capacidades

- Detección de regiones de texto, incluidas cajas rotadas, mediante el cabezal DB y post-procesado de caja mínima rotada.
- Reconocimiento de texto en chino, inglés y japonés con un vocabulario de 18.708 caracteres más espacio y token blank (18.710 clases de salida).
- Reconocimiento sobre fotografías de menús, envases y superficies con texto denso, inclinado o escrito a mano.
- Inferencia local en Apple Neural Engine y GPU Metal usando `MLComputeUnits.all`.
- Ejecución sin runtime C++ de terceros: los binarios Core ML los consume directamente el framework de Apple en iOS 17+ y macOS 14+.
- Soporte de dos variantes de peso intercambiables para ajustar tamaño de paquete y fidelidad.
- No incluye tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de entrar imagen y producir texto.

## Casos de uso

- Digitalización de menús de restaurante en una app iOS: se pasaría la foto del menú al detector (bucket horizontal 864×1152) y cada caja encontrada al reconocedor (bucket de `W` adecuado). El tamaño de 7,9 MB en INT8 permite incluir el modelo dentro del paquete sin inflar la descarga.
- Escaneo de etiquetas y envases en comercio minorista: la ventana FP16 con 90,7 % de recall sobre 43 frases de referencia es suficiente para extraer nombres de producto y datos regulatorios de una foto tomada con la cámara del dispositivo.
- Tareas de accesibilidad en macOS: un app que lea texto grande en carteles, pizarras o pantallas y lo reproduzca con VoiceOver. La inferencia en ANE evita bloquear la CPU y mantiene latencias de decenas de milisegundos.
- OCR incrustado en herramientas de captura de pantalla o notas: cada captura pasa por detección y reconocimiento antes de añadir el texto a un documento o buscador; el promedio de página completa de 157 ms permite un uso interactivo.
- Procesamiento documental a bordo para pymes: facturas, albaranes o recibos en papel con texto en chino o japonés se pueden digitalizar sin enviar imágenes a un servidor, lo que ayuda con requisitos de privacidad.
- Automatización de formularios en quioscos o terminales de autoservicio: leer campos impresos o rellenados a mano y pasarlos a un sistema de gestión; el modelo es lo bastante pequeño para estar en un iPad o un Mac mini y evita dependencias externas.
- Investigación en OCR móvil: punto de partida reproducible para comparar configuraciones de cuantización sobre Apple Silicon, ya que el repositorio publica script de conversión y checksums.

## Benchmarks y rendimiento

El autor publica un benchmark propio sobre 16 fotografías de referencia multilingües (43 frases de referencia en CJK y latín) y 16 menús difíciles con escritura a mano, pizarra, texto denso o inclinado, usando `MLComputeUnits.all`.

| Variante | Tamaño sin comprimir (`det` + `rec`) | Tarball | Recall de frases (43) | Líneas en 40 fotos / confianza media | `det` medio | Página completa media | Pico `phys_footprint` / RSS |
|---|---:|---:|---:|---:|---:|---:|---:|
| FP16 | 14,9 MB (4,9 + 10,0) | 12,58 MB | 39 / 43 (90,7 %) | 1.496 líneas / 0,9537 | 25,6 ms | 157,4 ms | 608,1 MB / 219,1 MB |
| INT8 (W8A16) | 7,9 MB (2,6 + 5,3) | 6,20 MB | 39 / 43 (90,7 %) | 1.486 líneas (-0,67 %) / 0,9529 | 24,8 ms | 158,9 ms | 667,6 MB / 266,1 MB |

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K u otros) porque el modelo no es un modelo de lenguaje. El propio autor señala que la versión INT8 reduce el tamaño un 47 % sin ganar velocidad y con un pico de memoria mayor (unos 60 MB más de `phys_footprint` y unos 47 MB más de RSS) por los buffers de descompresión del runtime Core ML.

## Requisitos de hardware

- Plataforma mínima: iOS 17+ o macOS 14+ para cargar los programas Core ML con las formas enumeradas.
- Memoria: pico de 608 MB (`phys_footprint`) en FP16 y de 668 MB en INT8 según el benchmark del autor; el RSS ronda los 219 MB y 266 MB respectivamente.
- Aceleradores: Apple Neural Engine y GPU Metal mediante `MLComputeUnits.all`; también funciona sobre CPU cuando no hay acelerador disponible.
- GPU equivalentes en otras plataformas no disponibles: los ficheros `.mlmodelc` solo son consumibles por Apple Silicon o dispositivos Apple; para A100, H100 o RTX 4090 habría que volver a los ONNX originales de PaddlePaddle.
- Despliegue: carga directa del `.mlmodelc` desde Swift o Objective-C con el framework Core ML; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI porque no es un modelo de texto generativo. Las formas enumeradas fijas obligan a redimensionar la entrada a 1152×864, 864×1152 o 960×960 (detección) y a uno de los cinco anchos (reconocimiento).
- Latencia: 25,6 ms de detección y 157,4 ms por página en FP16; 24,8 ms y 158,9 ms en INT8, medidos en Apple Silicon. No hay datos de throughput agregado.

## Comparativa con modelos similares

No se han proporcionado datos que permitan establecer una comparativa con otros modelos de la misma categoría. Como referencia estructural, podría compararse con las versiones ONNX originales de PaddlePaddle PP-OCRv6 Small o con otros OCR nativos de Apple, pero no se dispone de medidas comunes de este repositorio.

| Modelo | Parámetros | Contexto | Benchmark comparable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-OCRv6 small coreml (este) | No disponible | No aplica (OCR) | No disponible en fuentes externas; solo benchmark propio del autor | Apache 2.0 | Hugging Face, solo Core ML |
| PaddlePaddle/PP-OCRv6_small_det_onnx | No disponible | No aplica | No disponible | Apache 2.0 | ONNX oficial de PaddlePaddle |
| PaddlePaddle/PP-OCRv6_small_rec_onnx | No disponible | No aplica | No disponible | Apache 2.0 | ONNX oficial de PaddlePaddle |

## Limitaciones y advertencias

- Solo ejecutable en iOS 17+ y macOS 14+; los `.mlmodelc` no sirven en Linux, Android ni Windows.
- Vocabulario y dimensión de salida fijados a 18.710 clases; el autor documenta que hay que anteponer `""` en el índice 0 y añadir `" "` en el índice 18709 para el mapeo correcto del CTC. Un error aquí produce transcripciones vacías o erróneas.
- Idiomas limitados a `zh`, `en` y `ja`; no hay garantía para otros alfabetos o escrituras.
- Riesgo de error en escritura a mano o texto muy denso: la propia variante INT8 pierde aproximadamente un 0,7 % de líneas en pizarras densas o texto vertical y puede desviar diacríticos aislados en escritura difusa.
- El pico de memoria en INT8 es mayor que en FP16 por la descompresión en runtime; el ahorro de espacio no conlleva mejor velocidad.
- Las formas de entrada son estáticas: cualquier imagen fuera de los buckets (1152×864, 864×1152, 960×960 para detección) debe redimensionarse con relleno a cero, lo que puede afectar al umbral del detector.
- La licencia Apache 2.0 permite uso comercial y modificación, pero obliga a conservar `LICENSE-PaddleOCR.txt` y `NOTICE.txt` y a mantener los avisos de atribución a PaddlePaddle.
- El repositorio no tiene descargas ni likes al momento de la ficha y los pesos originales son de PaddlePaddle; conviene verificar los checksums `SHA256SUMS.txt` antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/QuincySx/pp-ocrv6-small-coreml
- Modelo base detector: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_onnx
- Modelo base reconocedor: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx
