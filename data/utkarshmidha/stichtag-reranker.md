# UtkarshMidha/stichtag-reranker

## Resumen
Stichtag reranker es un modelo de reranking (cross-encoder) para textos legales de la Union Europea en aleman, desarrollado por UtkarshMidha. Se construye sobre BAAI/bge-reranker-v2-m3, un modelo basado en arquitectura xlm-roberta con 567,8 millones de parametros, y se ha ajustado para ordenar parrafos de normativa europea segun su relevancia respecto a una consulta en aleman.

El modelo resuelve el problema de recuperacion precisa en corpus legales: dada una pregunta y un conjunto de parrafos candidatos, devuelve una puntuacion de relevancia que permite colocar primero el fragmento que mejor responde. Se ha entrenado con 18.133 preguntas sinteticas sobre CRR, REACH y DSGVO, cada una acompanada de cuatro parrafos incorrectos similares, durante 3 epocas con una tasa de aprendizaje de 1e-5.

Su relevancia radica en que mejora de forma medible la recuperacion sobre modelos de embeddings sin ajustar. Segun los resultados publicados por el autor en un conjunto de 1.413 preguntas sobre dos leyes no vistas en entrenamiento (MDR y LMIV), la combinacion del reranker con un modelo de embeddings propio alcanza un Recall@1 del 90%, frente al 49% de BM25 o el 79% de Qwen3-Embedding-8B sin ajustar.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en xlm-roberta (base: BAAI/bge-reranker-v2-m3) |
| Parametros totales | 567.755.777 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 768 tokens (max_length configurado en el ejemplo de uso) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento
El modelo es un cross-encoder derivado de BAAI/bge-reranker-v2-m3, que a su vez se basa en xlm-roberta. En lugar de generar representaciones independientes de consulta y documento, procesa ambos conjuntos de tokens de forma conjunta y produce una puntuacion de relevancia, lo que lo hace adecuado para la fase de reranking dentro de un pipeline de recuperacion en dos etapas (recuperacion inicial y reordenacion).

El ajuste se realizo sobre 18.133 preguntas sinteticas acerca de tres normativas europeas (CRR, REACH y DSGVO), cada una con cuatro parrafos incorrectos similares como negativos, durante 3 epocas y con una tasa de aprendizaje de 1e-5. El texto fuente procede de EUR-Lex (© Union Europea, CC BY 4.0) dividido en parrafos. No se indica en la informacion disponible si se aplicaron tecnicas de RLHF, DPO u otras.

## Capacidades
- Reranking de parrafos legales en aleman: ordena fragmentos de normativa de la UE segun su relevancia para una consulta.
- Puntuacion de pares consulta-documento mediante CrossEncoder de sentence-transformers.
- Integracion en pipelines de recuperacion en dos etapas (por ejemplo, combinado con modelos de embeddings como e5-large o Qwen3-Embedding-8B).
- Compatible con text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- Especializacion demostrada en normativa CRR, REACH y DSGVO, con evaluacion en MDR y LMIV.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso
- Busqueda juridica interna en despachos: el modelo reordena los parrafos recuperados de normativa alemana de la UE para que el articulo mas relevante aparezca primero, aprovechando su entrenamiento especifico en CRR, REACH y DSGVO.
- Asistentes de cumplimiento normativo (compliance): al responder consultas sobre obligaciones regulatorias, se usa como etapa de reranking tras una busqueda BM25 o vectorial para reducir falsos positivos.
- Sistemas RAG sobre EUR-Lex: integrado como cross-encoder en la fase de reordenacion de un pipeline RAG, con ventana de 768 tokens que encaja con parrafos legales individuales.
- Revision de contratos y politicas: dado un conjunto de clausulas candidatas, el modelo puntua cuales responden mejor a una pregunta concreta del revisor.
- Soporte a analistas regulatorios: priorizacion automatica de fragmentos relevantes en corpus de normativa europea traducida al aleman.
- Evaluacion de recuperadores: el modelo puede usarse como referencia para medir la calidad de un sistema de busqueda legal comparando su Recall@1 frente a baseline.

## Benchmarks y rendimiento
Resultados publicados por el autor en 1.413 preguntas sobre dos leyes no incluidas en el entrenamiento (MDR y LMIV), midiendo Recall@1 con el parrafo correcto en primera posicion:

| Sistema de busqueda | Recall@1 |
|---|---|
| BM25 | 49% |
| multilingual-e5-large, sin entrenar | 74% |
| Qwen3-Embedding-8B, sin entrenar | 79% |
| Stichtag e5-large | 81% |
| Stichtag e5-large + Stichtag reranker | 90% |

No se han publicado resultados adicionales de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 2,3 GB solo de pesos, mas overhead de activaciones; en fp16/bf16 el peso ronda 1,1 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; A100, H100 o RTX 4090 sobran para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con cuantizacion o fp16.
- Opciones de despliegue: sentence-transformers (CrossEncoder), text-embeddings-inference, y endpoints compatibles segun los tags del repositorio. No se documenta soporte explicito de llama.cpp, Ollama, vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stichtag reranker | 567,8 M | 768 tokens | Reranker legal aleman (cross-encoder) | Apache 2.0 | Hugging Face |
| BAAI/bge-reranker-v2-m3 | No disponible en la informacion | No disponible | Reranker multilingue general | No disponible en la informacion | Hugging Face |
| multilingual-e5-large | No disponible en la informacion | No disponible | Embeddings multilingues | No disponible en la informacion | Hugging Face |
| Qwen3-Embedding-8B | No disponible en la informacion | No disponible | Embeddings multilingues | No disponible en la informacion | Hugging Face |

Nota: los datos de los modelos comparables no estaban incluidos en la informacion proporcionada; la comparativa se limita a lo que el autor reporta en sus resultados.

## Limitaciones y advertencias
- Las preguntas de entrenamiento y de test fueron generadas por el mismo modelo de IA (Qwen3.8-27B, revisado por Gemma 4 31B), por lo que el rendimiento con preguntas reales puede ser inferior al reportado.
- Solo se ha evaluado en cinco leyes de la UE en aleman; la generalizacion a otros dominios legales o idiomas no esta demostrada.
- El modelo no constituye asesoramiento legal; su salida es una puntuacion de relevancia, no una respuesta juridica.
- Ventana de contexto limitada a 768 tokens, adecuada para parrafos pero no para documentos completos.
- Riesgo de sesgo derivado del corpus fuente (EUR-Lex) y de las preguntas sinteticas de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribucion del texto fuente EUR-Lex (CC BY 4.0).

## Enlaces
- Hugging Face: https://huggingface.co/UtkarshMidha/stichtag-reranker
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- EUR-Lex (fuente del texto de entrenamiento): https://eur-lex.europa.eu
