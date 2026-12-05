# Yanzino6/brasa-12m

## Resumen

brasa-12m es un modelo de lenguaje de tipo GPT entrenado íntegramente desde cero en PyTorch por el desarrollador Yanzino6: el transformer, el tokenizador BPE a nivel de byte, el bucle de entrenamiento, el recuperador y el motor de inferencia en navegador están escritos a mano, sin pesos preentrenados ni librerías de modelos. Con 12.194.688 parámetros y una ventana de contexto de 384 tokens, no es un asistente general, sino un modelo estrecho diseñado para responder preguntas sobre una única persona a partir de una base de conocimiento curada, en portugués o inglés.

Su relevancia práctica no reside en el rendimiento bruto, sino en el despliegue: los pesos cuantizados a int8 ocupan 12,4 MB y se ejecutan completamente en un navegador web mediante WebAssembly SIMD, con un fallback en JavaScript puro. El modelo combina recuperación BM25 con un prior de ranking destilado de un modelo profesor externo (usado solo durante el entrenamiento y nunca distribuido), y decodifica restringido a los hechos recuperados y a un conjunto fijo de respuestas.

La arquitectura es un transformer decoder-only de 6 capas, anchura 384, 6 cabezas, RMSNorm pre-norm, embeddings posicionales rotatorios, SwiGLU, embeddings atados y sin sesgos. El entrenamiento se realizó en dos fases: primero como modelo de lenguaje plano sobre Wikipedia (30.000 pasos, 737M tokens vistos, perplejidad de validación 15,1) y después sobre el corpus de preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 6 capas, anchura 384, 6 cabezas, RMSNorm pre-norm, RoPE, SwiGLU, embeddings atados, sin sesgos |
| Parametros totales | 12.194.688 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | float32 (pesos originales), float16 (bundle web), int8 con una escala por fila (bundle web cargado por el motor del navegador) |
| Idiomas soportados | Portugues, ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (float32), contenedor TGPT `.bin` (float16 e int8) |
| Tokenizador | BPE a nivel de byte entrenado desde cero, 4096 tokens (7 de control) |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 6 capas con anchura 384 y 6 cabezas de atención, normalización RMSNorm en configuración pre-norm, embeddings posicionales rotatorios (RoPE), activación SwiGLU, matriz de salida atada a los embeddings de entrada y ausencia total de términos de sesgo. El tokenizador es un BPE a nivel de byte entrenado desde cero con un vocabulario de 4096 tokens, de los cuales 7 son de control.

El entrenamiento se ejecutó en dos etapas sobre hardware `mps`. La primera fue un preentrenamiento como modelo de lenguaje plano sobre Wikipedia en portugués (117.397 artículos, 480 MB) e inglés (121.508 artículos, 480 MB), con 30.000 pasos y 737M tokens vistos en 282 minutos, alcanzando una perplejidad de validación de 15,1. La segunda etapa consistió en 10.000 pasos sobre el corpus de preguntas con AdamW y schedule coseno, en 248 minutos. Durante el entrenamiento se empleó un modelo profesor preentrenado externo para dar forma al ranking de recuperación; este profesor nunca se distribuye con el modelo. La innovación destacable es el pipeline de recuperación aumentada: un índice BM25 fusionado con un prior de ranking derivado del propio modelo, junto con decodificación restringida a los hechos recuperados y a las respuestas fijas.

## Capacidades

- Generación de texto y respuesta a preguntas extractivas en modalidad open-book sobre una base de conocimiento curada.
- Recuperación aumentada (RAG) integrada: índice BM25 más ranking denso fusionado con un prior almacenado en `retrieval.json`.
- Decodificación restringida a hechos recuperados y a un conjunto fijo de respuestas, lo que limita la generación libre.
- Capacidad de declarar explícitamente que no sabe algo cuando la pregunta queda fuera de su base de conocimiento.
- Multilingüe limitado a portugués e inglés.
- Inferencia en navegador mediante WebAssembly SIMD, con fallback en JavaScript puro y sin dependencias.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de preguntas frecuentes sobre una persona o perfil concreto: el modelo responde en portugués o inglés a partir de una base de hechos curada, con recuperación BM25 y decodificación restringida, lo que reduce drásticamente las respuestas fuera de dominio.
- Widget de chat embebido en una página web personal: los 12,4 MB del bundle int8 y el motor WebAssembly permiten ejecutar la inferencia en el cliente sin servidor ni coste de API.
- Demostración educativa de un pipeline RAG completo: sirve para ilustrar recuperación, ranking, prompting y decodificación restringida en un modelo lo bastante pequeño para inspeccionarlo por completo.
- Aplicación offline o de privacidad estricta: al ejecutarse íntegramente en el navegador, ninguna consulta del usuario sale del dispositivo.
- Prototipado de asistentes de dominio cerrado: la arquitectura de conocimiento acotado y respuesta con abstención es replicable para otros dominios sustituyendo la base de hechos.
- Evaluación de cuantización en modelos pequeños: el repositorio publica los tres formatos (float32, float16, int8) evaluados por separado, lo que permite medir el impacto de la cuantización en exact match y F1.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Question answering (open-book) | Brasa held-out questions, final split | exact_match (%, float32, open-book, hechos recuperados + prior de ranking) | 73,9 |
| Question answering (open-book) | Brasa held-out questions, final split | f1 (%, float32, open-book, hechos recuperados + prior de ranking) | 81,3 |

