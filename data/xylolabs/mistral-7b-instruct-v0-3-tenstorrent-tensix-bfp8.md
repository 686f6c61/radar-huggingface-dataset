# Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8

## Resumen

Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8 es una distribución cuantizada del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una conversión de pesos que aplica block floating point (BFP) en formato bfloat8_b a las capas de atención y MLP, manteniendo el resto en bf16, de modo que la inferencia pueda ejecutarse de forma nativa sobre hardware Tenstorrent mediante la pila tt-metal y TTNN.

El modelo base es un transformer decoder-only de 7.248.023.552 parámetros con 32 capas, atención con ventana deslizante y una longitud de contexto de 32.768 tokens en su versión v0.3. Xylolabs añade un pipeline de cuantización post-entrenamiento (tensix-bfp-gptq) que genera dos variantes en carpetas separadas: BFP4 (4,463 GB empaquetado, KL media de 0,03221 frente a BF16) y BFP8 (7,953 GB, KL media de 0,00070), evaluadas sobre 16.288 posiciones de texto en inglés y coreano.

Su relevancia es de nicho pero clara: permite desplegar un modelo instructivo de 7B en aceleradores Tenstorrent sin reentrenar ni recurrir a GPUs, con una pérdida de fidelidad medible y documentada. La licencia Apache 2.0 del modelo base se mantiene, y el repositorio incluye scripts de empaquetado y verificación (pack_tensix.py, verify_grid.py) que permiten validar el round-trip de los tensores en el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral-7B-Instruct-v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base v0.3) |
| Tipos de cuantizacion | bfloat8_b (BFP8) en atención y MLP; bfloat4_b (BFP4) en la carpeta alternativa; resto en bf16 |
| Idiomas soportados | no disponible en la model card (evaluación KL sobre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con índice model.safetensors.index.json y metadatos quant4.json) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-Instruct-v0.3: un transformer decoder-only con 32 capas, atención de múltiples cabezas con ventana deslizante, activación SwiGLU y normalización RMSNorm, afinado por instrucciones con datos de conversación y soporte de function calling en la versión v0.3. El contexto nativo es de 32.768 tokens.

Xylolabs no reentrena el modelo: aplica cuantización post-entrenamiento con block floating point, un esquema en el que un bloque de valores comparte un exponente y cada elemento conserva su mantisa. La carpeta bfp8/ almacena las matrices de atención y MLP en bfloat8_b, mientras que el resto de pesos permanece en bf16. La model card documenta una divergencia KL media de 0,00070 frente a BF16 para BFP8 (y 0,03221 para BFP4), calculada sobre 16.288 posiciones de WikiText-2 test y Wikipedia en coreano, tanto en texto plano como con la plantilla de chat, con un límite de 1,5 veces la referencia Q4_K_M. El repositorio incluye utilidades para empaquetar matrices en ttnn y verificar la reconstrucción exacta en el dispositivo.

## Capacidades

- Generación de texto instructivo y conversacional multi-turno, heredada de Mistral-7B-Instruct-v0.3.
- Razonamiento y resolución de problemas de complejidad media.
- Generación de código y tareas de programación básica a intermedia.
- Matemáticas elementales y de nivel medio.
- Soporte de tool calling / function calling (introducido en la versión v0.3 del modelo base).
- Capacidad de agentes con razonamiento multi-paso, limitada por el tamaño de 7B.
- Capacidades multilingües del modelo base; la model card no detalla la lista de idiomas.
- Ejecución nativa en NPU Tensix (Wormhole, Blackhole) mediante tt-metal y TTNN.
- Inferencia también posible en GPU/CPU con transformers cargando los pesos en bf16.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal; permite servir un modelo instructivo de 7B en Wormhole o Blackhole sin GPU, usando la pila tt-metal v0.81.1 y el demo simple_text_demo con configuraciones de precisión bfp8.
- Prototipado de pipelines de inferencia en hardware no NVIDIA: útil para equipos que evalúan alternativas a GPU y necesitan un modelo de referencia con licencia permisiva y pesos ya empaquetados para TTNN.
- Asistentes conversacionales de dominio acotado: con 32.768 tokens de contexto, el modelo puede mantener conversaciones multi-turno con documentación adjunta en aplicaciones de soporte interno.
- Generación de código en herramientas de desarrollo: el soporte de function calling permite integrarlo en asistentes que invocan APIs o ejecutan comandos estructurados.
- Extracción y resumen de documentos: la ventana de contexto amplia facilita tareas de resumen de informes, actas o artículos sin troceado agresivo.
- Investigación en cuantización: la pareja BFP4/BFP8 con métricas KL documentadas sirve como banco de pruebas para estudiar el impacto de block floating point en calidad de generación.
- Evaluación comparativa de hardware: el repositorio incluye scripts de verificación que permiten medir fidelidad numérica y rendimiento en distintos dispositivos Tensix.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de cuantización, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| BFP4 | 4,463 | 0,03221 |
| BFP8 | 7,953 | 0,00070 |

La evaluación KL cubre 16.288 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat, con un límite de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: aproximadamente 14-16 GB en bf16, unos 8 GB en cuantización de 8 bits y 4-5 GB en 4 bits (estimación a partir del tamaño de parámetros; no publicada por el autor).
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole; el repositorio está diseñado para ejecutarse sobre tt-metal v0.81.1 con TTNN.
- GPU recomendadas para la ruta transformers: A100, H100, L40S o RTX 4090; en consumer, una RTX 3090/4090 con 24 GB permite bf16.
- Cabe en GPU consumer: sí, en tarjetas con 16 GB o más para bf16; en 8 GB con cuantización.
- Opciones de despliegue: tt-metal/tt-transformers (ruta nativa Tensix), transformers con device_map="auto", y potencialmente vLLM o llama.cpp si se convierten los pesos (no documentado por el autor).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8 | 7,25B | 32.768 | Apache 2.0 | Hugging Face (Xylolabs) |
| mistralai/Mistral-7B-Instruct-v0.3 | 7,25B | 32.768 | Apache 2.0 | Hugging Face (oficial) |
| Mistral-7B-Instruct-v0.3 cuantizado GGUF (Q4_K_M) | 7,25B | 32.768 | Apache 2.0 | Hugging Face (comunidad) |

La diferencia principal frente a las alternativas es el backend: esta variante está empaquetada para TTNN y no para llama.cpp o vLLM. En calidad, la BFP8 se sitúa muy cerca del BF16 original (KL 0,00070), mientras que la BFP4 introduce mayor divergencia (KL 0,03221). No se dispone de comparativas de rendimiento en tareas frente a otros modelos.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda todos los sesgos y limitaciones de Mistral-7B-Instruct-v0.3.
- Riesgo de alucinación inherente a un modelo de 7B, especialmente en dominios especializados.
- La ruta de ejecución nativa requiere tt-metal v0.81.1 y el flag --use_hf_rope; versiones distintas pueden romper la compatibilidad.
- El repositorio ocupa 28,5 GB porque incluye ambas variantes (BFP4 y BFP8); conviene descargar solo la carpeta necesaria con --include.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso NOTICE con los cambios realizados.
- La evaluación de fidelidad se limita a inglés y coreano; no hay garantías documentadas para otros idiomas.
- No se han publicado benchmarks de tareas ni métricas de latencia/throughput, lo que dificulta estimar el rendimiento real en producción.
- El soporte de tool calling depende del modelo base y no está verificado específicamente tras la cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Benchmarks completos: BENCHMARKS.md dentro del repositorio del modelo
