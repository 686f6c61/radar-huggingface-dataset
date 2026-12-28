# turkishai/Kumru-2B-Base

## Resumen

Kumru-2B-Base es un modelo de lenguaje de 2.375 millones de parámetros entrenado desde cero para turco por VNGRS. Se publica como versión base (solo preentrenamiento, sin ajuste supervisado) y esta réplica en la cuenta `turkishai` conserva los pesos originales de `vngrs/Kumru-2B-Base` con una model card divulgativa en turco orientada a experimentos de continuación de texto.

El modelo emplea una arquitectura tipo Mistral (transformer decoder-only) con 8.192 tokens de contexto nativo y un tokenizador BPE propio de 50.176 entradas diseñado específicamente para turco, incluyendo plantilla de chat y soporte para código y matemáticas. Su relevancia radica en la eficiencia del tokenizador: según el autor, los modelos multilingües abiertos consumen entre un 38 % y un 98 % más de tokens para representar el mismo texto en turco, lo que afecta directamente a coste y velocidad en producción.

Se entrenó sobre 500 GB de corpus depurados y deduplicados, con 300.000 millones de tokens procesados, y se distribuye bajo licencia Apache 2.0. La versión instruct ajustada está disponible como `vngrs-ai/Kumru-2B`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Mistral |
| Parametros totales | 2.375.138.304 (2,38 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos; longitud efectiva estimada entre 1.128 y 1.618 tokens frente a modelos multilingües |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; admite cuantización estándar con herramientas externas) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers; tamaño del repo 4,8 GB) |

Otros datos de interés: vocabulario de 50.176 tokens (BPE con regex de pre-tokenización y plantilla de chat); pipeline `text-generation`; etiquetas de compatibilidad con Text Generation Inference y endpoints.

## Arquitectura y entrenamiento

Kumru-2B-Base es un transformer decoder-only con arquitectura Mistral, entrenado desde cero (no es un ajuste fino de otro modelo) sobre un corpus de 500 GB depurado y deduplicado, del que se procesaron 300.000 millones de tokens durante el preentrenamiento. El conjunto de datos declarado en la model card es `vngrs-ai/vngrs-web-corpus`.

El tokenizador es un BPE moderno con 50.176 entradas, regex de pre-tokenización y plantilla de chat, desarrollado de forma nativa para turco. Según las mediciones del autor, otros modelos abiertos necesitan entre un 38 % y un 98 % más de tokens para representar el mismo texto turco, pese a tener vocabularios mayores; esto se traduce en mayor capacidad efectiva dentro de los 8.192 tokens de ventana, además de menor coste y latencia por token.

La versión Base solo ha recibido preentrenamiento. La model card menciona un ajuste supervisado con 1 millón de ejemplos como parte del proyecto Kumru, pero ese ajuste corresponde a la variante instruct (`vngrs-ai/Kumru-2B`), no a esta versión base. No se detalla si hubo RLHF o DPO.

## Capacidades

- Generación y continuación de texto en turco, con coherencia local y preservación de detalles del prefijo (la model card propone como prueba la continuación de recetas).
- Capacidad de modelado de lenguaje base: no está ajustado para seguir instrucciones ni para conversación multiturno real, aunque incluye plantilla de chat en el tokenizador.
- Soporte declarado en el tokenizador para código y matemáticas (tokenizador "for Turkish, supporting code, math and chat template"); no se documenta una evaluación específica de código o matemáticas.
- Modelado de estructuras sacadas de contexto: al ser un modelo base, puede usarse para extracción/etiquetado por continuación (few-shot prompting con prefijo).
- Sin capacidades de visión, audio, tool calling, agentes ni modo de razonamiento explícito documentadas.
- Multilingüismo limitado al turco: los idiomas declarados son solo `tr`; no hay garantías de calidad en castellano u otros idiomas.

## Casos de uso

- Generación de datos sintéticos en turco: dado que es un modelo base, sirve para producir continuaciones de texto o pares de completado para aumentar corpus de entrenamiento turco, con filtrado posterior.
- Prototipado de asistentes en turco: partiendo de prompts con formato de chat, puede usarse como基线 para evaluar la calidad de la tokenización y del modelado antes de pasar a la versión instruct.
- Autocompletado de textos cortos y redacción asistida en turco: 2,38 B de parámetros permiten desplegarlo en una GPU media y ofrecer sugerencias de continuación con latencia baja.
- Puntuación de perplejidad para evaluación y filtrado de corpus turcos: al estar entrenado nativamente en turco, es útil como modelo de referencia para medir la calidad de conjuntos de datos propios.
- Experimento de eficiencia de tokenización: su tokenizador permite comparar coste en tokens y velocidad frente a modelos multilingües en tareas turcas concretas (por ejemplo, resúmenes y corrección gramatical, tareas donde el autor reporta buen rendimiento).
- Base para ajuste fino específico de dominio (recetas, noticias, atención al cliente): al ser base y con licencia Apache 2.0, se puede adaptar con SFT a corpus propios sin restricciones comerciales.
- Investigación académica sobre modelos nativos de idiomas de recursos medios: contexto de 8.192 tokens y un tokenizador especializado facilitan estudios de escalado y comparación de representación.

## Benchmarks y rendimiento

