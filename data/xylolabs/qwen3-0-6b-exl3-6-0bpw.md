# Xylolabs/Qwen3-0.6B-EXL3-6.0bpw

## Resumen

Xylolabs/Qwen3-0.6B-EXL3-6.0bpw es una cuantización en formato EXL3 (ExLlamaV3) del modelo Qwen3-0.6B, publicado por el autor Xylolabs. Se trata de un modelo de generación de texto conversacional en inglés/plurilingüe (idiomas exactos no disponibles en la información proporcionada) con 379.925.888 parámetros en pesos completos y un tamaño de checkpoint de aproximadamente 0,76 GB en el formato cuantizado de 6,0 bits por peso (bpw).

La relevancia de esta publicación radica en que permite ejecutar el modelo base Qwen3-0.6B en GPUs de gama de consumo con un consumo de VRAM notablemente reducido, manteniendo una fidelidad de top-1 del 95,37 % y una divergencia KL media de 0,00698 respecto al modelo en BF16. El paquete incluye el tokenizador original y la plantilla de chat de Qwen3, por lo que es directamente desplegable en TabbyAPI (backend de ExLlamaV3).

La ficha cubre las especificaciones técnicas disponibles, la arquitectura del modelo base, sus capacidades, casos de uso realistas para un modelo pequeño cuantizado de 6 bpw, requisitos de hardware y advertencias de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3, base Qwen/Qwen3-0.6B) |
| Parametros totales | 379.925.888 (aproximadamente 0,38 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | EXL3 (ExLlamaV3), 6,0 bits por peso (6.0 bpw), archivo `model.safetensors` de 0,759949 GB |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 para ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (post-training quantization) del modelo Qwen/Qwen3-0.6B, identificado en el Hub con el hash de revisión `c1899de289a04d12100db370d81485cdf75e47ca`. La arquitectura subyacente es la de Qwen3 en su variante densa de aproximadamente 0,38 B de parámetros, un transformer orientado a generación de texto y conversación. Los detalles finos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO, innovaciones como decodificación especulativa o attention lineal) no están disponibles en la información proporcionada y corresponden a la model card de Qwen/Qwen3-0.6B.

Sobre el proceso de cuantización, la model card indica que los pesos EXL3 se generaron con ExLlamaV3 1.7.5 y se evaluaron en una NVIDIA H200 sobre 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas held-out. El checkpoint resultante contiene el tokenizador original y la plantilla de chat de Qwen3, incluidos para preservar el comportamiento conversacional del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, `conversational`).
- Razonamiento y resolución de tareas de lenguaje del modelo base Qwen3-0.6B (el modelo base soporta modo de pensamiento con etiquetas think, aunque esta ficha no puede confirmar el comportamiento tras la cuantización).
- Soporte de tool calling / function calling: no confirmado explícitamente en la model card de esta cuantización, pero heredado del modelo base Qwen3 en caso de que este lo soporte.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidad especial de cuantización: el checkpoint está optimizado para el runtime ExLlamaV3 (librería `exllamav3`), lo que permite inferencia de 6,0 bpw con fidelidad de top-1 del 95,37 % respecto a BF16.
- No se ha confirmado soporte de visión, audio u otras modalidades en esta cuantización.

## Casos de uso

- **Chat local en GPU de consumo:** el checkpoint de 0,76 GB cabe en cualquier GPU moderna (incluso con 4-8 GB de VRAM) y permite servir un asistente conversacional en un portátil o un equipo de escritorio, usando TabbyAPI como backend de ExLlamaV3.
- **Prototipado rápido de aplicaciones de LLM:** al ser un modelo de 0,38 B parámetros en 6 bpw, el tiempo de arranque y la latencia son muy bajos, lo que lo hace adecuado para desarrollar y validar pipelines de prompts, plantillas de chat y flujos de agentes antes de pasar a modelos mayores.
- **Clasificación y etiquetado de texto a gran escala:** con 95,37 % de top-1 respecto a BF16, se puede usar como anotador automático de documentos, extracción de entidades o categorización de tickets en entornos con presupuesto de VRAM limitado.
- **Asistentes de chat embebidos en aplicaciones de escritorio o móviles:** el tamaño reducido (menos de 1 GB) permite distribuirlo dentro de aplicaciones que necesitan un asistente offline y sin conexión, usando TabbyAPI como servidor local.
- **Generación de código y completado en entornos locales:** para tareas sencillas de autocompletado o generación de snippets, el modelo base Qwen3-0.6B es suficiente y la cuantización mantiene la coherencia de la distribución de salidas (KL media de 0,00698).
- **Evaluación de cuantizaciones y comparación de técnicas:** este checkpoint sirve como referencia para estudiar la degradación introducida por la cuantización EXL3 6,0 bpw frente a BF16, con métricas publicadas (WikiText-2 KL 0,004877590, Chat KL 0,008008970, Held-out KL 0,008056395).
- **Chatbots de bajo coste con contexto moderado:** adecuado para atención al cliente simple y preguntas frecuentes, siempre que la longitud de contexto efectiva del modelo base sea suficiente (dato no especificado en esta cuantización).

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente al modelo en BF16. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Métrica | Valor |
|---|---:|
| Tamaño del archivo | 0,759949 GB |
| WikiText-2 KL (80 ventanas) | 0,004877590 |
| Chat KL (40 ventanas) | 0,008008970 |
| Held-out KL (40 ventanas) | 0,008056395 |
| Mean KL | 0,006980985 |
| Mean top-1 agreement | 95,3687 % |

