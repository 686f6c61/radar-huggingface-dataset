# Tamarillo/prompt-compressor-tiny-en

## Resumen

Tamarillo/prompt-compressor-tiny-en es un modelo encoder de 32,0 millones de parámetros especializado en compresión extractiva de prompts: recibe un texto de contexto (por ejemplo, documentos recuperados en un pipeline RAG o el historial de un agente) y decide, token a token, cuáles conservar y cuáles descartar, reduciendo la longitud hasta un 50 % sin reescribir el contenido. Lo desarrolla Tamarillo y se distribuye bajo licencia Apache-2.0. No es un modelo generativo: es un clasificador de tokens binario (DROP/KEEP) construido sobre la arquitectura ModernBERT, concretamente sobre el backbone jhu-clsp/ettin-encoder-32m.

Su relevancia actual radica en la economía de tokens: en aplicaciones RAG y agentes con ventanas de contexto largas, recortar el prompt a la mitad reduce coste de inferencia y latencia del modelo lector. La versión v2 se ha entrenado sobre un corpus propio (Tamarillo/prompt-compression-corpus-2026) 3,4 veces mayor que el de la v1, con ponderación de pérdida sensible a números y negaciones, y destilación desde su hermano mayor prompt-compressor-small. Frente a llmlingua-2-mBERT (178 M) es 5,5 veces más pequeño y entre 3,7 y 3,9 veces más rápido en CPU de 4 hilos en modo ONNX FP32.

El modelo es solo para inglés, con una ventana arquitectónica de 7.999 tokens, entrenamiento hasta 3.584 tokens y latencia medida en CPU hasta 2.048 tokens. Su formato de salida es token-classification, con pesos en safetensors y ONNX, y cuenta con soporte para transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForTokenClassification (etiquetas 0: DROP, 1: KEEP) |
| Parametros totales | 32.031.746 (32,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 7.999 tokens de máximo arquitectónico (position embeddings); entrenado hasta 3.584 tokens; medido en ONNX/CPU hasta 2.048 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (se menciona ONNX FP32; no se detallan cuantizaciones INT8/INT4) |
| Idiomas soportados | solo inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT para clasificación de tokens con dos clases (DROP y KEEP), inicializado desde jhu-clsp/ettin-encoder-32m y con 7.999 position embeddings. La tarea es compresión extractiva: selecciona un subconjunto de los tokens originales sin generar texto nuevo, de modo que el resultado es siempre una subsecuencia literal del prompt de entrada.

El entrenamiento se realizó sobre Tamarillo/prompt-compression-corpus-2026 v2, con 2.873 documentos de entrenamiento verificados con EOS y 345 de validación, ampliados desde 840 en la v1. El corpus incorpora 2.258 compresiones extractivas nuevas generadas con Qwen2.5-7B-Instruct (Apache-2.0) sobre 631 problemas de orca-math-word-problems-200k (filtrados con retención numérica de al menos el 85 %), 614 pasajes de PubMedQA, 423 de CNN/DailyMail, 299 de oasst2 y 277 pasajes multilingües de Aya, sin solapamiento SHA256 con ningún conjunto de evaluación. Se aplicó una ponderación de pérdida de 1,6 veces sobre errores KEEP en tokens con dígitos, símbolos monetarios o matemáticos, negaciones y comparativos cuantitativos (twice, half, more, less, per, each, remaining), además de destilación soft-logit desde prompt-compressor-small v2.

## Capacidades

- Compresión extractiva de prompts a tasas configurables (por ejemplo, 0,50 o 0,65 de retención de palabras).
- Clasificación token a token con decisión binaria DROP/KEEP, sin generación de texto.
- Preservación reforzada de operandos numéricos, unidades, moneda, negaciones y restricciones cuantitativas.
- Funcionamiento como preprocesador de pipelines RAG: reduce documentos recuperados antes de enviarlos al modelo lector.
- Compresión de historiales de agentes y trazas de observabilidad (evaluado con un conjunto de Agent JSON de 100 casos).
- Ejecución en CPU con latencia baja gracias a su tamaño y a la exportación ONNX.
- Despliegue en navegador mediante transformers.js (demo pública disponible).
- Soporte de tool calling / function calling: no disponible (el modelo no genera texto ni llama herramientas).
- Capacidades multilingües: no, solo inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Compresión de contexto en RAG: insertar el modelo entre el recuperador y el LLM lector para recortar los pasajes recuperados a la mitad, reduciendo coste por token y latencia del lector sin perder las respuestas, con resultados medidos de 0,8112 en SQuAD-v2 a tasa 0,50.
- Atención al cliente con historiales largos: comprimir el historial de conversación multi-turno antes de enviarlo al modelo generativo, manteniendo nombres, importes y condiciones mencionadas gracias a la ponderación numérica del entrenamiento.
- Problemas matemáticos con preámbulos largos: comprimir enunciados envueltos en boilerplate (caso GSM8K wrapped, 0,7100 a tasa 0,50) preservando operandos y comparativos, útil en asistentes de resolución de problemas.
- Observabilidad de agentes: reducir trazas JSON de agentes (conjunto Agent JSON de 100 casos) antes de almacenarlas o analizarlas, abaratando el coste de logging y de análisis posterior con LLM.
- Procesamiento en el navegador o en el edge: al caber en CPU y exportarse a ONNX y transformers.js, permite comprimir prompts en el cliente antes de enviarlos a una API, reduciendo ancho de banda y coste.
- Preprocesado en pipelines de CI/CD o servicios de backend: con 32,2 ms por llamada a 256 tokens en CPU de 4 hilos, puede ejecutarse de forma síncrona en servicios de alta concurrencia sin GPU dedicada.
- Filtrado previo en sistemas de búsqueda documental: seleccionar fragmentos relevantes de documentos largos (PubMedQA, CNN/DailyMail en el corpus) antes de pasarlos a un modelo mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) con lector congelado microsoft/Phi-4-mini-instruct, decodificación greedy, sobre conjuntos públicos disjuntos del entrenamiento.

