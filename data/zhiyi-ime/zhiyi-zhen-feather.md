# zhiyi-ime/zhiyi-zhen-feather

## Resumen
Zhiyi Feather-E25M (versión zhen-feather-1225) es un modelo de método de entrada (IME) para chino y inglés, desarrollado por zhiyi-ime y publicado en Hugging Face. Su función no es la generación de texto general, sino resolver tres tareas propias de un teclado predictivo: selección de palabra entre candidatos, composición de frases a partir de sílabas escritas en pinyin, zhuyin, jyutping, cangjie y otros esquemas, y predicción de palabras u caracteres siguientes. Está pensado para integrarse en el proyecto Zhiyi IME y distribuirse en un único fichero ONNX de 37,5 MB.

El modelo parte de jhu-clsp/mmBERT-small como base y lo combina con un decodificador de 4 capas y una tabla de memoria de n-gramas con hash compartida (1.000.003 filas x 64, almacenada con cuantización de productos, 16 MB). El autor declara unos 25 M de parámetros efectivos y unos 89 M en total, con 32.967.361 parámetros de pesos completos según los metadatos del Hub. Lee hasta 128 tokens de contexto.

Es relevante porque demuestra una aproximación compacta (inferencia en ONNX, 8 bits, licencia Apache-2.0) a un problema de nicho: los IME de chino tradicional, cantonés y esquemas basados en forma, donde los modelos de servidor suelen ser demasiado grandes y los n-gramas clásicos carecen de capacidad de reordenar frases completas. La versión 1225 mejora sobre todo los candidatos largos en chino tradicional y en inglés respecto a la 1222.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT (8 capas, anchura 256) + decodificador de 4 capas y anchura 384 + tabla de memoria de n-gramas con hash compartida |
| Parámetros totales | 32.967.361 según metadatos del Hub; el autor declara aproximadamente 89 M en total (unos 25 M efectivos + tabla de n-gramas de 64 M valores) |
| Parámetros activos | No es un MoE; el autor distingue "parámetros efectivos" (~25 M, red que se ejecuta) frente a la tabla de n-gramas que solo se consulta |
| Longitud de contexto | 128 tokens |
| Tipos de cuantización | 8-bit en el repositorio (tag `8-bit`); la tabla de n-gramas se almacena en cuantización de productos (PQ16, 16 MB) |
| Idiomas soportados | Chino (simplificado y tradicional), inglés, cantonés (yue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX; librería `onnx` |

## Arquitectura y entrenamiento
El modelo se basa en jhu-clsp/mmBERT-small, un encoder multilingüe tipo ModernBERT con 8 capas de anchura 256 y un vocabulario de 32.000 tokens. A ese encoder se le añade un decodificador de 4 capas y anchura 384 para las tareas secuenciales (composición de frases y predicción de la siguiente unidad) y una tabla de memoria de n-gramas con hash compartida de 1.000.003 filas x 64 valores, almacenada con cuantización de productos en 16 MB. La tabla solo se consulta (unas pocas filas por posición), por lo que aporta capacidad de memorización con casi ningún coste de cómputo.

El autor no detalla en la model card la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO. Sí indica que la evaluación de candidatos largos se realizó sobre un conjunto de desarrollo propio y reconoce que parte del texto de evaluación aparece de forma literal en los datos de entrenamiento (aproximadamente el 20 % en chino tradicional, el 19 % en inglés y el 40 % en chino simplificado en filas con al menos cuatro caracteres de contexto previo). La versión 1225 es compatible a nivel de fichero y de entradas/salidas con la 1222, que permanece en el historial del repositorio.

## Capacidades
- Selección de palabra: puntúa candidatos individuales en chino simplificado con pinyin completo (con o sin tonos), en inglés, y en chino tradicional con pinyin, zhuyin, jyutping, cangjie, Quick, Array 30 y Dayi.
- Composición de frases: a partir de sílabas escritas genera la frase completa, por ejemplo `qu gong yuan san bu` → `去公园散步`, `w m ming tian jian` → `我们明天见`, `nei hou maa` → `你好嗎`, y luego reordena sus propias frases como modelo de lenguaje.
- Predicción de siguientes palabras y caracteres tras confirmar un término, en modo chino o inglés.
- Predicción de signos de puntuación como siguiente unidad si se solicita explícitamente (`，`, `。`, `？`, `》` tras un término chino; `.`, `,`, `!` tras una palabra inglesa).
- Finalización de una palabra china cuando ya se han escrito los primeros caracteres.
- Relleno de huecos en mitad del texto: con el cursor dentro de la frase lee también el texto posterior (`你的作业｜了吗`).
- No se describen capacidades de tool calling, agentes, visión, audio ni modo de razonamiento largo.

## Casos de uso
- Teclado IME de escritorio y móvil: integrar el fichero ONNX en un cliente Zhon/Zhiyi IME para la selección de candidatos y la predicción de la siguiente unidad con latencia baja, al ser un modelo de ~25 M de parámetros efectivos.
- Escritura de chino simplificado con pinyin sin tonos: el modelo puntúa tanto candidatos cortos como spans largos (78,6 % de acierto en selección de span completo en el conjunto de desarrollo propio del autor).
- Escritura de chino tradicional con esquemas no fonéticos: cubre zhuyin con tonos, jyutping, cangjie, Quick, Array 30 y Dayi, con un 83,5 % de selección del span completo en chino tradicional en la versión 1225.
- Entrada de cantonés con jyutping: composición de frases a partir de sílabas con tonos y reordenación de candidatos (45,9 % en composición reordenada en jyutping sobre el conjunto de desarrollo del autor).
- Redacción e inserción de puntuación asistida: activar la opción de signos como siguiente unidad (`marks=True`) para ofrecer `？`, `，`, `。` o `》` tras confirmar un término chino, o `.`, `,`, `!` tras una palabra inglesa.
- Edición en mitad de un documento: al recolocar el cursor, el modelo completa huecos arrastrando el contexto posterior, útil para corregir frases ya escritas.
- Sustitución de n-gramas clásicos en teclados de bajo consumo: el fichero de 37,5 MB y la tabla de memorias efímera de 16 MB permiten despliegue local sin GPU.

## Benchmarks y rendimiento
Los datos son del propio autor sobre conjuntos de desarrollo internos, no benchmarks independientes. Tabla comparativa entre zhen-feather-1222 y zhen-feather-1225 (PyTorch fp32, tabla como PQ16):

| Prueba | zhen-feather-1222 | zhen-feather-1225 |
|---|---|---|
| Selección de palabra, neutral v2 / v3 / v4 / v5 | 94,30 / 94,38 / 92,58 / 72,80 % | 94,13 / 94,21 / 92,42 / 74,54 % |
| Candidatos largos, span completo: simplificado / tradicional / inglés | 79,0 / 57,4 / 65,8 % | 78,6 / 83,5 / 73,1 % |
| Composición reordenada, web neutral / chat | 57,4 / 46,2 % | 56,5 / 45,9 % |
| Composición reordenada: pinyin tradicional / zhuyin / jyutping | 50,6 / 75,1 / 46,2 % | 50,0 / 75,8 / 45,9 % |
| Siguiente palabra, chino (modo palabra), primera / en el top 5 | 14,2 / 25,7 % | 13,9 / 25,5 % |
| Siguiente unidad incluyendo caracteres sueltos (3.548) | 20,4 / 35,3 % | 20,4 / 35,9 % |
| Finalización en chino | 53,4 / 75,2 % | 52,7 / 74,5 % |
| Siguiente palabra, inglés | 21,9 / 41,2 % | 21,6 / 40,3 % |
| Puntuación: texto web donde la siguiente unidad es un signo (2.191), primera / en el top 5 | 52,5 / 83,6 % | 51,7 / 82,6 % |

Además, en el conjunto completo de selección de palabra, 5 de 17 pruebas suben y 12 bajan, la mayoría menos de 1 punto; la mayor caída es de 1,1 puntos en texto web en inglés. Como indicador de "selección de span completo contando un prefijo correcto más corto", el simplificado cae de 86,5 a 84,1 % y el tradicional sube de 86,5 a 88,2 %. No hay datos de MMLU, HumanEval, GSM8K ni benchmarks públicos similares.

## Requisitos de hardware
- VRAM para inferencia: no se necesitan GPU; el fichero ONNX pesa 37,5 MB (8 bits) y la tabla de n-gramas 16 MB en PQ16.
- GPU recomendadas: cualquiera con soporte ONNX Runtime; tampoco requiere GPU para uso en escritorio.
- Compatible con GPU de consumo: sí, en cualquier GPU (o incluso en CPU); no hay datos de rendimiento con GPU concreta.
- Opciones de despliegue: ONNX Runtime (librería `onnx` del repositorio) y el ejemplo en Python `example.py` del proyecto Zhiyi IME. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Feather-E25M (zhen-feather-1225) | Encoder+decodificador para IME, n-gramas con hash | ~25 M efectivos / ~89 M totales (32.967.361 en pesos) | 128 tokens | Apache-2.0 | ONNX + safetensors en Hugging Face |
| zhen-feather-1222 | Versión anterior del mismo modelo | Igual, ~25 M efectivos | 128 tokens | Apache-2.0 | Historial del repositorio |
| jhu-clsp/mmBERT-small | Encoder multilingüe base | No disponible en la información | No disponible | No disponible | Modelo base en Hugging Face |
| Alternativas IME de producción (Google Pinyin, Rime) | N-gramas/estadísticos | No disponible | No disponible | Distintas | Distintas |

La comparativa con sistemas comerciales de IME no está documentada en la información proporcionada y requeriría evaluación independiente con los mismos conjuntos.

## Limitaciones y advertencias
- Los resultados de rendimiento proceden de conjuntos de desarrollo propios del autor y no de benchmarks independientes; parte del texto de evaluación aparece literal en los datos de entrenamiento (aproximadamente 20 % en chino tradicional, 19 % en inglés, 40 % en chino simplificado en filas con suficiente contexto).
- La versión 1225 mejora los candidatos largos en tradicional e inglés, pero empeora ligeramente la composición reordenada (0,9 puntos en web neutra y 0,3 en chat; zhuyin sube 0,7) y la predicción de palabras siguientes (hasta 0,9 puntos), además de 12 de 17 pruebas de selección de palabra.
- No se detalla la composición de los datos de entrenamiento ni el uso de técnicas de alineación (RLHF/DPO), por lo que no es posible evaluar el riesgo de sesgo observado en bilingüismo o variantes regionales.
- La redacción de puntuación solo se activa con la bandera `marks=True` y como unidad siguiente completa; no se ofrece como texto libre.
- El contexto es de solo 128 tokens, insuficiente para tareas de generación larga o razonamiento multi-paso.
- Licencia Apache-2.0: permite uso comercial, pero exige conservar avisos de licencia y atribución; el modelo base jhu-clsp/mmBERT-small debe cumplir su propia licencia.
- La integración está orientada a ONNX Runtime; no hay soporte documentado para servidores de inferencia estándar como vLLM o TGI.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
