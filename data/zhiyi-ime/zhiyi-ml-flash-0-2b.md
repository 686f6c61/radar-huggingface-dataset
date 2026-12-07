# zhiyi-ime/zhiyi-ml-flash-0.2B

## Resumen

Zhiyi Flash-E73M (también identificado como ml-flash-next-1130) es un modelo especializado en métodos de entrada (IME, *input method editor*) desarrollado por zhiyi-ime para el teclado Zhiyi IME. No es un modelo de lenguaje generativo de propósito general, sino un clasificador y predictor de siguiente palabra pensado para asistir la escritura en chino simplificado, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick), japonés, coreano, vietnamita y cantonés. Resuelve tres tareas concretas: elección de palabra entre candidatos, composición de entrada larga a nivel de carácter y predicción de siguientes palabras (incluido texto intermedio con cursor y caracteres sueltos).

Arquitectura híbrida: 8 capas de ModernBERT de anchura 384 derivadas de mmBERT-small, más una tabla de memoria de n-gramas hasheada compartida (2.000.003 filas × 64 valores en cuantización de producto, 32 MB) y un decodificador de siguiente palabra de 4 capas, todo empaquetado en un único grafo ONNX. El autor distingue entre parámetros efectivos (~73 M, la red que se ejecuta) y totales (~201 M, incluyendo la tabla que solo se consulta). El contexto de lectura es de 128 tokens.

El modelo sustituye a la versión ml-flash-next-preview-1114 en el mismo repositorio y añade la tabla de n-gramas como memoria auxiliar, un vocabulario reducido de 100.000 filas (frente a 126.963) y datos de entrenamiento con contexto largo. Su relevancia radica en que ofrece inferencia local muy ligera (91-115 MB en ONNX) para teclados multilingües, con mejoras medibles en vietnamita (tasa de `<unk>` por debajo del 0,3 %) y en predicción de texto intermedio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 8 capas ModernBERT (anchura 384) + tabla de memoria de n-gramas hasheada + decodificador de siguiente palabra de 4 capas |
| Parametros totales | 104.973.628 (safetensors); ~201 M contando la tabla de n-gramas (2.000.003 filas × 64) |
| Parametros activos | ~73 M efectivos (red que se ejecuta); la tabla solo se consulta por filas |
| Longitud de contexto | 128 tokens de lectura |
| Tipos de cuantizacion | Q8_0 (matrices al cargar), tabla como códigos PQ16 + codebooks; variante "slim" con tabla y embeddings de unidad en 4 bits |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8: 115 MB; slim: 91 MB), referencia en Rust (candle 0.11) |

## Arquitectura y entrenamiento

El modelo combina un codificador transformer (ModernBERT, 8 capas, anchura 384, inicializado desde jhu-clsp/mmBERT-small con 100.000 tokens del tokenizador conservados) con una tabla de memoria de n-gramas hasheada compartida entre codificador y decodificador. El codificador suma a su entrada las filas de bigramas y trigramas de cada token y las filas de cada sílaba tecleada; el decodificador de siguiente palabra lee cuatro filas alrededor del cursor como memoria adicional. Todo reside en un único grafo ONNX con caché KV para elección de palabra y composición.

El entrenamiento parte de la versión 1114 y añade datos de contexto largo (hasta 256 tokens de texto) para siguiente palabra, texto intermedio y caracteres sueltos en los seis idiomas, además de filas de elección de palabra y composición de la versión 1103 con nuevos ejemplos de contexto largo. El vocabulario se redujo a 100.000 filas por frecuencia sobre el texto de entrenamiento de los seis idiomas más palabras de diccionario y tokens especiales. La model card no detalla el número total de tokens de entrenamiento ni si hubo RLHF o DPO; se trata de un modelo discriminativo y predictivo, no generativo, por lo que esas técnicas no aplican del mismo modo.

## Capacidades

- Elección de palabra: asigna una puntuación por candidato en chino simplificado, inglés, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick), japonés, coreano y vietnamita.
- Composición: convierte entrada larga escrita como frase, un carácter por sílaba tecleada (`char_logits`), en chino simplificado, tradicional y japonés.
- Predicción de siguiente palabra en los seis idiomas tras confirmar una palabra.
- Predicción en texto intermedio: con el cursor dentro del texto, lee también lo que hay después del cursor (p. ej. `你的作业｜了吗`).
- Predicción de caracteres sueltos cuando se solicita (chino simplificado, tradicional y japonés).
- Salida de clasificación por candidato y logits de carácter; no es un modelo conversacional ni de generación libre.
- Soporte multilingüe integrado mediante etiquetas de idioma (`lang_tags`) y máscaras por idioma en `next_rows.json`.
- No se documenta soporte de *tool calling*, agentes ni visión.

## Casos de uso

