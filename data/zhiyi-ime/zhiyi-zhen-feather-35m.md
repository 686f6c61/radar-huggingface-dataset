# zhiyi-ime/zhiyi-zhen-feather-35M

## Resumen

Zhiyi Feather-E25M (zhen-feather-1206) es un modelo compacto especializado en motores de entrada (IME, *input method editor*) para chino y cantonés, desarrollado por el proyecto Zhiyi IME. Su función no es la generación de texto libre, sino resolver tres tareas concretas dentro de un teclado predictivo: selección de palabra entre candidatos, composición de frases a partir de sílabas tecleadas (pinyin, zhuyin, jyutping) y predicción de la siguiente palabra. Se distribuye como un único archivo ONNX de 37,5 MB, lo que lo hace viable en dispositivos de gama baja sin GPU dedicada.

Arquitectura poco convencional: un codificador de 8 capas ModernBERT de anchura 256 sobre un vocabulario de 32.000 tokens, un decodificador de 4 capas y anchura 384, y una tabla de memoria de n-gramas con hash de 1.000.003 filas por 64 valores almacenada mediante cuantización de producto. El autor distingue entre unos 25 M de parámetros efectivos (la red que se ejecuta) y los 64 M de valores de la tabla de consulta, hasta unos 89 M en total; el checkpoint en safetensors declara 32.967.361 parámetros.

La relevancia actual está en que sustituye a zhen-feather-1127 dentro de Zhiyi IME desde la versión 1.8.0, con una mejora sustancial en composición de frases (del 39,4 % al 57,3 % de acierto en la primera frase sobre texto web neutral) a costa de un mayor coste de cómputo y de una ligera pérdida en predicción de siguiente palabra. La licencia Apache 2.0 y el formato ONNX lo hacen directamente integrable en aplicaciones de escritorio y móviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador ModernBERT (8 capas, anchura 256) + decodificador (4 capas, anchura 384) + tabla de n-gramas con hash compartida |
| Parametros totales | 32.967.361 (safetensors); ~25 M efectivos en ejecución + 64 M valores de tabla de consulta (~89 M en total) |
| Parametros activos | No aplica (no es MoE); ~25 M efectivos por inferencia |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | Pesos del decodificador y tablas de tokens/unidades ya en 4 bits (bloques ggml Q4_0); matrices del codificador y de la cabeza en F16, cuantizadas a Q8_0 al cargar; tabla de n-gramas en PQ16; resto F32 |
| Idiomas soportados | Chino (zh), inglés (en), cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo combina un codificador tipo transformer (ModernBERT) de 8 capas y anchura 256 que lee 128 tokens de contexto, con un decodificador autorregresivo de 4 capas y anchura 384 que comparte vocabulario de 32.000 tokens. La pieza diferencial es una tabla de memoria de n-gramas con hash de 1.000.003 filas por 64 valores, almacenada como códigos PQ16 más libros de códigos (16 MB), consultada por los tokens del contexto, los candidatos y el decodificador; solo se accede a unas pocas filas por posición, por lo que el coste computacional es mínimo. El archivo `model.safetensors` (39,5 MB) contiene la tabla de tokens, la tabla de unidades y el decodificador ya en 4 bits como bloques ggml Q4_0, las matrices del codificador y de la cabeza en F16, y el resto en F32.

El decodificador se preentrenó como modelo de lenguaje con una pasada sobre 46.800 millones de tokens y conservó esa capacidad durante el entrenamiento conjunto mediante *language-model replay*. Esto permite que, tras la composición con haz de 8 frases, el mismo decodificador reordene las candidatas puntuándolas como modelo de lenguaje: `log p(composición) + w · log P(lenguaje)`, con w = 0,5 para chino simplificado y 0,3 para tradicional. Respecto a 1127, desaparecen las claves de sílaba en la tabla de n-gramas y la composición ya no se lee un carácter por sílaba, sino que el decodificador escribe la frase token a token restringido a los caracteres que cada sílaba permite. El coste sube a unos 4.200 millones de multiplicaciones-suma por fila de texto web neutral (frente a 1.200 millones en 1127).

