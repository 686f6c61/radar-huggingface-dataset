# zhiyi-ime/zhiyi-ml-pumpkin

## Resumen
Zhiyi pumpkin-E92M (ml-pumpkin-1225) es un modelo especializado en motores de entrada de texto (IME) desarrollado por zhiyi-ime, pensado para resolver tres tareas concretas de escritura: elección de palabra candidata (word choice), composición de frases largas (composition) y predicción de siguientes palabras o signos de puntuación (next words). Deriva de jhu-clsp/mmBERT-small y se distribuye como un grafo ONNX además de los pesos en safetensors, con licencia Apache 2.0.

Su estructura combina 16 capas de encoder ModernBERT de anchura 384 (vocabulario de 100.000 tokens del tokenizador de mmBERT-small), una tabla de memoria de n-gramas compartida con hashing (2.000.003 filas por 64 valores, almacenada como product quantization en 32 MB) y un decodificador de 8 capas (4 con self-attention y 4 ligeras con cosine cross-attention). El modelo declara aproximadamente 92 M de parámetros efectivos en ejecución y unos 220 M contando la tabla de n-gramas, que solo se consulta por filas.

Es relevante ahora porque cubre IME multilingüe en un solo archivo de ONNX para chino simplificado y tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), inglés, japonés, coreano y vietnamita, e incorpora mejoras de la versión 1225 sobre elección de candidatos largos (Traditional Chinese 76,0 → 89,2 %, inglés 72,4 → 78,4 %) manteniendo entradas y salidas compatibles con la versión anterior.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: encoder ModernBERT (16 capas, ancho 384) + tabla de n-gramas con hash + decodificador de 8 capas (4 con self-attention, 4 con cosine cross-attention) |
| Parametros totales | 124.022.665 según metadatos del Hub; ~92 M efectivos en ejecución y ~220 M incluyendo la tabla de n-gramas |
| Parametros activos | No disponible (no es MoE; la tabla de n-gramas solo se consulta por filas) |
| Longitud de contexto | 256 tokens leídos por el encoder |
| Tipos de cuantizacion | Matrices en F16 en el archivo safetensors; tabla de n-gramas como códigos PQ16; distribución en ONNX |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura de tipo encoder-decoder simplificada: un encoder ModernBERT de 16 capas y 384 de anchura procesa hasta 256 tokens de contexto con el tokenizador de mmBERT-small (conservando 100.000 tokens del vocabulario). Una tabla de memoria de n-gramas compartida, con 2.000.003 filas de 64 valores almacenada mediante product quantization (32 MB), se consulta mediante hash por posición sin coste computacional apreciable. Sobre esa base opera un decodificador de 8 capas: 4 capas con self-attention seguidas de 4 capas ligeras que combinan cosine cross-attention y un bloque feed-forward, sin self-attention.

El decodificador cumple dos funciones: generar candidatos de composición (hasta 8 frases mediante beam search de 8, que luego el propio decodificador reordena actuando como modelo de lenguaje) y puntuar alternativas de word choice. El modelo se construye según el mismo esquema que Zhiyi Flash 1225, con el doble de profundidad de encoder, el doble de contexto y cuatro capas ligeras de decodificador con cosine cross-attention frente a las dos de Flash. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades
- Elección de palabra (word choice) en chino simplificado (pinyin con o sin tonos), inglés, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), japonés, coreano y vietnamita.
- Composición de entradas largas en una frase generada token a token, un carácter por sílaba tecleada (o un kana en japonés), en chino simplificado, chino tradicional y japonés, con reordenación de 8 candidatos por beam 8.
- Predicción de siguientes palabras en los seis idiomas: al cerrar una palabra, para completar una palabra, en mitad del texto (incluyendo el texto tras el cursor), y de caracteres individuales cuando se solicita.
- Predicción de signos de puntuación como unidad siguiente (por ejemplo `，`, `。`, `！`, `.`, `,` y el resto de marcas de cada idioma).
- Clasificación de texto (pipeline_tag `text-classification`) y puntuación por candidato.
- Soporte multidioma zh/en/ja/ko/vi/yue.
- No se documentan tool calling, modo agente ni capacidades de visión o audio.

