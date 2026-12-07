# salgr/SalgrAI_v3.1_Ultra_1202

## Resumen

SalgrAI v3.1 Ultra 1202 es un modelo de lenguaje de 964 millones de parámetros derivado de Qwen2.5-Coder-1.5B-Instruct mediante un proceso de poda de vocabulario y de las capas MLP, seguido de destilación de conocimiento. Lo desarrolla el autor independiente conocido como Salgr, y su objetivo declarado es ofrecer un modelo compacto centrado en ruso (con inglés preservado para código y chat) que reduzca el peso en disco y los requisitos de memoria respecto al modelo del que parte, manteniendo una calidad conversacional y factual razonable en su rango de tamaño.

El modelo emplea una arquitectura transformer decoder-only de tipo Qwen2, con 28 capas, dimensión oculta de 1.536, 12 cabezas de atención con GQA (2 cabezas KV) y una FFN reducida de 8.960 a 5.376 neuronas. El contexto máximo es de 32.768 tokens y el vocabulario se ha recortado de 151.936 a 75.776 tokens, lo que explica en parte la reducción de parámetros hasta los 964,3 millones (un 62,5 % del modelo original de 1,54 B).

Es relevante para quienes necesitan un modelo pequeño, desplegable en CPU o en GPU de consumo, con licencia Apache-2.0 y pesos disponibles en safetensors y GGUF (Q8_0 y Q4_K_M). El autor reporta mejoras en su propia suite de evaluación (SBKCB V1.0) respecto al modelo completo previo, aunque advierte de que la ejecución de código Python se degrada en esta versión comprimida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 podado (28 capas, hidden 1.536, 12 cabezas, 2 KV heads con GQA, FFN 5.376) |
| Parametros totales | 964.310.528 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | bfloat16 (safetensors), float16 (GGUF F16), Q8_0, Q4_K_M |
| Idiomas soportados | Ruso (principal), inglés (código y chat) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16), GGUF (F16, Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen2, sometido a una poda estructural en dos frentes. Primero se recorta el vocabulario de 151.936 a 75.776 tokens mediante un remapeo exacto de IDs que conserva un subconjunto ruso/inglés/código; después se poda la MLP SwiGLU de 8.960 a 5.376 neuronas guiándose por la importancia de activación (producto de la RMS de activación por la norma L2 de la matriz de bajada), calibrada sobre 240 secuencias equilibradas entre Wikipedia en ruso, funciones Python verificadas, trazas matemáticas y diálogos rusos.

El entrenamiento sigue un pipeline de destilación en dos etapas sobre el modelo profesor SalgrAI v3 Ultra Full (1,54 B), a su vez afinado con LoRA sobre Qwen2.5-Coder-1.5B-Instruct. La etapa 1 (450 pasos) recupera capa a capa las MLP con atención y embeddings congelados (coseno 0,9816, pérdida de capa 0,0372); la etapa 2 (700 pasos) aplica destilación end-to-end con divergencia KL sobre logits (temperatura 2,0), entropía cruzada y destilación de estados ocultos en 4 capas. No se documentan detalles sobre RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en ruso e inglés con plantilla ChatML y system prompt por defecto integrado.
- Generación y asistencia de código, especialmente Python y HTML, heredada del modelo base Coder.
- Razonamiento básico y respuesta a preguntas enciclopédicas en ruso, reforzado mediante destilación de conocimiento de Wikipedia y Q&A.
- Soporte de conversaciones multi-turno con historial (el script `chat_example.py` mantiene el contexto de diálogo).
- Manejo de límites y rechazos alineados mediante diálogos de frontera del dataset `salgrai-dialogts-2.txt`.
- Capacidad multilingüe limitada a ruso e inglés; no se documentan otros idiomas.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking.

## Casos de uso

- Asistente conversacional en ruso para entornos con recursos limitados: el modelo cabe en CPU con la cuantización Q4_K_M (607 MB) y mantiene diálogo multi-turno, adecuado para chatbots locales o embebidos.
- Generación de código Python en local: hereda la capacidad Coder del modelo base y puede integrarse en editores o scripts de automatización, aunque el autor advierte de una caída en la ejecución de Python (15/25 frente a 24/25 del modelo completo).
- Respuesta a preguntas enciclopédicas en ruso: la destilación de Wikipedia y Q&A busca mejorar la precisión factual en dominios cubiertos, útil para asistentes de consulta cerrada.
- Prototipado rápido y pruebas de concepto: el tamaño reducido y los formatos GGUF permiten iterar en portátiles sin GPU dedicada mediante llama.cpp.
- Despliegue en dispositivos de borde o sistemas embebidos: los 964 M de parámetros y la ventana de 32.768 tokens permiten procesar documentos moderadamente largos en hardware modesto.
- Filtrado y moderación de conversaciones: los diálogos de frontera y rechazo del entrenamiento pueden aprovecharse para tareas de clasificación conversacional básica, aunque el autor recomienda moderación externa.

## Benchmarks y rendimiento

Los datos disponibles provienen de la suite propia del autor (SBKCB V1.0) y de su conjunto de Python, no de benchmarks estándar como MMLU o HumanEval.

| Evaluacion | SalgrAI v3.1 Ultra (bf16) | SalgrAI v3.1 Ultra (Q8_0 GGUF) | SalgrAI v3 Ultra Full (1,54 B) |
|---|---|---|---|
| SBKCB V1.0 total | 108/150 | 110/150 | 97/150 |
| SBKCB conocimiento | 57/90 | 59/90 | 44/90 |
| Python (suite propia) | 15/25 | no disponible | 24/25 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB en bfloat16 (safetensors de 1,93 GB); unos 1,1 GB en Q8_0 y unos 0,7 GB en Q4_K_M.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060 o superiores funcionan sin problema. En A100/H100 el modelo queda infrautilizado pero es válido para servir muchas instancias.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer actuales, e incluso en CPU con las cuantizaciones GGUF.
- Opciones de despliegue: transformers (bfloat16), llama.cpp y llama-server (GGUF), así como cualquier runtime compatible con GGUF (Ollama, etc.). El tag `text-generation-inference` sugiere compatibilidad con TGI, aunque no se detalla configuración.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| SalgrAI v3.1 Ultra 1202 | 964 M | 32.768 | ru, en | Apache-2.0 | Podado y destilado desde Qwen2.5-Coder-1.5B |
| Qwen2.5-Coder-1.5B-Instruct | 1,54 B | 32.768 | multilingüe | Apache-2.0 | Modelo base; mayor capacidad de código |
| SalgrAI v3 Ultra Full | 1,54 B | 32.768 | ru, en | Apache-2.0 | Profesor del que deriva; mejor Python (24/25) |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 | multilingüe | Apache-2.0 | Alternativa aún más pequeña, sin especialización en ruso |

La comparación con modelos de referencia estándar de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Alucinaciones factuales en trivia no vista: el propio autor advierte de que persisten y recomienda moderación externa para despliegues públicos.
- Degradación en ejecución de código: la suite propia de Python baja de 24/25 (modelo completo) a 15/25 en esta versión comprimida.
- Cobertura lingüística restringida a ruso e inglés; el rendimiento en otros idiomas no está garantizado.
- El vocabulario podado puede afectar a la tokenización de texto fuera de los dominios ruso/inglés/código cubiertos.
- Los benchmarks reportados son propietarios (SBKCB V1.0) y no comparables directamente con MMLU, HumanEval u otros estándares.
- Licencia Apache-2.0 permite uso comercial, pero debe revisarse el archivo NOTICE por tratarse de un modelo derivado.
- Existe una versión más reciente indicada en la model card (`salgr/SalgrAI_v3.1_Ultra_1205`), por lo que conviene verificar cuál es la recomendada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/salgr/SalgrAI_v3.1_Ultra_1202
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Modelo profesor (SalgrAI v3 Ultra Full): https://huggingface.co/salgr/SalgrAI_v3_Ultra_Full
- Blueprint de compresión (SalgrAI_v2.1_Pro): https://huggingface.co/salgr/SalgrAI_v2.1_Pro
- Versión más reciente indicada: https://huggingface.co/salgr/SalgrAI_v3.1_Ultra_1205