| Metrica | Valor |
|---|---|
| Media 3 suites públicas EN (HotpotQA + SQuAD-v2 + GSM8K wrapped) @ rate=0,50 | 0,7021 |
| Media 4 suites públicas (incluye XQuAD) @ rate=0,50 | 0,6094 |
| Media 5 suites (incluye GSM8K wrapped y Agent JSON) @ rate=0,50 | 0,6875 |
| Media 4 suites públicas @ rate=0,65 | 0,6537 |
| SQuAD-v2 @ rate=0,50 | 0,8112 |
| GSM8K (wrapped) @ rate=0,50 | 0,7100 |
| HotpotQA @ rate=0,50 | 0,5850 |
| llmlingua-2-XLM-R-Large (17,5 veces mayor) @ rate=0,50, media 3 suites EN | 0,5755 |

Comparativa de eficiencia declarada frente a llmlingua-2-mBERT (178 M) en ONNX FP32: 122,4 MB frente a 676,8 MB (5,5 veces más pequeño) y 32,2 ms frente a 125,5 ms a 256 tokens en CPU de 4 hilos (3,90 veces más rápido); 74,9 ms frente a 279,8 ms a 512 tokens (3,74 veces más rápido).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 (32 M de parámetros, unos 128 MB de pesos); en la práctica puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX 3060, RTX 4090) lo ejecuta con holgura. En servidor, A100 o H100 no son necesarias.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU; el autor publica latencias medidas en CPU de 4 hilos.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js en navegador; integración mediante el paquete auxiliar duoi-bt/tamarillo-guardrails (clase TamarilloPromptCompressor). Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible (no es un modelo generativo).
- Latencia y throughput: 32,2 ms a 256 tokens y 74,9 ms a 512 tokens en CPU de 4 hilos con ONNX FP32, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media 3 suites EN @ 0,50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/prompt-compressor-tiny-en v2 | 32,0 M | 7.999 (entrenado a 3.584) | 0,7021 | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| llmlingua-2-mBERT | 178 M | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| llmlingua-2-XLM-R-Large | 560 M (17,5 veces mayor) | no disponible | 0,5755 | no disponible en la informacion | Hugging Face |
| Tamarillo/prompt-compressor-small v2 | 141 M | no disponible | 4 suites públicas: 0,6608 @ 0,50 | Apache-2.0 (mismo proyecto) | Hugging Face |

## Limitaciones y advertencias

- Solo admite inglés; no debe usarse con prompts en castellano u otros idiomas.
- Es un compresor extractivo: no reescribe ni resume, de modo que si el contexto original es redundante o irrelevante, el recorte no corrige la calidad del contenido.
- La ventana arquitectónica es de 7.999 tokens, pero el entrenamiento solo cubrió hasta 3.584 tokens y las mediciones en CPU llegan a 2.048; el rendimiento más allá de esos límites no está validado.
- Los benchmarks son declarados por el autor y marcados como no verificados; no hay evaluación independiente publicada.
- Riesgo de eliminar información crítica en dominios no representados en el corpus (por ejemplo, textos legales o médicos especializados), con posible degradación de la respuesta del lector.
- La preservación de números y negaciones está reforzada pero no garantizada al 100 %; conviene validar en producción con datos propios.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- No sustituye a un modelo generativo: no responde preguntas ni ejecuta herramientas, solo selecciona tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/prompt-compressor-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/prompt-compression-corpus-2026
- Modelo hermano: https://huggingface.co/Tamarillo/prompt-compressor-small
- Paquete auxiliar: https://github.com/duoi-bt/tamarillo-guardrails
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/prompt-compressor-demo
- Suite de agentes: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
