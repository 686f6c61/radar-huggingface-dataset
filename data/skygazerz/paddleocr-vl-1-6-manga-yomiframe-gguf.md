# SkyGazerZ/PaddleOCR-VL-1.6-manga-yomiframe-GGUF

## Resumen

PaddleOCR-VL-1.6-manga-yomiframe-GGUF es un ajuste fino del modelo multimodal PaddleOCR-VL-1.6 de PaddlePaddle, especializado en el reconocimiento de texto japonés en recortes de páginas de manga. Lo publica el usuario SkyGazerZ como parte del proyecto YomiFrame, un traductor de manga, y se distribuye en formato GGUF (BF16) para el servidor multimodal de llama.cpp. El modelo resuelve un problema muy concreto: leer una única región de texto recortada de una página de manga (bocadillos, narración, cartelas y elementos de página como títulos, créditos o avisos) y devolver el texto japonés exacto, sin traducir ni explicar.

El modelo base es PaddleOCR-VL-1.6, un modelo de visión-lenguaje orientado a OCR. El ajuste fino se realizó mediante LoRA sobre el codificador visual, el proyector y el decodificador, empleando el conjunto Manga109 (release de 2026-05-21) junto con filas sintéticas generadas con fuentes con licencia SIL Open Font License. El resultado es un checkpoint de aproximadamente 466,6 millones de parámetros que se reparte en dos ficheros GGUF: el modelo de lenguaje (935.767.936 bytes) y el codificador visual más el proyector (881.769.760 bytes).

Su relevancia actual radica en que ofrece OCR de manga japonés ejecutable localmente con llama.cpp, con una mejora medida frente al modelo base tanto en precisión de lectura como, sobre todo, en la tasa de error de caracteres sobre texto generado (0,52 % frente a 10,95 %). Es una pieza de infraestructura para pipelines de traducción de manga, no un modelo conversacional generalista.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (codificador visual + proyector + decodificador de lenguaje); detalles internos no disponibles |
| Parametros totales | 466.654.208 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (única variante publicada) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo de lenguaje + mmproj para el codificador visual) |

## Arquitectura y entrenamiento

El modelo parte de PaddleOCR-VL-1.6 (revisión `132c45f52c0a26ed5a6b2f6bd8e3985794cc27dd`) y sigue una arquitectura de visión-lenguaje con un codificador visual, un proyector hacia el espacio del decodificador y un modelo de lenguaje que genera el texto reconocido. El ajuste se hizo con LoRA: rango 64 en el codificador visual y el proyector, rango 32 en el decodificador, con alpha el doble del rango. Se dio una pasada sobre aproximadamente 108.600 filas con batch 16, learning rate 1e-4 con warm-up y decaimiento coseno, en bf16. La fusión se aplicó con un blend de 0,75 (elegido sobre datos de validación), calculando cada tensor modificado como base + 0,75 × 2 × (B·A) en float32 y almacenándolo de nuevo en BF16. La conversión a GGUF se realizó con `convert_hf_to_gguf.py` de llama.cpp (release `b9842`) con `--outtype bf16` y `--mmproj` para el proyector.

Los datos de entrenamiento combinan dos fuentes. Por un lado, unas 90.100 filas extraídas de las cajas de texto de 9.522 páginas de 99 libros de Manga109, recortadas igual que lo hace el traductor; las etiquetas son las del dataset, contrastadas con las lecturas del modelo base y de HayaiOCR 2.7, y normalizadas con una convención de marcas tipográficas (raya larga como `——`, em dash de un carácter como `ー`, un `…` por cada tres puntos, como máximo tres `〜`). Por otro, unas 18.500 filas generadas con fuentes bajo SIL OFL (Noto Sans/Serif CJK, Zen Kaku Gothic New, Zen Maru Gothic, Shippori Mincho, Zen Old Mincho, Zen Antique, Yomogi, Zen Kurenaido, Klee One), cuyo texto se construye a partir de pares de palabras de las etiquetas de entrenamiento segmentadas con UniDic (unidic-lite). No se menciona RLHF ni DPO.

## Capacidades

- Reconocimiento de texto japonés en recortes de imagen de manga: bocadillos, narración, cartelas y elementos de página (títulos, créditos, avisos).
- Lectura de texto multilínea largo (artículos, sinopsis, avisos) con buena calidad según el autor.
- Preservación de marcas tipográficas tal como están impresas: rayas largas `——`, puntos contados (`…` por cada tres puntos), olas hasta tres `〜`, corazones de contorno `♡`.
- Salida estricta de solo texto: no traduce ni explica, siguiendo el prompt de entrenamiento.
- Procesamiento de una región recortada por petición a través de la API de chat de llama.cpp, con decodificación greedy y un máximo de 256 tokens nuevos.
- No cubre onomatopeyas dibujadas a mano ni escritura manual; el rōmaji (ruby) se omite.
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso; es un modelo de OCR de un solo paso.

## Casos de uso