La model card indica que Kumru-7B y Kumru-2B se evalúan en el benchmark Cetvel y afirma que Kumru supera a modelos considerablemente más grandes como LLaMA-3.3-70B, Gemma-3-27B, Qwen-2-72B y Aya-32B, destacando en corrección de errores gramaticales y resumen de textos en turco. Sin embargo, las figuras están publicadas como imágenes y no se ofrecen cifras numéricas en la información disponible.

| Benchmark | Resultado | Comparativa |
|---|---|---|
| Cetvel | No disponible (solo gráfico en la model card) | El autor afirma superioridad sobre LLaMA-3.3-70B, Gemma-3-27B, Qwen-2-72B y Aya-32B, sin cifras |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en FP16/BF16: aproximadamente 4,8 GB de pesos, por lo que se recomienda alrededor de 6-8 GB de VRAM teniendo en cuenta buffer de clave-valor para 8.192 tokens.
- En cuantización de 8 bits: aproximadamente 2,5-3 GB; en 4 bits: aproximadamente 1,5-2 GB (estimación estándar; no se publican cifras del autor).
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070/4080 y RTX 4090 en FP16; para lotes grandes o throughput alto, A10G, L4, A100 o H100.
- Despliegue: compatible con `transformers` (ejemplo de uso aportado en la model card) y con Text Generation Inference (etiqueta `text-generation-inference` en el Hub). No se documenta compatibilidad explícita con llama.cpp, Ollama ni vLLM, aunque los safetensors permiten conversión con herramientas estándar.
- Latencia y throughput: no disponibles (no hay mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque de idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kumru-2B-Base | 2,38 B | 8.192 tokens | Turco nativo, tokenizador propio de 50.176 | Apache 2.0 | Hugging Face (`vngrs-ai/Kumru-2B-Base`, réplica `turkishai/Kumru-2B-Base`) |
| Kumru-2B (instruct) | 2,38 B | 8.192 tokens | Turco nativo, ajuste supervisado | Apache 2.0 | Hugging Face (`vngrs-ai/Kumru-2B`) |
| LLaMA-3.3-70B | 70 B | No disponible en la ficha | Multilingüe generalista | Licencia de comunidad LLaMA | Meta / Hugging Face |
| Gemma-3-27B | 27 B | No disponible en la ficha | Multilingüe generalista | Términos de uso de Gemma | Google / Hugging Face |
| Qwen-2-72B | 72 B | No disponible en la ficha | Multilingüe generalista | Qwen (según variante) | Alibaba / Hugging Face |

La comparativa de rendimiento en turco procede únicamente de la afirmación del autor sobre Cetvel; no hay cifras verificables en la información disponible.

## Limitaciones y advertencias

- Es una versión base: no sigue instrucciones ni mantiene conversaciones multiturno de forma fiable sin ajuste previo (SFT o prompt engineering específico).
- Riesgo de alucinación propio de un modelo de 2,38 B: falta de anclaje factual esperable, especialmente en preguntas de conocimiento y generación larga.
- Longitud de contexto efectiva estimada entre 1.128 y 1.618 tokens según el autor, muy por debajo de los 8.192 nativos declarados.
- Soporte limitado a turco: no hay evaluación ni garantías de calidad en castellano u otros idiomas.
- Sesgos no documentados: la model card no describe análisis de sesgos ni de seguridad.
- Requiere ajuste de generación (repetition_penalty y no_repeat_ngram_size en el ejemplo oficial) para evitar repeticiones; esto indica tendencia a bucles en decodificación por defecto.
- Licencia Apache 2.0 sin restricciones adicionales de uso comercial; conviene conservar la atribución al trabajo original de VNGRS, tal como pide la model card de la réplica.
- Réplica de terceros: `turkishai/Kumru-2B-Base` conserva los pesos originales, pero para citas y soporte conviene referenciar `vngrs-ai/Kumru-2B-Base` (revisión 55711ea224e4bf5d4e11a4baf79130ae73785ece).
- Bajo uso observado (47 descargas, 0 likes en el repositorio de la réplica) y actualización reciente (diciembre de 2026): ecosistema y documentación aún limitados.

## Enlaces

- Repositorio de la réplica: https://huggingface.co/turkishai/Kumru-2B-Base
- Modelo original (base): https://huggingface.co/vngrs/Kumru-2B-Base
- Revisión concreta de los pesos originales: https://huggingface.co/vngrs/Kumru-2B-Base/tree/55711ea224e4bf5d4e11a4baf79130ae73785ece
- Modelo instruct: https://huggingface.co/vngrs-ai/Kumru-2B
- Dataset de preentrenamiento: https://huggingface.co/datasets/vngrs-ai/vngrs-web-corpus
- Dataset de recetas (ejemplo de la model card): https://huggingface.co/datasets/Ethosoft/Turkish-Recipe-Corpus
- Tarjeta de experimentos de la réplica: https://turkishai-blog.static.hf.space/kartlar/kumru-2b-base.html
- Entrada de blog de Turkish AI: https://turkishai-blog.static.hf.space/posts/turkish-ai-topluluk.html
- Listado de modelos de Turkish AI: https://turkishai-blog.static.hf.space/modeller.html
- Demo del modelo 7B: https://kumru.ai/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Cita oficial: Turker, Meliksah; Ari, Erdi; Han, Aydin (2025). Kumru. https://huggingface.co/vngrs-ai/Kumru-2B-Base
