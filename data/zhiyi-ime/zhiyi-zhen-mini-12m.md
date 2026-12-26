# zhiyi-ime/zhiyi-zhen-mini-12M

## Resumen

Zhiyi Mini-E15M (denominado `zhen-mini-1222` en la documentación) es un modelo compacto de método de entrada (IME) para chino y otros sistemas de escritura de Asia Oriental, desarrollado por zhiyi-ime como componente del proyecto de código abierto Zhiyi IME. Deriva de `jhu-clsp/mmBERT-small` (ModernBERT) y ocupa aproximadamente 12 MB en disco: cuatro capas de ModernBERT de anchura 256 que se ejecutan dos veces con los mismos pesos (encoder en bucle), una ventana de contexto de 32 tokens y un vocabulario de 32.000 tokens, con pesos cuantizados a 4 bits.

El modelo resuelve tres tareas típicas de un IME: selección de palabras candidatas (chino simplificado y tradicional, inglés, pinyin con y sin tonos, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), composición de frases completas a partir de sílabas tecleadas con posterior reordenación por modelo de lenguaje, y predicción de la siguiente palabra, incluida la finalización de huecos en mitad de un texto. Su relevancia radica en que ofrece estas capacidades de forma local, con inferencia en teléfono y a una fracción del coste de un modelo transformer convencional, combinando un codificador pequeño con una tabla de memoria de n-gramas hash de 250.007 filas por 64 valores, almacenada mediante cuantización de producto (PQ16).

La versión 1222 incorpora dos novedades sobre `zhen-mini-1212`: lectura de tonos tecleados en pinyin simplificado y dos códigos de forma tradicional adicionales, Array 30 (行列 30) y Dayi (大易). Mantiene exactamente los mismos ficheros, entradas y salidas del grafo ONNX que la versión anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (4 capas, anchura 256) en bucle, ejecutado dos veces con los mismos pesos, más una tabla de memoria de n-gramas hash y un decodificador de 2 capas |
| Parametros totales | 12.578.433 según metadatos del Hub; el autor indica unos 15 M efectivos (red que se ejecuta) más una tabla de n-gramas de 16 M de valores, en total unos 31 M |
| Parametros activos | No es MoE. Aproximadamente 15 M ejecutados por posición; de la tabla de n-gramas solo se consultan unas pocas filas por posición |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | 4 bits para los pesos del encoder y del decodificador; tabla de n-gramas en cuantización de producto PQ16 (4 MB); se mencionan también variantes de 4 y 8 bits en los tags |
| Idiomas soportados | `zh` (simplificado y tradicional), `en`, `yue` (cantonés con jyutping) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (librería declarada `onnx`) y safetensors |

Datos adicionales: vocabulario de 32.000 tokens; tabla de memoria de n-gramas de 250.007 filas × 64 valores almacenada como PQ16; identificadores de tono por sílaba = unit id + 3833 × tono (tonos 1–4 y 5 para el neutro, configurables en `config.json` → `ml.tones`); marcas de código de forma `array:` y `dayi:` configurables en `config.json` → `ml.shape_marks`. Tamaño del repositorio: 0,5 GB. Descargas en el Hub: 284. Pipeline declarado: `text-classification`.

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder ModernBERT multilingüe, y lo reduce a cuatro capas de anchura 256 que se aplican dos veces de forma recurrente con los mismos pesos (looped encoder). Sobre ese tronco se añade una tabla de memoria de n-gramas hash compartida de 250.007 filas × 64 valores, almacenada como cuantización de producto PQ16 (4 MB): en cada posición solo se consultan unas pocas filas, por lo que el coste computacional añadido es casi nulo. El decodificador es una red de 2 capas que comparte los tokens del vocabulario de 32.000 entradas y dispone de un segundo vector de arranque: cuando se inicia con él, lee las sílabas codificadas y escribe la frase token a token, restringiendo en cada paso a los caracteres que permite la sílaba tecleada (por lo que la salida siempre es compatible con la entrada). Además, las frases generadas se reordenan usando el mismo modelo como modelo de lenguaje.

En cuanto al entrenamiento, la versión 1222 partió de `zhen-mini-1212`, que entrenó una ronda adicional sobre su propia mezcla de datos más las nuevas filas (tonos de pinyin simplificado, Array 30 y Dayi), y después se promediaron los pesos 0,7/0,3 con la versión 1212. La model card no especifica el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicó RLHF o DPO. Los datos de evaluación de Array 30 y Dayi provienen de 3.000 filas de test cada uno de texto web FineWeb-2 (subconjunto `cmn_Hani`).

## Capacidades

