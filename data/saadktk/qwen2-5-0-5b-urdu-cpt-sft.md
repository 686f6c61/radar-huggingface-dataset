# Saadktk/qwen2.5-0.5b-urdu-cpt-sft

## Resumen

`Saadktk/qwen2.5-0.5b-urdu-cpt-sft` es un modelo compacto de 0,5B parámetros derivado de Qwen2.5-0.5B, adaptado al urdu mediante un proceso en dos fases: preentrenamiento continuo (CPT) con LoRA sobre 40M de tokens (75% urdu, 25% inglés de replay con FineWeb-Edu) y posterior ajuste de instrucciones (SFT) también con LoRA sobre un conjunto bilingüe urdu-inglés. Lo publica el usuario Saadktk como proyecto de semestre titulado "Building a Bilingual (Urdu–English) Compact Language Model via Continual Pre-Training and Instruction Tuning".

El problema que aborda es la escasez de modelos ligeros con competencia real en urdu: el Qwen2.5-0.5B original obtiene 1,32 sobre 5 en prompts en urdu según la evaluación LLM-as-a-Judge del autor, frente a 2,95 del modelo final con CPT+SFT. Es relevante para desarrolladores que necesitan un modelo desplegable en hardware muy limitado (GPU de consumo, CPU o móvil) con soporte razonable de urdu e inglés y licencia Apache 2.0.

Arquitectura transformer tipo Qwen2, 0,5B parámetros totales, contexto nativo del modelo base (32.768 tokens según la familia Qwen2.5), pesos en safetensors y formato de chat ChatML. Repo de 2,0 GB, 31 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (causal LM, decoder-only), adaptado con LoRA en CPT y SFT |
| Parametros totales | 0,5B (modelo base Qwen2.5-0.5B; el autor no publica recuento verificado del checkpoint final) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens |
| Tipos de cuantizacion | No disponible en la model card (pesos safetensors; cuantizaciones GGUF/AWQ/BnB no publicadas por el autor) |
| Idiomas soportados | Urdu (ur) e ingles (en), bilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer decoder-only con atención por grupos de consultas (GQA) y tokenizador BPE orientado a multilingüismo parcial. Sobre esa base, el autor aplica dos etapas con LoRA: primero preentrenamiento continuo con 40M de tokens en proporción 75% urdu / 25% inglés (replay con FineWeb-Edu para mitigar el olvido catastrófico), usando un corpus de urdu que incluye Wikipedia en urdu, CC-100 Urdu y noticias rastreadas por el propio autor (Assignment-1); después ajuste supervisado de instrucciones con un dataset bilingüe compuesto por urdu-instruct, Alpaca en urdu e inglés, Aya (urdu), Dolly y XL-Sum (ur/en).

El formato de conversación es ChatML con las etiquetas especiales `<|im_start|>` y `<|im_end|>`. No se documenta en la información disponible si hubo RLHF, DPO u otros métodos de alineación posteriores al SFT, ni los hiperparámetros concretos (rank de LoRA, tasa de aprendizaje, número de épocas). Tampoco se reporta decodificación especulativa ni técnicas de atención lineal; se trata de un ajuste estándar de SFT sobre un modelo denso pequeño.

## Capacidades

- Generación de texto bilingüe urdu-inglés con formato de chat ChatML.
- Instrucciones en lenguaje natural: el autor indica que el modelo responde en el mismo idioma que el usuario si se instruye así en el mensaje de sistema.
- Comprensión y generación en urdu, mejorada respecto al base mediante CPT y SFT (puntuación 2,95/5 en prompts en urdu frente a 1,32/5 del base).
- Capacidad de generación en inglés preservada parcialmente mediante el 25% de replay en CPT (3,43/5 frente a 3,57/5 del base).
- Razonamiento básico, matemáticas y código heredados de Qwen2.5-0.5B, aunque no se reportan benchmarks específicos para estas tareas.
- No se documentan capacidades de visión, audio, tool calling, function calling ni modo de razonamiento con etiquetas think.

## Casos de uso

- Atención al cliente en urdu en entornos con recursos mínimos: despliegue en una única GPU de consumo o incluso CPU para respuestas cortas sobre preguntas frecuentes, aprovechando la ventana heredada del modelo base y su licencia Apache 2.0.
- Clasificación y resumen de noticias en urdu: con XL-Sum (ur/en) en el SFT, el modelo está expuesto a tareas de resumen; útil para pipelines de agregación de noticias locales donde no se requiere una calidad de nivel estado del arte.
- Traducción asistida urdu-inglés en herramientas internas: el modelo produce texto en ambos idiomas y puede usarse como borrador de traducción humana revisada, dado su perfil bilingüe.
- Generación de datos sintéticos en urdu para entrenar modelos mayores o fine-tunes: un modelo pequeño con licencia permisiva sirve para crear pares instrucción-respuesta a gran escala y filtrar después con un juez más capable.
- Educación y prototipado en entornos académicos: útil para experimentos de CPT/SFT sobre lenguas de bajos recursos, replicando el pipeline (LoRA en dos fases con corpus pequeño) con coste computacional reducido.
- Asistente local en dispositivos con poca VRAM (inferencia en móvil o mini-PC): al ser un 0,5B denso, se presta a cuantización a 4 u 8 bits en herramientas de la familia llama.cpp/Ollama, aunque el autor no publica versiones cuantizadas.
- Chatbot bilingüe de demostración: la plantilla ChatML y el ejemplo de la model card permiten integrarlo rápidamente en aplicaciones de chat para evaluar la calidad en urdu antes de escalar a modelos mayores.

