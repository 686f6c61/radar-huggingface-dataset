# zhiyi-ime/zhiyi-zhen-mini-E15M

## Resumen

Zhiyi Mini-E15M (zhen-mini-1203) es un modelo compacto de clasificación de texto y generación de tokens diseñado específicamente para un motor de entrada (IME, input method editor) de chino, inglés y cantonés. Lo desarrolla el proyecto Zhiyi IME, un IME de código abierto para teléfonos, y se publica con licencia Apache 2.0. El modelo resuelve tres tareas propias de un teclado predictivo: elección de palabra entre candidatos, composición de frases completas a partir de sílabas tecleadas y predicción de la siguiente palabra.

La arquitectura es un transformer tipo ModernBERT reducido: 4 capas de anchura 256 que se ejecutan dos veces con los mismos pesos (encoder en bucle o looped encoder), con una ventana de contexto de 32 tokens y un vocabulario de 32.000 tokens. Sobre esa red se apoya una tabla de memoria de n-gramas con hash compartida (250.007 filas x 64 valores, almacenada como product quantization de 4 bits). El autor distingue entre unos 15 M de parámetros efectivos (la red que realmente se ejecuta) y unos 31 M contando la tabla de memoria, que solo se consulta. Los pesos reales en safetensors suman 12.578.433 parámetros.

La relevancia del modelo está en su tamaño: unos 12 MB de pesos en 4 bits, lo que permite ejecutarlo en un teléfono con latencia de decenas de milisegundos por pulsación. La versión 1203 introduce una novedad técnica concreta: el decodificador se entrena con replay del texto de preentrenamiento para que conserve su calidad como modelo de lenguaje, y luego se usa para reordenar las frases generadas por composición, lo que mejora la tasa de acierto de la primera frase entre 1,9 y 5,2 puntos porcentuales según el conjunto de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ModernBERT reducido, encoder de 4 capas de anchura 256 ejecutado dos veces con pesos compartidos (looped encoder) + decodificador de 2 capas + tabla de memoria de n-gramas con hash |
| Parametros totales | 12.578.433 (safetensors); ~15 M efectivos en la red + tabla de n-gramas de 16 M valores (~31 M en total) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | Pesos en 4 bits (bloques ggml Q4_0); tabla de n-gramas como PQ16 (product quantization); resto en F32; variante con decodificador en 8 bits (`onnx/w4-dec8`) |
| Idiomas soportados | Chino (simplificado y tradicional), inglés, cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de los pesos preentrenados de jhu-clsp/mmBERT-small y los reduce a una red de 4 capas de anchura 256 con vocabulario de 32.000 tokens. El encoder se ejecuta dos veces con los mismos pesos (loop), con una normalización propia del bucle (`loop_norm.0.weight`). Sobre el encoder se montan tres cabezas funcionales: una cabeza de elección de palabra (un score por candidato), un decodificador de 2 capas para predicción de siguiente palabra y una tabla de memoria de n-gramas con hash de 250.007 filas x 64 valores, almacenada como códigos PQ16 y consultada por filas (pocas filas por posición, casi sin cómputo).

La composición de frases no usa una cabeza separada: el decodificador tiene un segundo vector de inicio y, cuando arranca con él, lee las sílabas codificadas y escribe la frase token a token sobre el mismo vocabulario de 32.000 tokens, recibiendo en cada paso el estado del encoder de la sílaba correspondiente. Solo se permiten los caracteres que admite cada sílaba, de modo que la salida siempre coincide con la entrada tecleada. En la versión 1203 el decodificador se entrena en la etapa conjunta con replay del texto de preentrenamiento (language-model replay), de forma que conserva su capacidad como modelo de lenguaje. Eso permite un segundo paso barato: la composición mantiene las 8 frases del beam 8, el decodificador en modo siguiente-palabra puntúa cada una como modelo de lenguaje tras el contexto y se reordenan por `log p(composición) + w · log P(modelo de lenguaje)`, con w = 1,0 para simplificado y 0,5 para tradicional. El coste es aproximadamente el doble de cómputo que la composición sola: 1.670 millones de multiply-adds por fila de texto web neutro (0,90 mil millones escribiendo las frases y 0,77 mil millones reordenando), frente a 13,2 ms si se hace solo la composición en CPU con 4 hilos, 22,6 ms con el reordenado.

## Capacidades

- Elección de palabra: asigna una puntuación a cada candidato en chino simplificado e inglés, y en chino tradicional con pinyin, Zhuyin, Jyutping, Cangjie y Quick.
- Composición de frases completas a partir de sílabas tecleadas: pinyin completo o iniciales, pinyin tradicional, Zhuyin con tonos y Jyutping. Ejemplos de la model card: `qu gong yuan san bu` produce `去公园散步`, `w m ming tian jian` produce `我们明天见` y `nei hou maa` produce `你好嗎`.
- Reordenación de las frases compuestas por el propio decodificador usado como modelo de lenguaje (novedad de la versión 1203).
- Predicción de siguientes palabras tras confirmar una palabra: palabras en chino simplificado en modo chino y palabras en inglés en modo inglés.
- Predicción de caracteres sueltos cuando se solicita (`是`, `我`, `的`).
- Completado de una palabra china cuyos primeros caracteres ya están tecleados.
- Relleno de huecos en mitad del texto: con el cursor dentro del texto, el modelo también lee el texto posterior al cursor (ejemplo `你的作业｜了吗`).
- Capacidades multilingües limitadas a chino, inglés y cantonés.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio según la información disponible.

## Casos de uso

