# Yesianrohn/OpenOCRv2

## Resumen

OpenOCRv2 es un sistema de OCR (reconocimiento optico de caracteres) desarrollado por el equipo OpenOCR y publicado en el repositorio de Hugging Face `Yesianrohn/OpenOCRv2`. Resuelve dos tareas complementarias: deteccion de regiones de texto en escenas y documentos, y reconocimiento del texto contenido en esas regiones. Se distribuye como tres submodelos independientes (detector, reconocedor CTC y reconocedor autorregresivo) que pueden combinarse libremente y cargarse por separado mediante el parametro `subfolder=`.

La arquitectura combina un backbone compacto HGNetV2-B4 con adaptadores deformables para la deteccion, y un encoder visual derivado de SVTRv2 (bloques ConvNeXt locales seguidos de self-attention global con RoPE bidimensional) para el reconocimiento. El reconocedor CTC predice todas las posiciones en paralelo, mientras que el AR decodifica token a token. Los tres modelos suman menos de 70 millones de parametros en total, lo que permite inferencia en CPU y en GPU de consumo.

Su relevancia actual radica en la cobertura multilingue: ambos reconocedores soportan 229 idiomas en 10 sistemas de escritura (latin, cirilico, chino simplificado y tradicional, japones, coreano, arabe, devanagari, bengali, tailandes y tibetano) sin necesidad de especificar el idioma de entrada. La licencia Apache 2.0 y el tamano reducido del repositorio (0,3 GB) facilitan su integracion en pipelines de digitalizacion documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector: HGNetV2-B4 con adaptadores deformables y representacion de contornos (LRANet + Prism). Reconocedores: encoder visual derivado de SVTRv2 (ConvNeXt local + self-attention global con RoPE 2D) con cabeza CTC o decoder autorregresivo |
| Parametros totales | 9,4M (detector) + 22,0M (Rec-CTC) + 36,7M (Rec-AR); 68,1M en total |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | 229 idiomas en 10 sistemas de escritura: latin, cirilico, chino simplificado y tradicional, japones, coreano, arabe, devanagari (hindi), bengali (bangla), tailandes y tibetano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Desglose por submodelo:

| Subcarpeta | Modelo | Parametros | Peso en disco |
|---|---|---:|---:|
| `det/` | OpenOCRv2-Det | 9,4M | 36 MB |
| `rec_ctc/` | OpenOCRv2-Rec-CTC | 22,0M | 85 MB |
| `rec_ar/` | OpenOCRv2-Rec-AR | 36,7M | 141 MB |

## Arquitectura y entrenamiento

El detector parte de la investigacion del equipo OpenOCR en representacion de contornos de bajo rango (LRANet) y anade la supervision densa y dispersa complementaria de Prism. Sobre un backbone HGNetV2-B4 compacto incorpora adaptadores deformables en los strides 8 y 16 para seguir la geometria variable de las regiones de texto, lo que le permite modelar texto inclinado, curvo o en perspectivas complejas.

Los reconocedores extienden SVTR y SVTRv2. Su encoder visual combina bloques ConvNeXt locales con self-attention global y embeddings posicionales rotatorios bidimensionales. Ambos comparten el diseno del encoder pero se entrenan con pesos independientes: el reconocedor AR decodifica un token cada vez a partir de las caracteristicas 2D, mientras que el CTC agrupa (pool) a lo largo de la altura y predice todas las posiciones en paralelo. Cualquiera de los dos puede emparejarse con el mismo detector. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de RLHF o DPO.

## Capacidades

- Deteccion de regiones de texto en escenas naturales y documentos, con salida de cuadrilateros por region.
- Reconocimiento de texto en 229 idiomas y 10 sistemas de escritura sin especificar el idioma de entrada.
- Dos modos de reconocimiento: CTC (mayor rendimiento y menor latencia) y AR (mayor precision, decodificacion token a token).
- OCR de pagina completa con ordenacion de lectura configurable: `"top_left"` (por defecto) o `"layout"` (agrupa regiones en filas y lee columnas separadas de izquierda a derecha).
- Puntuacion de confianza (`rec_score`) por region reconocida.
- API programatica en Python con `transformers` y `torch`: `det.detect()`, `rec.recognize()` y `det.ocr()`.
- Ejecucion en CPU y en GPU CUDA de forma transparente segun disponibilidad.
- No dispone de tool calling, modo de razonamiento ni capacidades de audio.