## Capacidades

- Selección de palabra (*word choice*): una puntuación por candidato en chino simplificado e inglés, y en chino tradicional con pinyin, zhuyin, jyutping, cangjie y modo rápido.
- Composición de frases a partir de sílabas tecleadas: pinyin completo o iniciales, pinyin tradicional, zhuyin con tonos y jyutping. Ejemplos de la model card: `qu gong yuan san bu` → `去公园散步`, `w m ming tian jian` → `我们明天见`, `nei hou maa` → `你好嗎`.
- Reordenación de las frases compuestas mediante el propio decodificador usado como modelo de lenguaje.
- Predicción de siguiente palabra tras confirmar un término, en chino o inglés según el modo, incluyendo caracteres sueltos (`是`, `我`, `的`).
- Completado de palabras chinas cuando ya se han tecleado los primeros caracteres.
- Relleno de huecos en mitad del texto: con el cursor dentro del texto lee también lo que hay después (`你的作业｜了吗`).
- Clasificación de texto como tarea declarada en el pipeline de Hugging Face.
- Multilingüe limitado a chino, inglés y cantonés; no cubre otras lenguas.
- No dispone de tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Teclados predictivos en móvil y escritorio: el modelo ocupa 37,5 MB en ONNX y ~25 M de parámetros efectivos, por lo que puede ejecutarse en CPU sin GPU y con latencia baja en dispositivos de gama media.
- Entrada de chino simplificado con pinyin: selección de candidatos y composición de frases completas a partir de iniciales o pinyin completo, adecuada para usuarios que escriben rápido y aceptan correcciones del motor.
- Entrada de chino tradicional con zhuyin, jyutping o cangjie: cubre los métodos de teclado habituales en Taiwán, Hong Kong y Macao; los datos reportados muestran 75,8 % de acierto en zhuyin y 47,4 % en jyutping en la primera frase.
- Predicción de siguiente palabra y autocompletado: útil en aplicaciones de mensajería donde se sugiere la palabra o el carácter siguiente tras confirmar un término, o se completa una palabra ya empezada.
- Relleno de huecos en edición de texto: permite insertar palabras en mitad de una frase existente leyendo el contexto posterior al cursor, útil en correctores o asistentes de redacción.
- Motor IME embebido en aplicaciones de terceros: al estar en ONNX y con licencia Apache 2.0, puede integrarse en editores, terminales o apps de notas sin depender del proyecto original.
- Investigación en modelos compactos de IME: sirve como referencia reproducible de arquitectura codificador-decodificador con memoria de n-gramas para experimentos académicos.

## Benchmarks y rendimiento

Datos comparativos publicados en la model card frente a zhen-feather-1127:

| Tarea | zhen-feather-1127 | zhen-feather-1206 |
|---|---|---|
| Composición, texto web neutral (2.000 filas, cuatro estilos), primera frase correcta | 39,4 % | 57,3 % (53,4 % antes de reordenar) |
| Composición, chat neutral (LCCC, 1.800 filas) | 34,7 % | 46,8 % (44,4 %) |
| Composición, pinyin tradicional / zhuyin / jyutping (3.000 filas cada uno) | 41,5 / 71,9 / 37,2 % | 50,8 / 75,8 / 47,4 % (49,0 / 74,6 / 45,1 %) |
| Selección de palabra, neutral v2 / v3 / v4 / v5 | 93,61 / 93,99 / 92,22 / 72,36 % | 94,38 / 94,31 / 92,56 / 72,49 % |
| Siguiente palabra, chino, primera / en el top 5 | 14,6 / 26,5 % | 13,6 / 25,8 % |
| Siguiente palabra, inglés, primera / en el top 5 | 22,5 / 41,4 % | 21,9 / 41,3 % |
| Completado de chino, primera / en el top 5 | 55,7 / 78,3 % | 53,3 / 75,4 % |
| Tamaño del archivo ONNX | 39,8 MB | 37,5 MB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son específicas del dominio IME.