Evaluación realizada con ExLlamaV3 1.7.5 en NVIDIA H200.

## Requisitos de hardware

- **VRAM estimada para inferencia:** aproximadamente 1-1,5 GB para el checkpoint (0,76 GB de pesos EXL3 más KV cache y overhead del runtime ExLlamaV3), dependiendo de la longitud de contexto.
- **GPU recomendadas:** cualquier GPU NVIDIA con soporte CUDA y al menos 2-4 GB de VRAM; en el benchmark publicado se usó una H200, pero el modelo está pensado para GPUs mucho más pequeñas.
- **¿Cabe en GPU de consumo?** Sí, en cualquier RTX 30xx/40xx y en GPUs con 4 GB o más, así como en portátiles con iGPU recientes que soporten ExLlamaV3.
- **Opciones de despliegue:** TabbyAPI (recomendado por la model card, carga desde `models/`), ExLlamaV3 directamente. También pueden considerarse backends compatibles con pesos EXL3; otros runtimes (llama.cpp, Ollama, vLLM) no están confirmados para este formato.
- **Latencia y throughput estimados:** no disponibles en la información proporcionada; por el tamaño del modelo se esperan latencias de milisegundos por token en GPU de consumo, pero no hay medida publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-0.6B-EXL3-6.0bpw | ~0,38 B (6,0 bpw) | No disponible | Apache-2.0 | EXL3 / safetensors (0,76 GB) | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-0.6B (modelo base BF16) | ~0,6 B (nominal) | No disponible en esta ficha | Apache-2.0 | safetensors BF16 | Hugging Face |
| Otras cuantizaciones de Qwen3-0.6B (por ejemplo, GGUF) | ~0,6 B | No disponible | Apache-2.0 | GGUF | No confirmado en esta búsqueda |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, salvo las métricas propias de fidelidad de la cuantización.

## Limitaciones y advertencias

- **Sesgos conocidos:** no disponibles en la información proporcionada; el modelo base Qwen3-0.6B puede heredar sesgos de su dataset de entrenamiento.
- **Riesgo de alucinación:** un modelo de 0,38 B parámetros tiene capacidad limitada para razonamiento complejo y tiende a alucinar con mayor frecuencia que modelos de mayor tamaño; conviene validar sus salidas en producción.
- **Limitaciones de contexto o idioma:** la longitud de contexto y los idiomas no están documentados en esta cuantización; deben consultarse en la model card del modelo base.
- **Degradación por cuantización:** aunque la fidelidad es alta (KL media 0,00698, top-1 95,37 %), existe una pérdida respecto a BF16 que puede acumularse en tareas de razonamiento o código de varios pasos.
- **Compatibilidad de runtimes:** el formato EXL3 solo es cargable por ExLlamaV3 (y backends que lo soporten, como TabbyAPI); no funciona directamente en vLLM, llama.cpp u Ollama.
- **Restricciones de licencia:** Apache-2.0 permite uso comercial, pero conviene revisar el archivo NOTICE y el LICENSE incluidos por posibles atribuciones adicionales de Xylolabs Inc. y Jiyong Youn (hletrd).
- **Estado del repositorio:** 0 descargas y 0 likes en el momento de la consulta; la comunidad de usuarios y el soporte son nulos, lo que implica riesgo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-EXL3-6.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Revisión del modelo base usada: https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca
- TabbyAPI (runtime recomendado): https://github.com/theroyallab/tabbyAPI
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark details del repo: BENCHMARKS.md (relativo al repositorio del modelo)
- CSV de precisión: accuracy-by-size.csv (relativo al repositorio del modelo)
