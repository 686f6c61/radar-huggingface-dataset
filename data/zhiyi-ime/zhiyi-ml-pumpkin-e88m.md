# zhiyi-ime/zhiyi-ml-pumpkin-E88M

## Resumen

Zhiyi ml-pumpkin-E88M (también referido como pumpkin-E92M o ml-pumpkin-1222) es un modelo multilingüe especializado en métodos de entrada (IME, *input method editor*) desarrollado por zhiyi-ime, el proyecto detrás del motor de teclado Zhiyi IME. Resuelve tres tareas concretas de un IME: selección de palabra candidata (*word choice*), composición de frases largas a partir de la entrada tecleada y predicción de la siguiente palabra o unidad. Está construido sobre el encoder jhu-clsp/mmBERT-small y se distribuye como un único archivo ONNX con pesos en safetensors.

La arquitectura combina un encoder de 16 capas ModernBERT de anchura 384 (con el tokenizador de mmBERT-small, 100.000 tokens) que lee 256 tokens de contexto, una tabla de memoria de n-gramas con hash compartida (2.000.003 filas × 64, almacenada como cuantización de producto PQ16, 32 MB) y un decodificador de 8 capas: 4 con self-attention y 4 ligeras con cross-attention coseno y bloque feed-forward. El modelo reporta unos 92 M de parámetros efectivos (los que se ejecutan) más la tabla de n-gramas de 128 M valores consultados por búsqueda, en torno a 220 M en total; los metadatos del Hub indican 124.022.665 parámetros en los pesos.

Es relevante ahora porque la versión 1222 añade pinyin simplificado con tonos tecleados y dos códigos de forma para chino tradicional (Array 30 y Dayi), manteniendo compatibilidad de entradas y salidas con la versión anterior (ml-pumpkin-1214) y cubriendo seis idiomas: chino (simplificado y tradicional), inglés, japonés, coreano, vietnamita y cantonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (16 capas, anchura 384) + tabla de memoria de n-gramas con hash (PQ16) + decodificador de 8 capas (4 con self-attention y 4 ligeras con cross-attention coseno) |
| Parametros totales | 124.022.665 (metadatos del Hub); el autor indica ~92 M efectivos + tabla de n-gramas de 128 M valores, ~220 M en total |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | Tabla de n-gramas almacenada como cuantización de producto PQ16 (32 MB); el resto de pesos se distribuye en ONNX y safetensors (no se detallan otras cuantizaciones) |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (un único archivo) y safetensors |

## Arquitectura y entrenamiento

El modelo sigue un diseño encoder-decoder específico para IME. El encoder es un ModernBERT de 16 capas y anchura 384 que usa el tokenizador de mmBERT-small con 100.000 tokens retenidos y procesa 256 tokens de contexto. A la salida del encoder se consulta una tabla de memoria de n-gramas con hash compartida de 2.000.003 filas × 64 valores, almacenada como cuantización de producto PQ16 (32 MB), de la que solo se consultan unas pocas filas por posición. El decodificador tiene 8 capas: 4 con self-attention y 4 ligeras con cross-attention coseno y bloque feed-forward únicamente. Todo se empaqueta en un solo archivo ONNX.

