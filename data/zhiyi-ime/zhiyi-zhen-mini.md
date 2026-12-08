# zhiyi-ime/zhiyi-zhen-mini

## Resumen

Zhiyi Mini-E15M (zhen-mini-1203) es un modelo compacto de clasificación de texto desarrollado por zhiyi-ime para su motor de entrada (IME) Zhiyi, orientado a dispositivos móviles. Se trata de un modelo derivado de jhu-clsp/mmBERT-small mediante destilación y adaptación, con 12,58 millones de parámetros totales y un tamaño de repositorio de 0,4 GB. Su función principal es la selección de palabras candidatas, la composición de frases a partir de sílabas escritas y la predicción de palabras siguientes en chino, inglés y cantonés.

El modelo resuelve tres tareas concretas dentro de un teclado predictivo: puntuar candidatos de palabra (chino simplificado, inglés y chino tradicional con pinyin, zhuyin, jyutping, cangjie y quick), componer frases completas a partir de sílabas tecleadas y proponer palabras o caracteres siguientes tras confirmar una palabra. Emplea una arquitectura encoder de 4 capas ModernBERT de anchura 256 ejecutadas dos veces con los mismos pesos (encoder en bucle), una ventana de contexto de 32 tokens y un vocabulario de 32.000 tokens.

