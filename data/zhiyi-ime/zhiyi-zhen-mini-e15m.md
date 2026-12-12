# zhiyi-ime/zhiyi-zhen-mini-E15M

## Resumen

Zhiyi Mini-E15M (también identificado como zhen-mini-1212) es un modelo compacto de clasificación de texto especializado en motores de entrada (IME, *input method engine*) para chino, inglés y cantonés. Lo desarrolla el proyecto Zhiyi IME, una iniciativa de teclado predictivo para dispositivos móviles. El modelo resuelve tres tareas concretas dentro del flujo de escritura: elección de palabra entre candidatos, composición de frases a partir de sílabas escritas (pinyin completo o iniciales, zhuyin con tonos, jyutping) y predicción de la siguiente unidad (palabra, carácter o signo de puntuación).

La arquitectura es un encoder tipo ModernBERT de 4 capas y anchura 256 que se ejecuta dos veces con los mismos pesos (encoder en bucle), con una ventana de contexto de 32 tokens y un vocabulario de 32.000 tokens. Los pesos están cuantizados a 4 bits. A esto se suma una tabla de memoria de n-gramas con hash compartida (250.007 filas × 64, almacenada como cuantización de producto de 4 MB). El autor distingue entre unos 15 M de parámetros efectivos (la red que se ejecuta) y unos 31 M en total contando la tabla de n-gramas, que solo se consulta por filas.

El modelo base es jhu-clsp/mmBERT-small y el conjunto pesa aproximadamente 12 MB, lo que lo hace apto para inferencia en el propio dispositivo. Es relevante ahora porque sustituye a zhen-mini-1203 en el mismo repositorio y añade, como novedad de la versión 1212, signos de puntuación como unidades siguientes en la predicción, además de completar huecos a mitad de texto leyendo lo que hay tras el cursor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT en bucle (4 capas, anchura 256, ejecutadas dos veces con los mismos pesos) + tabla de memoria de n-gramas con hash compartida; decodificador de 2 capas para composición y predicción |
| Parametros totales | 12.578.433 (safetensors); ~15 M efectivos en la red + 16 M en la tabla de n-gramas (~31 M en total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | 4 bits (pesos); tabla de n-gramas en cuantización de producto PQ16; se mencionan también 8-bit y ONNX |
| Idiomas soportados | Chino (zh), inglés (en), cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El núcleo es un encoder ModernBERT de 4 capas y anchura 256 con un vocabulario de 32.000 tokens que se ejecuta dos veces reutilizando los mismos pesos (encoder en bucle), leyendo 32 tokens de contexto. Sobre esta base se añade una tabla de memoria de n-gramas con hash compartida de 250.007 filas × 64 valores, almacenada mediante cuantización de producto en 4 MB y consultada por unas pocas filas por posición, con coste computacional casi nulo. Los pesos de la red van en 4 bits, lo que permite un paquete de unos 12 MB.

El decodificador de 2 capas comparte los mismos pesos preentrenados de lenguaje y dispone de un segundo vector de arranque: cuando arranca con él, lee las sílabas codificadas y escribe la frase token a token sobre el mismo vocabulario de 32.000 tokens, recibiendo en cada paso el estado del encoder de la sílaba correspondiente. Solo puede escribir los caracteres que permite cada sílaba, de modo que la salida siempre coincide con la entrada tecleada. La composición se reordena después con el propio decodificador como modelo de lenguaje (novedad de la versión 1203). En la versión 1212 solo se entrenó más el decodificador (dos rondas cortas) para incorporar signos de puntuación; el encoder, la cabeza de elección de palabra y la tabla de n-gramas permanecen idénticos bit a bit a los de 1203. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de referencias a textos web de C4 y LCCC para evaluación.

## Capacidades

- Elección de palabra: una puntuación por candidato en chino simplificado e inglés, y en chino tradicional con pinyin, zhuyin, jyutping, cangjie y Quick.
- Composición de frases a partir de sílabas tecleadas: pinyin completo o iniciales, pinyin tradicional, zhuyin con tonos y jyutping (`qu gong yuan san bu` → `去公园散步`, `w m ming tian jian` → `我们明天见`, `nei hou maa` → `你好嗎`), con reordenación posterior de las frases generadas como modelo de lenguaje.
- Predicción de siguientes palabras tras confirmar una palabra: palabras en chino simplificado en modo chino y palabras en inglés en modo inglés, además de caracteres sueltos cuando se solicitan (`是`, `我`, `的`).
- Predicción de signos de puntuación como unidad siguiente cuando se solicita (`，` `。` `？` `》` tras confirmar en chino; `.` `,` `!` tras una palabra en inglés), novedad de la versión 1212.
- Completado de palabras chinas cuyos primeros caracteres ya están escritos.
- Relleno de huecos a mitad de texto: con el cursor dentro del texto, lee también lo que hay después del cursor (`你的作业｜了吗`).
- Capacidades multilingües limitadas a chino, inglés y cantonés.

## Casos de uso

- Teclados predictivos en móvil: el modelo cabe en unos 12 MB y se ejecuta en el dispositivo, por lo que puede ofrecer predicción de siguiente palabra y de puntuación sin llamadas a servidor ni coste de red, con privacidad total del texto tecleado.
- Entrada de chino tradicional con métodos fonéticos: usuarios de pinyin tradicional, zhuyin o jyutping pueden componer frases completas a partir de sílabas y obtener la frase reordenada como modelo de lenguaje, lo que reduce el número de correcciones manuales.
- Escritura en cantonés: la predicción de siguientes palabras y la composición con jyutping cubren el flujo de usuarios que escriben cantonés, un caso poco atendido por los IME genéricos.
- Autocompletado de palabras a medio escribir: al completar palabras chinas cuyas primeras letras ya se han tecleado, el modelo ahorra pulsaciones en textos largos y repetitivos.
- Edición dentro de un texto existente: la capacidad de leer el texto posterior al cursor permite sugerir la unidad que encaja en un hueco (`你的作业｜了吗`), útil en aplicaciones de edición o corrección sobre texto ya escrito.
- Sugerencia de puntuación en dictado o escritura rápida: al ofrecer `，` `。` `？` `》` como siguiente unidad tras confirmar una palabra, el modelo ayuda a puntuar correctamente sin interrumpir el flujo de tecleo.
- Filtrado o clasificación ligera de candidatos en un pipeline de IME: la cabeza de elección de palabra puntúa candidatos con una precisión de entorno al 93% en los conjuntos neutrales v2 y v3, lo que permite descartar candidatos poco probables antes de mostrarlos.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a la tarea de predicción de siguiente unidad y composición, medidos en PyTorch fp32 con la tabla como PQ16 y beam 12 (los 5 primeros de la lista):

| Metrica | zhen-mini-1212 | zhen-feather-1212 |
|---|---|---|
| Texto web, la siguiente unidad es un signo (@1 / @5) | 48,3 / 82,0% | 51,8 / 83,5% |
| ... un signo entre los 5 en total | 92,4% | 93,3% |
| Texto web, la siguiente unidad es palabra o carácter | 12,6 / 26,1% | 14,6 / 28,9% |
| Chat, la siguiente unidad es un signo | 24,9 / 67,4% | 32,5 / 71,5% |
| Chat, la siguiente unidad es palabra o carácter | 10,8 / 25,6% | 13,0 / 29,4% |
| Inglés, signo tras una palabra | 51,1 / 80,8% | 56,3 / 84,9% |

Precisión por signo (web, entre los 5): `，` 93,7%, `。` 89,9%, `、` 75,0%, `”` 72,4%, `？` 74,3%, `》` 83,9%, `：` 46,5%, `“` 44,4%, `《` 28,1%.

Comparación con la versión anterior (sin signos, `marks=False`):

| Metrica | zhen-mini-1203 | zhen-mini-1212 |
|---|---|---|
| Siguiente palabra, chino, primera / entre las 5 | 10,6 / 20,9% | 10,6 / 20,0% |
| Siguiente unidad, con caracteres sueltos (3.548) | 15,6 / 30,1% | 16,2 / 30,6% |
| ... de ellos caracteres sueltos (1.489) | 24,5 / 45,3% | 26,5 / 47,5% |
| Completado en chino | 47,2 / 69,4% | 45,4 / 68,0% |
| Siguiente palabra, inglés | 19,4 / 36,5% | 19,6 / 36,6% |
| Composición, texto web neutral, reordenada (w = 1,0) | 47,8% | 47,2% |
| Composición, chat neutral, reordenada | 38,6% | 38,7% |
| Composición, pinyin tradicional / zhuyin / jyutping, reordenada (w = 0,5) | 43,3 / 70,5 / 39,4% | 42,9 / 70,4 / 39,1% |
| Elección de palabra, neutral v2 / v3 / v4 / v5 | 93,32 / 93,39 / 92,33 / 70,84% | idéntico (encoder y cabeza de 1203) |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el paquete completo ronda los 12 MB (pesos en 4 bits) más la tabla de n-gramas de 4 MB, por lo que la inferencia cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU móvil. En escritorio, cualquier GPU (RTX 4090, A100, H100) ejecutaría la inferencia con holgura, aunque el modelo está pensado para despliegue en dispositivo.
- Cabe en GPU consumer: sí, en todas, con un consumo de memoria despreciable.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio), safetensors para PyTorch, y cuantizaciones de 4 bits y 8 bits. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Mini-E15M | 12,6 M (safetensors); ~31 M con tabla de n-gramas | 32 tokens | IME chino/inglés/cantonés, clasificación y predicción | Apache 2.0 | Hugging Face, ONNX |
| zhen-mini-1203 | Misma estructura | 32 tokens | Versión anterior del mismo modelo | Apache 2.0 | Mismo repositorio (sustituido) |
| zhen-feather-1212 | No disponible | No disponible | Variante del mismo proyecto con mejor precisión en las métricas publicadas | No disponible | No disponible |

