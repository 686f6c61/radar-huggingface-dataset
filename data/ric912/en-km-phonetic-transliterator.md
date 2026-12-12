# ric912/en-km-phonetic-transliterator

## Resumen

El modelo `en-km-phonetic-transliterator` es un transliterador fonético inglés-khmer desarrollado por el usuario ric912 (Richard Cheam). Su función es convertir una palabra o nombre en inglés a su representación fonética en escritura khmer, sin traducir el significado. Por ejemplo, "coffee" se convierte en ខូហ្វ៊ី y "Johnson" en ចនសុន. Es relevante para tareas de normalización de préstamos lingüísticos y nombres propios en textos khmer, así como para front-ends de síntesis de voz.

Se trata de un transformer encoder-decoder a nivel de carácter entrenado desde cero, sin modelo base preentrenado. Tiene 2,6 millones de parámetros, con d_model 192, 3 capas de encoder y 3 de decoder, 4 cabezas de atención y feed-forward de 512. El vocabulario de entrada cubre las letras a-z y el de salida 78 caracteres khmer. Se distribuye como un archivo `model.npz` de 10,5 MB con arrays NumPy y metadatos JSON, y se ejecuta únicamente en CPU mediante el paquete `khmer-translit`.

El modelo se presenta explícitamente como una vista previa de investigación (research preview): la calidad fonética no ha sido validada de forma independiente y las métricas reportadas miden la coincidencia con grafías de referencia especificadas por el autor, no la precisión fonética real. Aun así, resulta interesante por su enfoque ligero, su entrenamiento desde cero con datos minados automáticamente y su runtime sin dependencias de PyTorch ni GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder a nivel de carácter (sequence to sequence) |
| Parametros totales | 2,6 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrada de hasta 32 letras (una sola palabra) |
| Tipos de cuantizacion | No disponible (pesos en NumPy, sin cuantización documentada) |
| Idiomas soportados | Inglés (entrada) y khmer (salida) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `model.npz` (arrays NumPy más entrada JSON de metadatos) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-decoder a nivel de carácter entrenado desde cero, sin modelo base preentrenado. La dimensión del modelo es 192, con 3 capas de encoder y 3 de decoder, 4 cabezas de atención y una capa feed-forward de 512. El vocabulario de entrada son las letras a-z y el de salida 78 caracteres khmer. La inferencia utiliza búsqueda por haz (beam search) de anchura 4 y devuelve hasta 8 candidatos ordenados por `log_score`, que es una log-probabilidad del modelo para ordenar candidatos y no una confianza calibrada.

El entrenamiento se realizó con 9.735 pares inglés-khmer y 296 pares adicionales reservados para pérdida de validación. Los datos se minaron automáticamente de texto web khmer donde una grafía khmer va seguida de la palabra inglesa entre paréntesis, por ejemplo "ចនសុន (Johnson)". Las fuentes son el subconjunto khmer `khm_Khmr` de FineWeb-2 (un shard, 9.807 pares) y el volcado de Wikipedia en khmer del 2026-10-01 (693 pares), con 469 pares presentes en ambas fuentes. Los filtros exigen que la palabra inglesa esté en el CMU Pronouncing Dictionary, no parezca khmer romanizado, pase un filtro de ruido y no esté relacionada con ninguna palabra de evaluación. No se usaron datos sintéticos ni etiquetas escritas a mano; un modelo de transliteración interno anterior ayudó a seleccionar y alinear los pares, pero sus salidas nunca se usaron como etiquetas. El procedimiento fue AdamW con learning rate 1e-3, 500 pasos de calentamiento y decaimiento coseno, weight decay 0.01, label smoothing 0.1 y batch 128, durante 40 épocas, eligiendo la mejor época (27) sobre un conjunto separado de 86 palabras revisadas. El entrenamiento completo llevó unos 15 minutos en la CPU de un portátil.

## Capacidades

