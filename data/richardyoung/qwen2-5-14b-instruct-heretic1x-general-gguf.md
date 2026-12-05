# richardyoung/Qwen2.5-14B-Instruct-heretic1x-general-GGUF

## Resumen

Qwen2.5-14B-Instruct-heretic1x-general-GGUF es una cuantización en formato GGUF del modelo richardyoung/Qwen2.5-14B-Instruct-heretic1x-general, una variante "abliterated" (también etiquetada como "heretic" y "uncensored") del Qwen2.5-14B-Instruct de Alibaba. El autor, richardyoung, publica esta versión cuantizada para su uso con llama.cpp y Ollama, orientada a investigación sobre alineamiento y comportamiento de modelos sin las capas de rechazo habituales. El modelo conserva la arquitectura y el tamaño del Qwen2.5-14B-Instruct original, con 14.770.033.664 parámetros reales según los pesos en safetensors del modelo base.

La relevancia de esta ficha es doble: por un lado documenta un caso de "abliteration" aplicado a un modelo instructivo de 14B, una técnica que modifica direcciones de activación para eliminar respuestas de rechazo; por otro, muestra el flujo de publicación de cuantizaciones GGUF con imatrix para consumo en hardware de consumo. El repositorio está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo. La licencia declarada es Apache 2.0, heredada del Qwen2.5 original.

No se dispone de información sobre el proceso exacto de abliteration, la composición del dataset de ajuste ni resultados de benchmarks específicos de esta variante. Todo lo que sigue distingue explícitamente entre datos confirmados del repositorio y datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-14B-Instruct) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el Qwen2.5-14B-Instruct base soporta 32.768 tokens nativos, ampliables; no confirmado para esta variante) |
| Tipos de cuantizacion | GGUF (variantes concretas no detalladas en la informacion; el repo ocupa 24.7 GB, compatible con Q4_K_M, Q5_K_M, Q6_K y Q8_0 tipicos de llama.cpp) |
| Idiomas soportados | en (declarado en la model card; el base Qwen2.5 es multilingue, pero esta variante solo declara ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Herramientas compatibles | llama.cpp, Ollama, endpoints compatibles |
| Tecnica de cuantizacion | imatrix (declarado en tags) |
| Modelo base | richardyoung/Qwen2.5-14B-Instruct-heretic1x-general |
| Descargas | 151 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-14B-Instruct: un transformer decoder-only denso con atención por ventanas deslizantes combinada con atención completa, normalización RMSNorm, activación SwiGLU y embeddings de tokens compartidos con la cabeza de salida. El modelo base Qwen2.5-14B-Instruct fue entrenado por Alibaba con un corpus multilingüe de aproximadamente 18 billones de tokens y posteriormente ajustado con instrucciones y preferencias (SFT y DPO/RLHF según la documentación oficial de Qwen). Esta variante concreta parte de ese checkpoint y aplica una modificación de tipo "abliteration" (etiquetada "heretic1x"), que típicamente identifica y resta direcciones de activación asociadas a respuestas de rechazo, sin reentrenamiento completo.

El autor publica además una versión GGUF con cuantización asistida por imatrix, una técnica que calcula matrices de importancia a partir de datos de calibración para preservar mejor la calidad en cuantizaciones agresivas. No se dispone de información sobre el dataset de calibración, el número de tokens usado en la abliteration ni si hubo ajuste adicional tras la modificación. Tampoco se documenta la innovación técnica específica más allá de la etiqueta "heretic1x", que sugiere una iteración de un método previo del mismo autor.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del Qwen2.5-14B-Instruct.
- Razonamiento y matemáticas de nivel medio-alto, propio de un modelo de 14B.
- Generación de código en múltiples lenguajes, con soporte de instrucciones de formato.
- Respuestas sin las capas de rechazo habituales (comportamiento "uncensored"), lo que puede incluir contenido sensible si se solicita.
- Soporte de tool calling y function calling, heredado del modelo instructivo base (no confirmado explícitamente en esta variante).
- Capacidad multilingüe del base Qwen2.5 (chino, inglés y otros), aunque la model card solo declara inglés.
- No incluye visión, audio ni modo de razonamiento extendido (thinking mode); es un modelo puramente textual.

## Casos de uso

- Investigación sobre alineamiento y seguridad: permite estudiar cómo se comporta un modelo de 14B cuando se eliminan las direcciones de rechazo, comparando respuestas con el Qwen2.5-14B-Instruct original en el mismo conjunto de prompts.
- Evaluación de técnicas de abliteration: sirve como referencia para medir la degradación de capacidades (MMLU, HumanEval) tras la modificación, usando el checkpoint base como control.
- Generación de texto creativo sin restricciones: útil para escritura de ficción, guiones o narrativa que requiera temáticas que el modelo alineado rechazaría, con revisión humana posterior.
- Despliegue local en hardware de consumo: al estar en GGUF con imatrix, puede ejecutarse en llama.cpp u Ollama en una GPU de 16-24 GB con cuantizaciones Q4-Q5, ideal para prototipos offline.
- Experimentación con pipelines de agentes: su contexto y soporte de tool calling permiten probar flujos multi-paso en entornos controlados donde el filtrado de contenido no es un requisito.
- Análisis de sesgos y toxicidad: al ser un modelo "uncensored", es útil para generar corpus de prueba que estresen clasificadores de contenido y sistemas de moderación.
- Fine-tuning posterior: al estar bajo Apache 2.0 y en formato GGUF, puede servir como base para destilación o ajuste en dominios específicos, aunque para entrenamiento conviene partir del safetensors del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas con el Qwen2.5-14B-Instruct original. Cualquier cifra que se cite para esta variante debe obtenerse midiendo localmente, ya que la abliteration puede degradar capacidades de razonamiento y código de forma no trivial.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización GGUF típica):
  - Q4_K_M: ~9-10 GB
  - Q5_K_M: ~11-12 GB
  - Q6_K: ~13-14 GB
  - Q8_0: ~16-17 GB
  - FP16: ~29-30 GB (no recomendado en consumo)