La model card indica que las tablas de evaluación incluyen una columna de pesos con resultados para float32, float16 e int8, pero en la información disponible solo se recogen los valores en float32.

## Requisitos de hardware

- VRAM para float32: aproximadamente 49 MB de pesos (48,8 MB en `model.safetensors`), más overhead de activaciones y del índice de recuperación (10,6 MB); cabe en cualquier GPU consumer y en CPU.
- VRAM para float16: aproximadamente 24,4 MB de pesos (`web/model.f16.bin`).
- VRAM para int8: aproximadamente 12,4 MB de pesos (`web/model.i8.bin`), el bundle que carga el motor del navegador.
- GPU recomendadas: no se requieren; el modelo se entrenó en `mps` (Apple Silicon) y está pensado para ejecutarse en CPU o en navegador. Cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es sobredimensionada para la inferencia.
- Despliegue: motor propio del repositorio en el navegador (WebAssembly SIMD con fallback JavaScript), paquete Python `brasa` con PyTorch, y carga directa de safetensors. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brasa-12m | 12,2M | 384 tokens | GPT from scratch + RAG cerrado, inferencia en navegador | MIT | Hugging Face + GitHub |
| GPT-2 small | 124M | 1024 tokens | Modelo de lenguaje general preentrenado | MIT | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2048 tokens | Modelo de lenguaje general | Apache 2.0 | Hugging Face |
| Modelos comparables de 12M con RAG en navegador | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con GPT-2 small y TinyLlama es solo orientativa por tamaño y propósito: ambos son modelos generales preentrenados, mientras que brasa-12m es un modelo estrecho de dominio cerrado con recuperación integrada y despliegue en navegador. No se dispone de benchmarks comunes que permitan una comparación directa de rendimiento.

## Limitaciones y advertencias

- Modelo de dominio cerrado: no conoce nada fuera de su base de conocimiento y está entrenado para declararlo; no debe usarse como asistente general.
- Ventana de contexto muy corta (384 tokens), insuficiente para conversaciones multi-turno largas o documentos extensos.
- Solo portugués e inglés; no hay soporte de otros idiomas.
- La decodificación restringida a hechos recuperados y respuestas fijas limita la generación libre y puede producir respuestas rígidas o incompletas.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente; el dataset de evaluación es propio (`brasa-qa-final`), lo que dificulta la comparación con otros modelos.
- Riesgo de alucinación reducido por el diseño de recuperación y restricción, pero no eliminado; la calidad depende de la cobertura del índice BM25 y del prior de ranking.
- Sesgos: no documentados en la información disponible; al entrenarse sobre Wikipedia en portugués e inglés, puede heredar los sesgos de esa fuente.
- Licencia MIT, que permite uso comercial sin restricciones adicionales; no obstante, el modelo incluye texto de Wikipedia bajo CC BY-SA 3.0 y GFDL en su entrenamiento, lo que conviene revisar según el uso previsto.
- El prior de ranking se destiló de un modelo profesor externo durante el entrenamiento; aunque el profesor no se distribuye, su influencia en el comportamiento del recuperador debe tenerse en cuenta.
- No hay soporte documentado para frameworks de serving estándar (vLLM, TGI, llama.cpp), lo que limita su integración en infraestructuras de producción convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yanzino6/brasa-12m
- Repositorio de código: https://github.com/yanzino6/brasa
- Dataset de Wikipedia en portugués: https://huggingface.co/datasets/wikimedia/wikipedia (revisión `b04c8d1c`, dump 2023-11-01)
