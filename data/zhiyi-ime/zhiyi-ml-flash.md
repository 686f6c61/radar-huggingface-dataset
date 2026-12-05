# zhiyi-ime/zhiyi-ml-flash

## Resumen

Zhiyi Flash-E73M (ml-flash-next-1130) es un modelo especializado en métodos de entrada (IME) multilingüe desarrollado por zhiyi-ime. No es un modelo generativo de propósito general, sino una red de clasificación y puntuación de candidatos que resuelve tres tareas concretas dentro de un teclado predictivo: selección de palabras candidatas, composición de texto largo a partir de sílabas tecleadas y predicción de la siguiente palabra (incluyendo predicción intra-texto y de caracteres sueltos).

Arquitectura híbrida sobre jhu-clsp/mmBERT-small: 8 capas de encoder ModernBERT de anchura 384 con un tokenizador de 100.000 filas efectivas, más una tabla de memoria de n-gramas compartida (2.000.003 filas × 64 valores, almacenada como cuantización de producto, 32 MB) y un decodificador de siguiente palabra de 4 capas. Todo empaquetado en un único grafo ONNX. El autor distingue entre parámetros efectivos (unos 73 M de cómputo real) y parámetros totales incluyendo la tabla de memoria consultada (unos 201 M), siguiendo la convención de nomenclatura de Gemma 3n.

Es relevante para quien construye teclados o sistemas de entrada multilingües: cubre chino simplificado y tradicional (pinyin, zhuyin, jyutping, cangjie), japonés, coreano, vietnamita e inglés en un solo modelo de 115 MB (versión w8) o 91 MB (versión slim), con licencia Apache 2.0 y soporte de inferencia tanto en ONNX como en Rust (candle). Sustituye a ml-flash-next-preview-1114 en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (8 capas, anchura 384) + tabla de memoria de n-gramas con hash + decodificador de siguiente palabra de 4 capas |
| Parametros totales | 104.973.628 (safetensors); ~201 M contando la tabla de n-gramas; ~73 M efectivos de cómputo |
| Parametros activos | No es MoE; el autor reporta ~73 M "efectivos" por el patrón de consulta escasa a la tabla |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | Q8_0 (w8), 4 bits para tabla de tokens y embeddings de unidad (slim); tabla de n-gramas en PQ16 |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8 y slim), referencia Rust candle |

## Arquitectura y entrenamiento

El modelo combina un encoder transformer ModernBERT pequeño (derivado de mmBERT-small, 8 capas de anchura 384) con un mecanismo de memoria de n-gramas poco convencional: una tabla de 2.000.003 filas × 64 valores bajo cuantización de producto (32 MB) que se consulta de forma dispersa. El encoder suma las filas de bigramas y trigramas de cada token, así como las filas de cada sílaba tecleada, a su entrada; el decodificador de siguiente palabra lee cuatro filas alrededor del cursor como memoria adicional. Todo comparte la misma tabla. La salida se organiza en tres cabezas: puntuación de candidatos (word choice), logits por carácter para composición y predicción de siguiente palabra.

El entrenamiento parte de la versión 1114 y añade datos: filas de contexto largo (hasta 256 tokens) para siguiente palabra, predicción intra-texto y caracteres sueltos en los seis idiomas, además de las filas de word choice y composición de 1103 con nuevos ejemplos de contexto largo. El vocabulario se redujo de 126.963 a 100.000 filas por frecuencia sobre el texto de entrenamiento de los seis idiomas más todas las palabras de diccionario y tokens especiales, lo que redujo la tasa de `<unk>` en vietnamita del 3,3% a menos del 0,3%. El modelo se distribuye con vectores de prueba (16 entradas de word choice/composición y 18 de siguiente palabra) con las salidas de referencia en PyTorch para validar implementaciones.

## Capacidades

- Selección de palabras candidatas (word choice): una puntuación por candidato en chino simplificado, inglés, chino tradicional (pinyin, zhuyin, jyutping, cangjie, Quick), japonés, coreano y vietnamita.
- Composición de texto largo: convierte una entrada escrita como frase con un carácter por sílaba tecleada en texto cohesionado, en chino simplificado, tradicional y japonés.
- Predicción de siguiente palabra en los seis idiomas, tras confirmar una palabra.
- Predicción intra-texto: con el cursor en medio del texto, lee también lo que hay después del cursor para completar.
- Predicción de caracteres sueltos: sugiere caracteres individuales (por ejemplo, partículas en chino y japonés) cuando se solicita.
- Multilingüe en una sola red: chino, inglés, japonés, coreano, vietnamita y cantonés.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de clasificación, no un generador de instrucciones.
- Inferencia disponible en ONNX (grafo único con caché KV) y en Rust con candle 0.11.

## Casos de uso

