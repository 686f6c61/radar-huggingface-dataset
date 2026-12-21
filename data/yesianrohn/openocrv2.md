# Yesianrohn/openocrv2

## Resumen

OpenOCRv2 es un sistema de OCR (reconocimiento óptico de caracteres) publicado en Hugging Face por el usuario Yesianrohn, que combina un detector de texto y dos reconocedores independientes. El paquete cubre tanto la detección de regiones de texto en escenas y documentos como su transcripción, y destaca por su soporte de 229 idiomas repartidos en 10 sistemas de escritura (latino, cirílico, chino simplificado y tradicional, japonés, coreano, árabe, devanagari, bengalí, tailandés y tibetano) sin necesidad de especificar el idioma de entrada.

El sistema se distribuye en tres subcarpetas con pesos safetensors: un detector de 9,4 M de parámetros (36 MB) y dos reconocedores de 22,0 M (CTC, 85 MB) y 36,7 M (AR, 141 MB). El repositorio completo ocupa 0,3 GB, lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia en CPU o en GPU de consumo. La licencia es Apache 2.0, lo que facilita su integración en productos comerciales.

Su relevancia actual radica en que ofrece una alternativa open source compacta frente a pipelines OCR propietarios o modelos de visión-lenguaje de gran tamaño, con la flexibilidad de elegir entre un reconocedor rápido (CTC, predicción paralela) y uno orientado a precisión (AR, decodificación autorregresiva) usando el mismo detector.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector: LRANet/Prism con backbone HGNetV2-B4 y adaptadores deformables; reconocedores: encoder visual derivado de SVTRv2 (ConvNeXt local + self-attention global con RoPE 2D) con cabeza CTC o decoder autorregresivo |
| Parametros totales | 9,4 M (det) + 22,0 M (rec_ctc) o 36,7 M (rec_ar); el sistema completo con AR suma 46,1 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje con ventana de contexto; procesa imágenes) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión original; no se documentan variantes cuantizadas) |
| Idiomas soportados | 229 idiomas en 10 sistemas de escritura: latino, cirílico, chino simplificado y tradicional, japonés, coreano, árabe, devanagari (hindi), bengalí (bangla), tailandés y tibetano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (subcarpetas `det/`, `rec_ctc/`, `rec_ar/`) |

## Arquitectura y entrenamiento

El detector (`det/`) hereda la representación de contorno de bajo rango de LRANet y la supervisión densa y dispersa complementaria de Prism. Utiliza un backbone compacto HGNetV2-B4 con adaptadores deformables en los strides 8 y 16 para seguir la geometría variable del texto. Los reconocedores (`rec_ctc/` y `rec_ar/`) extienden SVTR y SVTRv2: un encoder visual con bloques ConvNeXt locales seguido de self-attention global con embeddings posicionales rotatorios bidimensionales. Ambos reconocedores comparten el diseño de encoder pero se entrenan con pesos independientes.

La diferencia clave está en la decodificación. El reconocedor AR decodifica un token cada vez a partir de las características bidimensionales, lo que prioriza la precisión a costa de latencia. El reconocedor CTC agrupa las características a lo largo de la altura y predice todas las posiciones en paralelo, lo que prioriza el throughput. Cualquiera de los dos puede emparejarse con el mismo detector. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, algo esperable en un modelo OCR.

## Capacidades

- Detección de texto en escenas y documentos mediante contornos poligonales (`det.detect()`).
- Reconocimiento de texto en imágenes ya recortadas (`rec.recognize()`) o pipeline completo con recorte y OCR (`det.ocr()`).
- Soporte de 229 idiomas en 10 sistemas de escritura sin especificar el idioma de entrada.
- Dos modos de reconocimiento seleccionables: CTC (rápido, paralelo) y AR (preciso, autorregresivo).
- Ordenación de lectura configurable: `"top_left"` por defecto o `"layout"` para páginas completas, que agrupa regiones en filas y lee columnas separadas de izquierda a derecha.
- Devuelve puntuación de reconocimiento (`rec_score`), texto y cuadrilátero (`quad`) por región.
- Ejecución en CPU y GPU (CUDA) con detección automática del dispositivo.
- No dispone de tool calling, modo de razonamiento ni capacidades de audio o visión general más allá del OCR.

## Casos de uso