- Teclados IME en escritorio y móvil: el modelo puntúa candidatos de conversión en pinyin, Zhuyin, Jyutping, Cangjie y Quick, integrándose en el motor del teclado con un grafo ONNX de 91-115 MB que cabe en memoria de dispositivo.
- Predicción de siguiente palabra en aplicaciones de mensajería: tras confirmar una palabra, sugiere la siguiente en chino, japonés, coreano, vietnamita, inglés o cantonés, mejorando la velocidad de escritura.
- Edición en texto intermedio: al colocar el cursor en medio de una frase, el modelo lee el contexto posterior y sugiere la palabra o carácter que encaja, útil en correctores y editores.
- Composición de frases largas en chino y japonés: convierte una secuencia de sílabas tecleadas en una frase completa a nivel de carácter, adecuado para entrada rápida en procesadores de texto.
- Localización de teclados multilingües: un único modelo cubre seis idiomas, lo que simplifica el despliegue en teclados que alternan entre chino, japonés, coreano y vietnamita sin cargar modelos separados.
- Investigación en IME y PNL: los vectores de prueba (`test_vectors.safetensors`) y la referencia en Rust (candle) permiten validar implementaciones propias y experimentar con la tabla de n-gramas.
- Aplicaciones de accesibilidad: la predicción de caracteres sueltos y palabras reduce pulsaciones en usuarios con movilidad reducida.

## Benchmarks y rendimiento

Los datos de la model card comparan con la versión 1114 (PyTorch, tabla tal cual, PQ16). No se aportan comparaciones con otros modelos externos.

| Tarea / conjunto | Flash-E73M | 1114 |
|---|---|---|
| Elección de palabra neutral v2 (chino) | 93,78 % | 93,46 % |
| Elección de palabra neutral v3 | 93,67 % | 93,58 % |
| Elección de palabra neutral v4 | 91,70 % | 90,78 % |
| Elección de palabra neutral v5 | 73,43 % | 72,32 % |
| Chino simplificado, entrada larga | 84,5 % | 83,0 % |
| Inglés, elección de palabra (3 conjuntos) | 89,3 / 87,1 / 85,8 % | 89,9 / 87,3 / 86,1 % |
| Zhuyin (bopomofo_tw) | 91,5 % | 92,0 % |
| Siguiente palabra, chino simplificado | 14,3 % | 12,5 % |
| Siguiente palabra, japonés | 14,0 % | 10,9 % |
| Siguiente palabra, vietnamita | 19,3 % | 14,1 % |
| Texto intermedio, chino simplificado | 20,2 % | 3,5 % |
| Caracteres sueltos, chino simplificado | 30,4 % | 2,8 % |
| Tasa de `<unk>` en vietnamita | < 0,3 % | 3,3 % |

## Requisitos de hardware

- VRAM estimada: muy baja; el grafo ONNX int8 ocupa 115 MB y el slim 91 MB, más overhead de runtime (típicamente por debajo de 500 MB en total).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU sin problema dado el tamaño.
- Cabe en GPU consumer y en dispositivos móviles o embebidos; el autor lo orienta a teclados locales.
- Opciones de despliegue: ONNX Runtime (formato nativo), referencia en Rust con candle 0.11; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card menciona que el coste por fila es el de 1114 más las consultas a la tabla y dos proyecciones pequeñas, pero no publica cifras concretas de latencia ni tokens por segundo.

## Comparativa con modelos similares

No se dispone de comparaciones con modelos externos en la información proporcionada. La única referencia directa es la versión anterior del mismo autor:

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Zhiyi Flash-E73M | ~73 M efectivos / ~201 M con tabla | 128 tokens | Apache 2.0 | ONNX, safetensors | Versión actual |
| ml-flash-next-preview-1114 | ~73 M efectivos (sin tabla de n-gramas) | 128 tokens | Apache 2.0 | ONNX, PyTorch | Versión anterior, sin texto intermedio ni caracteres sueltos |
| Modelos IME de propósito general | no disponible | no disponible | no disponible | no disponible | No se aportan datos |

## Limitaciones y advertencias

- Modelo especializado en IME: no es un modelo de lenguaje generativo; no sirve para conversación, código ni razonamiento general.
- Contexto limitado a 128 tokens, insuficiente para documentos largos.
- Rendimiento desigual por idioma: el inglés y el Zhuyin empeoran ligeramente respecto a 1114 (hasta 0,6 puntos), y las posiciones chinas cuyo siguiente unidad es una palabra de dos o más caracteres bajan al 12,2 % (desde 14,2 %) cuando se permiten caracteres sueltos.
- El autor lo marca como "preview": Zhiyi IME todavía no lo utiliza en producción.
- Riesgo de alucinación en el sentido de sugerencias incorrectas de siguiente palabra o caracteres; las tasas de acierto en texto intermedio (20,2 %) y caracteres sueltos (30,4 %) son moderadas.
- Sesgos no documentados en la model card; al entrenarse sobre texto de seis idiomas, puede heredar sesgos de esos corpus.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos de los datos de entrenamiento, no detallados.
- El vocabulario reducido a 100.000 filas puede afectar a términos poco frecuentes fuera de los seis idiomas soportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-0.2B
- Repositorio del teclado Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release de la versión anterior 1114: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-ml-flash-next-preview-1114
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