- Transliteración fonética de palabras y nombres ingleses a escritura khmer, sin traducción del significado.
- Normalización de la entrada: NFKC Unicode, minúsculas, eliminación de acentos, apóstrofos y guiones (por ejemplo, "O'Neil" pasa a "oneil" y "Wi-Fi" a "wifi").
- Generación de hasta 8 candidatos de grafía por palabra, ordenados por log-probabilidad, con búsqueda por haz de anchura 4.
- Rechazo explícito de entradas no válidas con un estado: texto vacío (`empty`), varias palabras (`unsupported_multiword`), dígitos o caracteres khmer u otros (`unsupported_characters`) y más de 32 letras (`too_long`). El modelo nunca trunca ni adivina.
- Procesamiento por lotes mediante línea de comandos, con una línea JSON por entrada y salida en el mismo orden, y códigos de salida 0 (todo correcto), 1 (alguna entrada rechazada) y 2 (errores de uso o modelo ausente o corrupto).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Elaboración de glosarios de préstamos ingleses en khmer: el modelo genera borradores de grafía fonética para que un revisor humano los valide, adecuado por su bajo coste y su ejecución en CPU.
- Front-ends de síntesis de voz en khmer: convertir nombres y palabras inglesas incrustadas en un texto a una representación khmer pronunciable antes de la síntesis.
- Normalización de nombres propios en pipelines de datos: dado un nombre inglés como "Johnson", obtener candidatos de grafía khmer para su uso en bases de datos o índices de búsqueda.
- Preprocesamiento en sistemas de traducción o localización: generar representaciones fonéticas de marcas y términos técnicos que no deben traducirse, con revisión posterior por un lector khmer.
- Herramienta de escritorio o CLI para periodistas y traductores: el comando `khmer-translit predict` permite procesar listas de palabras por lotes y obtener JSONL para su revisión.
- Prototipado e investigación en transliteración de bajo recurso: al ser un modelo pequeño entrenado desde cero con datos minados, sirve como línea base reproducible para experimentos académicos.
- Integración en aplicaciones sin GPU: al requerir solo NumPy y ejecutarse en CPU con tiempos de carga de 0,15 s, puede embeberse en entornos con recursos limitados.

## Benchmarks y rendimiento

| Conjunto de prueba | Palabras | La respuesta principal coincide con la referencia | La referencia está entre las 4 mejores |
|---|---|---|---|
| Préstamos y nombres ingleses, grafías de referencia revisadas por el autor | 165 | 16,7% | 40,4% |
| Mismas clases de palabras, grafías sugeridas por un LLM y verificadas por muestreo | 400 | 30,1% | 51,3% |

Notas sobre estas cifras: cada palabra tiene una única grafía de referencia, por lo que una grafía fonéticamente correcta pero escrita de otra forma cuenta como error, lo que infravalora la utilidad. Las referencias no fueron revisadas de forma independiente: las cifras miden coincidencia con esas grafías, no precisión fonética, y no son un resultado de benchmark general. Reentrenamientos con otras semillas aleatorias dieron 15,1% y 16,0% en el primer conjunto de prueba.

Rendimiento medido en un Intel Core i7-8750H, en un proceso nuevo: tiempo de carga de 0,15 s. El resto de medidas de velocidad y throughput no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta únicamente en CPU y no requiere GPU.
- GPU recomendadas: ninguna; no se necesita GPU.
- Cabe en cualquier ordenador de consumo: el archivo `model.npz` ocupa 10,5 MB y el runtime usa solo NumPy.
- Software: Python 3.10–3.12 y NumPy ≥ 2 (probado con 2.2.6). No requiere PyTorch ni acceso a red tras la instalación.
- Opciones de despliegue: paquete `khmer-translit` desde PyPI, con CLI (`khmer-translit predict`) y API de Python (`Transliterator.from_pretrained()`); también se puede pasar el archivo `model.npz` directamente. No es compatible con vLLM, llama.cpp, Ollama ni TGI, y `AutoModel.from_pretrained` no puede cargarlo.
- Latencia y throughput: tiempo de carga medido de 0,15 s; el resto de latencias y el throughput no están disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de transliteración fonética inglés-khmer en la documentación proporcionada. Se indica "no disponible" para esta sección.

## Limitaciones y advertencias

- Vista previa de investigación: la calidad fonética no ha sido validada de forma independiente y las métricas miden coincidencia con grafías de referencia del autor, no precisión fonética.
- No es un modelo de traducción: solo escribe cómo suena una palabra inglesa en khmer, no traduce su significado.
- No admite frases ni oraciones: solo una palabra o nombre por entrada, con un máximo de 32 letras.
- No procesa khmer romanizado ("sok sabay") ni nombres que deban leerse en su idioma original en lugar de en inglés.
- Riesgo de grafías incorrectas o inconsistentes: la coincidencia exacta con la referencia es del 16,7% en el conjunto principal, por lo que se recomienda revisión por un lector khmer antes de publicar cualquier grafía.
- Sesgos potenciales derivados de los datos minados automáticamente de FineWeb-2 y Wikipedia en khmer, que pueden sobrerrepresentar ciertos dominios o convenciones de escritura.
- El `log_score` no es una confianza calibrada y no debe usarse como umbral de fiabilidad en producción.
- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribución y compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- No es un checkpoint de Transformers: no puede cargarse con `AutoModel.from_pretrained` ni desplegarse en servidores de inferencia estándar como vLLM o TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ric912/en-km-phonetic-transliterator
- Paquete en PyPI: https://pypi.org/project/khmer-translit/
- Repositorio en GitHub: https://github.com/richardcheam/khmer-transliterator
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
