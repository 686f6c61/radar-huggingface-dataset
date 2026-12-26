# zhiyi-ime/zhiyi-zhen-mini

## Resumen

Zhiyi Mini-E15M (denominación interna zhen-mini-1222) es un modelo compacto de método de entrada (IME, *input method editor*) para chino y inglés, desarrollado por zhiyi-ime como parte del proyecto Zhiyi IME orientado a teclados de telefonía móvil. Deriva de `jhu-clsp/mmBERT-small` y se distribuye en un repositorio de unos 0,5 GB con pesos en 4 bits y versión ONNX, pensado para ejecutarse en dispositivo con un consumo de memoria mínimo (aproximadamente 12 MB de red efectiva).

Resuelve tres tareas propias de un IME: selección de palabra candidata (*word choice*) a partir de pinyin simplificado con o sin tonos, pinyin tradicional, zhuyin, jyutping, cangjie, quick, array 30 y dayi; composición de frases completas desde sílabas tecleadas con reordenación posterior mediante el propio decodificador; y predicción de siguiente palabra, carácter o signo de puntuación, incluyendo relleno de huecos en mitad del texto. Su relevancia radica en conseguir estas capacidades con una arquitectura de codificador en bucle de 4 capas de anchura 256 y 12,58 M de parámetros, lo que permite inferencia local en móvil sin servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ModernBERT con codificador en bucle (4 capas de anchura 256 ejecutadas dos veces con los mismos pesos) y decodificador compartido de 2 capas; tabla de memoria n-grama con hash compartida |
| Parametros totales | 12.578.433 (metadatos del Hub); alrededor de 15 M efectivos en la red activa más 16 M de valores en la tabla n-grama, aproximadamente 31 M en total |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | 4 bits en los pesos; tabla n-grama almacenada como cuantización de producto PQ16 (4 MB); se mencionan etiquetas 4-bit y 8-bit en el repositorio |
| Idiomas soportados | Chino (simplificado y tradicional), inglés y cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small` y aplica una arquitectura de eficiencia basada en los llamados "parámetros efectivos" (E15M): un codificador de 4 capas ModernBERT de anchura 256 que se ejecuta dos veces reutilizando los mismos pesos, una ventana de 32 tokens y un vocabulario de 32.000 tokens. A ello se añade una tabla de memoria n-grama con hash de 250.007 filas por 64 dimensiones almacenada mediante cuantización de producto de 16 bits (PQ16, 4 MB), de la que solo se consultan unas pocas filas por posición. El decodificador de 2 capas comparte pesos entre las tareas de composición y predicción de siguiente palabra: utiliza un segundo vector de inicio para la composición, leyendo el estado del codificador correspondiente a la sílaba en curso y restringiendo la salida a los caracteres permitidos por la entrada tecleada.

El dato de entrenamiento principal es que la versión 1222 se obtiene de zhen-mini-1212 mediante una ronda adicional de entrenamiento sobre su propia mezcla más las nuevas filas (tonos en pinyin simplificado, códigos array 30 y dayi), seguida de un promedio de pesos 0,7/0,3 con 1212 y re-cuantización de la tabla n-grama como PQ16. No se indica el número total de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO en la información disponible.

## Capacidades

- Selección de palabra candidata para chino simplificado con pinyin completo (con o sin tonos tecleados), inglés, chino tradicional con pinyin, zhuyin, jyutping, cangjie, quick, array 30 y dayi.
- Composición de frases completas a partir de sílabas tecleadas (pinyin completo con o sin tonos, iniciales, pinyin tradicional, zhuyin con tonos, jyutping) y reordenación posterior de las frases generadas como modelo de lenguaje.
- Predicción de siguiente palabra tras confirmar una palabra (palabras en chino simplificado o inglés según el modo), de caracteres sueltos cuando se solicita (por ejemplo, "是", "我", "的") y de signos de puntuación ("，", "。", "？", "》" en chino; ".", ",", "!" en inglés).
- Autocompletado de palabras chinas cuyos primeros caracteres ya están tecleados.
- Relleno de huecos en mitad del texto: con el cursor dentro del texto, el modelo lee también el texto posterior al cursor (ejemplo de la model card: "你的作业｜了吗").
- Lectura de tonos en pinyin simplificado por sílaba (tonos 1 a 4 y 5 para el tono neutro) tanto en selección de palabra como en composición.
- Clasificación de texto (etiqueta de pipeline `text-classification`) y procesamiento multilingüe para zh, en y yue.
- No se mencionan capacidades de visión, audio, tool calling ni razonamiento agente.

## Casos de uso

- Teclado de sistema para Android o iOS: el modelo se empaqueta en ONNX (unos 12 MB de red) y realiza la selección de candidatos y la composición de frases de forma local, sin conexión, con una ventana de 32 tokens suficiente para la palabra o frase en curso.
- Entrada de pinyin con tonos para usuarios de chino simplificado que necesitan desambiguar homófonos: el modelo lee los tonos tecleados y mejora la composición de frases largas (57,0 % con todas las sílabas tonadas frente a 50,2 % sin tonos en sus pruebas).
- Entrada de chino tradicional con códigos de forma: usuarios de cangjie, quick, array 30 o dayi obtienen selección de candidatos con precisión entre el 74,1 % y el 93,4 % según el código, útil en Taiwán y Hong Kong.
- Entrada de cantonés con jyutping: el modelo compone frases en yue a partir de sílabas jyutping (por ejemplo, `nei hou maa` → `你好嗎`).
- Predicción de siguiente palabra y puntuación en editores de texto móviles: tras confirmar una palabra, el decodificador propone la siguiente palabra o signo de puntuación, reduciendo pulsaciones en conversaciones de chat.
- Relleno de texto en mitad de una frase: útil en corrección rápida o edición de borradores, donde el modelo lee tanto el texto anterior como el posterior al cursor.
- Procesado de texto para aplicaciones de diccionario o aprendizaje de idiomas: la etiqueta `text-classification` y la selección de palabra permiten puntuar candidatos y filtrar por lectura o tono.

## Benchmarks y rendimiento

Resultados publicados en la model card (PyTorch fp32, tabla n-grama como PQ16), comparando zhen-mini-1212 con zhen-mini-1222:

| Tarea | zhen-mini-1212 | zhen-mini-1222 |
|---|---|---|
| Selección de palabra, palabras y pares (4.719), sin tonos / todas las sílabas con tono | 89,6 % / 89,8 % | 90,0 % / 90,2 % |
| Selección de palabra, entrada larga (1.345), sin tonos / con tonos | 83,9 % / 85,0 % | 83,6 % / 84,5 % |
| Selección de palabra con filtro de lectura (candidatos con tono discordante al final), sin tonos / con tonos | 87,1 % / 88,4 % | 87,0 % / 87,5 % |
| Composición, pinyin largo (3.000), frase completa: sin tonos / todas las sílabas con tono / cerca de la mitad | 50,3 % / 55,9 % / 52,5 % | 50,2 % / 57,0 % / 53,5 % |
| Selección de palabra, neutral v2 / v3 / v4 / v5 | 93,32 % / 93,39 % / 92,33 % / 70,84 % | 93,40 % / 93,37 % / 92,30 % / 71,25 % |
| Composición reordenada, web neutral / chat | 47,2 % / 38,7 % | 47,3 % / 38,7 % |

Resultados de códigos de forma tradicional (3.000 filas de prueba cada uno, texto web de FineWeb-2 `cmn_Hani`, acierto del primer candidato):

| Código | Orden de la tabla de códigos | zhen-mini-1212 | zhen-mini-1222 |
|---|---|---|---|
| Array 30 (行列 30) | 54,9 % | 82,0 % | 86,5 % |
| Dayi (大易) | 57,6 % | 84,7 % | 87,1 % |
| Cangjie 5 (comparación) | 67,4 % | 92,6 % | 93,4 % |
| Quick 3 (comparación) | 39,1 % | 72,1 % | 74,1 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores son evaluaciones internas del autor específicas de tareas de IME.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en inferencia; el repositorio completo ocupa 0,5 GB y la red efectiva ronda los 12 MB con pesos en 4 bits, más 4 MB para la tabla n-grama en PQ16.
- GPU recomendadas: no se especifican en la model card; por su tamaño, el modelo está orientado a CPU y GPU integrada en dispositivos móviles más que a GPUs de centro de datos. Cualquier GPU consumer reciente (por ejemplo, GTX 1060 o superior, RTX 3060, RTX 4090) ejecuta la inferencia sin limitaciones apreciables de memoria.
- Cabe en GPU consumer: sí, de forma holgada, y también en CPU y en aceleradores NPU móviles mediante el formato ONNX.
- Opciones de despliegue: exportación ONNX (formato principal, etiqueta `library_name: onnx`), pesos safetensors para PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Mini-E15M (zhen-mini-1222) | 12,58 M (≈15 M efectivos + 16 M n-grama) | 32 tokens | IME chino/inglés: selección, composición, siguiente palabra | Apache 2.0 | Hugging Face, ONNX y safetensors |
| `jhu-clsp/mmBERT-small` (modelo base) | No disponible en la información | No disponible | Codificador multilingüe general | No disponible en la información | Hugging Face |
| zhen-mini-1212 (versión anterior) | Misma estructura (12,58 M) | 32 tokens | IME chino/inglés | Apache 2.0 | Sustituido por 1222 en el mismo repositorio |
| zhen-mini-Feather (mencionado en la model card) | No disponible | No disponible | IME chino/inglés | No disponible | No disponible en la información |

## Limitaciones y advertencias

- Ventana de contexto muy corta (32 tokens), adecuada para palabras y frases cortas pero insuficiente para párrafos o documentos largos.
- La composición de frases en pinyin sin tonos alcanza resultados modestos (alrededor del 50 % en pinyin largo y 47,3 % en web neutral reordenado; 38,7 % en chat), por lo que en producción conviene combinar el modelo con otras fuentes de candidatos o con reordenación adicional.
- El modelo aprendió menos de los tonos que la variante Feather: la selección de palabra con tonos empeora ligeramente respecto a sin tonos en entrada larga (84,5 % frente a 85,0 % en 1212, pérdida similar en 1222).
- No se documentan datos de entrenamiento, composición del dataset ni procesos de alineación (RLHF/DPO), lo que dificulta evaluar sesgos y riesgos de alucinación del decodificador en composición.
- No se han publicado métricas de latencia ni de consumo energético en dispositivo, relevantes para integración en teclados móviles.
- Licencia Apache 2.0 permitida para uso comercial; conviene verificar los términos del modelo base `jhu-clsp/mmBERT-small` para cumplir las condiciones de la licencia de origen.
- El número de descargas (284) y de favoritos (1) indica una adopción muy temprana; la validación independiente es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- FineWeb-2 (conjunto de texto web citado en las pruebas): https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
