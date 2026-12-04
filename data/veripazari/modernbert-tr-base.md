# veripazari/modernbert-tr-base

## Resumen

ModernBERT-TR es un encoder de tipo masked language model (MLM) especializado en turco, desarrollado originalmente por el equipo ytu-ce-cosmos y reempaquetado por VeriPazarı. Se basa en la arquitectura ModernBERT, que combina atención global y local alternada, y cuenta con 149,4 millones de parámetros con una ventana de contexto de 8.192 tokens, muy superior a los 512 tokens típicos de los encoders BERT clásicos. Resuelve tareas de comprensión del lenguaje (clasificación, inferencia de pares, recuperación de información, aceptabilidad lingüística) sobre texto en turco, un idioma con relativamente pocos recursos en el ecosistema open source.

El modelo se preentrenó desde inicialización aleatoria sobre aproximadamente 320.000 millones de tokens en varias fases, con una mezcla predominantemente turca (81,4 %), complementada con inglés, código y textos paralelos, y una extensión posterior de contexto a 8.192 tokens con documentos largos, jurídicos y PDF en turco. Su relevancia actual radica en que ofrece una alternativa moderna y de contexto largo a BERTurk, TabiBERT o mmBERT para pipelines de NLP en turco, con licencia Apache-2.0 permisiva para uso comercial.

La ficha se basa exclusivamente en la información publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención global y local alternada) |
| Parametros totales | 149.378.392 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors y ONNX; no se documentan cuantizaciones GGUF/int8) |
| Idiomas soportados | Turco (tr); entrenamiento con mezcla de turco, inglés, código y texto paralelo |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Capas | 22 |
| Ancho oculto | 768 |
| Cabezas de atención | 12 |
| Ancho feed-forward GLU | 1.152 |
| Tokenizer | WordPiece con distinción de mayúsculas, 50.008 tokens |
| Tarea | fill-mask (masked language modeling) |
| Tamano del repo | 2,2 GB |

## Arquitectura y entrenamiento

ModernBERT-TR sigue la arquitectura ModernBERT, un encoder transformer que alterna capas de atención global y local para reducir el coste computacional en secuencias largas, con feed-forward de tipo GLU de ancho 1.152 y 22 capas de 768 dimensiones. El tokenizer es un WordPiece sensible a mayúsculas con 50.008 tokens. El preentrenamiento se realizó desde inicialización aleatoria con secuencias empaquetadas, enmascaramiento dinámico, precisión BF16 y el optimizador StableAdamW, con un tamano de lote efectivo de 1,05 millones de tokens.

El entrenamiento se estructuró en fases: una fase base de 200.000 millones de tokens a longitud 1.024 con calentamiento de 6.000 millones de tokens hasta una tasa de 5e-4, seguida de una continuación de 20.000 millones de tokens con decaimiento a cero y una continuación de baja tasa (1e-4) de 100.000 millones de tokens. Posteriormente se realizó una extensión de contexto de 50.000 millones de tokens a longitud 8.192 con tasa constante de 2e-4 y un decaimiento terminal de 20.000 millones de tokens. La mezcla de la fase 1k es aproximadamente 81,4 % turco, 8,5 % inglés, 10,0 % código y 0,1 % texto paralelo; la mezcla de 8k anade fuentes de PDF, documentos jurídicos y textos largos en turco. La revisión `main` combina al 50 % el "soup" decaído de 1k y el decaimiento terminal de 8k. No se documenta RLHF ni DPO (es un modelo encoder, no generativo).

## Capacidades

- Enmascaramiento y relleno de huecos (fill-mask) sobre texto en turco.
- Extracción de representaciones contextuales para clasificación de secuencias y etiquetado de tokens.
- Inferencia de pares de frases (pairwise inference) y tareas de similitud semántica.
- Recuperación de información (retrieval) mediante embeddings de encoder congelado.
- Evaluación de aceptabilidad lingüística en turco.
- Procesamiento de contexto largo de hasta 8.192 tokens, apto para documentos extensos.
- No soporta tool calling, function calling ni razonamiento multi-paso de agentes: es un encoder MLM, no un modelo generativo.
- Capacidades multilingües limitadas: el idioma objetivo es el turco; el inglés y el código aparecen solo como parte de la mezcla de entrenamiento.

## Casos de uso

