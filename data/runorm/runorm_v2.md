# RUNorm/RUNorm_v2

## Resumen

RUNorm v2.1 es un conjunto de pesos para la librería `runorm` dedicada a la normalización de texto en ruso antes de la síntesis de voz (TTS). Su función es convertir a palabras, con la declinación gramatical correcta, elementos como números, fechas, cantidades monetarias, unidades de medida, abreviaturas, siglas y texto en alfabeto latino, de modo que un sistema TTS pueda leerlos de forma natural en lugar de deletrearlos o ignorarlos.

Lo desarrolla el autor RUNorm sobre el código de `Den4ikAI/runorm` y se distribuye con licencia MIT (código, datos y pesos). La versión 2.1 elimina la dependencia de `torch` y `transformers` en inferencia: el tokenizador `ByteBPE` es puro Python y la ejecución se hace con ONNXRuntime o NumPy. Ofrece dos variantes: `base` (RuModernBERT en ONNX, ~323 MB de pesos) y `lite` (clasificador y lector destilados en INT8, 10,7 MB, solo NumPy).

Es relevante para equipos que construyen pipelines TTS en ruso en producción con requisitos de RAM y latencia estrictos: la variante `lite` alcanza 90,87 % de acierto en el conjunto de dominios (12 800 casos) con ~158 MB de RAM y ~8 ms por frase, mientras que `base` llega al 91,24 % y 73/73 en el conjunto golden.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador transformer `RuModernBERT` (clasificador de slots + backbone lector con cabezas ONNX); `lite` usa clasificador y lector destilados en INT8; kirilizador de latín OOV con char-RoFormer |
| Parametros totales | No disponible en la información proporcionada (tamaños de fichero: 132 MB + 132 MB + 13 MB + 13 MB + 33 MB en `base`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (modelos `lite`, formato `.npz`); `base` en ONNX sin cuantizar declarada |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`.onnx`) para `base`; NumPy comprimido (`.npz`) para `lite`; también `.pt` en directorios `case_clf_prod/`, `reader_prod/`, `tag_translit/` (~330 MB) |

## Arquitectura y entrenamiento

La pipeline es de dos etapas sobre `RuModernBERT`: un clasificador de slots (`onnx/classifier.onnx`, 132 MB, marcado como NaN-safe) que identifica los fragmentos a normalizar y un lector (`onnx/reader_bb.onnx`, 132 MB, entrenado con focal loss y *soup*) con dos cabezas especializadas: expansión de abreviaturas (`reader_head_abbr.onnx`, 13 MB) y elección del modo de lectura (`reader_head_read.onnx`, 13 MB). Además, un kirilizador basado en char-RoFormer (`tag_translit.onnx`, 33 MB) translitera al cirílico el texto latino fuera de vocabulario.

La variante `lite` aplica destilación sobre el clasificador (`fast_clf.npz`, 4,4 MB) y el lector (`fast_reader.npz`, 6,3 MB) en INT8 para ejecutarse solo con NumPy. No se han proporcionado detalles en la información disponible sobre volumen de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Normalización de números cardinales y ordinales a palabras en ruso.
- Conversión de fechas, importes monetarios (símbolo ₽ y otros), unidades de medida y numeración de documentos (por ejemplo, «№ 48217» → «номер сорок восемь тысяч двести семнадцать»).
- Expansión de abreviaturas y siglas con declinación en el caso gramatical correcto.
- Transliteración al cirílico de texto latino fuera de vocabulario (OOV).
- Detección de slots (clasificación) previa a la lectura, para decidir qué fragmentos normalizar.
- Ejecución sin `torch` ni `transformers` en inferencia: tokenizador `ByteBPE` en Python puro con ONNXRuntime o NumPy.
- Descarga automática de pesos por el paquete `runorm` en el primer uso.
- Compatibilidad de API con RUNorm v1 (`load(model_size="big"|"lite", device="cpu", workdir=...)`).
- No dispone de tool calling, modo thinking, capacidades de visión, audio ni generación de texto libre.

## Casos de uso