Su relevancia radica en la eficiencia: los pesos se almacenan en 4 bits y el modelo completo ocupa unos 12 MB, lo que permite ejecución en CPU de teléfonos móviles con latencias de decenas de milisegundos. La versión 1203 introduce el reordenamiento de las frases compuestas mediante el propio decodificador actuando como modelo de lenguaje, lo que mejora la precisión de la primera frase en 2-5 puntos porcentuales respecto a la composición sola.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT en bucle (4 capas, anchura 256, dos pasadas con los mismos pesos) + decodificador de 2 capas + tabla de memoria n-gram con hashing |
| Parametros totales | 12.578.433 (aprox. 12,9 MB de pesos); aprox. 15 M efectivos en ejecución + tabla n-gram de 16 M valores (aprox. 31 M en total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | Pesos en 4 bits (bloques ggml Q4_0), tabla n-gram en PQ16 (product quantization), resto en F32; variante con decodificador en 8 bits disponible en `onnx/w4-dec8` |
| Idiomas soportados | Chino (simplificado y tradicional), ingles, cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de los pesos preentrenados de jhu-clsp/mmBERT-small y se entrena en dos fases. La primera es un preentrenamiento como modelo de lenguaje; la segunda es una fase conjunta que entrena el decodificador sobre texto de preentrenamiento (language-model replay), de modo que el decodificador conserva su capacidad como modelo de lenguaje además de aprender la tarea de composición. El encoder consta de 4 capas ModernBERT de anchura 256 que se ejecutan dos veces con los mismos pesos (encoder en bucle), con una ventana de contexto de 32 tokens y un vocabulario de 32.000 tokens.

La innovación principal de la versión 1203 es el reordenamiento de las frases compuestas: la composición mantiene las 8 frases del haz (beam 8) y el decodificador, en su modo de predicción de palabra siguiente, puntúa cada frase como modelo de lenguaje tras el contexto; las frases se reordenan según `log p(composición) + w · log P(modelo de lenguaje)`, con w = 1,0 para chino simplificado y w = 0,5 para tradicional. El decodificador comparte los mismos 32.000 tokens y dispone de un segundo vector de inicio para la composición, leyendo el estado del encoder de la sílaba correspondiente en cada paso; solo se permiten los caracteres que cada sílaba admite, de modo que la salida siempre coincide con la entrada tecleada. La tabla de memoria n-gram compartida tiene 250.007 filas de 64 valores almacenadas como product quantization (4 MB) y solo se consulta, sin cómputo apreciable.

## Capacidades

- Selección de palabras (word choice): asigna una puntuación a cada candidato en chino simplificado e inglés, y en chino tradicional con pinyin, zhuyin, jyutping, cangjie y quick.
- Composición de frases (sentence composition): a partir de sílabas tecleadas (pinyin completo o iniciales, pinyin tradicional, zhuyin con tonos, jyutping) el decodificador escribe la frase completa, por ejemplo `qu gong yuan san bu` → `去公园散步`, `w m ming tian jian` → `我们明天见`, `nei hou maa` → `你好嗎`.
- Reordenamiento de frases compuestas: el decodificador puntúa las 8 frases del haz como modelo de lenguaje y las reordena.
- Predicción de palabras siguientes: tras confirmar una palabra, propone las siguientes palabras (chinas en modo chino, inglesas en modo inglés) y también caracteres sueltos cuando se solicitan (`是`, `我`, `的`).
- Completado de palabras chinas cuyos primeros caracteres ya están tecleados.
- Relleno de huecos en mitad del texto: con el cursor dentro del texto, lee también el texto posterior al cursor (`你的作业｜了吗`).
- Capacidades multilingües en chino simplificado, chino tradicional, inglés y cantonés.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio.

## Casos de uso

- Teclado predictivo en móviles: el modelo puntúa candidatos de palabra y propone palabras siguientes en tiempo real con un consumo de memoria de unos 12 MB, adecuado para dispositivos con recursos limitados.
- Composición de frases en pinyin: el usuario teclea sílabas y el modelo genera la frase completa, útil para entrada rápida en chino simplificado y tradicional.
- Entrada en cantonés con jyutping: el modelo compone frases a partir de sílabas jyutping, cubriendo un idioma con escaso soporte en teclados predictivos.
- Entrada con zhuyin con tonos: composición de frases en chino tradicional para usuarios de teclados zhuyin.
- Relleno de huecos en mitad de texto: corrección o completado de palabras cuando el cursor está dentro de una frase ya escrita, leyendo el contexto posterior.
- Predicción de caracteres sueltos: sugerencia de caracteres individuales frecuentes (`是`, `我`, `的`) para acelerar la escritura.
- Completado de palabras parciales: finalización de palabras chinas cuyos primeros caracteres ya se han tecleado.

## Benchmarks y rendimiento

Resultados de composición (PyTorch, tabla como PQ16, beam 8), primera frase correcta:

| Conjunto | Composición sola | Reordenada |
|---|---|---|
| Texto web neutro (2.000 filas, cuatro estilos de tecleo) | 42,6% | 47,8% |
| Chat neutro (LCCC, 1.800 filas) | 36,9% | 38,6% |
| Pinyin simplificado largo (3.000 filas) | 50,3% | 53,0% |
| Pinyin tradicional (3.000 filas, w = 0,5) | 40,2% | 43,3% |
| Zhuyin (3.000 filas, w = 0,5) | 69,5% | 70,5% |
| Jyutping (3.000 filas, w = 0,5) | 37,3% | 39,4% |

Selección de palabras (PyTorch, tabla como PQ16, neutral v2-v5): 93,32 / 93,39 / 92,33 / 70,84% (1201: 92,98 / 93,31 / 92,30 / 70,98%).

Predicción de palabras siguientes: chino 10,6 / 20,9% (1201: 11,2 / 21,6%), inglés 19,4 / 36,5% (1201: 19,9 / 37,1%), chino en mitad de texto 12,1 / 24,7% (1201: 13,5 / 26,0%). Filas de caracteres raros en composición: 12,9 / 13,3% (1201: 17,1 / 19,2%).

Decodificador usado solo como modelo de lenguaje para elegir entre candidatos de neutral v5: 67,0% (1201: 58%; pesos preentrenados: 69,2%).

Coste computacional del reordenamiento: 1,67 miles de millones de multiply-adds por fila web neutra (0,90 de escritura de frases y 0,77 de reordenamiento); en CPU, 22,6 ms por fila web neutra frente a 13,2 ms con composición sola, con 4 hilos.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 12 MB de pesos; el modelo completo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; está diseñado para ejecución en CPU de teléfonos móviles. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo sobradamente.
- Cabe en cualquier GPU consumer e incluso en dispositivos móviles sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (formato principal del repositorio), PyTorch con safetensors; el ejemplo de uso se encuentra en `example.py` del repositorio.
- Latencia estimada: 22,6 ms por fila web neutra en CPU con 4 hilos (composición con reordenamiento); 13,2 ms con composición sola.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Zhiyi Mini-E15M (zhen-mini-1203) | 12,58 M (aprox. 31 M con tabla n-gram) | 32 tokens | Apache 2.0 | IME predictivo en chino, inglés y cantonés |
| zhen-mini-1201 (versión anterior) | Misma estructura | 32 tokens | Apache 2.0 | IME sin reordenamiento por modelo de lenguaje |
| jhu-clsp/mmBERT-small (modelo base) | No disponible | No disponible | No disponible | Modelo de lenguaje multilingüe base |

No se dispone de datos de benchmarks comparativos con otros modelos de IME en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy corta (32 tokens), adecuada para entrada de teclado pero insuficiente para tareas de comprensión de texto largo.
- A 4 bits, la composición pierde 3-5 puntos de frases completas; la selección de palabras y la predicción de palabras siguientes pierden mucho menos.
- La predicción de palabras siguientes y las filas de caracteres raros en composición empeoran ligeramente respecto a la versión 1201.
- El modelo es una vista previa: Zhiyi IME todavía no lo utiliza.
- No dispone de tool calling, agentes, visión ni audio.
- Riesgo de alucinación en la composición de frases cuando la entrada es ambigua o poco frecuente.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0, que permite uso comercial con atribución; conviene revisar las condiciones de los pesos base de mmBERT-small.
- El rendimiento está optimizado para chino, inglés y cantonés; otros idiomas no están soportados.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini
- Repositorio del IME Zhiyi: https://github.com/dd1000001000/zhiyi_ime
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release de zhen-mini-next-preview-1116: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-zhen-mini-next-preview-1116
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
