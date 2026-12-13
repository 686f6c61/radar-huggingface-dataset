# zhiyi-ime/zhiyi-zhen-feather-E25M

## Resumen

Zhiyi Zhen Feather-E25M (también identificado como zhen-feather-1212) es un modelo compacto de método de entrada (IME) para chino, inglés y cantonés, desarrollado por el proyecto Zhiyi IME. No es un modelo generativo de propósito general, sino un componente especializado que resuelve tres tareas concretas dentro de un teclado predictivo: selección de palabra candidata (word choice), composición de frases a partir de sílabas tecleadas (pinyin, zhuyin, jyutping, cangjie) y predicción de la siguiente palabra o carácter. Se distribuye como un único archivo ONNX de 37,5 MB, lo que permite ejecución local en dispositivos de consumo.

La arquitectura combina un codificador de 8 capas ModernBERT de anchura 256 con 128 tokens de contexto, un decodificador de 4 capas y anchura 384, un vocabulario de 32.000 tokens y una tabla de memoria n-grama hasheada compartida de 1.000.003 filas por 64 valores almacenada con cuantización de producto. El modelo deriva de jhu-clsp/mmBERT-small y declara unos 25 millones de parámetros efectivos más 64 millones de valores de tabla consultados por búsqueda, hasta unos 89 millones en total.

Su relevancia actual radica en que demuestra que un IME neuronal multilingüe (chino simplificado, chino tradicional con cuatro sistemas de entrada, cantonés e inglés) puede caber en un archivo de decenas de megabytes y ejecutarse sin GPU, compitiendo con enfoques de n-gramas clásicos en latencia y superándolos en calidad de composición y predicción. La versión 1212 añade signos de puntuación como unidades siguientes propuestas por el decodificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador ModernBERT (8 capas, anchura 256) + decodificador (4 capas, anchura 384) + tabla de memoria n-grama hasheada compartida |
| Parametros totales | 32.967.361 (safetensors); ~25 M efectivos en la red + 64 M valores de tabla (búsqueda, ~89 M en total) |
| Parametros activos | No aplica (no es MoE); ~25 M efectivos por inferencia |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | 8-bit (tag del repo); tabla n-grama en product quantization de 16 valores (PQ16) |
| Idiomas soportados | Chino (simplificado y tradicional), inglés, cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors; archivo único ONNX de 37,5 MB |
| Vocabulario | 32.000 tokens |
| Modelo base | jhu-clsp/mmBERT-small |
| Tamano del repositorio | 0,7 GB |
| Pipeline declarado | text-classification |

## Arquitectura y entrenamiento

El modelo sigue un diseño de dos torres asimétricas. El codificador es un ModernBERT de 8 capas y anchura 256 que procesa hasta 128 tokens de contexto y alimenta la cabeza de selección de palabra (una puntuación por candidato). El decodificador, de 4 capas y anchura 384, es el encargado tanto de escribir la frase completa a partir de las sílabas tecleadas como de proponer las siguientes unidades tras una confirmación. Ambos comparten una tabla de memoria n-grama hasheada de 1.000.003 filas por 64 valores, almacenada con cuantización de producto de 16 valores (16 MB), que se consulta por búsqueda de unas pocas filas por posición y apenas consume cómputo.

La versión 1212 reentrena únicamente el decodificador en dos rondas cortas para añadir signos de puntuación como unidades siguientes; el codificador, la cabeza de selección de palabra y la tabla n-grama son idénticos bit a bit a los de la versión 1206, por lo que la selección de palabra es exactamente la de 1206. La composición de frases la escribe el decodificador (no se lee un carácter por sílaba, como en versiones anteriores) y después se reordena como modelo de lenguaje. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Selección de palabra (word choice): una puntuación por candidato en chino simplificado e inglés, y en chino tradicional con pinyin, zhuyin, jyutping, cangjie y Quick.
- Composición de frases a partir de sílabas tecleadas: pinyin completo o iniciales, pinyin tradicional, zhuyin con tonos y jyutping; por ejemplo `qu gong yuan san bu` produce `去公园散步` y `nei hou maa` produce `你好嗎`.
- Reordenación de las frases compuestas como modelo de lenguaje.
- Predicción de siguientes palabras tras confirmar una unidad, en chino o inglés según el modo.
- Predicción de caracteres sueltos cuando se solicitan (`是`, `我`, `的`).
- Predicción de signos de puntuación como unidad siguiente cuando se activa `marks=True` (novedad de 1212): `，` `。` `？` `》` tras confirmación china; `.` `,` `!` tras palabra inglesa.
- Completado de palabras chinas con los primeros caracteres ya tecleados.
- Relleno de huecos en mitad del texto: lee también el texto posterior al cursor (`你的作业｜了吗`).
- Ejecución local en un único archivo ONNX de 37,5 MB, sin necesidad de GPU.

## Casos de uso

- Teclados predictivos en movil: el modelo se integra como archivo ONNX de 37,5 MB y ofrece predicción de siguiente palabra y carácter con latencia baja, adecuado para dispositivos sin GPU dedicada.
- Entrada de chino tradicional en Taiwan y Hong Kong: soporta zhuyin con tonos, jyutping y cangjie, con composición de frase completa a partir de las sílabas y reordenación posterior por el decodificador.
- Escritura asistida en cantonés: `nei hou maa` se compone directamente como `你好嗎`, lo que permite teclear cantonés con romanización en lugar de caracteres.
- Autocompletado de texto en editores y formularios web: la capacidad de rellenar huecos en mitad del texto (leyendo el contexto posterior al cursor) sirve para sugerir la palabra que falta en una frase ya escrita.
- Predicción de puntuación en asistentes de redacción: con `marks=True` el modelo propone `，` `。` `？` o `.` `,` `!` como siguiente unidad, útil para corrección automática de puntuación en textos chinos e ingleses.
- Completado de palabras a medio teclear: cuando el usuario ha escrito los primeros caracteres de una palabra china, el modelo la completa, reduciendo pulsaciones en entradas largas.
- Sistemas de entrada bilingües chino-inglés: el modo cambia entre palabras chinas e inglesas, lo que permite un único modelo para usuarios que alternan idiomas en la misma conversación.