- Teclado predictivo en teléfonos: el modelo se integra en un IME para elegir la palabra correcta entre los candidatos que genera el motor de entrada, con puntuaciones por candidato y un coste de cómputo mínimo gracias a sus 15 M de parámetros efectivos.
- Composición de frases en pinyin: el usuario teclea iniciales o pinyin completo y el modelo escribe la frase entera, lo que reduce el número de pulsaciones frente a la selección carácter a carácter. La ventana de 32 tokens es suficiente para una frase corta de teclado.
- Entrada en chino tradicional con métodos fonéticos y de formas: soporte de Zhuyin, Jyutping, Cangjie y Quick, útil para usuarios de Taiwán, Hong Kong y Macao.
- Predicción de siguiente palabra en conversación: tras confirmar una palabra, el decodificador propone las siguientes palabras en chino o inglés según el modo activo, lo que acelera la escritura en aplicaciones de mensajería.
- Completado en mitad de una edición: cuando el usuario coloca el cursor en medio de un texto ya escrito, el modelo lee también el texto posterior y rellena el hueco, un caso frecuente al corregir mensajes largos.
- Despliegue en dispositivos de gama baja: con unos 12 MB de pesos en 4 bits y una variante ONNX, el modelo puede ejecutarse en un teléfono sin GPU dedicada, con latencias de decenas de milisegundos por pulsación en CPU.
- Evaluación y ajuste de motores IME: al publicarse con pesos en safetensors y ONNX y con un `example.py` que incluye `Composer.compose_lm`, sirve como referencia reproducible para comparar estrategias de composición y reordenado.

## Benchmarks y rendimiento

Los datos publicados en la model card son métricas internas de tasa de acierto de la primera frase o del candidato correcto, no benchmarks estándar de la industria. Se presentan en PyTorch, con la tabla como PQ16 y beam 8.

| Tarea / conjunto | Composición sola | Reordenada por LM |
|---|---|---|
| Texto web neutro (2.000 filas, cuatro estilos de tecleo) | 42,6% | 47,8% |
| Chat neutro (LCCC, 1.800 filas) | 36,9% | 38,6% |
| Pinyin simplificado largo (3.000 filas) | 50,3% | 53,0% |
| Pinyin tradicional (3.000 filas, w = 0,5) | 40,2% | 43,3% |
| Zhuyin (3.000 filas, w = 0,5) | 69,5% | 70,5% |
| Jyutping (3.000 filas, w = 0,5) | 37,3% | 39,4% |

| Tarea | Resultado |
|---|---|
| Elección de palabra, neutral v2 / v3 / v4 / v5 | 93,32 / 93,39 / 92,33 / 70,84% |
| Siguiente palabra en chino (dos métricas) | 10,6 / 20,9% |
| Siguiente palabra en inglés (dos métricas) | 19,4 / 36,5% |
| Siguiente palabra en chino en mitad del texto | 12,1 / 24,7% |
| Caracteres raros en composición (dos métricas) | 12,9 / 13,3% |
| Decodificador usado solo como LM para elegir entre candidatos de neutral v5 | 67,0% (pesos preentrenados: 69,2%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo ocupa unos 12,9 MB de pesos en safetensors (4 bits), por lo que cabe en cualquier GPU consumer e incluso en memoria unificada de un teléfono. No se especifica una VRAM mínima concreta.
- GPU recomendadas: no se indican GPU concretas; el modelo está pensado para CPU de teléfono con 4 hilos. Cualquier GPU consumer (por ejemplo, una RTX 4090) lo ejecuta con holgura, pero el cuello de botella no es la memoria.
- Cabe en GPU consumer: sí, en cualquier modelo, dado el tamaño de 12 MB.
- Opciones de despliegue: ONNX (librería indicada en el repo) y safetensors para PyTorch; el autor menciona PyTorch y ONNX en las evaluaciones. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 13,2 ms por fila de texto web neutro en CPU con 4 hilos para composición sola, y 22,6 ms con el reordenado por LM. El coste del reordenado es de 1.670 millones de multiply-adds por fila (0,90 mil millones escribiendo las frases y 0,77 mil millones reordenando).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Mini-E15M (zhen-mini-1203) | 12,6 M reales (~15 M efectivos, ~31 M con tabla) | 32 tokens | IME chino/inglés/cantonés | Apache 2.0 | Hugging Face, ONNX y safetensors |
| zhen-mini-1201 (versión anterior del mismo proyecto) | misma estructura | 32 tokens | IME | Apache 2.0 | Historial del repositorio |
| jhu-clsp/mmBERT-small (modelo base) | no disponible en la información | no disponible | Codificación multilingüe | no disponible | Hugging Face |

No se dispone de datos de otros IME neuronales comparables en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy corta: solo 32 tokens, suficiente para frases de teclado pero no para documentos largos.
- Cobertura lingüística limitada a chino, inglés y cantonés; no se documentan otros idiomas.
- En 4 bits, la composición pierde de 3 a 5 puntos de frases completas, aunque la elección de palabra y la predicción de siguientes palabras pierden mucho menos. Existe la variante `onnx/w4-dec8` con el decodificador en 8 bits para mitigarlo.
- La predicción de siguientes palabras y los caracteres raros en composición tienen tasas de acierto bajas (en torno al 10-25% y al 13%, respectivamente), por lo que el modelo puede proponer continuaciones incorrectas.
- El modelo es una preview: Zhiyi IME todavía no lo usa en producción según la model card.
- Riesgo de alucinación en la composición: el decodificador solo puede escribir los caracteres que admite cada sílaba, pero la reordenación por modelo de lenguaje puede favorecer frases gramaticales pero no deseadas por el usuario.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-small antes de redistribuir derivados.
- No dispone de tool calling, agentes, visión ni audio; no es adecuado como modelo de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-E15M
- Repositorio del IME Zhiyi: https://github.com/dd1000001000/zhiyi_ime
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release de zhen-mini-next-preview-1116: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-zhen-mini-next-preview-1116
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