El modelo base es jhu-clsp/mmBERT-small. La versión 1222 se entrenó partiendo de ml-pumpkin-1214 con una ronda corta adicional sobre su propia mezcla de datos más las filas nuevas (tonos de pinyin simplificado, Array 30 y Dayi), y después se promediaron los pesos 0,7 / 0,3 con 1214. La tabla de n-gramas se volvió a almacenar como PQ16. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Selección de palabra candidata (*word choice*) con una puntuación por candidato en chino simplificado (pinyin completo con o sin tonos tecleados), inglés, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), japonés, coreano y vietnamita.
- Composición de frases largas: el decodificador escribe la frase token a token, un carácter por sílaba tecleada (en japonés, por kana), en chino simplificado, chino tradicional y japonés; genera 8 frases (beam 8) y el mismo decodificador, leído como modelo de lenguaje, las reordena.
- Predicción de la siguiente palabra o unidad en los seis idiomas: tras confirmar una palabra, para completar una palabra, en mitad del texto (leyendo también el texto posterior al cursor), caracteres sueltos cuando se solicitan y signos de puntuación (`，`, `。`, `！`, `.`, `,` y el resto de marcas de cada idioma) como unidad propia.
- Lectura de tonos en pinyin simplificado: cada sílaba se codifica como id de unidad + 3833 × tono (tonos 1 a 4 o 5 para el tono neutro), según `config.json` `ml.tones`.
- Códigos de forma para chino tradicional con marca explícita: `array:` para Array 30 y `dayi:` para Dayi, según `config.json` `ml.shape_marks`.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Motor de teclado en escritorio y móvil: el modelo puntúa candidatos de palabra para pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi, de modo que el IME puede ordenar la lista de candidatos con 256 tokens de contexto en lugar de usar solo reglas o un diccionario.
- Composición de pinyin largo en chino simplificado: ante una entrada de varias sílabas sin espacios, el decodificador genera hasta 8 frases candidatas y las reordena como modelo de lenguaje; en las pruebas del autor alcanza 67,1 % de frase completa con todos los tonos tecleados y 62,7 % sin tonos.
- Predicción de siguiente palabra en inglés y japonés: tras confirmar una palabra, el modelo propone la siguiente unidad leyendo el texto anterior y posterior al cursor, útil para autocompletado en editores y campos de texto.
- Entrada de chino tradicional por códigos de forma: con Array 30 y Dayi el modelo mejora la selección de candidato del 54,9 % y 57,6 % (orden de la tabla de códigos) al 88,0 % y 88,6 % respectivamente, lo que permite integrarlo en teclados para usuarios de Taiwán y Hong Kong.
- Predicción de puntuación: el modelo puede proponer signos de puntuación como unidad siguiente, lo que sirve para insertar marcas de forma automática en dictado o transcripción asistida.
- Integración en un pipeline ONNX en producción: al distribuirse como un único archivo ONNX con entradas y salidas compatibles con ml-pumpkin-1214, un cliente ya escrito para la versión anterior puede ejecutarlo sin cambios y desplegarlo en dispositivos con recursos limitados.
- Soporte multilingüe en un solo modelo: cubre chino, inglés, japonés, coreano, vietnamita y cantonés, lo que evita mantener modelos separados por idioma en un IME.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan ml-pumpkin-1222 con ml-pumpkin-1214 en PyTorch fp32 con la tabla en PQ16.

| Tarea (PyTorch) | ml-pumpkin-1214 | ml-pumpkin-1222 |
|---|---|---|
| Selección de palabra, pinyin simplificado completo, palabras y pares (4.719): sin tonos / todas las sílabas con tono | 91,5 / 92,2 % | 91,6 / 92,9 % |
| Selección de palabra, entrada larga (1.345): sin tonos / todas las sílabas con tono | 86,4 / 89,6 % | 86,5 / 90,0 % |
| Composición, pinyin largo (3.000), frase completa: sin tonos / todas / aproximadamente la mitad | 62,8 / 66,3 / 62,3 % | 62,7 / 67,1 / 63,3 % |
| Array 30 (3.000 filas) | 83,2 % | 88,0 % |
| Dayi (3.000 filas) | 85,0 % | 88,6 % |
| Cangjie 5 (referencia) | 95,5 % | 95,4 % |
| Quick 3 (referencia) | 79,4 % | 79,3 % |
| Selección de palabra, neutral v2 / v3 / v4 / v5 | 94,97 / 94,53 / 91,92 / 76,88 % | 94,82 / 94,50 / 92,08 / 76,86 % |
| Composición reordenada, web / chat neutro | 58,6 / 46,5 % | 57,8 / 46,3 % |
| Composición reordenada, pinyin tradicional / Zhuyin / Jyutping | 56,1 / 79,8 / 51,2 % | 56,1 / 79,3 / 52,0 % |
| Composición reordenada, kana japonés | 77,8 % | 77,6 % |
| Siguiente palabra, chino, primera / en las 5 | 15,6 / 27,8 % | 15,7 / 28,0 % |
| Siguiente unidad, incluidos caracteres sueltos | 20,8 / 36,8 % | 20,4 / 36,9 % |
| Siguiente palabra, inglés | 24,0 / 43,9 % | 24,5 / 44,1 % |
| Completado en inglés | 27,9 / 38,0 % | 26,4 / 39,5 % |
| Completado en japonés | 53,0 / 75,2 % | 52,0 / 75,2 % |