- Teclados predictivos en móvil: el modelo puntúa candidatos y predice la siguiente palabra con un grafo ONNX de 91-115 MB, adecuado para ejecución en dispositivo sin depender de la nube.
- Entrada de chino con múltiples métodos: un mismo modelo cubre pinyin, zhuyin, jyutping y cangjie, lo que simplifica el mantenimiento de un teclado que sirve a usuarios de China continental, Taiwán, Hong Kong y comunidades de la diáspora.
- Composición de frases largas: al escribir una frase sílaba a sílaba, la cabeza de composición convierte la secuencia en texto legible, útil en asistentes de escritura o correctores en línea.
- Predicción intra-texto en editores: al corregir o insertar texto en medio de un párrafo, el modelo lee el contexto posterior al cursor para sugerir la palabra adecuada, lo que encaja en editores de documentos y apps de mensajería.
- Teclados para vietnamita y japonés: las mejoras en vocabulario vietnamita (menos del 0,3% de `<unk>`) y la predicción de caracteres sueltos en japonés lo hacen viable para mercados donde los teclados genéricos suelen fallar.
- Sistemas de entrada para escritorio Linux/Windows: la referencia en Rust con candle permite integrar el modelo en un IME nativo sin runtime de Python.
- Validación de implementaciones: los vectores de prueba incluidos permiten verificar portes a otras plataformas (Android NNAPI, Core ML) comparando salidas con PyTorch.

## Benchmarks y rendimiento

El autor reporta resultados comparativos frente a la versión 1114 (PyTorch, tabla tal cual, PQ16):

| Tarea | Flash-E73M | 1114 |
|---|---|---|
| Word choice neutro v2 | 93,78% | 93,46% |
| Word choice neutro v3 | 93,67% | 93,58% |
| Word choice neutro v4 | 91,70% | 90,78% |
| Word choice neutro v5 | 73,43% | 72,32% |
| Chino simplificado, entrada larga | 84,5% | 83,0% |
| Inglés word choice (3 conjuntos) | 89,3 / 87,1 / 85,8% | 89,9 / 87,3 / 86,1% |
| Zhuyin (bopomofo_tw) | 91,5% | 92,0% |
| Siguiente palabra, chino simplificado | 14,3% | 12,5% |
| Siguiente palabra, japonés | 14,0% | 10,9% |
| Siguiente palabra, vietnamita | 19,3% | 14,1% |
| Intra-texto, chino simplificado | 20,2% | 3,5% |
| Caracteres sueltos, chino simplificado | 30,4% | 2,8% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no es un modelo de propósito general.

## Requisitos de hardware

- VRAM estimada: el archivo w8 ONNX ocupa 115 MB y el slim 91 MB; la inferencia cabe holgadamente en cualquier GPU consumer con 2 GB o más, e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en GPUs integradas y en cualquier RTX o Apple Silicon. Para despliegues de alto volumen, una A100 o H100 estaría sobredimensionada.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 2 GB de memoria.
- Opciones de despliegue: ONNX Runtime (grafo único con caché KV), candle 0.11 en Rust, y cualquier runtime compatible con ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo autoregresivo estándar.
- Latencia y throughput: el autor menciona que el cómputo por fila es el de 1114 más las consultas a la tabla y dos proyecciones pequeñas, pero no publica cifras concretas de latencia o throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Flash-E73M | ~73 M efectivos / ~201 M con tabla | 128 tokens | IME multilingüe (word choice, composición, siguiente palabra) | Apache 2.0 | Hugging Face, ONNX, Rust |
| ml-flash-next-preview-1114 | Similar (versión anterior) | 128 tokens | IME multilingüe | Apache 2.0 | Historial del repo y release en GitHub |
| mmBERT-small (base) | ~? (no disponible) | No disponible | Clasificación/embedding multilingüe | No disponible | Hugging Face (jhu-clsp) |

No se dispone de datos de benchmarks de terceros para comparar directamente con alternativas comerciales de IME (como los modelos internos de Gboard o Sogou), que no son públicos.

## Limitaciones y advertencias

- No es un modelo generativo: no responde a instrucciones ni mantiene conversaciones; solo puntúa candidatos y predice tokens dentro de su vocabulario de 100.000 filas.
- Contexto limitado a 128 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo de sesgo lingüístico: el vocabulario se seleccionó por frecuencia, lo que puede penalizar términos especializados, nombres propios poco comunes o variantes dialectales.
- El rendimiento en vietnamita mejoró pero sigue dependiendo de la cobertura del vocabulario; palabras capitalizadas y nombres propios pueden seguir generando `<unk>`.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye como preview y el autor indica que Zhiyi IME aún no lo utiliza en producción.
- La cuantización a 4 bits de la versión slim puede degradar ligeramente la precisión frente a la w8; el autor no publica la comparación completa entre ambas.
- No hay garantías de latencia en dispositivos de gama baja; la tabla de n-gramas añade consultas de memoria que pueden afectar el rendimiento en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release de la versión 1114: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-ml-flash-next-preview-1114
- Proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
