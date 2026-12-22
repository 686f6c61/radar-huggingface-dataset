# phanerozoic/oasis

## Resumen

Oasis es un modelo multimodal de vision-lenguaje desarrollado por Cactus Compute (publicado bajo la cuenta `phanerozoic` en Hugging Face) que convierte una fotografia en un registro JSON estructurado con la descripcion de la escena, los objetos detectados con cajas y mascaras, el texto leido mediante OCR, las relaciones entre objetos y una traza de razonamiento breve. Ademas, dado un formulario, rellena campos de opcion multiple, conteos, texto y coordenadas. Es un finetune de `Cactus-Compute/mirage` orientado a despliegue en CPU mediante un motor C++17 disenado para residir en cache L3.

Su relevancia radica en la compresion extrema: el modelo completo de siete idiomas ocupa 14,1 MB en disco frente a los 21,6 MB de Mirage, con un conjunto de trabajo de decodificacion en caliente de 10,38 MiB y un pico de RSS de 144 MiB. Emplea cuantizacion de 1, 2 y 3 bits en tablas de engramas y embeddings, y ejecuta inferencia en CPU x86 (AVX2/F16C) y Arm de 64 bits sin GPU. El pipeline declarado es `image-text-to-text` y soporta ingles, aleman, frances, espanol, italiano, neerlandes y polaco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con encoder HConvGLU (84 bandas), cuello y cabeza de deteccion de objetos, rama de prototipos de mascara y decoder autorregresivo con engramas y cross-attention |
| Parametros totales | no disponible (peso en disco de 14,1 MB tras cuantizacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 1-bit (tablas de engramas), 2-bit (lector de texto), 3-bit (tabla de embeddings), 4-bit (matrices de enrutamiento `mhc_phi`), 6-bit per-channel (bandas HConvGLU del encoder), 8-bit int8 (bandas HConvGLU de 8 bits o menos), float32 (fallback via `OASIS_EXACT=1`) |
| Idiomas soportados | en, de, fr, es, it, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | `oasis.oasis` (formato propio del motor C++17); repo de 0,7 GB |

## Arquitectura y entrenamiento

Oasis parte de `Cactus-Compute/mirage` y se reentrena de extremo a extremo con quantizacion-aware training. El encoder contiene 84 bandas HConvGLU cuantizadas a enteros per-channel de 6 bits (2,1 MB frente a 4,3 MB a 12 bits) mediante destilacion de caracteristicas sobre COCO `train2017`. El cuello y la cabeza de deteccion se refinan sobre COCO `train2017` con regresion de cajas GIoU y calibracion de picos, preservando propuestas de vocabulario abierto. Las ramas de prototipos y coeficientes de mascara combinan destilacion de fronteras del profesor con supervision soft-Dice sobre poligonos.

El decoder comprime ambas tablas de engramas a codigos de 1 bit Walsh-Hadamard con signo y escala, y la tabla de embeddings de tokens a 3 bits (14,10 MB totales en disco), entrenado con destilacion KL de vocabulario completo sobre descripciones en siete idiomas y formularios calibrados sobre cajas detectadas por el propio estudiante. El lector de texto de 2 bits se entrena con TextOCR, ICDAR2013 train, IIIT5K train y lineas sinteticas ajustadas en los siete idiomas, activando las 306 clases del charset. El motor C++17 mantiene las caches KV de cross-attention y self-attention por grupo en float de 16 bits sobre AVX2/F16C y Arm de 64 bits, y ejecuta multiplicaciones Walsh-Hadamard de 2, 3 y 4 bits con kernels bloqueados de 4 filas.

## Capacidades

- Generacion de descripciones de escena en JSON valido de forma consistente (0 registros invalidos de 300 fotos COCO frente a 58 de Mirage).
- Deteccion de objetos con cajas en escala 0-1000 por eje y puntuaciones de confianza.
- Segmentacion de instancias con mascaras en formatos `largest`, `polygons`, `merged` y `bitmap`.
- OCR multilingue con 306 clases de charset, incluyendo letras acentuadas de scripts europeos.
- Extraccion estructurada de formularios: campos `enum`, `integer`, texto y referencias a cajas (`x-source`, `x-of`).
- Traza de razonamiento breve controlable mediante la opcion `reasoning`.
- Control de descripcion mediante `keywords`, umbrales `conf` y `text_conf`, y limites `max_objects`, `max_text_lines`, `max_tokens`.
- Soporte de siete idiomas de descripcion (en, de, fr, es, it, nl, pl) con validacion de etiquetas no soportadas.
- Ejecucion en CPU sin GPU, con multihilo via OpenMP (`OMP_NUM_THREADS`).

## Casos de uso

- Digitalizacion de formularios en movil o dispositivo embebido: `model.extract` rellena campos de opcion multiple, conteos y texto sobre cajas detectadas en 85 ms en x86, adecuado para aplicaciones de campo sin GPU.
- Lectura de senales y carteles multilingues: el lector de texto de 2 bits alcanza 81,9% de palabras leidas en ICDAR2013 (CER 0,124) y 57,8% en recortes ajustados con acentos, util en escenarios europeos con caracteres acentuados.
- Inventario y conteo de objetos en retail: la deteccion con F1 0,342 en COCO y mascaras con IoU 0,685 permite generar registros JSON con cajas y poligonos para auditoria automatica.
- Accesibilidad visual en dispositivos de bajo consumo: con 10,38 MiB de conjunto de trabajo en caliente y 144 MiB de pico de RSS, cabe en cache L3 y puede ejecutarse en portatiles o mini-PC con Arm de 64 bits.
- Pipelines de anotacion automatica de imagenes: el JSON garantizado (0 invalidos de 300 fotos COCO) elimina reintentos en procesos de etiquetado masivo sobre conjuntos tipo COCO.
- Asistentes de escena para robots o drones ligeros: la descripcion con relaciones entre objetos y traza de razonamiento permite alimentar planificadores de bajo nivel en 204 ms por foto en x86.
- Extraccion de datos de documentos escaneados con formularios: la combinacion de OCR y campos estructurados con referencias a cajas (`x-source: bbox`, `x-of`) simplifica la trazabilidad de cada valor extraido.

## Benchmarks y rendimiento

Datos publicados por el autor comparando Oasis con su modelo base Mirage:

| Metrica | Mirage | Oasis |
|---|---:|---:|
| Peso en disco | 21,6 MB | 14,1 MB |
| Describir foto, x86 | 912 ms | 204 ms |
| Leer texto en foto, x86 | 848 ms | 39 ms |
| Rellenar formulario de 4 campos, x86 | 650 ms | 85 ms |
| Registros no JSON valido (de 300 fotos COCO) | 58 | 0 |
| Registros vacios a `conf` 0,5 (de 300 fotos COCO) | 2 | 0 |
| ICDAR2013 palabras leidas (CER) | 80,9% (0,145) | 81,9% (0,124) |
| IIIT5K palabras leidas (CER) | 77,6% (0,520) | 79,1% (0,504) |
| Palabras con acentos en recorte ajustado (CER) | 35,4% (0,425) | 57,8% (0,250) |
| Letras acentuadas recuperadas | 0,7% | 28,9% |
| COCO objetos, F1 (P / R) | 0,273 (0,249 / 0,302) | 0,342 (0,382 / 0,309) |
| COCO mascara bitmap IoU | 0,670 | 0,685 |
| COCO contorno relleno IoU | 0,673 | 0,681 |

Los tiempos son medianas sobre 24 fotos en x86. Los objetos se evaluan sobre 100 imagenes de COCO val2017 a IoU 0,5. El texto acentuado se mide sobre 500 lineas sinteticas en los siete idiomas con fuentes no usadas en entrenamiento.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para inferencia en CPU. Pico de RSS de 144 MiB y conjunto de trabajo en caliente de 10,38 MiB.
- GPU recomendadas: no disponibles ni necesarias; el motor es C++17 con kernels AVX2/F16C y Arm de 64 bits.
- CPU: x86 con AVX2/F16C o Arm de 64 bits; el build usa `-march=native` en x86. Usa todos los procesadores menos uno en maquinas de cuatro o menos; `OMP_NUM_THREADS` fija el numero de hilos.
- Cabe en cualquier equipo consumer: portatiles, mini-PC y dispositivos embebidos con L3 de 12 MiB o superior.
- Despliegue: compilacion con `python oasis.py build` (GCC, Clang o MSVC, con OpenMP) y uso via CLI (`python oasis.py photo.jpg '{"language": "de"}'`) o API Python (`Oasis("oasis.oasis")`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 204 ms para describir una foto, 39 ms para leer texto y 85 ms para un formulario de cuatro campos en x86 (medianas sobre 24 fotos).

## Comparativa con modelos similares

| Modelo | Parametros / peso | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oasis | 14,1 MB en disco | no disponible | COCO F1 0,342; ICDAR2013 CER 0,124; 0 JSON invalidos/300 | Apache 2.0 | Hugging Face (`phanerozoic/oasis`) |
| Mirage (base) | 21,6 MB en disco | no disponible | COCO F1 0,273; ICDAR2013 CER 0,145; 58 JSON invalidos/300 | no disponible en la informacion proporcionada | Hugging Face (`Cactus-Compute/mirage`) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento de deteccion moderado: F1 de 0,342 en COCO implica falsos positivos y falsos negativos frecuentes; el recall es 0,309.
- OCR con acentos limitado: aunque mejora respecto a Mirage (28,9% de letras acentuadas recuperadas), mas del 70% de letras acentuadas no se recuperan.
- CER alto en IIIT5K (0,504), lo que indica errores frecuentes en texto de escena no controlado.
- El modelo esta comprimido a 1-3 bits en varias componentes, con posible perdida de precision frente a modelos de mayor tamano.
- No se especifica longitud de contexto; el limite efectivo depende de `max_tokens` y de la longitud de la traza de razonamiento.
- Solo siete idiomas de descripcion; etiquetas de idioma no soportadas devuelven error.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `Cactus-Compute/mirage` tiene licencia no disponible en la informacion proporcionada; conviene verificar sus terminos antes de produccion.
- El motor requiere compilacion nativa C++17 con OpenMP; no hay artefactos precompilados mencionados.
- Riesgo de alucinacion en descripciones y relaciones entre objetos no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phanerozoic/oasis
- Modelo base: https://huggingface.co/Cactus-Compute/mirage
- Dataset OCR: https://huggingface.co/datasets/MiXaiLL76/TextOCR_OCR
- Dataset COCO: https://huggingface.co/datasets/detection-datasets/coco
