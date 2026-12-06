# opencompose/compose2

## Resumen

Compose2 es un modelo de lenguaje de 197 millones de parámetros entrenado desde cero por el autor opencompose, diseñado específicamente para generar respuestas concisas de una a cuatro frases en conversaciones de uno o varios turnos. Emplea una arquitectura Llama clásica (14 capas, dimensión oculta 1024, atención con GQA y embeddings atados) con una ventana de contexto de solo 1024 tokens y un vocabulario de 49152 entradas heredado del tokenizador de SmolLM2-135M.

El modelo se distribuye bajo licencia Apache-2.0 con pesos en safetensors (fp16) y tres cuantizaciones GGUF (f16, Q8_0 y Q4_K_M), además de artefactos listos para Ollama. Está orientado exclusivamente al inglés y su entrenamiento combina datos preentrenados de calidad educativa (FineWeb-Edu deduplicado, Cosmopedia-v2, FineMath, Simple Wikipedia, TinyStories) con un ajuste fino sobre subconjuntos de respuestas concisas de SmolTalk, Alpaca-cleaned, Dolly-15k y Everyday-Conversations.

Su relevancia radica en ser un ejercicio de entrenamiento from-scratch reproducible y ligero, útil para experimentación, despliegue en hardware muy modesto y estudio de pipelines de preentrenamiento y ajuste con pocos recursos. El propio autor advierte que, por su tamaño, produce respuestas fluidas pero en ocasiones inexactas, y reporta un 36,6% de accuracy normalizada en HellaSwag 0-shot sobre los primeros 1000 ejemplos de validación (el azar se sitúa en el 25%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only), 14 capas, hidden 1024, 16 cabezas con 4 KV heads (GQA), embeddings atados |
| Parametros totales | 197.161.984 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | safetensors fp16, GGUF f16, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp16), GGUF (f16, Q8_0, Q4_K_M), artefactos Ollama (Modelfile, template, params) |

## Arquitectura y entrenamiento

Compose2 es un transformer decoder-only con la arquitectura Llama estándar: 14 capas, dimensión oculta de 1024, 16 cabezas de atención con solo 4 cabezas KV (grouped-query attention), embeddings de entrada y salida atados y un vocabulario de 49152 tokens. El tokenizador es un BPE a nivel de byte tomado de SmolLM2-135M (Apache-2.0), con tokens especiales en formato ChatML (`<|im_start|>` y `<|im_end|>`). La ventana de contexto es de 1024 tokens, lo que limita tanto la longitud de las conversaciones como el tamaño de los documentos procesables.

El preentrenamiento consumió aproximadamente 0,8 mil millones de tokens procedentes de FineWeb-Edu deduplicado, Cosmopedia-v2, FineMath, Simple Wikipedia y TinyStories. Posteriormente se aplicó un ajuste fino supervisado sobre subconjuntos filtrados para respuestas concisas de SmolTalk, Alpaca-cleaned, Dolly-15k y Everyday-Conversations. La model card no documenta el uso de RLHF ni DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal; se trata de un modelo convencional de escala pequeña entrenado íntegramente desde cero.

## Capacidades

- Generación de texto conversacional en inglés con respuestas deliberadamente concisas (1-4 frases).
- Conversaciones de uno o varios turnos mediante plantilla ChatML.
- Respuestas a preguntas factuales sencillas y tareas de conocimiento general básico.
- Razonamiento superficial y resolución de problemas simples; sin capacidades matemáticas avanzadas documentadas.
- Generación de código: no documentada de forma explícita en la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking o etiquetas think: no disponible.
- Multilingüismo: limitado al inglés.

## Casos de uso

- Asistente conversacional ligero en local: el modelo puede gestionar diálogos de uno o varios turnos con respuestas breves en inglés, adecuado para prototipos y demos que se ejecutan en CPU o GPU de gama baja gracias a sus 197M parámetros.
- Despliegue en dispositivos con recursos limitados: con la cuantización Q4_K_M cabe en menos de 200 MB de memoria, lo que permite integrarlo en aplicaciones de escritorio, Raspberry Pi o entornos embebidos mediante llama.cpp u Ollama.
- Generación de respuestas cortas para interfaces de chat: su ajuste específico para respuestas de 1-4 frases lo hace apropiado para asistentes de FAQ o widgets donde la concisión es un requisito de producto.
- Filtrado y clasificación ligera de texto: puede emplearse como generador de etiquetas o resúmenes muy breves en pipelines de preprocesamiento donde el coste por inferencia debe ser mínimo.
- Base para experimentación académica: sirve como punto de partida reproducible (entrenamiento from-scratch documentado) para estudiar efectos del preentrenamiento, ajuste fino y cuantización en modelos pequeños.
- Evaluación comparativa de técnicas de despliegue: al ofrecer pesos en safetensors y GGUF, es útil para comparar latencia y calidad entre transformers, llama.cpp y Ollama en un mismo modelo.
- Juguete educativo y demos interactivas: su tamaño reducido y licencia permisiva permiten incluirlo en tutoriales, notebooks y talleres sin costes de infraestructura.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| HellaSwag | 0-shot, primeros 1000 ejemplos de validación, modelo base | acc_norm 36,6% (azar = 25%) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp16, 0,2 GB en Q8_0 y 0,12-0,15 GB en Q4_K_M (pesos); añadir memoria para el contexto de 1024 tokens y overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna es sobredimensionada; funciona sin problemas en GTX 1650, RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM; también en CPU y en dispositivos de placa única.
- Opciones de despliegue: transformers (safetensors), llama.cpp (GGUF), Ollama (Modelfile incluido) y text-generation-inference (tag del repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por token en GPU y decenas de milisegundos por token en CPU, aunque no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Compose2 | 197M | 1024 | Apache-2.0 | Entrenado from-scratch, respuestas concisas, solo inglés |
| SmolLM2-135M | 135M | 8192 | Apache-2.0 | Contexto mayor y tokenizador compartido; más pequeño |
| SmolLM2-360M | 360M | 8192 | Apache-2.0 | Mayor capacidad y contexto, misma familia de tokenizador |
| Qwen2.5-0.5B | 494M | 32768 | Apache-2.0 | Multilingüe y contexto mucho mayor, mayor coste de inferencia |

No se dispone de resultados de benchmarks comparativos oficiales entre Compose2 y estas alternativas en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Tamaño muy reducido: el propio autor advierte de respuestas fluidas pero a veces inexactas; alta probabilidad de alucinación en preguntas factuales.
- Contexto de solo 1024 tokens: insuficiente para documentos largos, historiales extensos o tareas de recuperación aumentada.
- Solo inglés: no soporta castellano ni otros idiomas de forma fiable.
- Sin datos sobre sesgos: no se documentan evaluaciones de sesgo, toxicidad o seguridad.
- Rendimiento débil en razonamiento: HellaSwag 0-shot de 36,6% frente al 25% del azar indica capacidad limitada.
- Licencia Apache-2.0 en los pesos, pero los datasets de entrenamiento tienen sus propias licencias; el autor recomienda revisarlas antes de un uso comercial.
- Sin soporte documentado de tool calling, agentes ni multimodalidad, lo que restringe su uso en pipelines complejos.
- No apto para producción crítica sin validación adicional: la falta de benchmarks y de evaluaciones de seguridad desaconseja su uso en aplicaciones sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/opencompose/compose2
- Tokenizador de referencia SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Dataset SmolLM corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset Alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset Dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset Everyday-Conversations: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
