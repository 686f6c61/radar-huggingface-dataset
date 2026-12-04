# OmgItsAmmer/urdu-nastaliq-ocr-qwen3vl-2b-GGUF

## Resumen

Urdu Nastaliq OCR es un modelo especializado en reconocimiento óptico de caracteres (OCR) para texto urdu escrito en caligrafía nastaliq, desarrollado por el usuario independiente OmgItsAmmer. Se trata de un ajuste fino mediante LoRA del modelo multimodal Qwen3-VL-2B-Instruct, distribuido en formato GGUF para su ejecución con llama.cpp en CPU, sin necesidad de GPU ni conexión a internet. El modelo está diseñado para una única tarea: recibir una imagen (foto, escaneo o manuscrito) de texto urdu y devolver el texto transcrito en escritura urdu.

La relevancia del modelo radica en la dificultad intrínseca del nastaliq, un estilo caligráfico en el que las letras se unen y las palabras descienden hacia la izquierda, lo que rompe la mayoría de herramientas OCR convencionales. El autor documenta que Tesseract, el modelo base Qwen3-VL-2B sin ajuste y el modelo Qaari 0.1 fallan en distintos escenarios (manuscritos, fotos de páginas tipográficas, bucles de generación). Este ajuste busca resolver esos fallos con un modelo pequeño (~1.720 millones de parámetros) y desplegable localmente, preservando la privacidad de documentos.

El modelo se entrenó en tres rondas incrementales (v1, v2, v3) sobre un total de aproximadamente 130.000 ejemplos, combinando líneas sintéticas, páginas de noticias, manuscritos de tableta re-renderizados como fotos de cuaderno y una segunda tipografía (Noto Nastaliq Urdu). La versión actual (v3) alcanzó una pérdida de evaluación final de 0,127.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL-2B-Instruct) con adaptador LoRA r=32, alpha=64 sobre todas las capas lineales (modelo de lenguaje y visión) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens en la configuración de inferencia recomendada (`-c 8192`); entrenamiento con longitud máxima de 2.560 tokens |
| Tipos de cuantizacion | Q8_0 (1,83 GB) y Q4_K_M (1,11 GB); proyector de visión en f16 (0,82 GB) |
| Idiomas soportados | Urdu (ur) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-2B-Instruct, un transformer multimodal que procesa imágenes en parches de 32 píxeles y las proyecta al espacio del modelo de lenguaje. Sobre esta base se aplicó un ajuste fino con LoRA (r=32, alpha=64) en todas las capas lineales, tanto del modelo de lenguaje como del codificador visual, en precisión bf16, con batches empaquetados por presupuesto de tokens y longitud máxima de 2.560 tokens. El entrenamiento se realizó con transformers 5.24, PEFT 0.22 y torch 2.14 sobre una única RTX 3090.

El entrenamiento se estructuró en tres rondas incrementales: v1 (82.670 ejemplos, 5,4 h, 18,0 GB de VRAM pico) con líneas sintéticas nastaliq de una tipografía, páginas de noticias y manuscritos de tableta; v2 (22.366 ejemplos, 2,6 h, 17,8 GB) re-renderizando los mismos datos como fotos (manuscrito sobre papel rayado, líneas apiladas en páginas multilínea); y v3 (25.569 ejemplos, 1,9 h, 11,4 GB) añadiendo una segunda tipografía (Noto Nastaliq Urdu, licencia OFL). Las fuentes de datos son abiertas: PuristanLabs1/urdu-ocr-1M (MIT), oddadmix Qaari 0.1 news (MIT) y OUHD-L (CC BY 4.0, 311 escritores, división por escritor). Un hallazgo técnico destacable es el preprocesado de ampliación de imagen: al medir la altura de las letras a partir de las manchas de tinta conectadas (eliminando las líneas del papel) y ampliar la imagen hasta que las letras alcancen unos 48 píxeles, el CER de una página tipográfica de 13 líneas pasó del 163 % (bucle repetitivo) a aproximadamente el 12 %, y el de una foto de manuscrito en cuaderno del 54 % al 8 %, sin reentrenamiento. También se documenta que cerca de un tercio de las líneas sintéticas originales estaban erosionadas (con letras incompletas pero etiquetas completas), lo que enseñaba al modelo a adivinar palabras; las rondas v2 y v3 conservaron solo líneas con tinta sólida.

