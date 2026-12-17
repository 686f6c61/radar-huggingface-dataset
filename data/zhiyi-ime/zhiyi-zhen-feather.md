# zhiyi-ime/zhiyi-zhen-feather

## Resumen

Zhiyi Feather-E25M (zhen-feather-1212) es un modelo neuronal de método de entrada (IME) para chino, inglés y cantonés desarrollado por zhiyi-ime, el componente de predicción del proyecto Zhiyi IME. Resuelve tres tareas propias de un teclado inteligente: elección de palabra candidata, composición de frases completas a partir de sílabas tecleadas (pinyin, zhuyin, jyutping) y predicción de la siguiente palabra o carácter. Se distribuye como un único archivo ONNX de 37,5 MB, lo que lo hace viable en dispositivos de usuario final.

Su arquitectura parte de jhu-clsp/mmBERT-small (8 capas encoder de anchura 256 con 128 tokens de contexto), al que añade un decoder de 4 capas y anchura 384, un vocabulario de 32.000 tokens y una tabla de memoria de n-gramas con hash compartida (1.000.003 filas x 64, cuantizada en product quantization, 16 MB). El modelo declara unos 25 M de parámetros efectivos, más 64 M de valores en la tabla de n-gramas (unos 89 M en total). La versión 1212 añade signos de puntuación como unidades siguientes en la predicción.