## Benchmarks y rendimiento

El autor publica una evaluación con LLM-as-a-Judge en escala 1–5, comparando modelos intermedios del proyecto:

| Modelo | Overall | Prompts en urdu | Prompts en inglés |
|---|---|---|---|
| base (Qwen2.5-0.5B) | 2,45 | 1,32 | 3,57 |
| instruct | 2,55 | 1,75 | 3,35 |
| sft_direct | 3,24 | 2,98 | 3,49 |
| cpt_sft (final) | 3,19 | 2,95 | 3,43 |

Observación: el modelo final `cpt_sft` obtiene una puntuación ligeramente inferior a `sft_direct` en overall (3,19 frente a 3,24), así que el CPT no supone una mejora medible frente al SFT directo con el juez empleado. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) ni el detalle del juez LLM utilizado ni el número de prompts evaluados.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: ~1 GB para pesos de un modelo de 0,5B parámetros (0,5B × 2 bytes) más KVs y overhead; en torno a 1,2–1,5 GB en la práctica. No es una cifra publicada por el autor.
- En cuantización 8 bits: aproximadamente 0,5–0,7 GB de pesos; en 4 bits: aproximadamente 0,3–0,4 GB. Cabe en prácticamente cualquier GPU de consumo.
- GPU recomendadas: ninguna en particular; funciona en RTX 3060 y superiores, con margen amplio en RTX 4090, A100 o H100, donde el único cuello de botella es el propio tamaño del modelo (poca paralelización útil por su tamaño).
- También desplegable en CPU: al ser 0,5B, la inferencia en CPU con cuantización es viable para generación de 256 tokens con latencias de segundos, aunque no se publican medidas.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` (ejemplo oficial en la model card), vLLM y TGI compatibles con arquitectura Qwen2, llama.cpp/Ollama mediante conversión y cuantización GGUF (no publicadas por el autor).
- Latencia y throughput estimados: no disponibles en la model card; no se han publicado cifras del proyecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Urdu (LLM-judge 1–5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen2.5-0.5B (base) | 0,5B | 32.768 | 1,32 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | No evaluado; el "instruct" del proyecto puntúa 1,75 y 2,55 overall | Apache 2.0 | Hugging Face |
| Saadktk/qwen2.5-0.5b-urdu-cpt-sft (este modelo) | 0,5B | No disponible (base: 32.768) | 2,95 | Apache 2.0 | Hugging Face |

No se dispone de comparaciones del autor con otros modelos ajustados al urdu (p. ej. de la familia Aya o Gemma) porque la model card no las incluye. Alternativas de mayor tamaño (varias decenas de miles de millones de parámetros) existen, pero no son comparables en el eje de hardware de consumo.

## Limitaciones y advertencias

- Con 0,5B parámetros, el autor advierte explícitamente de errores factuales (alucinaciones) y recomienda no usarlo para aplicaciones de alto riesgo.
- Cambios de código entre urdu e inglés (code-switching) ocasionales.
- Repeticiones en generaciones largas, especialmente en urdu, según la propia model card.
- El modelo con CPT no supera al SFT directo en la evaluación del autor (3,19 frente a 3,24 overall; 2,95 frente a 2,98 en urdu), por lo que la mejora del preentrenamiento continuo no está demostrada con los datos aportados.
- No se publica métrica del modelo final en inglés que supere al base (3,43 frente a 3,57), lo que sugiere cierta degradación del inglés tras el ajuste.
- Longitud y calidad del SFT limitadas; la evaluación es subjetiva (juez LLM) y sin prompts ni protocolo detallados.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluación rigurosa recomienda no desplegar en producción sin validación propia.
- No hay cuantizaciones oficiales publicadas (GGUF, AWQ, etc.), por lo que el usuario debe generarlas si quiere desplegar fuera de transformers.
- El proyecto tiene 31 descargas y 0 likes; no hay señales de mantenimiento continuado.
- Alcance del recuento de parámetros sin verificar por el autor: no se garantiza que el checkpoint final mantenga exactamente el tamaño del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Saadktk/qwen2.5-0.5b-urdu-cpt-sft
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Modelo Qwen2.5-0.5B-Instruct (referencia de la familia): https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- No se han encontrado en la búsqueda enlaces adicionales a paper, blog, repositorio de código o demo del proyecto más allá de la ficha del modelo en Hugging Face.