- Traducción automática de manga: el modelo actúa como primer eslabón del pipeline de YomiFrame, convirtiendo cada recorte de bocadillo en texto japonés limpio que después se pasa a un traductor. Su especialización en convenciones tipográficas del manga reduce la necesidad de postprocesado.
- Digitalización y archivado de colecciones: permite extraer el texto de páginas escaneadas de Manga109 y de obras similares para construir índices de búsqueda o transcripciones, procesando un recorte por petición con decodificación greedy.
- Localización editorial asistida: un equipo de localización puede preprocesar capítulos completos, obtener el texto japonés de cada región y revisarlo manualmente, acelerando el flujo frente a la transcripción manual.
- Herramientas de lectura accesible: integrado en un visor, puede generar el texto de los bocadillos para lectores con discapacidad visual o para funciones de texto seleccionable sobre la imagen.
- Investigación en visión-lenguaje aplicada al manga: sirve como línea base reproducible (GGUF, licencia Apache-2.0, datos Manga109 documentados) para comparar técnicas de OCR sobre un dominio concreto.
- Despliegue local en estaciones de trabajo: al ejecutarse con `llama-server` y dos ficheros BF16 de menos de 1 GB cada uno, cabe en equipos sin GPU de gran capacidad, lo que facilita prototipado y pruebas sin infraestructura en la nube.
- Extracción de metadatos de página: los elementos de página (títulos, créditos, avisos) también se reconocen, lo que permite poblar fichas de obra o créditos de autor de forma semiautomática.

## Benchmarks y rendimiento

Evaluación sobre datos reservados (los diez libros de Manga109 no usados en entrenamiento y un conjunto generado sin filas de entrenamiento):

| Prueba | Este build | PaddleOCR-VL-1.6 base |
|---|---|---|
| Palabras leídas correctamente, 2.568 cajas de texto de diez libros reservados de Manga109 | 2.509 | 2.337 |
| Cajas sin texto de esos libros leídas como palabras (de 500) | 182 | 288 |
| Error de caracteres en texto generado | 0,52 % | 10,95 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los dos ficheros GGUF suman unos 1,82 GB en BF16; la inferencia requiere adicionalmente memoria para el contexto y los tensores de activación, no cuantificada en la información disponible.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cualquier GPU con al menos 2-3 GB de memoria libre debería poder alojar los pesos, aunque no se confirma.
- GPU de consumo: por el tamaño de los pesos, es plausible que quepa en GPU de consumo (por ejemplo, gama RTX xx60 o superior), pero no hay datos publicados que lo confirmen.
- Despliegue: llama.cpp mediante `llama-server -m PaddleOCR-VL-1.6-manga-yomiframe.gguf --mmproj PaddleOCR-VL-1.6-manga-yomiframe-mmproj.gguf --temp 0`. No se mencionan otras opciones (vLLM, TGI, Ollama).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.6-manga-yomiframe (este) | 466.654.208 | no disponible | 2.509/2.568 palabras correctas; CER 0,52 % en texto generado | Apache-2.0 | GGUF en Hugging Face |
| PaddleOCR-VL-1.6 (base) | no disponible | no disponible | 2.337/2.568 palabras correctas; CER 10,95 % en texto generado | Apache-2.0 | Hugging Face (PaddlePaddle) |
| HayaiOCR 2.7 | no disponible | no disponible | usado como referencia de contraste en la validación de etiquetas; sin cifras publicadas | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otros modelos de OCR de manga (parámetros, contexto o benchmarks) en la información proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en japonés; no soporta otros idiomas.
- Solo procesa una región recortada por petición; no está pensado para páginas completas ni para detección de regiones.
- Las onomatopeyas dibujadas a mano y la escritura manual siguen siendo difíciles; no se entrenó con datos de onomatopeyas.
- Una región que solo contiene dibujo puede recibir una lectura corta inventada; hay que alimentarlo únicamente con regiones que contengan texto.
- El rōmaji (ruby) se omite en la salida.
- La tasa de falsos positivos en cajas sin texto es apreciable: 182 de 500 cajas sin texto se leyeron como palabras, frente a 288 del modelo base; conviene filtrar resultados en producción.
- Riesgo de alucinación en regiones ambiguas o de baja calidad, derivado de la generación autoregresiva.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se entrenó con Manga109, cuyos cómics son cortesía de sus autores; el autor pide citar los trabajos correspondientes en uso académico y no se incluyen imágenes, etiquetas ni fuentes en el repositorio.
- Solo se publica la variante BF16; no hay cuantizaciones más pequeñas (Q4, Q8, etc.) en la información disponible.
- El modelo tiene un uso muy acotado (OCR de un recorte) y no debe emplearse como modelo conversacional general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SkyGazerZ/PaddleOCR-VL-1.6-manga-yomiframe-GGUF
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
- Conversor utilizado: llama.cpp release `b9842` (`convert_hf_to_gguf.py`)
- Dataset de entrenamiento: Manga109 (release 2026-05-21, anotaciones Manga109-v2026)
- Cita académica del dataset: Baek et al., «Manga109-v2026: Revisiting Manga109 Annotations for Modern Manga Understanding», ICML Workshop, 2026
- Cita del dataset original: Aizawa et al., «Building a Manga Dataset Manga109 with Annotations for Multimedia Applications», IEEE MultiMedia, 2020