En los conjuntos completos de selección de palabra, el autor indica que 10 de 23 métricas suben y 12 bajan respecto a 1214. Como referencia de la tabla de códigos sin modelo, Array 30 obtiene 54,9 % y Dayi 57,6 % en el orden de la tabla de códigos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 2,1 GB y los pesos son ~124 M de parámetros más una tabla de n-gramas de 32 MB en PQ16; en fp32 los ~124 M de parámetros rondan los 0,5 GB, y en fp16/bf16 en torno a 0,25 GB, sin contar el runtime ONNX.
- GPU recomendadas: no disponible. Por tamaño, el modelo cabe en cualquier GPU de consumo actual (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y también en CPU, dado el reducido número de parámetros efectivos.
- Cabe en GPU de consumo: sí, por el tamaño de pesos indicado; el autor no publica requisitos mínimos.
- Opciones de despliegue: el modelo se distribuye como archivo ONNX, por lo que se ejecuta con ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-ml-pumpkin-E88M (1222) | 124.022.665 en pesos; ~92 M efectivos + tabla de n-gramas | 256 tokens | Selección de palabra, composición y siguiente palabra para IME | apache-2.0 | Hugging Face (ONNX y safetensors) |
| ml-pumpkin-1214 | No disponible en la información | 256 tokens (misma arquitectura base) | Igual que 1222 | apache-2.0 (misma familia) | Historial del repositorio |
| zhiyi-ml-flash-E73M (Flash 1222) | No disponible en la información | No disponible; el autor indica la mitad que pumpkin | Igual que 1222, con menor profundidad de encoder | No disponible en la información | Hugging Face (zhiyi-ime) |

No se han publicado en la información disponible comparativas con modelos de terceros de la misma categoría (IME o selección de palabra multilingüe).

## Limitaciones y advertencias

- El propio autor indica que Zhiyi IME todavía no usa este modelo porque su motor aún no puede ejecutar las capas ligeras del decodificador; se trata de una versión de vista previa.
- En los conjuntos completos de selección de palabra, 12 de 23 métricas empeoran ligeramente respecto a ml-pumpkin-1214, por lo que la mejora no es uniforme en todas las tareas.
- El modelo está especializado en tareas de IME (selección de palabra, composición y siguiente palabra); no es un modelo de propósito general y no se documentan capacidades de generación abierta, razonamiento, código ni matemáticas.
- La ventana de contexto es de 256 tokens, adecuada para entrada de teclado pero limitada para documentos largos.
- El autor advierte de que 1214 nunca se entrenó con tonos de pinyin simplificado y los leía solo a través de los vectores de tono aprendidos con Zhuyin; en 1222 los tonos se añadieron en una ronda corta de entrenamiento.
- No se documentan sesgos conocidos, tasas de alucinación ni restricciones de uso comercial más allá de la licencia apache-2.0.
- Los benchmarks publicados son del autor y se miden en PyTorch fp32 con la tabla en PQ16; no se reportan resultados del modelo ejecutado en ONNX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin-E88M
- Repositorio de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo Flash 1222: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Todos los modelos de Zhiyi: https://huggingface.co/zhiyi-ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
