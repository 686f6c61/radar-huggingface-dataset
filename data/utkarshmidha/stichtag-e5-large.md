# UtkarshMidha/stichtag-e5-large

## Resumen

Stichtag e5-large es un modelo de embeddings de frases especializado en la recuperación de párrafos de legislación de la Unión Europea en alemán. Lo desarrolla UtkarshMidha como un ajuste fino (fine-tuning) del conocido `intfloat/multilingual-e5-large`, una arquitectura XLM-RoBERTa de aproximadamente 560 millones de parámetros. El modelo resuelve un problema concreto de los sistemas RAG jurídicos: encontrar el párrafo exacto de una norma a partir de una pregunta en lenguaje natural, algo que los embeddings genéricos multilingües resuelven con precisión moderada.

Su relevancia actual radica en que demuestra que un ajuste fino relativamente ligero (18.133 preguntas sintéticas, 3 épocas, learning rate 5e-5) sobre normas concretas como CRR, REACH y DSGVO mejora de forma medible la recuperación frente a modelos mucho más grandes sin entrenar, como Qwen3-Embedding-8B. La ventana de contexto está limitada a 512 tokens, suficiente para párrafos legales pero no para documentos completos. Se publica bajo licencia MIT, con pesos en safetensors y compatibilidad con `sentence-transformers` y Text Embeddings Inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer, familia e5) |
| Parametros totales | 559.890.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | de (alemán); el modelo base es multilingüe, pero el ajuste solo se evaluó en alemán |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `intfloat/multilingual-e5-large`, un encoder transformer basado en XLM-RoBERTa con normalización de embeddings y prefijos obligatorios `query: ` y `passage: ` para tareas de recuperación asimétrica. El ajuste se realizó durante 3 épocas con learning rate 5e-5 sobre un conjunto de 18.133 preguntas sintéticas generadas sobre tres reglamentos europeos: CRR (requisitos de capital), REACH (sustancias químicas) y DSGVO (protección de datos). El texto de entrenamiento proviene de EUR-Lex (© Unión Europea, CC BY 4.0), segmentado en párrafos.

No se documentan innovaciones arquitectónicas propias; la contribución es el ajuste de dominio y el uso de un pipeline de recuperación en dos etapas (embedding + reranker). El autor no indica uso de RLHF/DPO, degradación de contexto ni técnicas de atención lineal: es un fine-tuning supervisado estándar de embeddings.

## Capacidades

- Generación de representaciones densas (embeddings) para similitud de frases y búsqueda semántica de párrafos legales en alemán.
- Recuperación asimétrica con prefijos `query: ` y `passage: `.
- Búsqueda de párrafos concretos de leyes de la UE: CRR, REACH, DSGVO y, según el autor, cinco leyes europeas en alemán.
- Integración con `sentence-transformers`, text-embeddings-inference y endpoints-compatible.
- Uso como primera etapa de un pipeline de RAG, combinable con un reranker propio (Stichtag reranker).
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un modelo de embeddings.

## Casos de uso

- Asistente RAG para cumplimiento normativo: se indexan los párrafos de CRR, REACH y DSGVO como `passage:` y se consulta cada pregunta del usuario como `query:`; el modelo devuelve el párrafo pertinente, que luego se pasa a un LLM generador.
- Búsqueda interna en despachos jurídicos: empleados que preguntan en lenguaje natural por obligaciones concretas (p. ej. plazos de notificación de brechas de datos) obtienen el artículo aplicable en lugar de una lista de documentos.
- Primera etapa de un pipeline de dos niveles: Stichtag e5-large recupera el top-10 de párrafos y el reranker de Stichtag reordena; el autor reporta 90 % Recall@1 frente al 81 % del modelo solo.
- Sistemas de auditoría y compliance técnico: indexación de fragmentos legales para que un equipo de producto consulte si una funcionalidad cumple REACH o DSGVO antes de desplegarla.
- RAG multibase con endpoint compatible con TEI: despliegue junto con un LLM local en arquitecturas tipo vLLM + Text Embeddings Inference, sin depender de APIs externas.
- Base para fine-tuning especializado en otras jurisdicciones: al ser XLM-RoBERTa y estar bajo MIT, se puede reentrenar sobre normativa alemana nacional o de otros países de la UE.