- Clasificación de documentos jurídicos en turco: el modelo puede ajustarse finamente para categorizar contratos o sentencias aprovechando su ventana de 8.192 tokens, que permite procesar documentos completos sin truncar.
- Búsqueda semántica y recuperación en corpus turcos: usando el encoder congelado se generan embeddings para un motor de búsqueda interna sobre artículos, FAQ o bases de conocimiento en turco.
- Moderación de contenido y filtrado de spam: ajuste fino sobre pares de frases para detectar mensajes tóxicos o duplicados en foros y plataformas turcas.
- Análisis de sentimiento en reseñas de producto: clasificación de secuencias sobre opiniones largas en turco, con la ventaja de contexto extendido para reseñas detalladas.
- Extracción de información de PDF y documentos largos: el modelo se entrenó con fuentes de PDF y textos jurídicos largos, por lo que es adecuado para tareas de etiquetado de entidades o segmentación en documentos extensos.
- Relleno asistido en herramientas de escritura: uso directo de fill-mask para sugerir palabras en correctores o editores de texto en turco.
- Evaluación de calidad lingüística: detección de frases agramaticales o poco naturales como parte de pipelines de control de calidad de contenido.

## Benchmarks y rendimiento

La model card reporta evaluaciones sobre 28 tareas de TabiBench, el protocolo fijo de cinco semillas de TrGLUE y probing lineal con encoder congelado mediante encoder-fast-eval. Se indica que ModernBERT-TR lidera la evaluación de encoder congelado y queda segundo en TabiBench y TrGLUE frente a TabiBERT, BERTurk y mmBERT. Sin embargo, no se proporcionan cifras numéricas concretas en la información disponible.

| Benchmark | Resultado | Comparativa |
|---|---|---|
| TabiBench (28 tareas) | Segundo puesto (sin cifras) | Por detrás de TabiBERT; por delante de BERTurk y mmBERT |
| TrGLUE (5 semillas) | Segundo puesto (sin cifras) | Por detrás de TabiBERT; por delante de BERTurk y mmBERT |
| Encoder congelado (fast-eval) | Primer puesto (sin cifras) | Por delante de TabiBERT, BERTurk y mmBERT |

No se han publicado cifras numéricas de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 300 MB para los pesos (149,4 M parámetros), más overhead de activaciones y tokenizer; en la práctica cabe en cualquier GPU consumer con 4 GB o más.
- En FP32: alrededor de 600 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente; para lotes grandes o contexto de 8.192 tokens se recomienda al menos 8-16 GB de VRAM.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con 4 GB o más.
- Opciones de despliegue: transformers (pipeline fill-mask), ONNX Runtime (el repo incluye ONNX), y servidores de inferencia compatibles con transformers; no se documenta soporte específico para vLLM, llama.cpp ni Ollama (son orientados a modelos generativos).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModernBERT-TR | 149,4 M | 8.192 | Lidera encoder congelado; 2.º en TabiBench y TrGLUE | Apache-2.0 | Hugging Face |
| TabiBERT | no disponible | no disponible | 1.º en TabiBench y TrGLUE según la model card | no disponible | Hugging Face |
| BERTurk | no disponible | no disponible (típicamente 512) | Por detrás de ModernBERT-TR en las tres evaluaciones | no disponible | Hugging Face |
| mmBERT | no disponible | no disponible | Por detrás de ModernBERT-TR en las tres evaluaciones | no disponible | Hugging Face |

Los datos de parámetros, contexto y licencia de los modelos comparables no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Es un encoder MLM, no un modelo generativo: no puede usarse para chat, generación libre de texto ni razonamiento multi-paso.
- El idioma objetivo es exclusivamente el turco; su rendimiento en otros idiomas no está garantizado.
- Riesgo de sesgos presente en los corpus de entrenamiento (turco, inglés, código y textos paralelos), no cuantificado en la model card.
- Riesgo de alucinación limitado al ser un encoder, pero las predicciones de fill-mask pueden ser incorrectas o reflejar sesgos del corpus.
- La ventana de 8.192 tokens es amplia para un encoder, pero el rendimiento en los extremos del contexto no está documentado con cifras.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento para cumplir con normativas de derechos de autor.
- El repositorio es un reempaquetado de VeriPazarı del modelo original de ytu-ce-cosmos; conviene contrastar con la fuente original para actualizaciones.
- No se documentan cuantizaciones GGUF ni formatos optimizados para CPU, lo que puede limitar el despliegue en entornos sin GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veripazari/modernbert-tr-base
- Modelo original: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base
- Blog de lanzamiento: https://cosmos-ytu.github.io/modernbert-tr/
- Colección de modelos: https://huggingface.co/collections/ytu-ce-cosmos/modernbert-tr
- Paper de ModernBERT: https://arxiv.org/abs/2412.13663
- Paper de TabiBench: https://arxiv.org/abs/2512.23065
- Paper de TrGLUE: https://arxiv.org/abs/2512.22100
- Repositorio encoder-fast-eval: https://github.com/mrbesher/encoder-fast-eval
- Plataforma VeriPazarı: https://veripazari.com.tr