## Casos de uso
- **Autocompletado en teclados móviles asiáticos**: el modelo puntúa candidatos de word choice para pinyin, Zhuyin, Jyutping, Cangjie o kana, adecuado porque un solo archivo ONNX cubre múltiples métodos de entrada y idiomas sin cambiar de modelo.
- **IME de escritorio para chino tradicional**: con entradas de método Cangjie, Quick, Array 30 y Dayi, el modelo selecciona candidatos y compone frases largas; la mejora de 76,0 a 89,2 % en spans completos lo hace preferible a la versión 1222 para usuarios con estos esquemas.
- **Predicción de siguiente palabra en escritura asistida**: al cerrar cada palabra, el modelo sugiere completaciones con una tasa de acierto en top-1 del 15,6 % en chino y 15,9 % en japonés según sus propios conjuntos de desarrollo; útil en editores para reducir pulsaciones.
- **Composición de frases a partir de sílabas**: el decodificador genera hasta 8 frases candidatas a partir de una entrada larga y las reordena con el propio decodificador como LM; encaja en motores de entrada que necesitan resolver entradas de una sola sílaba por carácter (escritura rápida sin segmentación previa).
- **Sugerencia de puntuación en editores**: el modelo propone marcas de puntuación como unidad siguiente (39,4 % top-1 en chino simplificado); aplicable en herramientas de redacción multilingüe que insertan puntuación automática.
- **Integración en aplicaciones con ONNX Runtime**: al distribuirse en un único archivo ONNX, el modelo es desplegable en cliente sin dependencias de Python (móviles, escritorio, navegador con coste de inferencia moderado por ~92 M de parámetros efectivos).
- **Aplicaciones de accesibilidad multilingüe**: para usuarios que alternan entre chino simplificado, tradicional, japonés, coreano y vietnamita, un único modelo atiende word choice y predicción en los seis idiomas.

## Benchmarks y rendimiento
Los siguientes resultados proceden de conjuntos de desarrollo propios del autor (no son benchmarks independientes). Las cifras de "Long candidates" miden la proporción de filas en las que el modelo elige el span completo cuando el candidato puede serlo. El autor advierte que en aproximadamente el 20 % (Traditional Chinese), 19 % (inglés) y 40 % (Simplified Chinese) de filas con al menos cuatro caracteres previos, el final del contexto junto con la respuesta aparece literalmente en el texto de entrenamiento; deben leerse como comparación antes/después entre versiones.

| Evaluación (PyTorch fp32, tabla como PQ16) | ml-pumpkin-1222 | ml-pumpkin-1225 |
|---|---|---|
| Word choice, neutral v2 / v3 / v4 / v5 | 94,82 / 94,50 / 92,08 / 76,86 % | 94,86 / 94,53 / 91,87 / 78,10 % |
| Long candidates, span completo: Simplified / Traditional / English | 80,2 / 76,0 / 72,4 % | 79,5 / 89,2 / 78,4 % |
| Composition re-ranked, neutral web / chat | 57,8 / 46,3 % | 57,4 / 45,7 % |
| Composition re-ranked, Traditional pinyin / Zhuyin / Jyutping | 56,1 / 79,3 / 52,0 % | 55,9 / 79,7 / 51,1 % |
| Composition re-ranked, Japanese kana | 77,6 % | 77,0 % |
| Next word, Chinese, first / in the 5 | 15,7 / 28,0 % | 15,6 / 28,0 % |
| Next unit, single characters too | 20,4 / 36,9 % | 20,5 / 36,7 % |
| Next word, English | 24,5 / 44,1 % | 23,8 / 43,4 % |
| Next word, Japanese | 15,9 / 29,3 % | 15,9 / 28,6 % |
| Punctuation, Simplified: marcador primero / en el top 5 | 38,5 / 70,4 % | 39,4 / 70,3 % |

| Long candidates (span completo elegido) | pumpkin 1222 | Flash 1225 | pumpkin 1225 |
|---|---|---|---|
| Simplified Chinese (4.534 filas) | 80,2 % | 78,4 % | 79,5 % |
| Traditional Chinese (1.861 filas) | 76,0 % | 88,3 % | 89,2 % |
| English (2.853 filas) | 72,4 % | 74,7 % | 78,4 % |

