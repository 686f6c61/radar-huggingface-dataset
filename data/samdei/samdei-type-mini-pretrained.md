# samdei/samdei-type-mini-pretrained

## Resumen

Samdei Type Mini (pretrained) es un modelo de traducción carácter a carácter desarrollado por Samdei Labs que convierte jemer romanizado (texto jemer escrito con caracteres latinos) en escritura jemer nativa. Se trata de un encoder-decoder Transformer de tipo Blenderbot con 7,43 millones de parámetros, diseñado específicamente para ser pequeño, rápido y apto para ejecución en dispositivos móviles, como teclados de teléfono.

El modelo es un checkpoint de preentrenamiento (etapa 1) que ha aprendido vocabulario y ortografía jemer a partir de millones de frases reales romanizadas mediante un generador de escritura basado en reglas, pero todavía no ha aprendido los hábitos reales de escritura en chats. Su propósito principal es servir como base para fine-tuning: permite adaptar el conversor a un estilo de escritura concreto, a un dominio específico o a datos propios recopilados por el usuario.

La relevancia de este modelo radica en su enfoque de eficiencia extrema: con solo 7,1 millones de parámetros y un tamaño de repositorio de 0,1 GB, ofrece una alternativa ligera a los grandes modelos multilingües para una tarea muy específica y de gran valor para la comunidad jemer. La versión v1 del checkpoint, entrenada 40.000 pasos adicionales, alcanza un CER de 0,071 en el benchmark Samdei Type Bench.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Pre-LN (BlenderbotForConditionalGeneration) |
| Parámetros totales | 7.431.611 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entradas recomendadas de máximo 8 palabras por fragmento) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Jemer (km) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, PyTorch (transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Transformer encoder-decoder Pre-LN con 6 capas de encoder y 2 capas de decoder, dimensión de modelo (d_model) de 256, 4 cabezas de atención y FFN de 1024. Los vocabularios de entrada y salida comparten un único espacio de identificadores (215 símbolos de entrada y 228 de salida, con los símbolos de salida primero), lo que da lugar a los 7,43 millones de parámetros contabilizados por transformers. Se carga como `BlenderbotForConditionalGeneration` porque comparte la arquitectura, aunque no tiene ninguna otra relación con BlenderBot.

El entrenamiento se realizó sobre 6,5 millones de pares: la segunda versión del generador de escritura aplicada a 1,41 millones de frases web y 2.400 frases de chat escritas por LLM, más romanizaciones de Gemma 4 de 2.000 frases reales (multiplicadas por 3). La parte jemer proviene de texto real de HPLT v2, FineWeb-2, Wikipedia jemer y ALT, además de las frases de chat. El entrenamiento total fue de 75.000 pasos en una GPU de portátil (Apple M5 Pro): una primera ejecución de 40.000 pasos (lr pico 1e-3, mejor en 35k) y dos ejecuciones adicionales de 20.000 pasos cada una (lr pico 5e-4 y luego 3e-4), continuando cada una desde la anterior. La selección de checkpoints se hizo sobre Dev-Sentences, Akkhara-Preview y Chat-Words.

## Capacidades

- Conversión de jemer romanizado a escritura jemer nativa a nivel de carácter.
- Generación de texto seq2seq mediante `AutoModelForSeq2SeqLM` de transformers.
- Procesamiento por fragmentos cortos (recomendado máximo 8 palabras por entrada).
- Base para fine-tuning en dominios específicos o estilos de escritura particulares.
- Soporte de entrenamiento con cualquier bucle seq2seq estándar de transformers.
- Capacidad de reranking mediante archivos `rerank.json` y modelos de lenguaje asociados.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Teclados móviles para jemer: el modelo, con 7,1 millones de parámetros y 0,1 GB, cabe en un dispositivo móvil y puede convertir la entrada romanizada del usuario en escritura jemer en tiempo real, integrándose en el flujo de tecleo.
- Fine-tuning para estilos de chat concretos: al ser un checkpoint de preentrenamiento, permite adaptar el conversor a los hábitos de escritura de una comunidad o plataforma específica usando pares (romanizado, jemer) propios.
- Conversión de dominios especializados: se puede afinar con vocabulario técnico, médico o legal romanizado para generar la ortografía jemer correcta en esos campos.
- Normalización de texto para pipelines de NLP: convierte entradas romanizadas en jemer estándar antes de pasarlas a otros sistemas de procesamiento de lenguaje o búsqueda.
- Investigación lingüística del jemer: permite generar pares romanizado-jemer a escala para estudios de ortografía, fonética o variación dialectal.
- Aplicaciones de accesibilidad: facilita la escritura en jemer a usuarios que no dominan el teclado jemer pero sí la romanización, mediante un conversor ligero y desplegable localmente.
- Prototipado rápido en entornos con recursos limitados: su reducido tamaño permite entrenar y desplegar en portátiles o GPUs de consumo sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados en Samdei Type Bench, con beam search de 5 y entradas en fragmentos de máximo 8 palabras (la coma de la entrada se cuenta como espacio):

| Checkpoint | CER | Exact |
|---|---|---|
| Este checkpoint (pretrained) | 0,071 | 19% |
| Samdei Type Mini v1 (fine-tuned desde este) | 0,063 | 23% |
| Samdei Type Mini v1 con reranking LM | 0,049 | 31% |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (7,43 millones de parámetros), por lo que cabe en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, Apple Silicon (fue entrenado en un Apple M5 Pro) y cualquier GPU consumer como RTX 3060 o superior.
- Cabe en GPU de consumo: sí, en todas las GPU consumer actuales e incluso en dispositivos móviles.
- Opciones de despliegue: transformers (PyTorch), librería `samdei-type` del repositorio de Samdei Labs; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Samdei Type Mini (pretrained) | 7,43 M | No disponible | 0,071 | Apache 2.0 | Hugging Face |
| Samdei Type Mini v1 | No disponible | No disponible | 0,063 | Apache 2.0 | Hugging Face |
| Samdei Type Base (pretrained) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento: no ha aprendido los hábitos reales de escritura en chats, por lo que su rendimiento en texto conversacional real es inferior al del modelo fine-tuned Samdei Type Mini.
- El CER de 0,071 y el 19% de exactitud indican que una parte significativa de las conversiones no es perfecta.
- Las entradas deben ser fragmentos cortos (máximo 8 palabras); no está diseñado para procesar mensajes largos de una sola vez.
- Solo soporta jemer; no es un modelo multilingüe.
- Riesgo de alucinación y de errores ortográficos en palabras poco frecuentes o dominios no representados en los datos de preentrenamiento.
- Para fine-tuning, es crítico usar `dropout=0.0` en el modelo (el dropout de Blenderbot también afecta a los embeddings, con lo que la pérdida de validación aumenta); el dropout de atención y FFN (0,1) se mantiene.
- Las etiquetas de salida se almacenan en el tokenizer como `"\ue000"` + carácter, un detalle que debe respetarse en cualquier bucle de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones de los datos de preentrenamiento (HPLT v2, FineWeb-2, Wikipedia, ALT) para producción.
- No se han publicado datos sobre sesgos específicos del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samdei/samdei-type-mini-pretrained
- Modelo fine-tuned Samdei Type Mini: https://huggingface.co/samdei/samdei-type-mini
- Checkpoint Base: https://huggingface.co/samdei/samdei-type-base-pretrained
- Revisión v0.1: https://huggingface.co/samdei/samdei-type-mini-pretrained/tree/v0.1
- Dataset de preentrenamiento: https://huggingface.co/datasets/samdei/samdei-type-pretraining-data
- Benchmark Samdei Type Bench: https://huggingface.co/datasets/samdei/samdei-type-bench
- Artículo de lanzamiento: https://huggingface.co/blog/mengsay/samdei-type
- Repositorio GitHub: https://github.com/Samdei-Labs/samdei-type