## Casos de uso

- Digitalizacion de archivo documental: `det.ocr(image, rec)` procesa paginas completas y devuelve el texto en orden de lectura, adecuado para convertir escaneos en texto indexable con la opcion `reading_order="layout"` en documentos con columnas.
- Extraccion de texto en imagenes de producto y catalogos: el detector localiza etiquetas y el reconocedor multilingue extrae nombres y descripciones en 229 idiomas sin configurar el idioma por imagen.
- Procesamiento de documentos administrativos multilingues: la cobertura de latin, cirilico, arabe, devanagari y chino permite tramitar formularios y cartas de distintos paises con un unico pipeline.
- Lectura de senalizacion y texto en escena para aplicaciones de accesibilidad: el detector con adaptadores deformables maneja texto inclinado o en perspectiva, y el reconocedor AR prioriza precision en carteles y rotulos.
- Pipeline de alto rendimiento en servidor CPU: con el reconocedor CTC (22M parametros) y el detector (9,4M), el sistema completo cabe en memoria modesta y puede procesar lotes de imagenes sin GPU.
- Verificacion de calidad en lineas de produccion: la puntuacion `rec_score` por region permite descartar o marcar lecturas de baja confianza en inspeccion de etiquetas impresas.
- Extraccion de texto de capturas y documentos para RAG: el texto reconocido puede alimentar indices vectoriales en aplicaciones de busqueda documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el sistema completo en precision completa (68,1M parametros en total); el detector solo requiere unos 36 MB de pesos.
- GPU recomendadas: cualquier GPU CUDA con al menos 1-2 GB de memoria libre es suficiente; no se requiere A100 ni H100.
- Cabe en GPU de consumo: si, en cualquier RTX con soporte CUDA, e incluso en CPU.
- Opciones de despliegue: `transformers` con `torch` (unica via documentada, con `trust_remote_code=True`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Dependencias documentadas: `torch==2.14.0`, `transformers==5.22.2`, `safetensors==0.8.0`, `numpy==2.2.6`, `pillow==12.3.0` y `opencv-python-headless==5.0.0.93` (esta ultima solo necesaria para el recorte de `det.ocr(...)`). No requiere `torchvision`.
- Latencia y throughput estimados: no disponibles. La model card indica cualitativamente que CTC es mas rapido que AR, sin cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada; la comparativa cuantitativa no esta disponible. A modo de referencia estructural, OpenOCRv2 se posiciona como alternativa compacta (menos de 70M de parametros) a sistemas OCR basados en modelos de vision-lenguaje de mayor tamano, con la ventaja de licencia Apache 2.0 y soporte de 229 idiomas.

## Limitaciones y advertencias

- No se han publicado datos de sesgos; el rendimiento por idioma o sistema de escritura puede variar y no esta cuantificado.
- Riesgo de alucinacion en el reconocedor AR: al decodificar token a token puede generar caracteres plausibles en regiones de baja calidad; conviene filtrar por `rec_score`.
- El reconocedor CTC puede ser menos preciso que el AR en texto complejo o poco comun, segun la propia model card.
- No se documenta la longitud maxima de texto por region ni el tamano maximo de imagen soportado.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero el codigo remoto (`trust_remote_code=True`) debe auditarse antes de desplegarlo en produccion.
- Requiere versiones muy especificas de `torch` y `transformers`; incompatibilidades con `torchvision` pueden provocar errores de importacion (`operator torchvision::nms does not exist`).
- El repositorio tiene 0 descargas registradas en el momento de la consulta, lo que sugiere una adopcion limitada y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Yesianrohn/OpenOCRv2
- Informe tecnico (arXiv:2612.19433): https://arxiv.org/abs/2612.19433
- Demo en vivo: https://huggingface.co/spaces/hugging-apps/openocrv2
- LRANet (arXiv:2306.15142): https://arxiv.org/abs/2306.15142
- Prism (arXiv:2611.26254): https://arxiv.org/abs/2611.26254
- SVTR (arXiv:2205.00159): https://arxiv.org/abs/2205.00159
- SVTRv2 (arXiv:2411.15858): https://arxiv.org/abs/2411.15858
- Guia de instalacion de PyTorch: https://pytorch.org/get-started/locally/
