# RUNorm/RUNorm_v2

## Resumen

RUNorm v2.1 es un sistema de normalización de texto en ruso pensado para su uso previo a la síntesis de voz (TTS). Convierte a palabras, con la flexión de caso correcta, todo aquello que un motor TTS leería mal: números, fechas, importes monetarios, unidades de medida, abreviaturas, siglas y fragmentos en alfabeto latino. Lo desarrolla el proyecto RUNorm, con código abierto en GitHub y un paquete en PyPI (`runorm`) que descarga los pesos automáticamente en el primer uso.

La relevancia técnica está en su despliegue sin dependencias de aprendizaje profundo pesadas: la inferencia es Python puro (tokenizador ByteBPE) con ONNXRuntime o NumPy, sin `torch` ni `transformers`. Se ofrece en dos variantes: `base`, construida sobre RuModernBERT exportada a ONNX, y `lite`, una combinación de clasificador de slots de 4 capas con dimensión 256 en RoPE y un lector con atención cruzada multi-cabeza, cuantizado a INT8 y ejecutable solo con NumPy (15,4 MB de pesos frente a los ~323 MB de `base`).

El modelo se especializa en un único idioma, ruso, y en una única tarea, la normalización textual previa al habla. Su conjunto de artefactos incluye además un transliterador cirílico para latino fuera de vocabulario (char-RoFormer) y cabezas específicas para expandir abreviaturas y elegir el modo de lectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `base`: RuModernBERT (encoder transformer) exportada a ONNX, con clasificador de slots y lector bicabecera (backbone + cabezas de abreviatura y de modo de lectura). `lite`: clasificador de slots de 4 capas, d=256, RoPE, y lector de 4 capas d=256 con atención cruzada multi-cabeza (INT8 NumPy) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (variante `lite`, artefactos `.npz`); ONNX en coma flotante para `base` (precisión exacta no disponible) |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT (código, datos y pesos) |
| Formato de pesos | ONNX (`.onnx`), NumPy (`.npz`) y `.pt` para los artefactos de entrenamiento; tokenizadores en `tokenizer.json` |

## Arquitectura y entrenamiento

La variante `base` se apoya en RuModernBERT como codificador: un clasificador de slots (`onnx/classifier.onnx`, 138 MB) identifica los segmentos normalizables del texto, un backbone lector (`onnx/reader_bb.onnx`, 138 MB) codifica el contexto y dos cabezas de 13,1 MB cada una deciden la expansión de abreviaturas y el modo de lectura. El modelo está marcado como «NaN-safe» y el backbone del lector se ha entrenado con «focal + soup» (pérdida focal y promediado de modelos). Para el latino fuera de vocabulario se emplea `onnx/tag_translit.onnx` (34,4 MB), un char-RoFormer de cirilización.

La variante `lite` sustituye la red grande por dos módulos compactos de 4 capas y dimensión 256: un clasificador de slots con codificación posicional rotatoria (RoPE) y un lector con atención cruzada multi-cabeza, ambos cuantizados a INT8 y almacenados en NumPy (6,0 MB y 9,4 MB) y ejecutables sin Runtime ONNX. No se han publicado detalles sobre el volumen de tokens ni la composición del corpus de entrenamiento; el material disponible no menciona etapas de RLHF ni DPO, y habla de entrenamiento supervisado por tarea. Los datos y los pesos se distribuyen bajo MIT.

## Capacidades

- Normalización de números cardinales y ordinales con la flexión de caso correspondiente («15 450» → «пятнадцать тысяч четыреста пятьдесят»).
- Normalización de fechas, horas e importes monetarios, incluyendo el nombre de la divisa.
- Expansión de unidades de medida, abreviaturas y siglas con cabezas dedicadas que eligen la lectura.
- Cirilización de fragmentos en alfabeto latino fuera del vocabulario mediante un modelo char-RoFormer, pensado para marcas, nombres o acrónimos técnicos.
- Selección del modo de lectura (por ejemplo, indicación de número, identificador o cifra leída letra a letra).
- Inferencia sin `torch` ni `transformers`: dos modos de despliegue, `base` (ONNXRuntime + NumPy) y `lite` (solo NumPy, INT8).
- Función de normalización de un solo paso vía paquete `runorm`; no se documentan capacidades de tool calling, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Normalización previa a un motor TTS en producción: insertar `runorm` en la pipeline justo antes del sintetizador para convertir fechas, cifras y abreviaturas en texto pronunciable, con 96,4 % de líneas sin errores y 93,6 % de entidades estrictamente correctas en el conjunto «Live» de 501 líneas y 1 086 entidades.
- Telefonía y asistentes de voz en tiempo real: la variante `lite` procesa 99,5 líneas por segundo con un solo hilo y latencia mediana de 7,1 ms, con 202 MB de RSS, apropiada para entornos de baja latencia.
- Servicios en contenedores o dispositivos de borde: `lite` pesa 15,4 MB en pesos INT8 y no requiere ONNXRuntime ni torch, lo que simplifica el empaquetado y evita conflictos de dependencias en despliegues ligeros.
- Locución de documentos financieros y facturas: los importes con símbolos monetarios y los identificadores («чек № 48217») se expanden con la flexión correcta, tal como muestra el ejemplo publicado de la model card.
- Accesibilidad y lectores de pantalla en ruso: el modelo convierte de forma sistemática fechas, horas y unidades de medida en palabras, reduciendo el error de lectura de cifras por parte de los motores de síntesis.
- Traducción de cifras a habla en kioscos, navegadores o sistemas de mensajería automática: permite normalizar entradas con siglas y marcas latinas (no incluidas en el vocabulario ruso) gracias al cirilizador OOV.
- Evaluación y preprocesamiento de corpus rusos: la variante `base` logra 86,5 % de exactitud y 91,2 % de política en el conjunto de 12 800 dominios, con 73/73 en el conjunto «golden», utilizable como paso previo a la lectura automática de contenido.