## Benchmarks y rendimiento

Resultados de la model card (PyTorch fp32, tabla como PQ16, beam 12, primeros 5 de la lista; textos de validación de C4, LCCC y diálogos de LCCC-base):

| Metrica | zhen-feather-1212 | zhen-mini-1212 |
|---|---|---|
| Texto web, siguiente unidad es un signo (@1 / @5) | 51,8 / 83,5% | 48,3 / 82,0% |
| Texto web, signo entre los 5 en algún caso | 93,3% | 92,4% |
| Texto web, siguiente unidad es palabra o carácter (@1 / @5) | 14,6 / 28,9% | 12,6 / 26,1% |
| Chat, siguiente unidad es un signo (@1 / @5) | 32,5 / 71,5% | 24,9 / 67,4% |
| Chat, siguiente unidad es palabra o carácter (@1 / @5) | 13,0 / 29,4% | 10,8 / 25,6% |
| Inglés, signo tras palabra (@1 / @5) | 56,3 / 84,9% | 51,1 / 80,8% |

Precisión por signo (texto web, entre los 5): `，` 94,4%, `。` 88,8%, `、` 77,1%, `”` 78,2%, `？` 77,1%, `》` 80,6%, `）` 82,1%, `：` 62,8%, `“` 48,1%, `《` 34,4%.

Comparación sin signos entre 1206 y 1212:

| Metrica | zhen-feather-1206 | zhen-feather-1212 |
|---|---|---|
| Siguiente palabra, chino (modo palabra), primero / entre los 5 | 13,6 / 25,8% | 13,9 / 25,9% |
| Siguiente unidad, incluidos caracteres sueltos (3.548) | 19,1 / 34,4% | 20,3 / 35,5% |
| De ellos, caracteres sueltos (1.489) | 28,1 / 47,6% | 31,9 / 51,2% |
| Completado en chino | 53,3 / 75,4% | 53,5 / 75,2% |
| Siguiente palabra, inglés | 21,9 / 41,3% | 22,0 / 41,4% |
| Composición reordenada, web neutra / chat | 57,3 / 46,8% | 56,7 / 46,3% |
| Composición reordenada, pinyin tradicional / zhuyin / jyutping | 50,8 / 75,8 / 47,4% | 50,5 / 75,7 / 47,1% |
| Selección de palabra, neutra v2 / v3 / v4 / v5 | 94,38 / 94,31 / 92,56 / 72,49% | idéntico (codificador y cabeza de 1206) |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el archivo ONNX de 37,5 MB y la tabla de 16 MB caben en memoria de cualquier dispositivo.
- GPU recomendadas: no aplica; el modelo está pensado para CPU. Cualquier GPU moderna puede ejecutarlo pero no es necesaria.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en dispositivos móviles, dado el tamaño del archivo.
- Opciones de despliegue: ONNX Runtime (formato principal del repo); los pesos safetensors permiten conversión a otros runtimes, aunque no se documentan recetas para vLLM, llama.cpp o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-zhen-feather-E25M (1212) | ~25 M efectivos + 64 M tabla | 128 tokens | IME neuronal con decodificador y memoria n-grama | Apache 2.0 | Hugging Face, ONNX |
| zhiyi-zhen-mini-E15M (1203) | ~15 M efectivos | No disponible | IME neuronal, estructura base de Feather | Apache 2.0 | Hugging Face |
| zhen-feather-1206 | Igual que 1212 | 128 tokens | Versión anterior, sin signos de puntuación | Apache 2.0 | Hugging Face (misma familia) |

No se dispone de comparativas con IMEs comerciales ni con modelos de n-gramas clásicos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en IME: no es un modelo generativo de propósito general ni un chatbot; su pipeline declarado es text-classification y sus salidas son puntuaciones de candidatos y unidades siguientes.
- Contexto limitado a 128 tokens, insuficiente para documentos largos.
- Solo cubre chino (simplificado y tradicional), inglés y cantonés; no soporta otras lenguas.
- La selección de palabra es idéntica a la de 1206, con precisión del 72,49% en el conjunto neutro v5, la más baja de los cuatro conjuntos evaluados.
- La composición reordenada baja entre 0,1 y 0,6 puntos respecto a 1206 en algunos conjuntos.
- Los signos de puntuación solo se proponen si se activan explícitamente (`marks=True`); por defecto el modelo no los ofrece.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero al ser un modelo entrenado sobre C4 y LCCC puede reflejar los sesgos de esos corpus.
- La versión 1212 aún no está integrada en la aplicación Zhiyi IME, que distribuye zhen-feather-1206 desde la versión 1.8.0; la interfaz de entrada y salida es compatible, pero la integración está pendiente.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base jhu-clsp/mmBERT-small.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather-E25M
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Release 1.8.0 de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime/releases/tag/v1.8.0
- Modelo predecesor zhen-mini: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-E15M
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