Es relevante porque demuestra un enfoque de IME neuronal de tamaño muy reducido, entrenado sobre mmBERT-small, que sustituye a zhen-feather-1206 manteniendo exactamente la misma interfaz de entrada y salida, de modo que cualquier integrador existente funciona sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (8 capas, anchura 256) + decoder de 4 capas (anchura 384) + tabla de memoria de n-gramas con hash compartida |
| Parametros totales | 32.967.361 (metadatos Hub); ~25 M efectivos + 64 M valores en tabla de n-gramas (~89 M en total) |
| Parametros activos | No es MoE; ~25 M efectivos en inferencia (la tabla de n-gramas solo se consulta) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | 8-bit (según tags del Hub); tabla de n-gramas en product quantization (PQ16) |
| Idiomas soportados | zh (chino simplificado y tradicional), en, yue (cantonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |
| Vocabulario | 32.000 tokens |
| Modelo base | jhu-clsp/mmBERT-small |
| Pipeline | text-classification |
| Tamano del repo | 0,7 GB (archivo ONNX de 37,5 MB) |

## Arquitectura y entrenamiento

El modelo se construye sobre jhu-clsp/mmBERT-small, un encoder tipo ModernBERT. Sobre él se dispone un decoder de 4 capas y anchura 384 que, a diferencia de versiones anteriores que puntuaban cada sílaba tecleada de forma independiente mediante la cabeza de elección de palabra, genera la frase completa y luego la reordena como modelo de lenguaje. La tabla de memoria de n-gramas con hash (1.000.003 filas x 64, almacenada en product quantization de 16 MB) se consulta en unas pocas filas por posición, con coste de cómputo casi nulo; el modelo sigue la nomenclatura de "parámetros efectivos" de Gemma 3n.

En la versión 1212 solo se reentrenó el decoder en dos rondas breves para añadir signos de puntuación como unidades siguientes; el encoder, la cabeza de elección de palabra y la tabla de n-gramas son idénticos bit a bit a los de 1206. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Elección de palabra: una puntuación por candidato para chino simplificado, inglés y chino tradicional con pinyin, zhuyin, jyutping, cangjie y Quick.
- Composición de frases: a partir de sílabas tecleadas (pinyin completo o iniciales, pinyin tradicional, zhuyin con tonos, jyutping) el decoder escribe la frase completa y la reordena como modelo de lenguaje. Ejemplos: `qu gong yuan san bu` → `去公园散步`, `w m ming tian jian` → `我们明天见`, `nei hou maa` → `你好嗎`.
- Predicción de siguientes palabras: tras confirmar una palabra, propone las siguientes (palabras en chino en modo chino, palabras en inglés en modo inglés), caracteres sueltos cuando se solicitan y signos de puntuación cuando se solicitan.
- Completado de palabras chinas cuyos primeros caracteres ya están tecleados.
- Relleno de huecos en mitad del texto: con el cursor dentro del texto, también lee el texto posterior al cursor (`你的作业｜了吗`).
- Predicción de signos de puntuación como unidad siguiente (nuevo en 1212): `你吃饭了吗` → `？` `，` `！` `啊` `。`; `苹果、香蕉` → `、` `和` `，` `等` `等等`; `Thank you so much` → `for` `to` `!` `,` `.`.
- Multilingüe en chino, inglés y cantonés.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento.

## Casos de uso

- Integración en un teclado de escritorio o móvil: el modelo ocupa 37,5 MB en un único archivo ONNX y corre en CPU, por lo que puede embeberse en el cliente del IME para elección de palabra y predicción en tiempo real sin depender de la nube.
- Composición de frases en pinyin: el usuario teclea iniciales o pinyin completo y el decoder genera la frase entera, reduciendo el número de selecciones manuales de candidato.
- Entrada en chino tradicional con zhuyin o jyutping: el modelo cubre zhuyin con tonos y jyutping para cantonés, con precisión de reordenado de composición del 75,7% y 47,1% respectivamente en los conjuntos evaluados.
- Predicción de siguiente palabra en chat: en dominios conversacionales, el decoder propone palabras y caracteres siguientes (13,0% @1 y 29,4% @5 en el conjunto de chat) para acelerar la escritura en mensajería.
- Completado de puntuación: tras confirmar una palabra, el modelo ofrece signos como `，`, `。`, `？`, `》` en chino y `.`, `,`, `!` en inglés, lo que permite cerrar frases y comillas sin cambiar de modo.
- Relleno de texto en mitad de una edición: al situar el cursor dentro de una frase ya escrita, el modelo lee el contexto posterior y propone la unidad que falta, útil en correctores y editores de texto.
- Sustitución directa de zhen-feather-1206: al mantener exactamente las mismas entradas y salidas, los integradores que ya usan 1206 pueden actualizar el archivo sin modificar código.

## Benchmarks y rendimiento

Resultados publicados en la model card (PyTorch fp32, tabla en PQ16, beam 12, primeros 5 de la lista; texto web reservado de C4 y LCCC test, diálogos de LCCC-base test y filas en inglés cuya unidad siguiente es un signo):

| @1 / @5 | zhen-feather-1212 | zhen-mini-1212 |
|---|---|---|
| Texto web, la unidad siguiente es un signo (2.191 filas) | 51,8 / 83,5% | 48,3 / 82,0% |
| ... un signo entre las 5 en total | 93,3% | 92,4% |
| Texto web, la unidad siguiente es palabra o carácter (11.841) | 14,6 / 28,9% | 12,6 / 26,1% |
| ... un signo primero en todos los casos | 12,4% | 12,7% |
| Chat, la unidad siguiente es un signo (1.026) | 32,5 / 71,5% | 24,9 / 67,4% |
| Chat, la unidad siguiente es palabra o carácter (8.509) | 13,0 / 29,4% | 10,8 / 25,6% |
| Inglés, un signo tras una palabra (5.653) | 56,3 / 84,9% | 51,1 / 80,8% |

Precisión por signo (web, entre las 5): `，` 94,4%, `。` 88,8%, `、` 77,1%, `”` 78,2%, `？` 77,1%, `》` 80,6%, `）` 82,1%, `：` 62,8%, `“` 48,1%, `《` 34,4%.

Comparativa 1206 frente a 1212 sin signos (`marks=False`, valor por defecto):

| | zhen-feather-1206 | zhen-feather-1212 |
|---|---|---|
| Siguiente palabra, chino (modo palabra), primero / entre las 5 | 13,6 / 25,8% | 13,9 / 25,9% |
| Siguiente unidad, también caracteres sueltos (3.548) | 19,1 / 34,4% | 20,3 / 35,5% |
| ... de ellos caracteres sueltos (1.489) | 28,1 / 47,6% | 31,9 / 51,2% |
| Completado en chino | 53,3 / 75,4% | 53,5 / 75,2% |
| Siguiente palabra, inglés | 21,9 / 41,3% | 22,0 / 41,4% |
| Composición reordenada, web neutro / chat | 57,3 / 46,8% | 56,7 / 46,3% |
| Composición reordenada, pinyin tradicional / zhuyin / jyutping | 50,8 / 75,8 / 47,4% | 50,5 / 75,7 / 47,1% |
| Elección de palabra, neutro v2 / v3 / v4 / v5 | 94,38 / 94,31 / 92,56 / 72,49% | idéntico (encoder y cabeza de 1206) |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el archivo ONNX pesa 37,5 MB y el modelo declara ~25 M de parámetros efectivos, por lo que cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es sobrada, y el caso de uso natural es CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer y también en dispositivos móviles o de escritorio sin GPU.
- Opciones de despliegue: el repositorio se publica con librería ONNX y también incluye safetensors; no se indican en la información disponible integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (unidad siguiente, web) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhen-feather-1212 | ~25 M efectivos (~89 M con tabla) | 128 tokens | 14,6 / 28,9% @1/@5 | Apache 2.0 | ONNX y safetensors en HF |
| zhen-mini-1212 | ~15 M efectivos | no disponible | 12,6 / 26,1% @1/@5 | Apache 2.0 | HF |
| zhen-feather-1206 | ~25 M efectivos | 128 tokens | 13,6 / 25,8% @1/@5 | Apache 2.0 | HF (sustituido en el repo) |
| Modelos de IME neuronales generales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes de la propia familia Zhiyi, ya que la información disponible no incluye otros modelos de IME neuronales comparables.

## Limitaciones y advertencias

- Es un modelo especializado en tareas de IME (elección de palabra, composición y predicción siguiente); no es un modelo de chat ni de generación libre de texto.
- Ventana de contexto de solo 128 tokens, adecuada para edición local pero insuficiente para documentos largos.
- La versión 1212 introduce signos de puntuación como unidad siguiente, pero con `marks=False` (valor por defecto) la composición reordenada es entre 0,1 y 0,6 puntos inferior a 1206 en algunos conjuntos.
- Los signos de puntuación solo se ofrecen cuando se solicitan explícitamente (`min_chars=1, marks=True`), y únicamente como unidad siguiente completa.
- Zhiyi IME distribuye todavía zhen-feather-1206 (desde la versión 1.8.0), no 1212, por lo que los usuarios finales de la aplicación aún no reciben la mejora de puntuación.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-small.
- No se han documentado en la información disponible sesgos conocidos, tasas de alucinación ni limitaciones específicas por idioma más allá de los idiomas cubiertos (zh, en, yue).
- El rendimiento en elección de palabra es idéntico a 1206 y no se ha reentrenado en 1212; las métricas de composición y siguiente palabra se midieron en PyTorch fp32 con la tabla en PQ16, por lo que la inferencia en 8-bit puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Release 1.8.0 de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime/releases/tag/v1.8.0
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Variante zhen-mini: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-E15M
