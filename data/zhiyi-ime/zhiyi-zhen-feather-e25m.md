# zhiyi-ime/zhiyi-zhen-feather-E25M

## Resumen

Zhiyi Feather-E25M (también distribuido como zhen-feather-1206) es un modelo compacto de elección de palabras y composición de frases para un método de entrada (IME) chino e inglés, desarrollado por el proyecto Zhiyi IME. No es un modelo de propósito general: está diseñado específicamente para integrarse en un teclado predictivo que asiste al usuario al escribir en chino simplificado, chino tradicional (con pinyin, Zhuyin, Jyutping, Cangjie y Quick) e inglés. Parte del encoder multilingüe jhu-clsp/mmBERT-small y se redistribuye como un único archivo ONNX de 37,5 MB.

La arquitectura combina un encoder de 8 capas ModernBERT de anchura 256 que lee 128 tokens de contexto, una cabeza de elección de palabras, una tabla de memoria n-gram compartida con hashing (1.000.003 filas × 64 valores, almacenada en product quantization) y un decodificador de 4 capas de anchura 384 con vocabulario de 32.000 tokens. El autor distingue entre unos 25 M de parámetros efectivos (la red que se ejecuta) y los 89 M totales contando la tabla n-gram, que solo se consulta por filas.

La relevancia de esta versión (1206) frente a la anterior (1127) está en que la composición de frases ahora la escribe el decodificador token a token, en lugar de leer un carácter por sílaba, y en que ese decodificador se preentrenó como modelo de lenguaje y se conserva mediante replay durante el entrenamiento conjunto. Esto permite reordenar las frases candidatas con una segunda pasada de modelo de lenguaje y mejora sustancialmente la precisión de composición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (8 capas, anchura 256) + cabeza de elección de palabras + tabla n-gram con hashing + decodificador (4 capas, anchura 384) |
| Parametros totales | 32.967.361 (safetensors); ~25 M efectivos + tabla n-gram de 64 M valores (~89 M en total según el autor) |
| Parametros activos | No es MoE; la tabla n-gram solo se consulta por filas (pocas por posición) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | Pesos del decodificador y tablas ya en 4 bits (ggml Q4_0); matrices del encoder y cabeza en F16, cuantizadas a Q8_0 al cargar; tabla n-gram en PQ16; resto F32 |
| Idiomas soportados | Chino (simplificado y tradicional), inglés, cantonés (yue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo sigue la estructura de zhen-mini-1203 pero sin bucle: las 8 capas del encoder se ejecutan una sola vez. El encoder lee 128 tokens de contexto y produce un estado por sílaba; la cabeza de elección de palabras puntúa cada candidato. La tabla n-gram compartida (1.000.003 filas × 64, en product quantization de 16 MB) se consulta a partir de los tokens del contexto y de los candidatos, y también por el decodificador; en esta versión se eliminaron las claves de ranura que usaba 1127. El decodificador de 4 capas escribe la composición token a token sobre el vocabulario de 32.000 tokens, restringido a los caracteres que permite cada sílaba.

El decodificador se preentrenó como modelo de lenguaje con una pasada sobre 46.800 millones de tokens y se mantuvo mediante language-model replay durante el entrenamiento conjunto. Esto habilita el reordenamiento de las 8 frases del beam con la fórmula `log p(composición) + w · log P(modelo de lenguaje)`, con w = 0,5 para simplificado y 0,3 para tradicional. El modelo no dispone de RLHF ni DPO según la información disponible; el pipeline declarado es text-classification.

## Capacidades

- Elección de palabras: una puntuación por candidato en chino simplificado e inglés, y en chino tradicional con pinyin, Zhuyin, Jyutping, Cangjie y Quick.
- Composición de frases a partir de sílabas tecleadas (pinyin completo o iniciales, pinyin tradicional, Zhuyin con tonos, Jyutping): `qu gong yuan san bu` → `去公园散步`, `nei hou maa` → `你好嗎`.
- Reordenamiento de las frases compuestas actuando el mismo decodificador como modelo de lenguaje.
- Predicción de próximas palabras tras confirmar una palabra (palabras chinas en modo chino, palabras inglesas en modo inglés).
- Predicción de caracteres sueltos cuando se solicitan (`是`, `我`, `的`).
- Completado de palabras chinas cuyos primeros caracteres ya están tecleados.
- Relleno de huecos en mitad del texto: con el cursor dentro del texto también lee lo que hay después (`你的作业｜了吗`).
- Soporte multilingüe en chino, inglés y cantonés.
- No se documentan tool calling, function calling, capacidades de agente, visión ni audio.

## Casos de uso

- Teclados predictivos en móvil y escritorio: el modelo cabe en un archivo ONNX de 37,5 MB y ofrece elección de palabras y predicción con latencia propia de un IME, sin depender de la nube.
- Composición asistida de frases en pinyin: el usuario teclea iniciales o sílabas completas y el decodificador escribe la frase entera, útil para reducir pulsaciones en pantallas táctiles.
- Entrada en chino tradicional con métodos fonéticos y de forma: cubre pinyin tradicional, Zhuyin con tonos, Jyutping y Cangjie, lo que permite un mismo motor para usuarios de Taiwán, Hong Kong y Canton.
- Predicción de próxima palabra en chats y mensajes cortos: propone palabras chinas o inglesas tras confirmar la anterior, acelerando la escritura conversacional.
- Completado y relleno de texto a mitad de frase: con el cursor dentro de un texto ya escrito, propone lo que falta leyendo también el contexto posterior, útil en edición de documentos.
- Corrección y desambiguación de candidatos en un IME existente: la cabeza de elección de palabras puntúa los candidatos que ofrece el motor y permite reordenarlos antes de mostrarlos.
- Integración en el proyecto Zhiyi IME: desde la versión 1.8.0 el IME distribuye zhen-feather-1206, por lo que encaja directamente en ese ecosistema.

## Benchmarks y rendimiento

Datos publicados por el autor comparando zhen-feather-1206 con zhen-feather-1127:

| Tarea | zhen-feather-1127 | zhen-feather-1206 |
|---|---|---|
| Composición, texto web neutro (2.000 filas, cuatro estilos), primera frase correcta | 39,4% | 57,3% (53,4% antes del reordenamiento) |
| Composición, chat neutro (LCCC, 1.800 filas) | 34,7% | 46,8% (44,4%) |
| Composición, pinyin tradicional / Zhuyin / Jyutping (3.000 filas cada uno) | 41,5 / 71,9 / 37,2% | 50,8 / 75,8 / 47,4% (49,0 / 74,6 / 45,1%) |
| Elección de palabras, neutro v2 / v3 / v4 / v5 | 93,61 / 93,99 / 92,22 / 72,36% | 94,38 / 94,31 / 92,56 / 72,49% |
| Próxima palabra, chino, primera / entre las 5 | 14,6 / 26,5% | 13,6 / 25,8% |
| Próxima palabra, inglés, primera / entre las 5 | 22,5 / 41,4% | 21,9 / 41,3% |
| Completado en chino, primera / entre las 5 | 55,7 / 78,3% | 53,3 / 75,4% |
| Tamaño del archivo ONNX | 39,8 MB | 37,5 MB |

El coste computacional de la composición aumenta: unas 4.200 millones de multiplicaciones-suma por fila web neutra frente a 1.200 millones en 1127, por el beam del decodificador y la segunda pasada de reordenamiento.

## Requisitos de hardware

- Inferencia en CPU: el modelo está pensado para ejecutarse en el propio dispositivo; el archivo ONNX de 37,5 MB y los ~89 M de parámetros totales permiten inferencia en CPU sin GPU.
- VRAM estimada: no disponible; al ser un modelo de IME orientado a dispositivo, no se publican requisitos de VRAM.
- GPU recomendadas: no disponibles; no se documentan requisitos de GPU dedicada.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU, dado el tamaño del modelo.
- Opciones de despliegue: ONNX Runtime (formato principal, librería declarada onnx); también hay safetensors. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explícita; el autor solo indica el coste en multiplicaciones-suma de la composición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Feather-E25M (1206) | ~25 M efectivos + tabla n-gram (~89 M totales) | 128 tokens | IME: elección de palabras, composición, próxima palabra | Apache-2.0 | Hugging Face, ONNX y safetensors |
| Zhiyi Feather 1127 | No disponible con detalle; archivo ONNX de 39,8 MB | 128 tokens | IME: elección de palabras, composición, próxima palabra | Apache-2.0 | Historial del repositorio |
| jhu-clsp/mmBERT-small | No disponible en la información | No disponible | Modelo de lenguaje enmascarado multilingüe | No disponible en la información | Hugging Face (modelo base) |
| Zhiyi zhen-mini-1203 | No disponible en la información | No disponible | IME, con bucle en el encoder | No disponible en la información | Hugging Face |

No se dispone de comparativas con modelos de IME de otros proyectos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en IME: no es un modelo de propósito general y no debe usarse para generación libre, razonamiento o código.
- Contexto muy corto: 128 tokens, insuficiente para documentos largos o conversaciones extensas.
- Regresión en predicción: la próxima palabra pierde alrededor de un punto respecto a 1127 (palabras chinas, caracteres sueltos, completado; inglés a mitad de texto 33,5% frente a 36,3% en primera posición).
- Algunos conjuntos de elección de palabras bajan hasta medio punto (Zhuyin y Jyutping tradicionales, los candidatos reales del IME).
- Mayor coste de composición que 1127 (unas 4,2 frente a 1,2 mil millones de multiplicaciones-suma por fila), lo que puede afectar a la latencia en dispositivos modestos.
- Ruptura de compatibilidad: 1206 tiene otras entradas y salidas para composición, por lo que un cliente escrito para 1127 no funciona sobre él.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo discriminativo y de composición restringida, el riesgo se limita a candidatos plausibles pero incorrectos.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de atribución correspondientes.
- Idiomas limitados a chino, inglés y cantonés; no hay soporte de otras lenguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather-E25M
- Repositorio del IME: https://github.com/dd1000001000/zhiyi_ime
- Release 1.8.0 del IME: https://github.com/dd1000001000/zhiyi_ime/releases/tag/v1.8.0
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release del modelo zhen-feather-preview-1121: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-zhen-feather-preview-1121
- Modelo relacionado zhen-mini-1203: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-E15M