## Capacidades

- Reconocimiento de texto urdu en escritura nastaliq a partir de imágenes: líneas impresas, páginas completas y manuscritos.
- Transcripción de manuscritos sobre papel rayado y de líneas apiladas en páginas multilínea.
- Procesamiento de texto tipográfico en al menos dos tipografías (la sintética original y Noto Nastaliq Urdu).
- Ejecución completamente local en CPU con llama.cpp, sin conexión a internet ni clave de API.
- Interfaz conversacional mediante `/v1/chat/completions` con prompt de sistema para transcripción literal.
- Limpieza de salida integrada: colapso de palabras repetidas (4 o más veces seguidas) y caracteres repetidos (30 o más veces), sin alterar texto normal (0 de 651 textos de referencia modificados).
- Capacidad multimodal heredada del modelo base Qwen3-VL-2B (visión y texto), aunque el ajuste está orientado exclusivamente a OCR urdu.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Digitalización de archivos y bibliotecas: procesar escaneos de libros y documentos urdu antiguos o modernos en nastaliq para generar texto buscable, aprovechando la ejecución local en CPU que permite procesar lotes sin coste de API.
- Digitalización de prensa histórica: transcribir páginas de noticias urdu (el modelo se entrenó con páginas del dataset Qaari 0.1 news) para construir hemerotecas digitales consultables.
- Procesamiento de manuscritos personales: transcribir fotos de cuadernos y notas manuscritas en papel rayado, un escenario específicamente cubierto en la ronda v2 con datos de 311 escritores.
- Preservación de documentos privados: al ejecutarse íntegramente en local sin conexión, es adecuado para digitalizar documentos confidenciales (legales, médicos, administrativos) sin enviarlos a servicios en la nube.
- Evaluación de calidad de impresión y OCR: usar el modelo como referencia para comparar la legibilidad de distintas tipografías o calidades de escaneo, dado que el autor publica comparativas frente a Tesseract y Qaari 0.1.
- Integración en pipelines de digitalización con llama.cpp: desplegar el servidor `llama-server` con el GGUF Q4_K_M (1,11 GB) en máquinas sin GPU para procesar imágenes por lotes vía API compatible con OpenAI.
- Aplicaciones educativas o de accesibilidad: convertir material impreso en urdu a texto digital para lectores de pantalla o para búsqueda, con latencia de unos 3,5 s por línea manuscrita en CPU.

## Benchmarks y rendimiento

La model card no presenta una tabla formal de benchmarks estándar (MMLU, HumanEval, GSM8K), pero sí datos de evaluación propios y mediciones de rendimiento en CPU:

| Metrica | Valor |
|---|---|
| Perdida de evaluacion final (v3) | 0,127 (v2: 0,146) |
| CER en pagina tipografica de 13 lineas (tras ampliacion a ~48 px) | ~12 % (frente a 163 % con bucle repetitivo sin ampliacion) |
| CER en foto de manuscrito de cuaderno (tras ampliacion) | 8 % (frente a 54 % sin ampliacion) |
| Textos de referencia alterados por la limpieza de salida | 0 de 651 |

Rendimiento medido solo en CPU (Intel i7-13700KF, 8 hilos, sin GPU, una petición a la vez):

