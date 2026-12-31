# readakshar/akshar-ocr-folio

## Resumen

Akshar OCR Folio (v4.4) es un ajuste fino de parametros completos en BF16 de PaddlePaddle/PaddleOCR-VL-1.6, un modelo multimodal de tipo image-text-to-text de 0,9B de parametros (905.601.648 pesos segun los metadatos del Hub). Lo desarrolla el equipo de ReadAkshar dentro de su pila abierta de digitalizacion historica de literatura clasica india, y esta especializado en OCR de impresiones tipograficas de tipos metalicos en devanagari de los siglos XIX y principios del XX, incluyendo sanscrito y marcas vedicas de svara (udatta, anudatta y svarita).

El modelo resuelve un problema concreto: los escaneos de ediciones historicas en devanagari presentan tipografia metalica irregular, tinta desigual y diacriticos vedicos (U+0951 y U+0952) que los OCR genericos suelen perder o confundir. La ficha del autor declara un CER del 2,02% en bandas de sanscrito metalico del siglo XIX, del 2,95% en paginas acentuadas del Rigveda y del 7,35% en paginas completas de un conjunto de validacion de 211 paginas, con una tasa de bucles de repeticion del 0,83% (2 de 240 casos).

Es relevante por su licencia Apache-2.0 heredada del modelo base, por su procedencia de entrenamiento declarada como dominio publico anterior a 1931 mas renders sinteticos con fuentes SIL OFL (sin conjuntos restringidos ni no comerciales), y por su compatibilidad con el pipeline de transformers y con endpoints. El repositorio ocupa 1,8 GB y el modelo se publico el 30 de diciembre de 2026, sin descargas ni valoraciones registradas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text: codificador de vision NaViT dinamico de 27 capas y decodificador ERNIE de 18 capas (PaddleOCR-VL) |
| Parametros totales | 905.601.648 (aproximadamente 0,9B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el checkpoint se distribuye en BF16 |
| Idiomas soportados | Sancrito (sa) e hindi (hi), con enfasis en devanagari historico y marcas vedicas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (requiere custom_code y la libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de PaddleOCR-VL-1.6, que combina un codificador de vision NaViT (Native Resolution Vision Transformer) dinamico de 27 capas con un decodificador tipo ERNIE de 18 capas. El ajuste se realizo sobre todos los parametros en precision BF16, sin congelar componentes. La entrada es una imagen (o una region recortada de una pagina) junto con un prompt conversacional en el que la instruccion habitual es "OCR:", y la salida es el texto transcrito.

La informacion disponible no detalla el numero de tokens de entrenamiento ni la composicion completa del dataset, pero si la procedencia: impresiones de archivo en devanagari de dominio publico anteriores a 1931 y renders sinteticos de tipos metalicos generados con fuentes SIL OFL. El autor declara no haber usado conjuntos restringidos o no comerciales. Como innovacion practica, la calibracion del modelo se realizo para bandas horizontales de 3 a 5 lineas (con un lado maximo de aproximadamente 1000 a 1536 px) y para paginas limpias de una sola columna, de modo que dividir paginas densas en bandas reduce el CER de forma notable frente a alimentar la pagina completa reducida. Tambien se menciona un entrenamiento con "cooldown" sobre paginas reales sin collage para reducir bucles de repeticion (tasa declarada del 0,83% en 240 casos). No se indica si hubo RLHF o DPO; no disponible.

## Capacidades

- Reconocimiento optico de caracteres sobre imagenes de texto impreso, con pipeline image-text-to-text.
- Transcripcion de devanagari de tipos metalicos historicos de los siglos XIX y principios del XX.
- Preservacion de marcas vedicas de acento svara: udatta y anudatta (U+0951 y U+0952) en paginas del Rigveda.
- Procesamiento de recortes en bandas horizontales de 3 a 5 lineas, ademas de paginas limpias de una sola columna.
- Interfaz conversacional mediante plantilla de chat (chat template) del procesador, con prompts del tipo "OCR:".
- Generacion determinista recomendada en la ficha del autor (do_sample=False) con hasta 1024 tokens nuevos.
- Soporte de custom_code en transformers, lo que implica cargar codigo remoto del repositorio.
- No se documentan capacidades de tool calling, function calling, agentes, vision general fuera de OCR, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalizacion masiva de ediciones historicas en sanscrito: se recortan las paginas escaneadas en bandas de 3 a 5 lineas, se envian al modelo con el prompt "OCR:" y se recompone el texto por bandas; el CER declarado del 2,02% en bandas de sanscrito metalico lo hace adecuado para corpus academicos que requieren transcripcion fiel.
- Recuperacion de textos vedicos con acentos: el modelo conserva las marcas udatta y anudatta (U+0951 y U+0952), lo que permite reconstruir ediciones acentuadas del Rigveda sin perder informacion prosodica (CER declarado del 2,95%).
- Construccion de corpus paralelos para investigacion linguistica: la transcripcion de paginas de validacion multi-edicion (CER del 7,35% en 211 paginas) sirve como primera pasada para alinear ediciones y generar datos de entrenamiento posteriores.
- Catalogacion automatica de fondos bibliotecarios antiguos: el modelo transcribe encabezados, pies de pagina y anotaciones en devanagari, lo que permite indexar fondos de bibliotecas sin transcripcion manual completa.
- Generacion de datos sinteticos verificables: al ser un ajuste sobre un modelo pequeno (0,9B) con licencia Apache-2.0, puede desplegarse en instalaciones locales para procesar material sensible o con derechos de digitalizacion restringidos sin salida a servicios externos.
- Integracion en servicios de investigacion via API: el autor publica un servidor MCP sin autenticacion y una API abierta en readakshar.com, de modo que el OCR puede consumirse desde flujos de trabajo de investigacion sobre su biblioteca digital.
- Procesado por lotes en GPU de consumo: con 0,9B de parametros, un solo dispositivo permite procesar miles de bandas de linea en un flujo nocturno de digitalizacion, reduciendo el coste frente a modelos multimodales de mayor tamano.
- Evaluacion comparativa de OCR historico: su licencia y su origen declarado lo hacen util como linea base reproducible en estudios sobre OCR de escrituras indicas historicas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card, sobre conjuntos de validacion de dominio historico:

| Conjunto de evaluacion | Akshar OCR Folio (v4.4) | Notas |
|---|---:|---|
| 19th-Century Metal-Type Sanskrit Bands (metal_sa_cer) | 2,02% CER | Baja frente al 5,11% de checkpoints anteriores de pagina completa (2,5x) |
| Rigveda Accented Pages (rigveda_cer) | 2,95% CER | Conserva las marcas vedicas udatta y anudatta (U+0951, U+0952) |
| Full-Page Held-Out Val-211 (val211_ft_cer) | 7,35% CER | Libros historicos de sanscrito de varias ediciones |
| Band Loop / Repetition Rate (n=240) | 0,83% (2 de 240) | Entrenado con cooldown sobre paginas reales sin collage |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estandar de OCR general en la informacion disponible. Tampoco se proporcionan cifras del modelo base PaddleOCR-VL-1.6 para comparar directamente.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 del checkpoint suman aproximadamente 1,8 GB (el tamano declarado del repositorio), por lo que la inferencia puede ejecutarse con menos de 4 GB de VRAM, incluyendo cache de activaciones para imagenes de hasta 1536 px de lado.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, incluidas RTX 3060, RTX 3090, RTX 4090, A6000, A100 y H100; los modelos de gama alta no aportan ventaja de memoria, solo mayor concurrencia de peticiones.
- Cabe en GPU de consumo: si; por ejemplo, RTX 3050 de 8 GB, RTX 3060 de 12 GB, RTX 4060 o superiores.
- Tambien es viable la inferencia en CPU, aunque con mayor latencia; no se confirman velocidad ni throughput en la informacion disponible.
- Opciones de despliegue: transformers con AutoModelForImageTextToText y AutoProcessor (segun el ejemplo de la ficha), con device_map="auto". El tag endpoints_compatible sugiere compatibilidad con el servicio de endpoints de Hugging Face. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y el tag custom_code indica que se necesita cargar codigo remoto del repositorio.
- Latencia y throughput: no disponibles. La model card recomienda do_sample=False y max_new_tokens=1024 para transcripciones completas de banda.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Notas |
|---|---:|---|---|---|---|
| Akshar OCR Folio v4.4 | 0,9B (905.601.648) | No disponible | 2,02% CER en bandas de sanscrito metalico del XIX; 2,95% CER en Rigveda acentuado; 7,35% CER en 211 paginas completas | Apache-2.0 | Ajuste especifico para devanagari y sanscrito historico |
| PaddleOCR-VL-1.6 (modelo base) | 0,9B | No disponible | No disponible en la informacion proporcionada | Apache-2.0 (heredada) | Modelo base generico; el autor indica que el ajuste mejora su dominio |
| OCR genericos para devanagari (alternativas) | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de comparativas con otras alternativas de la misma categoria (mismo tamano o misma tarea de OCR historico en devanagari) en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: el modelo esta especializado en devanagari impreso con tipos metalicos historicos y en marcas vedicas; su comportamiento en escritura manuscrita, imprenta moderna o escrituras indicas distintas no esta documentado ni disponible.
- El CER sobre paginas completas (7,35%) es notablemente peor que el de bandas de linea (2,02%): procesar paginas densas sin segmentar es un uso suboptimo y el autor recomienda explicitamente el recorte en bandas.
- Tasa de repeticion residual declarada del 0,83% en 240 casos, con la posibilidad de bucles en transcripciones largas; se recomienda postprocesado y deteccion de repeticiones.
- Riesgo de alucinacion de caracteres y diacriticos en imagenes con baja calidad de escaneo; no se han publicado evaluaciones de calibracion ni de confianza por caracter.
- Cobertura de idiomas limitada a sanscrito e hindi; no hay evidencia declarada de soporte para otras lenguas ni para texto en alfabeto latino.
- Requiere cargar codigo remoto (custom_code) desde el repositorio de Hugging Face, lo que conlleva revisar el codigo antes de ejecutarlo en entornos de produccion.
- Licencia Apache-2.0 heredada del modelo base, sin restricciones adicionales declaradas para uso comercial; no obstante, el usuario debe verificar que los datos de entrada que procesa cumplan con sus propias condiciones de digitalizacion.
- Repositorio recien publicado (30 de diciembre de 2026) con zero descargas y zero valoraciones: no existe validacion independiente de las cifras declaradas por el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/readakshar/akshar-ocr-folio
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
- Biblioteca digital ReadAkshar: https://readakshar.com
- Benchmark Panini Sandhi (CC0-1.0): https://huggingface.co/datasets/readakshar/panini-sandhi-bench
- Space interactivo Chandas & Scripture X-Ray: https://huggingface.co/spaces/readakshar/sanskrit-xray
- Servidor MCP: https://readakshar.com/docs/mcp
- API abierta: https://readakshar.com/api/v1/
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