- GPU recomendadas: RTX 4090 (24 GB) para Q6/Q8 con contexto largo; RTX 4080/4070 Ti Super (16 GB) para Q4/Q5; A100 40 GB o H100 para FP16 y serving concurrente.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con Q5-Q8, y en RTX 4060 Ti 16 GB con Q4.
- Opciones de despliegue: llama.cpp, Ollama, endpoints compatibles con la API de OpenAI (según tags), y servidores GGUF como llama-cpp-python o text-generation-webui. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones; para serving de alta concurrencia conviene convertir a safetensors.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia orientativa para un 14B en Q4 con llama.cpp en RTX 4090, cabría esperar decenas de tokens por segundo, pero no se confirma con datos del repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| richardyoung/Qwen2.5-14B-Instruct-heretic1x-general-GGUF | 14,77B | no disponible | Apache 2.0 | GGUF | Variante abliterated, gated, solo inglés declarado |
| Qwen/Qwen2.5-14B-Instruct | 14,77B | 32.768 nativos | Apache 2.0 | safetensors, GGUF | Modelo alineado original, multilingüe, benchmarks públicos |
| Qwen/Qwen2.5-14B-Instruct-GGUF | 14,77B | 32.768 nativos | Apache 2.0 | GGUF | Cuantización oficial, sin modificación de rechazo |
| Meta Llama 3.1 8B Instruct | 8,03B | 131.072 | Llama 3.1 Community | safetensors, GGUF | Menor tamaño, contexto mucho mayor, licencia con restricciones |

La comparación directa más útil es contra el Qwen2.5-14B-Instruct original: misma arquitectura y tamaño, pero con alineamiento intacto, benchmarks publicados y contexto documentado. Frente a Llama 3.1 8B, esta variante ofrece más parámetros pero menor contexto declarado y licencia más permisiva (Apache 2.0 frente a Llama Community).

## Limitaciones y advertencias

- Modelo "uncensored": puede generar contenido sensible, ofensivo o ilegal si se solicita; no es apto para producción orientada a usuarios finales sin moderación adicional.
- La abliteration puede degradar capacidades de razonamiento, matemáticas y código respecto al Qwen2.5-14B-Instruct original; no hay benchmarks que cuantifiquen esa pérdida.
- Riesgo elevado de alucinación, como en cualquier modelo de 14B, agravado por la falta de evaluación específica de esta variante.
- La model card solo declara inglés; el multilingüismo del base Qwen2.5 no está garantizado tras la modificación.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y el despliegue automatizado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado; la responsabilidad legal del contenido generado recae en el usuario.
- El repositorio tiene muy poca tracción (151 descargas, 0 likes) y fue creado en noviembre de 2026; no hay evidencia de comunidad ni de mantenimiento a largo plazo.
- Para entrenamiento o fine-tuning conviene usar el safetensors del modelo base, no el GGUF, ya que este último está pensado solo para inferencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/richardyoung/Qwen2.5-14B-Instruct-heretic1x-general-GGUF
- Modelo base (safetensors): https://huggingface.co/richardyoung/Qwen2.5-14B-Instruct-heretic1x-general
- Qwen2.5-14B-Instruct original: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Qwen2.5-14B-Instruct-GGUF oficial: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- Documentación de Qwen2.5: https://qwen.readthedocs.io