No se dispone de datos de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy corta (32 tokens): no puede manejar documentos largos ni conversaciones multi-turno extensas; está diseñado exclusivamente para el flujo local de un IME.
- Idiomas limitados a chino, inglés y cantonés; no cubre otras lenguas.
- La precisión de predicción de siguiente palabra es modesta (10,6% en la primera posición para chino, 19,6% para inglés), lo que refleja la dificultad intrínseca de la tarea más que un fallo del modelo, pero conviene calibrar las expectativas en producción.
- La precisión de composición en jyutping es la más baja del conjunto (39,1% reordenada), frente al 70,4% del zhuyin.
- La elección de palabra cae notablemente en el conjunto neutral v5 (70,84%) frente a v2 y v3 (por encima del 93%), lo que sugiere sensibilidad al dominio del texto.
- Solo el decodificador se reentrenó en la versión 1212; el encoder y la cabeza de elección de palabra son idénticos a 1203, por lo que los cambios se limitan a la predicción de signos y a pequeñas variaciones en caracteres sueltos.
- Riesgo de alucinación: al ser un modelo de predicción y clasificación, no genera texto libre; el riesgo se limita a sugerencias incorrectas de palabras o signos, no a contenido inventado extenso.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-small por si impone requisitos adicionales.
- Los benchmarks publicados proceden del propio autor y no de una evaluación independiente; deben interpretarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-E15M
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