- Selección de palabras candidatas: puntúa cada candidato en chino simplificado con pinyin completo (con o sin tonos), inglés, y chino tradicional con pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi.
- Composición de frases: a partir de sílabas tecleadas (pinyin completo con o sin tonos, iniciales, pinyin tradicional, Zhuyin con tonos, Jyutping) genera la frase entera y la reordena como modelo de lenguaje. Ejemplos de la model card: `qu gong yuan san bu` → `去公园散步`, `w m ming tian jian` → `我们明天见`, `nei hou maa` → `你好嗎`.
- Predicción de la siguiente palabra: palabras en chino simplificado en modo chino y palabras en inglés en modo inglés, con opción de caracteres sueltos (`是`, `我`, `的`) y de signos de puntuación (`，` `。` `？` `》` tras commit en chino; `.` `,` `!` tras palabra inglesa).
- Finalización de palabras: completa una palabra china cuyos primeros caracteres ya están tecleados.
- Relleno de huecos en mitad del texto: con el cursor dentro del texto, también lee lo que hay después del cursor (`你的作业｜了吗`).
- Lectura de tonos tecleados en pinyin simplificado (en todas o en algunas sílabas: `shi4 jian4` → `事件`, `shi2 jian1` → `时间`).
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso; el modelo es un clasificador/generador especializado en IME.

## Casos de uso

- Teclado de método de entrada para teléfono en chino e inglés: el modelo convierte pinyin, Zhuyin o Jyutping en candidatos y frases con 32 tokens de contexto, en unos 12 MB, por lo que cabe en un teclado de sistema sin depender de la nube.
- Selección de candidatos en chino simplificado con pinyin tecleado con tonos: útil en teclados que permiten escribir `shi4 jian4` para desambiguar `事件` frente a `时间` con un 90,2 % de acierto en el conjunto de palabras y pares.
- Composición de frases para escritura rápida (chat, mensajería): con pinyin completo o iniciales (`w m ming tian jian` → `我们明天见`) y reordenación por modelo de lenguaje, el modelo genera la frase completa y el usuario corrige menos.
- Predicción de siguiente palabra y puntuación en modo chino o inglés: tras confirmar una palabra, el decodificador propone palabras siguientes o signos (`，` `。` `？`) coherentes con el contexto de hasta 32 tokens.
- Edición con el cursor en mitad del texto: rellenar una palabra o frase en un hueco (`你的作业｜了吗`) aprovechando que el modelo lee también el texto posterior al cursor.
- Escritura en chino tradicional con códigos de forma: usuarios de Cangjie, Quick, Array 30 (行列 30) o Dayi (大易) obtienen candidatos ordenados con precisión del 86,5 % (Array 30) y 87,1 % (Dayi) en el test de 3.000 filas, frente al 54,9 % y 57,6 % del orden de tabla original.
- Escritura en cantonés con jyutping: el modelo genera frases en yue (`nei hou maa` → `你好嗎`) y puntúa candidatos, útil en teclados para usuarios de Hong Kong y Macao.
- Integración en servicios de corrección/autocompletado de texto chino: el mismo ONNX puede usarse como clasificador de candidatos o modelo de reordenación en un servidor ligero, al ocupar aproximadamente 0,5 GB de repositorio y 12 MB de pesos activos.

## Benchmarks y rendimiento

Resultados publicados en la model card (PyTorch fp32, tabla de n-gramas como PQ16). "Acierto de selección de palabra" mide la precisión de elegir el candidato correcto; "composición" mide la frase completa correcta.

| Evaluación (PyTorch) | zhen-mini-1212 | zhen-mini-1222 |
|---|---|---|
| Selección de palabra, palabras y pares en pinyin simplificado (4.719), sin tonos / todas las sílabas con tono | 89,6 / 89,8 % | 90,0 / 90,2 % |
| Selección de palabra, entrada larga (1.345), sin tonos / con tonos | 83,9 / 85,0 % | 83,6 / 84,5 % |
| Selección de palabra, entrada larga con filtro de lectura (sin tonos / con tonos) | 87,1 / 88,4 % | 87,0 / 87,5 % |
| Composición, pinyin largo (3.000), frase completa: sin tonos / todas las sílabas / aproximadamente la mitad | 50,3 / 55,9 / 52,5 % | 50,2 / 57,0 / 53,5 % |
| Selección de palabra, neutro v2 / v3 / v4 / v5 | 93,32 / 93,39 / 92,33 / 70,84 % | 93,40 / 93,37 / 92,30 / 71,25 % |
| Composición reordenada, web neutro / chat | 47,2 / 38,7 % | 47,3 / 38,7 % |

Resultados de códigos de forma (3.000 filas cada uno, texto web FineWeb-2 `cmn_Hani`, división de test, primer candidato correcto):