## Requisitos de hardware

- Inferencia en CPU: el modelo está pensado para ejecutarse sin GPU; 37,5 MB en ONNX y ~25 M de parámetros efectivos permiten despliegue en dispositivos de gama baja y móviles.
- VRAM estimada: no disponible; al ser un modelo ONNX orientado a CPU, no se publican requisitos de VRAM.
- GPU recomendadas: no aplica para el caso de uso previsto; cualquier GPU moderna puede ejecutarlo, pero no aporta ventaja significativa frente a CPU.
- Cabe en cualquier GPU de consumo, incluida una RTX 4090, aunque no es el escenario objetivo.
- Opciones de despliegue: ONNX Runtime como vía principal; el checkpoint safetensors permite carga en PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y por tamaño y arquitectura no son las vías naturales.
- Latencia y throughput: no disponibles de forma numérica; la model card indica que la composición cuesta unas 4.200 millones de multiplicaciones-suma por fila de texto web neutral (1.200 millones en 1127), lo que da una idea del incremento de cómputo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-zhen-feather-1206 (este) | 32,97 M en safetensors; ~25 M efectivos + tabla de 64 M valores | 128 tokens | IME chino/inglés/cantonés con codificador ModernBERT + decodificador + n-gramas | Apache 2.0 | Hugging Face, ONNX y safetensors |
| zhen-feather-1127 | No disponible con detalle; tabla en PQ16 | No disponible | Versión anterior del mismo motor IME | Apache 2.0 (presumible, mismo proyecto) | Historial del repositorio |
| zhen-mini-1203 (zhiyi-zhen-mini-E15M) | ~15 M efectivos | No disponible | Estructura base que 1206 adopta, con bucle en el codificador | Apache 2.0 (presumible) | Hugging Face |

No se dispone de datos de benchmarks de modelos de terceros comparables en la información proporcionada; la comparación se limita a las variantes del mismo proyecto.

## Limitaciones y advertencias

- Dominio restringido: no es un modelo de propósito general; no genera texto libre, no razona, no escribe código ni resuelve matemáticas.
- Contexto muy corto: 128 tokens, suficiente para IME pero insuficiente para documentos o conversaciones largas.
- Cobertura lingüística limitada a chino, inglés y cantonés; no soporta otras lenguas.
- Regresión respecto a 1127 en predicción de siguiente palabra: pierde alrededor de un punto en chino (palabras, caracteres sueltos y completado) y en inglés en mitad de texto (33,5 % frente a 36,3 % en primera posición).
- Algunos conjuntos de selección de palabra bajan hasta medio punto, en particular zhuyin y jyutping tradicionales con los candidatos reales del IME.
- Mayor coste computacional en composición: haz de 8 frases más una segunda pasada de reordenación, unas 4.200 millones de multiplicaciones-suma por fila frente a 1.200 millones en 1127.
- Incompatibilidad de API: 1206 tiene entradas y salidas distintas para composición, por lo que un cliente escrito para 1127 no funciona sin adaptación.
- Riesgo de alucinación: aunque el decodificador está restringido a los caracteres que cada sílaba permite, la reordenación por modelo de lenguaje puede priorizar frases gramaticales pero semánticamente incorrectas en contextos ambiguos.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al entrenarse sobre texto web y de chat, puede heredar sesgos de esas fuentes.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene verificar las licencias de los datos de entrenamiento subyacentes, no detalladas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather-35M
- Repositorio del motor IME: https://github.com/dd1000001000/zhiyi_ime
- Release 1.8.0 de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime/releases/tag/v1.8.0
- Repositorio de todos los modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release del modelo zhen-feather-preview-1121: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-zhen-feather-preview-1121
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo zhen-mini-1203: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-E15M
