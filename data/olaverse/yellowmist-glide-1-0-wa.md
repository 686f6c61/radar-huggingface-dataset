# olaverse/YellowMIST-Glide-1.0-WA

## Resumen

YellowMIST-Glide-1.0-WA es un modelo de lenguaje diminuto especializado en predicción de siguiente palabra y autocompletado para teclados y cajas de texto en dispositivos. Lo desarrolla Olaverse Labs (usuario `olaverse` en Hugging Face) y forma parte de la familia YellowMIST Glide, donde cada modelo cubre una región o grupo de escritura concreto. Esta versión corresponde a `latn-africa-west`, que agrupa 25 lenguas africanas occidentales escritas en alfabeto latino, entre ellas yoruba, hausa, igbo, ewé, wolof, bambara y criollo.

El modelo resuelve un problema muy concreto: los teclados de los teléfonos ofrecen una calidad de autocompletado muy pobre para lenguas africanas de bajos recursos. Con unos 15,16 millones de parámetros y apenas 20 MB en formato int8 ONNX, Glide está pensado para ejecutarse en el propio dispositivo con una latencia de aproximadamente 20 ms por sugerencia. La arquitectura es un decoder estilo GPT-2 de 8 capas, dimensión 320, 5 cabezas de atención y una ventana de contexto de 512 tokens.

Es relevante ahora porque demuestra que un modelo de 15M de parámetros, entrenado específicamente para una familia de lenguas marginadas por los teclados comerciales, puede aportar valor real en producción (ahorro de pulsaciones medible) sin depender de la nube. La licencia Apache 2.0 y el soporte de ONNX Runtime lo hacen directamente integrable en aplicaciones móviles y de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo GPT-2 (transformer denso), 8 capas, d=320, 5 cabezas |
| Parametros totales | 15.160.640 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 ONNX (recomendado para dispositivo) y fp32 ONNX |
| Idiomas soportados | 25 lenguas: bam, ber, dag, dyu, eng, ewe, fon, fuf, fuv, hau, ibo, kab, kbp, kea, kri, mos, nzi, pcm, shi, sus, tiv, twi, wol, yal, yor |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y fp32), checkpoint PyTorch (`next.pt`), safetensors; tokenizer JSON (BPE byte-level, 16.384 tokens) |

## Arquitectura y entrenamiento

YellowMIST Glide es un transformer decoder de tipo GPT-2 con 8 capas, dimensión de modelo 320 y 5 cabezas de atención, lo que da un total de 15,16 millones de parámetros. Usa un tokenizer BPE byte-level de 16.384 tokens y un esquema de prompt en el que se antepone un token de idioma (por ejemplo `yor_Latn`) al texto ya escrito, de modo que un único modelo sirve para las 25 lenguas del grupo. La ventana de contexto es de 512 tokens, suficiente para el caso de uso de autocompletado en teclados.

La model card no detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo fases de RLHF o DPO; esa información no está disponible. Sí se documenta que el sistema completo combina el modelo con una lista de palabras y un modelo bigram de respaldo (`bigram/<label>.tsv.gz`) y con ajustes de calibración por idioma (`calibration.json`). La librería oficial añade una pequeña búsqueda por haz para completar la palabra a medio escribir y un umbral de "eagerness" (0-1) que controla cuántas sugerencias se muestran. Se ofrece además un notebook de fine-tuning para continuar el preentrenamiento o ajustar el modelo con texto propio.

## Capacidades

- Predicción de siguiente palabra y autocompletado de texto para teclados y cajas de entrada.
- Finalización de palabras a medio escribir mediante búsqueda por haz sobre las piezas BPE que las componen.
- Generación de sugerencias con umbral de confianza configurable (`eagerness`), devolviendo cadena vacía cuando no hay suficiente certeza.
- Soporte multilingüe para 25 lenguas africanas occidentales en alfabeto latino, seleccionables mediante token de idioma.
- Ejecución en dispositivo con ONNX Runtime sobre CPU, sin necesidad de GPU ni de conexión a red tras la descarga inicial.
- Integración mediante librería oficial en Python (`pip install yellowmist`), JavaScript (`npm install yellowmist`) y CLI (`yellowmist suggest`).
- Mecanismo de respaldo a lista de palabras y bigramas cuando el modelo no alcanza confianza suficiente.
- No dispone de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento; su alcance es exclusivamente la predicción de texto corto.