- Síntesis de voz en producción: preparar el texto antes de enviarlo al motor TTS para que números, fechas y moneda se lean como palabras y no se deletreen; `lite` con ~8 ms por frase permite hacerlo en tiempo real incluso en volúmenes altos.
- Lectura de notificaciones y alertas financieras: convertir «15 450 ₽» o fechas como «14.03» en su forma hablada con la declinación correcta, evitando errores de caso que suenan artificiales en TTS.
- Accesibilidad para usuarios con discapacidad visual: normalizar contenido web o de aplicaciones antes de pasarlo a un lector de pantalla con voz rusa, incluyendo siglas y abreviaturas.
- Despliegue en entornos con RAM limitada: la variante `lite` (10,7 MB de pesos, ~158 MB de RSS) cabe en contenedores pequeños o en dispositivos periféricos sin GPU.
- Sustitución de v1 sin cambios de código: los equipos que ya usan la API `RUNorm` pueden actualizar a v2.1 y cambiar entre modelos `base` y `lite` mediante parámetro.
- Procesamiento por lotes de corpus rusos: normalizar grandes volúmenes de texto para entrenar o evaluar modelos TTS, usando `base` (91,24 % en el conjunto de dominios) cuando la precisión pesa más que la latencia.
- Normalización de texto latino en documentos mixtos: el kirilizador `tag_translit.onnx` convierte el latín OOV a cirílico, útil en manuales técnicos y catálogos con marcas extranjeras.

## Benchmarks y rendimiento

Datos publicados en la model card (v2.1):

| Modelo | Pesos | RAM (VmRSS) | Arranque en frío | Velocidad (Live 501) | Dominios 12 800 (policy) | Golden |
|---|---:|---:|---:|---:|---:|---:|
| `base` | ~323 MB ONNX | ~553 MB | ~1,7 s | ~24,4 ms/frase (4 hilos) | 91,24 % (11 679) | 73/73 |
| `lite` | 10,7 MB INT8 | ~158 MB | ~0,7 s | ~8,0 ms/frase (p50 5,3 ms, 1 hilo) | 90,87 % (11 631) | 70/73 |

Resultados adicionales sobre texto real (`base`, 501 líneas / 1 090 entidades): 98,2 % de entidades correctas, 93,6 % de líneas sin errores y 0 casos de corrupción de texto.

## Requisitos de hardware

- Inferencia solo CPU: ninguna de las dos variantes requiere GPU.
- RAM estimada: ~553 MB de RSS para `base`; ~158 MB de RSS para `lite`.
- GPU recomendadas: no aplica; el modelo está orientado a CPU (ONNXRuntime o NumPy).
- Caben en cualquier equipo de consumo: `lite` funciona en máquinas con menos de 1 GB de RAM disponible.
- Opciones de despliegue: paquete `runorm` (`pip install "runorm[lite]"` o `pip install "runorm[ml]"`), ONNXRuntime para `base` y NumPy para `lite`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: `base` ~24,4 ms por frase con 4 hilos y arranque en frío de ~1,7 s; `lite` ~8,0 ms por frase (mediana 5,3 ms con 1 hilo) y arranque de ~0,7 s.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de benchmarks ni especificaciones de modelos comparables (por ejemplo, normalizadores rusos para TTS de otros autores). Los únicos puntos de comparación internos son `base` frente a `lite`:

| Aspecto | RUNorm `base` | RUNorm `lite` |
|---|---|---|
| Pesos | ~323 MB ONNX | 10,7 MB INT8 |
| RAM (VmRSS) | ~553 MB | ~158 MB |
| Arranque en frío | ~1,7 s | ~0,7 s |
| Velocidad | ~24,4 ms/frase (4 hilos) | ~8,0 ms/frase (1 hilo) |
| Dominios (12 800) | 91,24 % | 90,87 % |
| Golden | 73/73 | 70/73 |
| Dependencias | ONNXRuntime + NumPy | NumPy (opcionalmente ONNXRuntime para transliteración) |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en ruso: no admite otros idiomas de forma declarada.
- Es un normalizador de texto para TTS, no un modelo generativo: no produce respuestas, resúmenes ni código.
- La-longitud de contexto y la composición del dataset de entrenamiento no están documentadas en la información disponible, lo que dificulta anticipar el comportamiento en entradas anómalas o muy largas.
- En la variante `lite` el kirilizador `tag_translit.onnx` solo se carga si está instalado `onnxruntime` y el fichero está presente en local; en caso contrario se pierde la transliteración de latín OOV.
- La variante `lite` obtiene 70/73 en el conjunto golden frente a 73/73 de `base`, por lo que en casos de normalización delicados conviene preferir `base`.
- No hay datos publicados sobre sesgos, tasa de alucinación ni errores sistemáticos por dominio; la evaluación se limita a los conjuntos declarados (golden, dominios 12 800 y Live 501).
- Licencia MIT sin restricciones de uso comercial, pero conviene conservar el aviso de copyright y la atribución del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RUNorm/RUNorm_v2
- Repositorio del paquete `runorm`: https://github.com/Den4ikAI/runorm
