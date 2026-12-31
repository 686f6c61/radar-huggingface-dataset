# wokenlex/bubblecrawler-models

## Resumen

`wokenlex/bubblecrawler-models` es un repositorio de modelos convertidos a Core ML para su ejecución en el Neural Engine de Apple (ANE), orientado a inferencia local en dispositivos con silicio de Apple. El paquete agrupa dos familias: por un lado, dos variantes de un modelo de lenguaje de Google derivado de `google/gemma-4-E4B-it-qat-mobile-transformers` (texto únicamente, cuantización 2 y 4 bits, activaciones redondeadas a 8 bits); por otro, un modelo de embeddings derivado de `google/embeddinggemma-300m` para generar representaciones vectoriales de 768 dimensiones.

Las variantes de lenguaje se distinguen por su ventana de contexto: `Gemma4E4B-ANE` con 4096 tokens y `Gemma4E4B-ANE-8K` con 8192 tokens. El paquete pesa unos 3 GB por modelo de lenguaje, y el repo completo ocupa 9,4 GB. Es relevante ahora porque permite desplegar un modelo conversacional y un embedder en Mac y dispositivos Apple sin conexión a la nube, con decodificación por capas distribuidas (0-23 y 24-41) y caché KV gestionada por el llamador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Gemma 4 E4B, texto únicamente); modelo adicional de embeddings |
| Parámetros totales | No disponible explícitamente (etiqueta "E4B" del modelo base; sin desglose publicado) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (`Gemma4E4B-ANE`) y 8192 tokens (`Gemma4E4B-ANE-8K`); 128 tokens de entrada en el embedder |
| Tipos de cuantización | Pesos 2 y 4 bits (QAT de Google), activaciones redondeadas a 8 bits; embeddings 2 bits con escalas Float16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 para los modelos de lenguaje; Gemma Terms of Use para EmbeddingGemma (licencia combinada indicada como `apache-2.0-and-gemma`) |
| Formato de pesos | Core ML (`.mlmodelc`), `embeddings.bin`, `per-layer.bin`, tablas rotatorias `cos_*`/`sin_*` |

## Arquitectura y entrenamiento

Los modelos de lenguaje son conversiones a Core ML del checkpoint QAT de Google `google/gemma-4-E4B-it-qat-mobile-transformers`. La arquitectura es un transformer de 42 capas dividido en dos segmentos: las capas 0-23 procesan bloques de 64 tokens y devuelven las claves y valores nuevos; las capas 24-41 procesan bloques de 16 tokens y emiten los logits en 8 porciones (`l0`…`l7`). El llamador mantiene la caché KV: un anillo de 512 posiciones para la atención deslizante y todas las posiciones para la atención completa. Las capas 5, 11, 17 y 23 contienen funciones específicas para contexto 1024 y 4096 (y 8192 en la variante de 8K), lo que permite ejecutar el mismo grafo con diferentes ventanas.

No se detallan datos de entrenamiento (número de tokens, composición del corpus ni métodos de alineación como RLHF/DPO) en la información disponible. La innovación técnica destacable es la cuantización QAT heredada de Google, aplicada con pesos 2 y 4 bits y activaciones a 8 bits, junto con una partición por capas pensada para las restricciones de memoria y ancho del Neural Engine. La decodificación se realiza token a token y el tokenizador no añade token BOS, por lo que hay que anteponer `bos` manualmente. El embedder `EmbeddingGemma` es una conversión de `erjigit17/embeddinggemma-300m-ane-coreml` con entradas int32 `[1, 128]` (`input_ids`, `attention_mask`) y salida `embedding` de `[1, 768]`.

## Capacidades

- Generación de texto conversacional en local (texto únicamente).
- Razonamiento y respuesta a instrucciones heredando el comportamiento de Gemma 4 e IT.
- Generación de código y tareas de conocimiento general (sin benchmarks disponibles que lo verifiquen).
- Ventana de contexto ampliable hasta 8192 tokens en la variante 8K.
- Generación de embeddings de 768 dimensiones para búsqueda semántica, recuperación y agrupamiento.
- Ejecución completamente offline en el Neural Engine de Apple.
- No se indica soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo "thinking" en la información disponible.

## Casos de uso