## Casos de uso

- Teclados móviles para lenguas africanas: el modelo se integra en el teclado del sistema para sugerir la siguiente palabra o completar la actual en yoruba, hausa o igbo, con ~20 ms de latencia y ~20 MB de huella, lo que encaja en el presupuesto de memoria y batería de un teléfono de gama media.
- Cajas de texto en aplicaciones de mensajería: la librería `yellowmist` permite añadir autocompletado a un campo de entrada web o móvil seleccionando automáticamente la región correcta según el idioma detectado.
- Herramientas de accesibilidad: para usuarios con dificultades motoras, el ahorro de pulsaciones medido en YellowMIST-Bench (hasta 35,5% en inglés y 11,9% en hausa con calibración) reduce el esfuerzo de escritura de forma tangible.
- Aplicaciones de escritura offline en zonas de baja conectividad: al ejecutarse íntegramente en dispositivo con ONNX Runtime, funciona sin red una vez descargado el modelo, algo crítico en despliegues rurales.
- Localización de software de productividad: editores de texto, formularios y apps de notas pueden ofrecer autocompletado nativo en lenguas que los teclados comerciales ignoran, usando el mismo binario para las 25 lenguas del grupo.
- Investigación en PLN de bajos recursos: sirve como base para fine-tuning con corpus propios (el notebook oficial lo cubre) y como referencia ligera para experimentos de modelado de lenguaje en lenguas africanas.
- Filtrado o asistencia en la introducción de datos: el umbral de confianza y la salida vacía cuando no hay certeza permiten usar el modelo para sugerir solo cuando la predicción es fiable, evitando ruido en formularios críticos.

## Benchmarks y rendimiento

Los datos disponibles corresponden a YellowMIST-Bench (pista de siguiente palabra) sobre texto reservado, medidos como porcentaje de pulsaciones ahorradas con Tab. Se comparan los ajustes por defecto (corte fijo 0,4), calibrado (ajustes de `calibration.json`) y la línea base de lista de palabras más bigramas.

| Idioma | Ahorro por defecto | Ahorro calibrado | Acierto calibrado | Ahorro bigrama | Texto de prueba |
|---|---|---|---|---|---|
| eng_Latn | 31,9% | 35,5% | 55,2% | 3,6% | no indicado |
| hau_Latn | 10,3% | 11,9% | 43,2% | 1,9% | no indicado |
| yor_Latn | 2,5% | 4,3% | 45,1% | 1,9% | no indicado |
| ibo_Latn | 3,2% | 4,4% | 46,9% | 1,5% | no indicado |
| ewe_Latn | 2,1% | 3,8% | 44,0% | 1,5% | no indicado |
| kab_Latn | 0,6% | 0,7% | 38,2% | 0,4% | no indicado |
| wol_Latn | 0,3% | 2,3% | 39,7% | 1,7% | no indicado |
| tiv_Latn | 0,2% | 0,5% | 19,7% | 0,2% | SMOL |
| kea_Latn | 0,2% | 0,4% | 38,1% | 0,9% | no indicado |
| fon_Latn | 0,2% | 0,7% | 23,2% | 0,3% | FLORES |
| nzi_Latn | 0,1% | 1,5% | 27,1% | 1,1% | web (GlotCC) |
| pcm_Latn | 0,8% | 2,9% | 42,0% | 1,6% | no indicado |
| twi_Latn | 1,0% | 1,7% | 52,5% | 1,1% | no indicado |
| bam_Latn | 1,2% | 2,2% | 49,5% | 1,2% | no indicado |
| kri_Latn | 0,1% | 0,4% | 12,9% | 0,2% | SMOL |
| dag_Latn | 1,0% | 2,7% | 34,6% | 1,5% | Wikipedia |
| mos_Latn | 0,3% | 0,8% | 15,9% | 0,2% | no indicado |
| fuf_Latn | 0,6% | 0,9% | 36,0% | 0,9% | no indicado |
| kbp_Latn | 0,3% | 1,1% | 23,2% | 0,5% | FLORES |
| dyu_Latn | 0,1% | 0,9% | 21,5% | 0,5% | no indicado |
| shi_Latn | 0,1% | 0,4% | 14,1% | 0,2% | no indicado |
| fuv_Latn | 0,3% | 0,2% | 44,4% | 0,6% | no indicado |
| sus_Latn | 0,2% | 0,4% | 11,5% | 0,1% | SMOL |
| yal_Latn | 0,9% | 4,5% | 64,3% | 4,4% | web |