En los conjuntos completos de word choice, de 23 pruebas 4 mejoran y 16 empeoran, ninguna en más de 0,9 puntos. El coste de cómputo por fila y la velocidad son idénticos a los de 1222, ya que el grafo es el mismo.

## Requisitos de hardware
- **VRAM estimada**: no disponible de forma explícita; con ~92 M de parámetros efectivos y pesos en F16, los pesos ocupan del orden de 180–220 MB más la tabla de n-gramas (32 MB), y la memoria de trabajo depende del backend ONNX.
- **GPU recomendadas**: cualquier GPU moderna con soporte ONNX Runtime; el tamaño no requiere GPU de centro de datos. No se especifican modelos concretos en la información disponible.
- **Consumer GPU**: por el tamaño del modelo cabe holgadamente en cualquier GPU consumer (RTX 3060 en adelante) y probablemente en CPU, aunque el autor no publica requisitos mínimos.
- **Opciones de despliegue**: ONNX Runtime (formato principal, librería del Hub: onnx); pesos safetensors disponibles para carga con PyTorch.
- **Latencia y rendimiento**: el autor indica que la velocidad y el cómputo por fila son iguales a los de ml-pumpkin-1222 (mismo grafo), pero no publica valores absolutos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ml-pumpkin-1225 (este) | ~92 M efectivos, 124.022.665 totales | 256 tokens | Apache 2.0 | Hugging Face (ONNX + safetensors) |
| ml-pumpkin-1222 | ~92 M efectivos (misma arquitectura) | 256 tokens | Apache 2.0 | Historial del mismo repositorio |
| Flash 1225 (zhiyi-ml-flash-E73M) | ~73 M efectivos | 128 tokens | Apache 2.0 | Hugging Face (zhiyi-ime) |
| jhu-clsp/mmBERT-small | Modelo base; tamaño no disponible en la información | No disponible | No disponible en la información | Hugging Face |

Respecto a Flash 1225, pumpkin 1225 dobla la profundidad del encoder y el contexto (256 frente a 128 tokens) y añade cuatro capas ligeras de decodificador con cosine cross-attention frente a dos; en elección de spans largos obtiene 89,2 % frente a 88,3 % en chino tradicional y 78,4 % frente a 74,7 % en inglés, aunque va ligeramente por detrás en chino simplificado (79,5 % frente a 78,4 %, donde en realidad está por delante; ver tabla del autor).

## Limitaciones y advertencias
- Los conjuntos de evaluación de word choice y spans largos son propios del autor (no independientes) y presentan solapamiento con el texto de entrenamiento en un 19–40 % de las filas; las cifras no equivalen a precisión sobre texto no visto.
- Riesgo de alucinación en composición y next word: las tasas de acierto en top-1 son modestas (15–24 % en next word según idioma) y el modelo puede proponer candidatos plausibles pero incorrectos.
- No es un modelo conversacional: no incluye tool calling, razonamiento multi-paso ni capacidades de visión.
- Contexto limitado a 256 tokens, suficiente para predicción local de IME pero no para documentos largos.
- Idioma: entrenado y evaluado en zh/en/ja/ko/vi/yue; no se declara rendimiento para otras lenguas (castellano incluido).
- Advertencia para uso comercial: la licencia es Apache 2.0, pero el modelo derivado de jhu-clsp/mmBERT-small hereda las condiciones del modelo base, que no están detalladas en la información proporcionada.
- En la versión 1225 algunas métricas empeoran ligeramente respecto a 1222 (composición hasta 0,9 puntos de frases completas; next word en inglés 0,7 puntos); el número de descargas (239) y de likes (0) no indica adopción consolidada.
- La tabla de n-gramas en PQ16 introduce cuantización que puede afectar a la precisión frente a precisión completa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo relacionado Flash 1225: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Todos los modelos de zhiyi-ime: https://huggingface.co/zhiyi-ime
- Modelo base: jhu-clsp/mmBERT-small (enlace no disponible en la búsqueda)
