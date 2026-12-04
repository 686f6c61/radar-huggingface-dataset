# tssandor/hungarian-diacritics-small

## Resumen

hungarian-diacritics-small es un modelo ONNX de restauración de diacríticos para húngaro desarrollado por MerahModels (cuenta de Hugging Face tssandor). No es un modelo generativo: es un etiquetador a nivel de carácter que predice, para cada vocal ya presente en el texto, una de cuatro clases de acento (`NONE`, `ACUTE`, `DIAERESIS`, `DOUBLE_ACUTE`). Resuelve un problema muy concreto del húngaro, idioma con nueve vocales acentuadas (`á, é, í, ó, ö, ő, ú, ü, ű`) en el que la ausencia de acento cambia el significado de la palabra (por ejemplo, *örült* frente a *őrült*, o *szel* frente a *szél*).

El modelo está pensado para texto escrito sin acentos en teclados móviles o extranjeros, para reparar la corrupción histórica de `ő/ű` en `õ/û` (codificación Latin-1) y para texto mixto húngaro-inglés con URLs y código. Su propuesta diferencial es la garantía de cero alucinación por construcción: no genera texto libre, sino que modifica únicamente las vocales existentes, conservando de forma determinista consonantes, mayúsculas, puntuación y longitud de cadena.

El artefacto principal es un ONNX Int8 de 9,21 MB (se incluye también una versión FP32 de 34,67 MB), con vocabulario de 193 caracteres y sin dependencia de tokenizer, PyTorch ni la librería `transformers`. Esto permite ejecución en CPU en milisegundos o en el navegador mediante `onnxruntime-web` y WebAssembly. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Etiquetador a nivel de carácter sobre vocales (predicción de clase de acento); arquitectura de red no detallada en la información disponible |
| Parametros totales | no disponible (tamaño de pesos: 9,21 MB Int8; 34,67 MB FP32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Int8 (principal) y FP32 |
| Idiomas soportados | húngaro (hu), inglés (en) como idioma secundario en texto mixto |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, versión FP32 incluida); vocabulario en `vocab.json`; script `restore_hu.py` |

## Arquitectura y entrenamiento

La model card describe un modelo de etiquetado a nivel de carácter con un vocabulario de 193 caracteres. En lugar de generar secuencias, el modelo opera sobre las vocales del texto de entrada (`a, e, i, o, u, õ, û`) y predice para cada una una de cuatro clases de acento: `NONE`, `ACUTE`, `DIAERESIS` y `DOUBLE_ACUTE`. Los acentos inválidos para una vocal concreta se enmascaran a `-inf` durante la decodificación, lo que restringe el espacio de salida a combinaciones lingüísticamente posibles. Consonantes, letras base, mayúsculas, puntuación y longitud de la cadena se preservan de forma determinista.

El modelo incorpora un modo conservador opcional mediante el parámetro `tau`: si se pasa `tau=0.85`, solo se modifica una vocal cuando la probabilidad predicha es mayor o igual a ese umbral, lo que resulta útil en texto ya limpio o mixto. Los datos de entrenamiento declarados en la model card son los corpus HuggingFaceFW/fineweb-2, HuggingFaceFW/finepdfs y HuggingFaceFW/fineweb-edu; no se especifica el número de tokens, la composición exacta del dataset ni si hubo etapas de ajuste adicionales (RLHF/DPO no aplica en este tipo de tarea). No se detalla la topología interna de la red (capas, dimensión oculta, mecanismo de atención) en la información disponible.

## Capacidades

- Restauración de diacríticos en húngaro sobre texto sin acentos, parcialmente acentuado o con codificación Latin-1 corrupta (`õ/û` reparados a `ő/ű`).
- Predicción contextual de pares mínimos dependientes de significado (*szel* frente a *szél*, *örült* frente a *őrült*).
- Preservación determinista de consonantes, mayúsculas, puntuación, URLs, rutas de fichero y sintaxis de código.
- Manejo de texto mixto húngaro-inglés (hunglish) sin introducir acentos en tokens ingleses.
- Modo conservador con umbral de confianza (`tau`) para minimizar ediciones en texto ya limpio.
- Ejecución en CPU y en navegador vía WebAssembly (`onnxruntime-web`), sin tokenizer externo.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio ni modo thinking; no es un modelo de propósito general.

## Casos de uso