## Benchmarks y rendimiento

Datos publicados por el autor (v2.1.1):

| Modelo | Pesos | RAM (VmRSS) | Arranque | Velocidad (Live 300) | Dominios 12 800 (exact / policy) | Golden |
|---|---:|---:|---:|---:|---:|---:|
| `base` | ~323 MB ONNX | ~553 MB | ~1,8 s | 36,7 líneas/s (4 hilos, p50 17,9 ms) | 86,5 % / 91,2 % | 73/73 |
| `lite` | 15,4 MB INT8 | ~202 MB | ~0,6 s | 99,5 líneas/s (1 hilo, p50 7,1 ms) | 86,1 % / 90,7 % | 72/73 |
| `ml=False` | 0 MB | ~90 MB | ~0,4 s | 696,1 líneas/s (1 hilo, p50 1,3 ms) | 77,1 % / 81,6 % | — |

Sobre texto vivo (`base`, 501 líneas y 1 086 entidades): 96,4 % de líneas sin errores (483/501), 93,6 % de entidades estrictamente correctas (98,2 % contando ambigüedades) y 0 casos de corrupción del texto. En `lite`, el 92,0 % de coincidencia bit a bit con `base` sobre esas mismas 501 líneas.

## Requisitos de hardware

- Inferencia por CPU recomendada en ambos casos: el modelo está diseñado para CPU y no publica requisitos de GPU.
- `base`: ~553 MB de RSS en ejecución, arranque de ~1,8 s y 36,7 líneas/s con 4 hilos (p50 17,9 ms); requiere ONNXRuntime y NumPy.
- `lite`: ~202 MB de RSS, arranque de ~0,6 s y 99,5 líneas/s a un hilo (p50 7,1 ms); solo requiere NumPy y pesa 15,4 MB en INT8.
- Modo sin modelos (`ml=False`): 0 MB de pesos, ~90 MB de RSS y 696,1 líneas/s a un hilo (p50 1,3 ms), con menor exactitud (77,1 % / 81,6 %).
- Cabe en cualquier CPU contemporánea, incluidos entornos de borde; no se documentan requisitos de VRAM ni GPUs recomendadas.
- Opciones de despliegue: uso directo del paquete `runorm` en Python, inserción en servidores o pipelines TTS, y contenedores con `pip install "runorm[lite]"` o `pip install "runorm[ml]"`. No se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI, por tratarse de un modelo de normalización y no de un generador de texto.
- El cirilizador OOV (`tag_translit.onnx`, 34,4 MB) es opcional en `lite` y sólo se carga si está presente localmente y hay ONNXRuntime instalado.

## Comparativa con modelos similares

No se han publicado tablas comparativas con otros modelos de normalización de texto para TTS en la información disponible. La model card ofrece, en cambio, la comparación interna entre los tres modos de ejecución (`base`, `lite` y `ml=False`) recogida en la sección de benchmarks. Los modelos comparables de la categoría (normalizadores de texto rusos integrados en pipelines TTS) no están identificados en el material proporcionado, por lo que no se ofrece comparativa externa.

## Limitaciones y advertencias

- Especialización por idioma: sólo cubre ruso; no se documenta cobertura multilingüe.
- Tarea acotada: no es un modelo generativo ni un asistente; su salida es una normalización determinista del texto de entrada, sin razonamiento ni comprensión de diálogo.
- Riesgo de errores en entidades ambiguas: el autor reconoce un margen de discrepancia con el criterio «policy» (91,2 % frente a 86,5 % de exactitud en dominios), lo que indica decisiones de normalización que pueden variar según convención.
- La variante `lite` no reproduce exactamente a `base`: 92,0 % de coincidencia bit a bit en el conjunto Live y 72/73 en el «golden».
- No se han publicado detalles sobre sesgos del corpus de entrenamiento, datos demográficos ni composición del dataset.
- Advertencia de producción: el autor califica la salida de «0 corrupciones de texto» en la evaluación, pero no hay garantía explícita fuera de los conjuntos publicados; conviene validar sobre el dominio propio antes de desplegar.
- Licencia MIT sin restricciones comerciales documentadas; no se han publicado cláusulas adicionales, condiciones de uso aceptable ni notas de responsabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RUNorm/RUNorm_v2
- Demo en línea (Space): https://huggingface.co/spaces/RUNorm/RUNorm-demo
- Código fuente: https://github.com/Den4ikAI/runorm
- Paquete en PyPI: https://pypi.org/project/runorm/
- Paper: no disponible
- Blog técnico: no disponible