No se han publicado resultados de benchmarks de conocimiento general (MMLU, HumanEval, GSM8K) en la información disponible, y no tendrían sentido para un modelo de este tamaño y propósito.

## Requisitos de hardware

- Inferencia en CPU con ONNX Runtime; no requiere GPU. El modelo int8 ocupa unos 20 MB en disco y en memoria.
- VRAM: no aplica en el despliegue previsto; si se ejecuta en GPU, cabría en cualquier tarjeta con más de 1 GB de memoria (RTX 4090, A100, H100, integradas), pero no es el escenario de uso.
- Cabe en cualquier dispositivo de consumo: teléfonos de gama baja, Raspberry Pi, navegadores con ONNX Runtime Web y portátiles sin GPU.
- Opciones de despliegue: ONNX Runtime (recomendado, con `ORT_ENABLE_BASIC`), librería `yellowmist` en Python y JavaScript, CLI `yellowmist suggest`, y checkpoint PyTorch (`next.pt`) para fine-tuning.
- Latencia estimada por el autor: ~20 ms por sugerencia en el dispositivo. No se publican cifras de throughput agregado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (autocompletado en dispositivo para lenguas africanas) en la documentación proporcionada. La comparación más cercana disponible es la línea base interna de lista de palabras más bigramas, incluida en la tabla de benchmarks: el modelo supera al bigrama en todos los idiomas medidos, con diferencias especialmente amplias en inglés (35,5% frente a 3,6%) y hausa (11,9% frente a 1,9%). Para el resto de alternativas del mercado, el dato no está disponible.

## Limitaciones y advertencias

- El modelo es exclusivamente de predicción de siguiente palabra; no es un chatbot ni un generador de texto libre, y no debe usarse como tal.
- El rendimiento varía enormemente por idioma: el ahorro calibrado va del 35,5% en inglés al 0,2% en fuv_Latn, y el acierto calibrado baja hasta el 11,5% en sus_Latn y el 12,9% en kri_Latn. En varias lenguas el modelo apenas supera la línea base de bigramas.
- Algunos idiomas usan solo Glide (kab, kea, twi, fuv) y otros combinan Glide con respaldo de bigramas; el comportamiento en producción depende de esa combinación.
- Riesgo de sugerencias incorrectas o culturalmente inapropiadas en contextos de bajos recursos; el umbral `eagerness` y la salida vacía mitigan pero no eliminan este riesgo.
- La calidad depende del texto de entrada: con vocabulario fuera del dominio de entrenamiento (jerga, nombres propios, código) las sugerencias serán poco fiables.
- Ventana de contexto limitada a 512 tokens, adecuada para autocompletado pero insuficiente para documentos largos.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene validar el modelo con datos propios antes de desplegarlo.
- La model card no documenta sesgos específicos por idioma ni la composición del dataset de entrenamiento, lo que dificulta auditar su comportamiento en lenguas con pocos datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Glide-1.0-WA
- Documentación: https://olaverse-labs.github.io/yellowmist/
- Repositorio GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