- Normalización de texto de entrada en pipelines de NLP en húngaro: antes de pasar texto de usuario a un modelo mayor (clasificación, búsqueda, traducción), este restaurador devuelve acentos correctos en milisegundos en CPU, evitando el coste de invocar un LLM generativo.
- Corrección en clientes de mensajería y formularios web: integrado mediante `onnxruntime-web`, corrige acentos en el navegador sin enviar texto a un servidor, lo que es relevante para privacidad y latencia.
- Reparación de corpus legacy: textos antiguos con `ő/ű` corrompidos a `õ/û` por codificación Latin-1 se normalizan de forma segura, ya que el modelo no puede alterar caracteres fuera de las vocales objetivo.
- Preprocesado de datos para entrenamiento: limpieza de conjuntos de texto húngaro extraídos de web (HPLT, fineweb) antes de usarlos en ajuste fino, con una tasa declarada de falsos acentos del 0,00 % en URLs y código.
- Búsqueda y recuperación de información: indexar y consultar con acentos normalizados mejora la coincidencia en motores de búsqueda internos sobre documentación húngara.
- Protección de bloques de código en documentación técnica: al preservar rutas, URLs y sintaxis, puede aplicarse sobre README, issues y comentarios hunglish sin romper el código embebido.
- Accesibilidad y teclados alternativos: usuarios que escriben húngaro en teclados sin las teclas de acento obtienen texto correcto automáticamente.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| hungarian-diacritics-bench (minimal_pairs, test) | Minimal-Pair Target Accuracy (Int8 CPU y WASM) | 0,8934 |
| hungarian-diacritics-bench (hunglish_and_code, test) | Protected Token False-Accent Rate (Int8 CPU) | 0,003 |

Métricas adicionales citadas en la model card (sin entrada en el model-index):

| Metrica | Valor declarado |
|---|---|
| Precisión por palabra en prosa húngara no vista | 99,34 % |
| Precisión por palabra en texto web HPLT no visto | 99,16 % |
| Falsos acentos en URLs y código | 0,00 % |
| Falsos acentos en inglés puro | 0,00 % |
| Tasa de ediciones falsas en texto limpio | 0,029 % |
| Latencia p50 en CPU (frases cortas) | 3,48 ms |
| Latencia p50 en CPU (prosa general) | 5,97 ms |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para CPU. El artefacto Int8 ocupa 9,21 MB en disco y una huella de memoria del orden de decenas de MB en ejecución.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU de consumo, pero no es su escenario de despliegue previsto.
- Opciones de despliegue: `onnxruntime` en Python (con `numpy` y `huggingface_hub` para la descarga), `onnxruntime-web` con WebAssembly en navegador, y el script incluido `restore_hu.py`. No requiere `transformers`, PyTorch ni tokenizer.
- Latencia declarada: 3,48 ms p50 en frases cortas y 5,97 ms p50 en prosa general sobre CPU. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Enfoque | Precisión minimal-pair | Falsos acentos en hunglish | Licencia |
|---|---|---|---|---|---|
| hungarian-diacritics-small | 9,21 MB Int8 | Etiquetado de caracteres, ONNX | 89,34 % | 0,30 % | Apache-2.0 |
| hungarian-diacritics-base | 109,16 MB Int8 | HuBERT-base-cc + CharHead, ONNX | 94,49 % | 0,10 % | Apache-2.0 |
| LLM generativo de propósito general | GB | Generación de texto | no disponible | no disponible | variable |

El propio autor posiciona la variante `base` como la opción de alta precisión para servidor o escritorio (7,05 ms cortas / 10,16 ms general en CPU) y `small` como la opción por defecto para edge, navegador y prosa general, con mejor precisión en prosa (99,34 % frente a la de `base`) y en texto HPLT fuera de dominio (99,16 %). No se han identificado otros modelos públicos especializados en restauración de diacríticos húngaros en la información disponible.

## Limitaciones y advertencias

- Solo modifica vocales existentes; no puede insertar vocales ausentes ni corregir errores ortográficos que no sean de acentuación.
- La precisión en pares mínimos es del 89,34 %, por debajo de la variante `base` (94,49 %); en textos con muchos pares ambiguos conviene usar `base` o el modo `tau`.
- Tasa de falsos acentos del 0,30 % en texto hunglish y código, y 0,029 % de ediciones falsas en texto limpio; aunque bajas, no son cero.
- El modelo está entrenado para húngaro con soporte de inglés como idioma secundario en texto mixto; no es un restaurador multilingüe general.
- No se detalla la arquitectura interna ni el volumen de datos de entrenamiento, lo que limita la reproducibilidad y la evaluación independiente.
- Los benchmarks del model-index figuran como no verificados (`verified: false`); los valores de precisión por palabra y latencias provienen únicamente de la model card.
- Licencia Apache-2.0, que permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar los términos de los datasets de entrenamiento (fineweb-2, finepdfs, fineweb-edu) si se requiere trazabilidad completa.
- No apto para tareas generativas, resumen, traducción ni razonamiento; su uso fuera de la restauración de acentos no está soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tssandor/hungarian-diacritics-small
- Variante de alta precisión: https://huggingface.co/tssandor/hungarian-diacritics-base
- Demo en el navegador (WebAssembly): https://huggingface.co/spaces/tssandor/hungarian-diacritics
- Código fuente y aplicación de prueba local: https://github.com/tssandor/hungarian-diacritics
- Dataset de evaluación: https://huggingface.co/datasets/tssandor/hungarian-diacritics-bench
- Perfil del autor: https://huggingface.co/tssandor