- Asistentes de escritorio offline: integración en apps de notas o productividad en macOS para resumir y responder sobre documentos locales, aprovechando la ejecución en Neural Engine y la ventana de 8192 tokens de la variante 8K.
- Búsqueda semántica local: usar el embedder de 768 dimensiones para indexar corpus privados (código, documentación interna, correos) sin enviar datos fuera del dispositivo.
- Chat sobre documentos largos: la variante `Gemma4E4B-ANE-8K` permite resumir, extraer y responder sobre informes de varias páginas manteniendo coherencia en 8192 tokens.
- Clasificación y etiquetado de texto: generación de categorías y resúmenes en pipelines de datos que deben correr en Mac sin dependencia de servicio remoto.
- Recuperación aumentada (RAG) on-device: combinación del embedder para recuperar fragmentos y el LLM para generar la respuesta, todo en el mismo equipo.
- Prototipado y desarrollo de apps iOS/macOS: los `.mlmodelc` se cargan directamente en Xcode y permiten validar flujos de inferencia end-to-end antes de redimensionar.
- Privacidad y cumplimiento: despliegue en entornos regulados donde los datos no pueden salir del dispositivo, como registros médicos o jurídicos (siempre con las advertencias de alucinación aplicables).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Sí se ofrecen tiempos de inferencia medidos en un M1 Max:

| Escenario | Prompt (64 tokens) | Generación (token a token) | Observaciones |
|---|---|---|---|
| `Gemma4E4B-ANE` (4K) | ~55 ms | ~90 ms | Carga inicial ~1 min por compilación para ANE |
| `Gemma4E4B-ANE-8K` (≤4096 tokens) | ~55 ms | ~90 ms | Igual que la variante 4K |
| `Gemma4E4B-ANE-8K` (>4096 tokens) | ~70 ms | ~110 ms | Prompt de 8000 tokens en ~8 s |

## Requisitos de hardware

- VRAM equivalente: ~3 GB para cada modelo de lenguaje en cuantización QAT (2/4 bits); el embedder añade ~0,3 GB aproximados según el tamaño del modelo base de 300M.
- Hardware objetivo: Apple silicon con Neural Engine (M1 y posteriores). Los tiempos publicados corresponden a un M1 Max.
- No está pensado para GPU NVIDIA ni CUDA: el formato es Core ML (`.mlmodelc`), por lo que requiere macOS/iOS.
- Opciones de despliegue: Core ML directamente en apps nativas; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Carga inicial: ~1 minuto para compilar los modelos para el Neural Engine la primera vez.
- Latencia: ver tabla anterior (55-110 ms por pase de 64 tokens en M1 Max).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `wokenlex/bubblecrawler-models` | E4B (sin desglose) | 4096 / 8192 | Core ML | Apache 2.0 + Gemma | Conversión on-device para Apple |
| `google/gemma-4-E4B-it-qat-mobile-transformers` | E4B | No disponible en la información | Transformers | Apache 2.0 | Modelo original; requiere entorno Python, no ANE |
| `google/embeddinggemma-300m` | 300M | 128 (entrada) | Transformers | Gemma Terms of Use | Embedder original en PyTorch; este repo lo convierte a Core ML |
| `erjigit17/embeddinggemma-300m-ane-coreml` | 300M | 128 (entrada) | Core ML | Gemma Terms of Use | Conversión previa del embedder; base de la incluida aquí |

## Limitaciones y advertencias

- Solo texto: no hay soporte de visión, audio ni multimodalidad.
- El tokenizador no añade BOS automáticamente; hay que preparar el prompt manualmente o el modelo degradará su rendimiento.
- La caché KV y el anillo de 512 posiciones deben gestionarse en el código del llamador, lo que implica complejidad de integración.
- No se han publicado evaluaciones de rendimiento (MMLU, HumanEval, GSM8K); no hay evidencia pública de calidad frente al modelo original.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay señales de mantenimiento más allá de la actualización reciente.
- Licencias mixtas: los modelos de lenguaje son Apache 2.0, pero EmbeddingGemma está sujeto a Gemma Terms of Use y a la Gemma Prohibited Use Policy, lo que condiciona el uso comercial.
- Riesgo de alucinación y sesgos propios de un LLM de 4B, no evaluados en esta ficha.
- La compilación inicial para Neural Engine (~1 min) debe gestionarse en el ciclo de vida de la app.
- Idiomas soportados no documentados; si el modelo base de Gemma es multilingüe, el fine-tuning QAT podría no cubrir todos los idiomas con la misma calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wokenlex/bubblecrawler-models
- Modelo base del LLM: https://huggingface.co/google/gemma-4-E4B-it-qat-mobile-transformers
- Modelo base del embedder: https://huggingface.co/google/embeddinggemma-300m
- Conversión previa del embedder: https://huggingface.co/erjigit17/embeddinggemma-300m-ane-coreml
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
