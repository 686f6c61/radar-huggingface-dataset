# zhiyi-ime/zhiyi-zhen-mini

## Resumen

Zhiyi Mini-E15M (variante 1222, también llamada zhen-mini-1222) es un modelo neuronal compacto de método de entrada (IME) para chino, inglés y cantonés, desarrollado por zhiyi-ime para su uso en teléfonos móviles. Se deriva del modelo base jhu-clsp/mmBERT-small y está diseñado para ejecutarse en un espacio de aproximadamente 12 MB, lo que lo hace apto para integración en teclados móviles con recursos limitados.

El modelo resuelve tres tareas propias de un IME: selección de palabras candidatas a partir de la entrada del usuario (pinyin simplificado con o sin tonos, inglés, chino tradicional con pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), composición de frases completas a partir de sílabas tecleadas y predicción de siguientes palabras, caracteres y signos de puntuación. La versión 1222 añade soporte para tonos escritos en pinyin simplificado y dos nuevos códigos de forma para chino tradicional (Array 30 y Dayi).

La relevancia actual radica en su eficiencia: utiliza un encoder en bucle (looped encoder) de 4 capas ModernBERT de anchura 256 que se ejecuta dos veces con los mismos pesos, un vocabulario de 32.000 tokens, pesos en 4 bits y una tabla de memoria n-grama compartida con hash de 250.007 filas por 64 valores almacenada como cuantización de producto (4 MB). Todo ello con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT en bucle (looped encoder), 4 capas de anchura 256 ejecutadas dos veces con los mismos pesos; decodificador de 2 capas para composición y predicción de siguientes palabras; tabla de memoria n-grama con hash compartida |
| Parametros totales | 12.578.433 (metadatos Hub); aproximadamente 15 M efectivos en la red que se ejecuta, más 16 M valores en la tabla de memoria n-grama (aproximadamente 31 M en total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | 4 bits (pesos), 8 bits (mencionado en tags), PQ16 para la tabla n-grama (cuantización de producto, 4 MB) |
| Idiomas soportados | Chino (simplificado y tradicional), inglés, cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en jhu-clsp/mmBERT-small y emplea un encoder ModernBERT de 4 capas con anchura 256 que se ejecuta dos veces con los mismos pesos (looped encoder), leyendo un contexto de 32 tokens sobre un vocabulario de 32.000 tokens. Los pesos están cuantizados a 4 bits. La tabla de memoria n-grama compartida con hash tiene 250.007 filas por 64 valores, almacenada como cuantización de producto PQ16 (4 MB), y solo se consulta (pocas filas por posición, casi sin cómputo).

Para la composición de frases, el decodificador de 2 capas dispone de un segundo vector de inicio: cuando arranca con él, lee las sílabas codificadas y escribe la frase token a token sobre el mismo vocabulario de 32k, recibiendo en cada paso el estado del encoder de la sílaba correspondiente. Solo se pueden escribir los caracteres que cada sílaba permite, de modo que la salida siempre coincide con la entrada tecleada. El mismo decodificador de 2 capas propone las siguientes palabras tras confirmar una palabra, así como caracteres individuales y signos de puntuación cuando se solicitan, y completa palabras chinas o rellena huecos en mitad del texto leyendo también el texto posterior al cursor.

En cuanto al entrenamiento de la versión 1222, se partió de 1212, se entrenó una ronda adicional con su propia mezcla más las nuevas filas (tonos en pinyin simplificado, Array 30 y Dayi) y se promediaron los pesos 0.7 / 0.3 con 1212. La tabla n-grama se almacenó de nuevo como PQ16. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Selección de palabras (word choice): una puntuación por candidato para chino simplificado (pinyin completo con o sin tonos escritos), inglés, y chino tradicional con pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi.
- Composición de frases: a partir de sílabas tecleadas (pinyin completo con o sin tonos, iniciales, pinyin tradicional, Zhuyin con tonos, Jyutping) el decodificador escribe la frase completa y luego reordena sus frases como modelo de lenguaje.
- Predicción de siguientes palabras: el decodificador de 2 capas propone las siguientes palabras tras confirmar una palabra (palabras en chino simplificado en modo chino, palabras en inglés en modo inglés), caracteres individuales cuando se solicitan y signos de puntuación cuando se solicitan.
- Completado de palabras chinas cuyos primeros caracteres ya están tecleados.
- Relleno de huecos en mitad del texto: con el cursor dentro del texto, lee también el texto posterior al cursor.
- Soporte de tonos en pinyin simplificado (tono 1-4 o 5 para el tono neutro, codificado como id de unidad de sílaba + 3833 × tono).
- Nuevos códigos de forma para chino tradicional: Array 30 (行列 30) y Dayi (大易), introducidos con marcas `array:` y `dayi:`.
- Capacidades multilingües: chino, inglés y cantonés.
- No dispone de tool calling, function calling, modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Teclado móvil con selección de palabras en chino simplificado: el modelo puntúa cada candidato a partir del pinyin tecleado (con o sin tonos) y ordena las sugerencias; su tamaño de aproximadamente 12 MB y su contexto de 32 tokens lo hacen adecuado para ejecutarse en el propio teléfono sin conexión.
- Composición de frases en pinyin: el usuario teclea sílabas como `qu gong yuan san bu` y el decodificador escribe `去公园散步`, reordenando después las frases candidatas como modelo de lenguaje; útil para teclados que ofrecen composición de frase completa en lugar de selección palabra a palabra.
- Entrada en chino tradicional con códigos de forma: soporte de Cangjie, Quick, Array 30 y Dayi para usuarios de Taiwán y Hong Kong, con puntuación de candidatos por código tecleado; los datos publicados muestran precisiones del 86,5% en Array 30 y 87,1% en Dayi.
- Entrada en cantonés con Jyutping: composición y selección de palabras a partir de sílabas Jyutping (por ejemplo, `nei hou maa` → `你好嗎`), cubriendo el idioma yue.
- Predicción de siguientes palabras y puntuación: tras confirmar una palabra, el decodificador propone las siguientes palabras (o caracteres individuales y signos de puntuación cuando se solicitan), reduciendo pulsaciones en la escritura diaria.
- Relleno de huecos en mitad del texto: cuando el cursor está dentro de una frase ya escrita, el modelo lee también el texto posterior al cursor para completar el hueco (por ejemplo, `你的作业｜了吗`), útil para edición y corrección en el teclado.
- Integración en pipelines de IME embebidos: al exportarse en ONNX y safetensors con pesos en 4 bits, puede desplegarse en dispositivos con recursos muy limitados (móviles, teclados de sistema) mediante inferencia local.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan zhen-mini-1222 con zhen-mini-1212 en PyTorch fp32 con la tabla como PQ16.

Selección de palabras en pinyin simplificado completo:

| Prueba (PyTorch) | zhen-mini-1212 | zhen-mini-1222 |
|---|---|---|
| Selección de palabras, palabras y pares de palabras (4.719): sin tonos / todas las sílabas con tono | 89,6 / 89,8% | 90,0 / 90,2% |
| Selección de palabras, entrada larga (1.345): sin tonos / con tonos | 83,9 / 85,0% | 83,6 / 84,5% |
| ... con filtro de lectura (candidatos con tonos discordantes van al final): sin tonos / con tonos | 87,1 / 88,4% | 87,0 / 87,5% |
| Composición, pinyin largo (3.000), frase completa: sin tonos / todas las sílabas / aproximadamente la mitad | 50,3 / 55,9 / 52,5% | 50,2 / 57,0 / 53,5% |

Selección de palabras con códigos de forma (3.000 filas cada uno, texto web de FineWeb-2 `cmn_Hani`, primer candidato correcto):

| Selección de palabras, 3.000 filas cada uno, PyTorch | Orden de la tabla de códigos | zhen-mini-1212 | zhen-mini-1222 |
|---|---|---|---|
| Array 30 (行列 30) | 54,9% | 82,0% | 86,5% |
| Dayi (大易) | 57,6% | 84,7% | 87,1% |
| Cangjie 5, para comparación | 67,4% | 92,6% | 93,4% |
| Quick 3, para comparación | 39,1% | 72,1% | 74,1% |

Otros resultados (PyTorch fp32, tabla como PQ16):

| PyTorch, tabla como PQ16 | zhen-mini-1212 | zhen-mini-1222 |
|---|---|---|
| Selección de palabras, neutral v2 / v3 / v4 / v5 | 93,32 / 93,39 / 92,33 / 70,84% | 93,40 / 93,37 / 92,30 / 71,25% |
| Composición reordenada, web neutral / chat | 47,2 / 38,7% | 47,3 / 38,7% |

La model card indica que Mini aprendió menos de los tonos que Feather: los tonos ayudan a su composición (+1,1 puntos con todas las sílabas con tono), mientras que su selección de palabras los lee aproximadamente como ya lo hacía 1212 (entrada larga -0,5).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo ocupa aproximadamente 12 MB en pesos (4 bits) más 4 MB de tabla n-grama (PQ16), por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponible; por su tamaño está pensado para ejecutarse en CPU de dispositivos móviles.
- Cabe en GPU consumer: sí, con enorme margen, dado su tamaño de aproximadamente 12 MB; también cabe en CPU y en dispositivos embebidos.
- Opciones de despliegue: ONNX (librería declarada `onnx`) y safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zhiyi-zhen-mini (1222) | 12.578.433 (aproximadamente 15 M efectivos + 16 M tabla n-grama) | 32 tokens | Apache 2.0 | Hugging Face (zhiyi-ime/zhiyi-zhen-mini) |
| zhen-mini-1212 | Misma estructura que 1222 | 32 tokens | Apache 2.0 | Reemplazado en el mismo repositorio |
| jhu-clsp/mmBERT-small (modelo base) | No disponible | No disponible | No disponible | Hugging Face (jhu-clsp/mmBERT-small) |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría (IME neuronal) en la información proporcionada, salvo la comparación interna con zhen-mini-1212 recogida en la sección de benchmarks.

## Limitaciones y advertencias

- Contexto muy limitado: solo 32 tokens, lo que restringe la cantidad de texto previo que el modelo puede considerar al puntuar candidatos o componer frases.
- Sesgos conocidos: no se han documentado en la información disponible.
- Riesgo de alucinación: no aplica en el sentido habitual de generación libre, pero la composición de frases puede producir salidas incorrectas; los datos publicados muestran precisiones de composición reordenada del 47,3% en web neutral y 38,7% en chat.
- Limitaciones de idioma: el modelo está especializado en chino (simplificado y tradicional), inglés y cantonés; no cubre otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft; no se indican restricciones adicionales en la información disponible.
- Caveats para producción: la versión 1222 reemplaza a 1212 en el mismo repositorio con la misma estructura y los mismos archivos; las entradas y salidas del grafo ONNX son las de 1212 (y 1201), y los tonos y los dos nuevos códigos son nuevos valores de las mismas entradas. Los resultados de benchmarks publicados son en PyTorch fp32 con la tabla como PQ16, no necesariamente en la configuración ONNX de 4 bits.
- El modelo requiere que la salida de composición coincida con la entrada tecleada (solo se pueden escribir los caracteres que cada sílaba permite), lo que limita la flexibilidad de la composición.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini
- Repositorio GitHub de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