## Benchmarks y rendimiento

Datos reportados por el autor sobre 1.413 preguntas de dos leyes no vistas en el entrenamiento (MDR y LMIV), métrica Recall@1 con el párrafo correcto en primer lugar:

| Sistema | Recall@1 |
|---|---|
| BM25 | 49 % |
| multilingual-e5-large sin entrenar | 74 % |
| Qwen3-Embedding-8B sin entrenar | 79 % |
| Stichtag e5-large | 81 % |
| Stichtag e5-large + Stichtag reranker | 90 % |

No se han publicado otros resultados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,2 GB en FP32 (559,89 M parámetros × 4 bytes); ~1,1 GB en FP16; ~0,6 GB en INT8 y ~0,3 GB en INT4 aproximados, además del overhead de runtime.
- GPU recomendadas: cualquier GPU consumer moderna con ≥ 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) para FP16; GPU de datacenter (A100, H100) solo para indexación masiva o alta concurrencia.
- Cabe en GPU consumer: sí, en casi cualquier GPU dedicada de los últimos años; también en CPU (con mayor latencia).
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI), vLLM (embeddings), FastEmbed / ONNX si se exporta, y Hugging Face Inference Endpoints.
- Latencia y throughput: no publicados por el autor. Al ser un encoder de ~560 M parámetros con contexto fijo de 512 tokens, la latencia en GPU consumer es del orden de decenas de milisegundos por lote pequeño, pero es una estimación, no un dato medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Stichtag e5-large | ~560 M | 512 | MIT | 81 % Recall@1 (+ reranker: 90 %) | Hugging Face, safetensors |
| intfloat/multilingual-e5-large | ~560 M | 512 | MIT | 74 % Recall@1 en la misma prueba | Hugging Face, muy usado |
| Qwen3-Embedding-8B | ~8 B | mayor (no disponible en la info) | no disponible | 79 % Recall@1 en la misma prueba | Hugging Face |
| BM25 (baseline léxico) | — | — | — | 49 % Recall@1 | bibliotecas estándar |

El dato clave es que un modelo de 560 M ajustado supera en 2 puntos a un modelo de 8 B sin entrenar en este dominio concreto, a un coste de inferencia mucho menor. No hay datos de otros embeddings legales alemanes en la información proporcionada.

## Limitaciones y advertencias

- Sobreajuste al dominio: entrenado solo con CRR, REACH y DSGVO, y evaluado solo en cinco leyes de la UE en alemán; el rendimiento fuera de ese conjunto no está garantizado.
- Sesgo de datos sintéticos: las preguntas de entrenamiento y test las escribió el mismo modelo (Qwen3.8-27B, revisadas por Gemma 4 31B), por lo que con preguntas reales de usuarios el Recall puede ser inferior al reportado.
- Límite de contexto: 512 tokens, insuficiente para recuperar pasajes largos o artículos completos; requiere trocear en párrafos.
- Prefijos obligatorios: omitir `query: ` o `passage: ` degrada severamente el rendimiento silenciosamente.
- Una sola lengua: los tags declaran solo `de`; el modelo base es multilingüe pero el ajuste no se evaluó en otros idiomas.
- No es asesoramiento legal: el propio autor lo advierte explícitamente.
- Licencia MIT permisiva, sin restricción de uso comercial; los datos de entrenamiento provienen de EUR-Lex bajo CC BY 4.0, por lo que conviene revisar atribución si se redistribuyen derivados.
- Riesgo de alucinación: al ser un modelo de embeddings no genera texto, pero sí puede devolver párrafos incorrectos con alta confianza; se recomienda reranker o verificación posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UtkarshMidha/stichtag-e5-large
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large
- Código y aplicación en GitHub: https://github.com/UtkarshMidha/stichtag
- Vídeo demo: https://huggingface.co/UtkarshMidha/stichtag-app
- EUR-Lex (fuente de texto legal): https://eur-lex.europa.eu/
- Qwen3-Embedding-8B (referencia comparativa): https://huggingface.co/Qwen/Qwen3-Embedding-8B