| Selección de palabra | Orden de la tabla de códigos | zhen-mini-1212 | zhen-mini-1222 |
|---|---|---|---|
| Array 30 (行列 30) | 54,9 % | 82,0 % | 86,5 % |
| Dayi (大易) | 57,6 % | 84,7 % | 87,1 % |
| Cangjie 5 (referencia) | 67,4 % | 92,6 % | 93,4 % |
| Quick 3 (referencia) | 39,1 % | 72,1 % | 74,1 % |

La model card indica que los tonos ayudan a la composición de Mini (+1,1 puntos con todas las sílabas acentuadas) y que la selección de palabra con tonos queda aproximadamente igual que en 1212 (entrada larga: -0,5). No se han publicado resultados de otros benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparativas con modelos de IME de terceros.

## Requisitos de hardware

- VRAM aproximada: el modelo completo pesa unos 12 MB en disco con pesos de 4 bits y la tabla de n-gramas ocupa 4 MB (PQ16); la huella de inferencia en memoria es del orden de decenas de MB, muy por debajo de cualquier GPU de consumidor.
- GPU recomendadas: no se requieren GPU dedicadas; cualquier NPU, GPU integrada o CPU de móvil moderna es suficiente. El modelo está pensado para ejecutarse en teléfono con ONNX.
- Compatibilidad con GPU de consumidor: sí, con enorme margen, en cualquier RTX, GTX o iGPU.
- Opciones de despliegue: ONNX Runtime (librería declarada `onnx`) como vía principal; safetensors para carga en PyTorch; no se documenta soporte de llama.cpp, Ollama, vLLM ni TGI en la model card.
- Latencia y throughput: no disponibles. La model card no publica cifras de latencia ni de tokens por segundo, aunque indica que la tabla de n-gramas apenas consume cómputo (pocas filas por posición).

## Comparativa con modelos similares

La model card compara únicamente con la versión anterior del mismo modelo. No se proporcionan datos de otros modelos de IME.

| Modelo | Parámetros efectivos | Contexto | Vocabulario | Licencia | Selección de palabra (pinyin simplificado) |
|---|---|---|---|---|---|
| zhiyi-zhen-mini-1222 | unos 15 M (+ 16 M tabla n-gramas) | 32 tokens | 32.000 | Apache 2.0 | 90,0–90,2 % (palabras y pares) |
| zhiyi-zhen-mini-1212 | unos 15 M (+ 16 M tabla n-gramas) | 32 tokens | 32.000 | Apache 2.0 | 89,6–89,8 % (palabras y pares) |
| mmBERT-small (modelo base) | no disponible en la ficha | no disponible | no disponible | no disponible | no aplica (no es un IME) |

No hay datos en la información disponible sobre otros modelos de IME comparables de terceros.

## Limitaciones y advertencias

- Ventana de contexto muy corta: 32 tokens, por lo que el modelo pierde el contexto de conversaciones largas o de textos extensos.
- Riesgo de alucinación y de composición incorrecta: en la tarea de composición de frases largas, la precisión es de aproximadamente el 50 % sin tonos y del 57 % con todas las sílabas acentuadas; no es apto para generar texto libre sin corrección posterior.
- Dependencia de las restricciones de sílabas: la composición solo puede escribir los caracteres que permite cada sílaba tecleada, lo que limita la variedad lingüística fuera del conjunto de códigos contemplado.
- Cobertura limitada de códigos y marcas: solo se documentan pinyin (simplificado y tradicional), Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi; otros esquemas de entrada no están soportados.
- Modelo entrenado de forma incremental sobre 1212: la model card indica que con los tonos simplificados Mini aprendió menos que la variante Feather, y que la selección de palabra con tonos no mejora sobre 1212 (entrada larga: -0,5 puntos).
- Licencia Apache 2.0: permite uso comercial, pero no se detallan restricciones adicionales del proyecto Zhiyi IME; conviene revisar la licencia en el repositorio.
- No se han publicado benchmarks estándar ni evaluaciones de sesgo; el modelo se ha evaluado únicamente en tareas de IME sobre texto web FineWeb-2 y conjuntos internos.
- Idiomas soportados: `zh`, `en` y `yue`; no se documenta soporte para otras lenguas ni para variantes regionales fuera de las mencionadas.
- La model card indica que los archivos, entradas y salidas ONNX son idénticos a los de 1212 y 1201; los nuevos tonos y códigos se introducen como valores nuevos de las mismas entradas, por lo que la integración requiere actualizar `config.json` (`ml.tones`, `ml.shape_marks`) para aprovechar las novedades.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-12M
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo anterior citado en la model card: zhen-mini-1212 (referido en la model card; URL no disponible)
- Modelo variante citado en la model card: Feather (referido en la model card; URL no disponible)
- Dataset de evaluación citado: FineWeb-2, subconjunto `cmn_Hani` (URL no disponible en la información proporcionada)