- Digitalización de archivos y documentos históricos: el pipeline `det.ocr()` con `reading_order="layout"` permite procesar páginas completas respetando columnas y filas, adecuado para digitalizar prensa, libros o expedientes con maquetación compleja.
- Extracción de texto en aplicaciones móviles o de escritorio: al pesar el sistema completo menos de 0,3 GB y funcionar en CPU, puede embeberse en herramientas de escaneo de recibos, tarjetas de visita o formularios sin depender de servicios en la nube.
- Procesamiento de documentos multilingües: con 229 idiomas y 10 escrituras, es útil en entornos administrativos o de comercio internacional donde conviven documentos en árabe, devanagari, chino o cirílico sin necesidad de configurar el idioma por documento.
- Automatización de entrada de datos en back office: la salida estructurada por regiones (puntuación, texto y cuadrilátero) permite mapear campos de formularios o facturas a un esquema posterior con reglas o modelos ligeros.
- Indexación y búsqueda de contenido en imágenes: extraer el texto de capturas, carteles o fotos para alimentar un motor de búsqueda o un sistema RAG documental.
- Control de calidad en líneas de producción: inspección de etiquetas, códigos impresos o marcajes en envases usando el reconocedor CTC cuando la latencia es crítica y el AR cuando se requiere máxima exactitud.
- Accesibilidad: transcripción de texto presente en imágenes para lectores de pantalla o generación de subtítulos descriptivos en aplicaciones de asistencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el sistema completo con AR suma 46,1 M de parámetros (unos 185 MB en fp32 o 92 MB en fp16), por lo que la inferencia cabe holgadamente en cualquier GPU con 1-2 GB de VRAM libres; con CTC el total baja a 31,4 M de parámetros.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 son más que suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna, y también en CPU.
- Opciones de despliegue: la model card documenta el uso con `torch` y `transformers` mediante `AutoModel.from_pretrained(..., trust_remote_code=True)` y `subfolder=`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo OCR de este tipo.
- Latencia y throughput: no se han publicado cifras concretas. Cualitativamente, la model card indica que CTC es el reconocedor más rápido y AR el más preciso pero más lento por su decodificación token a token.
- Dependencias: `torch`, `transformers`, `safetensors`, `numpy`, `pillow` y `opencv-python-headless` (esta última solo para el paso de recorte de `det.ocr()`). No requiere `torchvision`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenOCRv2 | 31,4-46,1 M (según reconocedor) | Imagen (sin ventana de contexto) | 229 en 10 escrituras | Apache 2.0 | Hugging Face |
| Tesseract | No disponible | Imagen | Decenas de idiomas | Apache 2.0 | Open source |
| PaddleOCR | No disponible | Imagen | Decenas de idiomas | Apache 2.0 | Open source |
| EasyOCR | No disponible | Imagen | Decenas de idiomas | Apache 2.0 | Open source |

No se dispone en la información proporcionada de cifras de parámetros, contexto ni benchmarks de los modelos comparables, por lo que la comparativa se limita a licencia, disponibilidad y cobertura idiomática declarada.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo ni sobre su comportamiento en dominios específicos (manuscritos, texto degradado, baja resolución).
- Riesgo de alucinación: al ser un modelo OCR, el riesgo se traduce en errores de transcripción o regiones mal detectadas; la model card no documenta tasas de error por idioma o escritura.
- La cobertura de 229 idiomas se declara de forma agregada, pero no se detalla el rendimiento por idioma; los idiomas con menos datos de entrenamiento pueden degradarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el código de modelado se carga con `trust_remote_code=True`, lo que implica ejecutar código del repositorio y conviene revisarlo antes de desplegarlo en producción.
- Dependencia de `opencv-python-headless` para el recorte en `det.ocr()`; sin ella solo funcionan `det.detect()` y `rec.recognize()` sobre imágenes ya recortadas.
- La model card advierte de un error común de `transformers` que sugiere instalar `cv2`; el paquete correcto es `opencv-python-headless`.
- Posible conflicto con `torchvision` si el entorno no está limpio; se recomienda un entorno virtual nuevo con las versiones indicadas.
- El repositorio tiene 0 descargas en el momento de la consulta, lo que sugiere un modelo reciente o poco validado por la comunidad; conviene evaluarlo con datos propios antes de adoptarlo.
- No se documentan variantes cuantizadas ni soporte para despliegue en formatos como ONNX o TensorRT.

## Enlaces

- Hugging Face: https://huggingface.co/Yesianrohn/openocrv2
- Informe técnico: https://arxiv.org/abs/2612.19433
- Demo: https://huggingface.co/spaces/hugging-apps/openocrv2
- LRANet: https://arxiv.org/abs/2306.15142
- Prism: https://arxiv.org/abs/2611.26254
- SVTR: https://arxiv.org/abs/2205.00159
- SVTRv2: https://arxiv.org/abs/2411.15858
