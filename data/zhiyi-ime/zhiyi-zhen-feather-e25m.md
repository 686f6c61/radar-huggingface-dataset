# zhiyi-ime/zhiyi-zhen-feather-E25M

## Resumen

Zhiyi Feather-E25M (variante `zhen-feather-1212`) es un modelo de método de entrada (IME) para chino, inglés y cantonés desarrollado por zhiyi-ime, integrado en el proyecto Zhiyi IME. No es un modelo de propósito general: resuelve tres tareas concretas de teclado predictivo, la elección de palabra candidata (pinyin, zhuyin, jyutping, cangjie), la composición de frases completas a partir de sílabas tecleadas y la predicción de la siguiente palabra o carácter, incluyendo signos de puntuación.

Su interés técnico está en la relación entre tamaño y capacidades: declara unos 25 M de parámetros efectivos en la red que se ejecuta, más una tabla de memoria de n-gramas con hash de 64 M de valores que solo se consulta (unas 89 M en total), todo empaquetado en un único archivo de 37,5 MB. Se construye sobre `jhu-clsp/mmBERT-small` y se distribuye en ONNX y safetensors con cuantización de 8 bits, lo que permite ejecutarlo en dispositivos de usuario final con recursos muy limitados.

La versión 1212 añade signos de puntuación como siguiente unidad en la lista de candidatos, manteniendo idénticos el codificador, la cabeza de elección de palabra y la tabla de n-gramas de la versión 1206. Es relevante ahora porque demuestra que un transformer pequeño con memoria n-grama externa puede cubrir tareas de IME en producción sin depender de un LLM de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: codificador de 8 capas ModernBERT de anchura 256 + decodificador de 4 capas de anchura 384 + tabla de memoria n-grama con hash compartida |
| Parametros totales | 32.967.361 (metadatos del Hub); ~89 M efectivos incluyendo la tabla de n-gramas (25 M en la red + 64 M de valores consultados) |
| Parametros activos | No aplica (no es MoE); ~25 M de parámetros efectivos en la red que se ejecuta |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | 8 bits; tabla n-grama almacenada como product quantization (PQ16) |
| Idiomas soportados | Chino (`zh`), inglés (`en`), cantonés (`yue`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo combina un codificador de 8 capas ModernBERT de anchura 256 (heredado de `jhu-clsp/mmBERT-small`) que lee 128 tokens de contexto, un decodificador de 4 capas de anchura 384 con vocabulario de 32.000 tokens y una tabla de memoria n-grama con hash compartida de 1.000.003 filas por 64, almacenada como product quantization (16 MB). La tabla se consulta por posición (unas pocas filas por token) con un coste de cómputo casi nulo, de ahí la distinción entre parámetros efectivos y totales que el autor toma de la nomenclatura de Gemma 3n.

La innovación respecto a versiones anteriores (1127) es que la composición de frases la escribe el decodificador como modelo de lenguaje, en lugar de puntuar cada sílaba tecleada por separado con la cabeza de elección de palabra (`char_logits`). El decodificador genera la frase completa y después la reordena como LM. En la versión 1212 solo se entrenó adicionalmente el decodificador (dos rondas cortas) para emitir signos de puntuación como siguiente unidad; el codificador, la cabeza de elección de palabra y la tabla n-grama son idénticos bit a bit a los de 1206. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Elección de palabra: puntúa cada candidato para chino simplificado e inglés, y chino tradicional con pinyin, zhuyin, jyutping, cangjie y Quick.
- Composición de frases: a partir de sílabas tecleadas (pinyin completo o iniciales, pinyin tradicional, zhuyin con tonos, jyutping) el decodificador escribe la frase completa y la reordena como modelo de lenguaje. Ejemplos de la model card: `qu gong yuan san bu` → `去公园散步`, `w m ming tian jian` → `我们明天见`, `nei hou maa` → `你好嗎`.
- Predicción de siguientes palabras: tras confirmar una palabra, propone las siguientes (palabras en chino o inglés según el modo), caracteres sueltos si se solicitan y signos de puntuación cuando se piden (`marks=True`).
- Completado de palabras chinas cuyo primer carácter ya está tecleado.
- Relleno de huecos en mitad del texto: con el cursor dentro del texto también lee el texto posterior (`你的作业｜了吗`).
- Idiomas: chino simplificado y tradicional, inglés y cantonés (jyutping).
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido; la etiqueta de pipeline en el Hub es `text-classification`.

## Casos de uso

- Teclado predictivo en móvil y escritorio: el modelo cabe en 37,5 MB y ofrece elección de palabra y siguiente palabra con latencia baja en CPU, por lo que puede integrarse en un IME nativo sin depender de la nube.
- Composición de frases en pinyin abreviado: el decodificador convierte secuencias de iniciales o sílabas sin tonos en frases completas, útil para usuarios que teclean rápido y quieren confirmar con una sola pulsación.
- Entrada en chino tradicional con múltiples esquemas: soporte de zhuyin, jyutping, cangjie y Quick en el mismo modelo permite un IME multi-esquema para usuarios de Taiwán, Hong Kong y Macao.
- Autocompletado de puntuación: en modo `marks=True` el modelo propone `，`, `。`, `？`, `》` tras una confirmación en chino y `.`, `,`, `!` tras una palabra inglesa, reduciendo cambios de teclado.
- Edición en mitad de frase: la lectura del texto posterior al cursor permite sugerir la continuación correcta cuando el usuario inserta texto en un hueco, por ejemplo al corregir una frase ya escrita.
- Predicción de siguiente palabra en inglés: útil en teclados bilingües chino-inglés, con precisión @1 del 22,0 % en la evaluación del autor.
- Investigación en modelos compactos con memoria externa: la combinación de ModernBERT pequeño, decodificador ligero y tabla n-grama con hash es un caso de estudio reproducible para IME de bajo coste.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (PyTorch fp32, tabla como PQ16, beam 12, primeros 5 candidatos; textos web de C4 y LCCC, diálogos de LCCC-base y filas inglesas con signo de puntuación como siguiente unidad):

| Metrica | zhen-feather-1212 | zhen-mini-1212 |
|---|---|---|
| Texto web, siguiente unidad es signo (2.191 filas), @1 / @5 | 51,8 / 83,5 % | 48,3 / 82,0 % |
| Texto web, signo entre los 5 candidatos | 93,3 % | 92,4 % |
| Texto web, siguiente unidad es palabra o carácter (11.841), @1 / @5 | 14,6 / 28,9 % | 12,6 / 26,1 % |
| Texto web, signo primero cuando la unidad es palabra | 12,4 % | 12,7 % |
| Chat, siguiente unidad es signo (1.026), @1 / @5 | 32,5 / 71,5 % | 24,9 / 67,4 % |
| Chat, siguiente unidad es palabra o carácter (8.509), @1 / @5 | 13,0 / 29,4 % | 10,8 / 25,6 % |
| Inglés, signo tras palabra (5.653), @1 / @5 | 56,3 / 84,9 % | 51,1 / 80,8 % |

Precisión por signo en web (entre los 5): `，` 94,4 %, `。` 88,8 %, `、` 77,1 %, `”` 78,2 %, `？` 77,1 %, `》` 80,6 %, `）` 82,1 %, `：` 62,8 %, `“` 48,1 %, `《` 34,4 %.

Sin signos (`marks=False`, valor por defecto):

| Metrica | zhen-feather-1206 | zhen-feather-1212 |
|---|---|---|
| Siguiente palabra, chino (modo palabra), primero / en los 5 | 13,6 / 25,8 % | 13,9 / 25,9 % |
| Siguiente unidad incluyendo caracteres sueltos (3.548) | 19,1 / 34,4 % | 20,3 / 35,5 % |
| De ellos, caracteres sueltos (1.489) | 28,1 / 47,6 % | 31,9 / 51,2 % |
| Completado en chino | 53,3 / 75,4 % | 53,5 / 75,2 % |
| Siguiente palabra, inglés | 21,9 / 41,3 % | 22,0 / 41,4 % |
| Composición reordenada, web neutro / chat | 57,3 / 46,8 % | 56,7 / 46,3 % |
| Composición reordenada, pinyin tradicional / zhuyin / jyutping | 50,8 / 75,8 / 47,4 % | 50,5 / 75,7 / 47,1 % |
| Elección de palabra, neutro v2 / v3 / v4 / v5 | 94,38 / 94,31 / 92,56 / 72,49 % | idéntico (mismo codificador y cabeza) |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otras tareas de propósito general, ya que el modelo no las cubre.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo ocupa 37,5 MB en disco (8 bits); en ejecución en CPU con ONNX Runtime el consumo es de decenas de MB, sin necesidad de GPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Si se usa GPU, cualquier tarjeta con más de 1 GB de VRAM sirve.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en dispositivos móviles.
- Opciones de despliegue: ONNX Runtime (librería declarada en el Hub), con pesos también en safetensors para PyTorch; el proyecto Zhiyi IME integra el modelo directamente en el cliente.
- Latencia y throughput: no se han publicado cifras de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-zhen-feather-E25M (1212) | ~25 M efectivos + tabla n-grama de 64 M (~89 M totales) | 128 tokens | IME: elección de palabra, composición, siguiente palabra | Apache 2.0 | Hugging Face, ONNX y safetensors |
| zhiyi-zhen-mini-E15M (1203) | ~15 M efectivos (según el nombre) | no disponible | IME, misma familia | Apache 2.0 | Hugging Face |
| zhiyi-zhen-feather-1206 | igual que 1212 pero sin signos como siguiente unidad | 128 tokens | IME | Apache 2.0 | Hugging Face (versión anterior en el mismo repo) |
| jhu-clsp/mmBERT-small | modelo base multilingüe pequeño | no disponible | Codificación de texto | no disponible | Hugging Face |

No se dispone de comparativas con otros modelos de IME de terceros en la información proporcionada.

## Limitaciones y advertencias

- La precisión de siguiente palabra es baja en términos absolutos: @1 del 13,9 % en chino y del 22,0 % en inglés, y @5 del 25,9 % y 41,4 % respectivamente. No es un modelo de generación de texto libre.
- Ventana de contexto muy corta (128 tokens), insuficiente para documentos largos o conversaciones extensas.
- El modelo solo cubre chino, inglés y cantonés; no hay soporte de otros idiomas.
- Los signos de puntuación solo se ofrecen si el llamador los solicita (`marks=True`); por defecto están desactivados.
- La versión 1212 reduce ligeramente la precisión de composición reordenada respecto a 1206 (entre 0,1 y 0,6 puntos) y en algunos conjuntos de siguiente palabra.
- Zhiyi IME distribuye todavía la versión 1206 (desde la 1.8.0), no la 1212; los integradores deben actualizar manualmente.
- La tabla de n-gramas se almacena como product quantization, lo que introduce una pérdida de precisión controlada pero no nula frente a fp32.
- No hay datos publicados sobre sesgos, riesgo de alucinación en el sentido habitual de un LLM ni sobre el dataset de entrenamiento, por lo que no se puede evaluar su comportamiento fuera de las tareas de IME.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones adicionales, pero conviene revisar las condiciones del modelo base `jhu-clsp/mmBERT-small`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather-E25M
- Proyecto Zhiyi IME (GitHub): https://github.com/dd1000001000/zhiyi_ime
- Release 1.8.0 de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime/releases/tag/v1.8.0
- Modelo de la familia anterior, zhen-mini-1203: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-E15M
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
