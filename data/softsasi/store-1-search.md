# Softsasi/Store-1-Search

## Resumen

Store-1-Search es un modelo de lenguaje de menos de mil millones de parámetros (873,4 M) desarrollado por Softsasi, un estudio independiente, y publicado bajo licencia Apache 2.0. Se trata de un ajuste fino por LoRA del modelo base unsloth/Qwen3.5-0.8B, fusionado en un checkpoint de 16 bits, orientado específicamente a tareas de búsqueda semántica, expansión de consultas y reordenación de candidatos dentro del catálogo de aplicaciones de Softsasi Store.

El modelo resuelve un problema muy concreto: interpretar consultas de usuario en inglés, bengalí y bengalí romanizado (banglish) y transformarlas en JSON estructurado que el backend de la tienda pueda consumir directamente. Para ello ofrece tres modos de funcionamiento: búsqueda semántica que devuelve un array JSON de identificadores coincidentes, expansión de consultas en filtros estructurados por categoría, subcategoría y palabras clave, y reordenación de candidatos cuando el catálogo supera el centenar de entradas.

Su relevancia actual radica en que demuestra que un modelo sub-1B, entrenado con LoRA en apenas 6 minutos sobre dos Tesla T4, puede cumplir con adherencia total al esquema JSON (100 % declarado) en una tarea de producción multilingüe. Es una alternativa ligera y desplegable en local frente a llamadas a APIs propietarias para búsqueda semántica en catálogos pequeños o medianos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForConditionalGeneration), ajuste LoRA fusionado |
| Parámetros totales | 873.438.784 (873,4 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (heredada del modelo base) |
| Tipos de cuantización | GGUF Q4_K_M (547 MB) y Q8_0 (834 MB); pesos en 16 bits en el repo principal |
| Idiomas soportados | Inglés (en), bengalí (bn) y bengalí romanizado (banglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo Softsasi/Store-1-Search-GGUF) |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-0.8B, un transformer decoder-only con vocabulario de 248.320 tokens y capacidad multimodal (image-text-to-text) heredada del base. El ajuste se realizó mediante LoRA con rango 16, alpha 16 y dropout 0, aplicado únicamente a las capas de lenguaje (finetune_vision_layers: false), sobre el modelo base en 16 bits y con el modo "Train as: Language model". El entrenamiento se ejecutó en 2 GPUs Tesla T4 con DDP, batch size 1, acumulación de gradientes de 8 pasos, longitud máxima de secuencia de 2048, packing activado y entrenamiento sobre completaciones (train_on_completions), con learning rate 2e-4 y 6 pasos de warmup.

El proceso completo consumió 60 pasos (852.471 tokens en total) en 6 minutos y 11 segundos. Se exportó el checkpoint-40 por presentar la menor pérdida de validación (0,1889), frente a 0,1940 del checkpoint-60. El dataset de entrenamiento, Softsasi/Store-1-Search-Dataset, contiene 900 ejemplos de entrenamiento y 90 de validación, declarado libre de información personal identificable (zero-PII). La innovación principal no es arquitectónica sino de producto: el modelo está entrenado para emitir JSON crudo sin etiquetas think ni texto en prosa, con un system prompt que fuerza el modo sin razonamiento (enable_thinking: False).

## Capacidades

- Generación de JSON estructurado y estricto: arrays de identificadores, objetos con claves categories, subcategories y keywords, sin vallas Markdown ni texto adicional.
- Búsqueda semántica multilingüe sobre catálogos de aplicaciones, juegos, sitios web, recursos, temas y plugins.
- Expansión de consultas ambiguas en filtros estructurados de búsqueda.
- Reordenación (reranking) de candidatos preseleccionados según relevancia.
- Comprensión de consultas en inglés, bengalí nativo y bengalí romanizado (banglish).
- Modo sin razonamiento (zero-thinking) que evita la emisión de etiquetas think, reduciendo latencia y tokens de salida.
- Capacidad multimodal heredada del modelo base (procesamiento de imagen y texto), aunque el ajuste se aplicó solo a capas de lenguaje.
- Soporte de despliegue compatible con OpenAI SDK, vLLM, llama-server y transformers.

## Casos de uso

- Búsqueda semántica en tienda de aplicaciones: el modelo recibe la consulta del usuario y el resumen del catálogo, y devuelve un array JSON con los identificadores relevantes ordenados. Adecuado por su adherencia al esquema y su capacidad de manejar banglish coloquial.
- Expansión de consultas para motores de búsqueda internos: transforma frases ambiguas como "dark mode bangla news reading app" en filtros estructurados por categoría y palabras clave, que el backend puede aplicar directamente sobre índices Elasticsearch o similares.
- Reordenación de resultados en catálogos grandes: cuando el número de listados supera el centenar, el modelo reordena los candidatos preseleccionados por un recuperador léxico previo, mejorando la precisión sin coste de un modelo grande.
- Atención al cliente en bengalí e inglés: puede clasificar la intención de consultas de soporte y devolver categorías estructuradas para enrutar tickets, gracias a su comprensión de ambos idiomas y del banglish.
- Asistente de búsqueda en aplicaciones móviles: al pesar menos de 1 GB en cuantización Q4_K_M, puede ejecutarse en dispositivos o en servidores modestos para ofrecer búsqueda local sin conexión.
- Clasificación y etiquetado de contenido multilingüe: asignación automática de categorías y subcategorías a nuevas entradas del catálogo a partir de descripciones en inglés o bengalí.
- Prototipado rápido de pipelines de búsqueda: su reducido tamaño y su licencia Apache 2.0 permiten integrarlo en entornos de desarrollo y CI/CD sin costes de API, validando el esquema JSON de forma automática.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Métrica | Conjunto de evaluación | Valor |
|---|---|---|
| Adherencia a esquema JSON válido (%) | Store-1-Search-Dataset (validación, 50 casos) | 100 |
| Precisión de tarea EN/BN/Banglish (%) | Store-1-Search-Dataset (validación, 50 casos) | 86 |
| Pérdida de validación (checkpoint-40) | Store-1-Search-Dataset (validación) | 0,1889 |

Evolución de la pérdida durante el entrenamiento:

| Checkpoint | Pérdida de entrenamiento | Pérdida de evaluación |
|---|---|---|
| Paso 1 | 0,474711 | — |
| Paso 20 | 0,239327 | ~0,1900 |
| Paso 40 (exportado) | 0,078323 | ~0,1889 |
| Paso 60 | 0,059280 | ~0,1940 |

## Requisitos de hardware

- VRAM para inferencia en 16 bits: aproximadamente 1,8 GB de pesos más overhead de activaciones; cabe holgadamente en GPUs de 4 GB o más.
- VRAM en cuantización Q4_K_M: unos 547 MB de pesos; en Q8_0, unos 834 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU para cargas moderadas.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con al menos 4 GB de VRAM, e incluso en dispositivos con menos memoria usando Q4_K_M.
- Opciones de despliegue: vLLM (vllm serve Softsasi/Store-1-Search), llama.cpp/llama-server, Ollama (ollama run hf.co/Softsasi/Store-1-Search-GGUF:Q4_K_M), transformers con AutoModelForImageTextToText, y endpoints compatibles con OpenAI SDK.
- Latencia y throughput: no se han publicado mediciones específicas en la información disponible; por el tamaño del modelo se espera latencia de decenas de milisegundos por consulta en GPU consumer, pero no hay cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Store-1-Search | 873,4 M | 262.144 | Apache 2.0 | Búsqueda semántica y reranking multilingüe (EN/BN/Banglish) con JSON estricto |
| Qwen3.5-0.8B (base) | ~0,8 B | 262.144 | Apache 2.0 | Modelo generalista multimodal, sin ajuste específico de búsqueda |
| Softsasi/Store-1-Publisher | 24 B (según model card) | No disponible | No disponible | ASO y políticas legales, companion del mismo autor |

No se dispone de datos de benchmarks comparativos con otros modelos de búsqueda semántica en la información proporcionada; la comparación con alternativas de la misma categoría (por ejemplo, rerankers dedicados tipo bge-reranker o cross-encoders) no está disponible.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado exclusivamente para tareas de búsqueda, expansión de consultas y reranking en el catálogo de Softsasi Store; su rendimiento en tareas generales de generación de texto será inferior al del modelo base.
- Idiomas limitados: solo inglés, bengalí y banglish; no se declara soporte para castellano ni otros idiomas.
- Dataset de evaluación reducido: los benchmarks se basan en 50 casos de validación y están declarados por el autor sin verificación independiente (verified: false), por lo que deben tomarse con cautela.
- Riesgo de alucinación de identificadores: al generar arrays JSON de IDs, puede inventar identificadores inexistentes en el catálogo si la consulta es ambigua o el catálogo no está bien representado en el contexto.
- Dependencia del system prompt: el comportamiento de salida JSON estricto depende del prompt de sistema; sin él, el modelo puede emitir prosa o etiquetas think.
- Capacidad multimodal no ajustada: aunque hereda arquitectura image-text-to-text, las capas de visión no se entrenaron, por lo que su uso con imágenes no está validado.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Tamaño de contexto efectivo: aunque el base soporta 262.144 tokens, el entrenamiento se realizó con secuencias de 2.048 tokens, por lo que el rendimiento más allá de esa longitud no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Softsasi/Store-1-Search
- Versión GGUF: https://huggingface.co/Softsasi/Store-1-Search-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Softsasi/Store-1-Search-Dataset
- Modelo companion (Publisher): https://huggingface.co/Softsasi/Store-1-Publisher
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Perfil del autor: https://huggingface.co/Softsasi