| Escenario | Q8_0 (1,8 GB) | Q4_K_M (1,1 GB) |
|---|---|---|
| RAM pico | 5,6 GB | 5,6 GB |
| Una linea manuscrita | ~3,5 s | ~2,7 s |
| 1-5 lineas impresas | ~31 s | ~24 s |
| Pagina tipografica de 13 lineas | no disponible (tabla truncada) | no disponible (tabla truncada) |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo está pensado para CPU. En GPU, el GGUF Q8_0 (1,83 GB) más el proyector de visión f16 (0,82 GB) caben holgadamente en cualquier GPU consumer con 4 GB o más.
- RAM pico medida: 5,6 GB tanto para Q8_0 como para Q4_K_M en CPU.
- GPU recomendadas: cualquiera con al menos 4 GB de VRAM si se desea acelerar con `-ngl`; el autor entrenó en una RTX 3090, pero la inferencia documentada es en CPU.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, aunque el diseño prioriza CPU.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--mmproj` y `--jinja`; el repositorio incluye una aplicación web de comparación (`make demo`).
- Latencia y throughput: ~2,7-3,5 s por línea manuscrita y ~24-31 s para 1-5 líneas impresas en CPU (i7-13700KF, 8 hilos); no se documenta throughput con GPU.
- Recomendación de preprocesado: ampliar imágenes pequeñas hasta que las letras midan ~48 px de alto (`uocr.pages.prepare_for_reading` en el repositorio de código).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Urdu Nastaliq OCR (este modelo) | ~1.720 M | 8.192 tokens (inferencia) | OCR urdu nastaliq, GGUF para CPU | Apache 2.0 | Hugging Face (GGUF + LoRA) |
| Qwen3-VL-2B-Instruct (base) | ~1.720 M | no disponible en la informacion | Multimodal general | Apache 2.0 | Hugging Face |
| Qaari 0.1 Urdu OCR VL 2B Instruct | ~2.000 M (según nombre) | no disponible en la informacion | OCR urdu | no disponible en la informacion | Hugging Face (oddadmix) |
| Tesseract 5 con `urd` | no aplica (motor OCR clásico) | no aplica | OCR urdu clásico | Apache 2.0 | open source |

Según la model card, el modelo supera a los tres en sus pruebas: Tesseract falla en manuscritos y líneas impresas; el Qwen3-VL-2B base entra en bucles hasta el límite de tokens (tasa de error superior al 100 % en páginas); y Qaari 0.1 falla en fotos distintas de sus fuentes de entrenamiento y sobreescribe en páginas tipográficas. No se dispone de cifras comparativas completas en la información proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en urdu nastaliq; no está pensado para otros idiomas ni para otras escrituras urdu (p. ej., naskh).
- Riesgo de bucles repetitivos si la imagen es demasiado pequeña: es imprescindible el preprocesado de ampliación a ~48 px de altura de letra para evitar tasas de error superiores al 100 %.
- El modelo puede "adivinar" palabras cuando las letras están incompletas o erosionadas; el autor documenta este sesgo derivado de datos sintéticos con letras rotas.
- La limpieza de salida colapsa repeticiones, lo que podría enmascarar errores reales de repetición en el texto fuente (aunque el autor verifica que no altera texto normal en 651 referencias).
- Los datos de entrenamiento incluyen conjuntos sintéticos y de noticias; el rendimiento en dominios muy distintos (documentos legales, caligrafía decorativa, texto muy antiguo) no está validado, salvo una muestra de evaluación de un libro de 1908 que nunca se usó en entrenamiento.
- Las mediciones de CER proceden de transcripciones propias del autor en imágenes individuales, no de un benchmark público estandarizado.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las atribuciones de los datasets de origen (MIT, CC BY 4.0, SIL OFL 1.1).
- No se documentan evaluaciones de sesgos sociales ni de robustez frente a imágenes degradadas más allá de los casos descritos.
- La tabla de rendimiento en CPU está truncada en la información disponible para el caso de página tipográfica de 13 líneas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmgItsAmmer/urdu-nastaliq-ocr-qwen3vl-2b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset PuristanLabs1/urdu-ocr-1M: https://huggingface.co/datasets/PuristanLabs1/urdu-ocr-1M
- Dataset Qaari 0.1 news: https://huggingface.co/datasets/oddadmix/qaari-0.1-ocr-urdu-news-dataset-small
- Dataset OUHD-L (manuscrito urdu, DOI 10.5281/zenodo.20642162): https://huggingface.co/datasets/saad2002/ouhd-l-online-urdu-nastaliq-handwriting
- Tipografía Noto Nastaliq Urdu: https://fonts.google.com/noto/specimen/Noto+Nastaliq+Urdu
- Muestra de evaluación libro de 1908: https://huggingface.co/datasets/vettedlance/urdu-nastaliq-1908-eval-sample
- Baseline Qaari 0.1: https://huggingface.co/oddadmix/Qaari-0.1-Urdu-OCR-VL-2B-Instruct
