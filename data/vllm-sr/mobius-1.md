# vllm-sr/mobius-1

## Resumen

MOBIUS-1 es el primer modelo de la familia MOBIUS 1.0, descrita por su autor (vllm-sr) como modelos de decisión abiertos ("open foundation decision models"). Se trata de un modelo multimodal con unos 28,4B de parámetros (26,51B en el lenguaje, torre de visión y adaptador, más un readout de 1,7M en lugar de la cabeza LM) que no genera texto: lee una entrada (texto, JSON, imagen, vídeo o PDF) y responde a hasta 4.096 preguntas sobre ella, devolviendo la opción elegida y su probabilidad calibrada. El pipeline declarado en Hugging Face es `zero-shot-classification`, con tags adicionales de detección de objetos, extracción de información, PII, detección de alucinaciones y seguridad de contenido.

La propuesta relevante es doble: por un lado, sustituye la generación autoregresiva por un "readout" de decisión con probabilidades calibradas (el autor declara un ECE de 0,03 en una mitad reservada de su suite pública); por otro, ofrece una arquitectura extensible donde nuevas capacidades (Extract, Span, Verify, Relation, Box, Track) se enchufan al núcleo congelado sin alterar las respuestas del núcleo. Según la model card, obtiene 74,02 ± 0,48 en el Jev Decision Index (edición 0.3) y un 95,14% (1.019 de 1.071) en Decision Bench bench-v4.

Su relevancia práctica está en los casos donde hace falta una señal de decisión limpia y barata en vez de texto libre: enrutado de modelos, guardrails, evaluación automática, grounding para RAG, extracción documental o etiquetado a escala. La licencia Apache-2.0 y la disponibilidad de variantes FP8 e INT4 lo hacen desplegable en producción sin las restricciones típicas de los modelos de frontera cerrados, aunque conviene tener presente que el ecosistema de la familia es reciente y muy joven.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse_glimmer` (transformers), con torre de visión, adaptador multimodal y readout de 1,7M en lugar de cabeza LM; núcleo congelado más extensiones enchufables |
| Parametros totales | ~28,4B (26,51B de lenguaje + torre de visión y adaptador + readout); nombrado "30B" por su base. Cada extensión añade ~0,1B (relación ~0,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 posiciones para la entrada y la pregunta más larga |
| Tipos de cuantizacion | BF16 (este repo), FP8, INT4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 60,8 GB); requiere `custom_code` |

Otros datos de la model card: hasta 4.096 preguntas por petición con el runtime vLLM-SR (hasta 128 por llamada a `model.decide()`), imágenes de hasta 1,6 megapíxeles y hasta 64 por petición, vídeos de hasta 10 minutos y PDFs de hasta 50 páginas.

## Arquitectura y entrenamiento

La model card identifica la arquitectura con el identificador `muse_glimmer` en transformers. El diseño es multimodal: un modelo de lenguaje de 26,51B de parámetros se combina con una torre de visión y su adaptador, y la cabeza generativa habitual se sustituye por un readout de decisión de 1,7M de parámetros que emite distribuciones sobre las opciones, niveles o etiquetas que el usuario describe. El núcleo responde a tres tipos de pregunta (Choice con hasta 255 opciones, Yes/No, Score con hasta 10 niveles) y las extensiones se evalúan en una segunda pasada: Extract, Span, Verify, Relation (96 tipos de relación), Box y Track.

Los datos de entrenamiento no se detallan en la información disponible: no se indica número de tokens, composición del dataset ni si hubo RLHF o DPO. Tampoco se describen innovaciones de decodificación especulativa. La innovación declarada es el propio esquema de decisión: sin generación de texto, sin plantillas de prompt obligatorias y sin parseo de salida, con probabilidades calibradas y extensibilidad mediante adaptadores y cabezas que no modifican las respuestas del núcleo. Los resultados de evaluación que cita el autor son sus propias métricas (Jev Decision Index y Decision Bench), no benchmarks estándar de terceros.

## Capacidades

- Decisión cero-shot sobre texto y JSON: Choice (hasta 255 opciones), Yes/No y Score (hasta 10 niveles), con probabilidad por opción y nivel esperado.
- Entrada multimodal: imágenes, vídeos de hasta 10 minutos, PDFs de hasta 50 páginas (las páginas se leen como imagen junto con su capa de texto), hasta 64 imágenes por petición de 1,6 MP.
- Batching masivo de preguntas: hasta 4.096 preguntas en una sola lectura con el runtime vLLM-SR (1.024 respuestas en 2,7 s sobre una GPU AMD Instinct).
- Extracción de campos normalizados (texto, número o fecha) con posición y probabilidad (extensión Extract).
- Etiquetado de spans para las etiquetas indicadas (extensión Span).
- Verificación de respuestas frente a su fuente, devolviendo los fragmentos no respaldados (extensión Verify).
- Clasificación de relaciones entre dos entidades, con 96 tipos de relación (extensión Relation).
- Detección de objetos por descripción en imagen o página de PDF (Box) y seguimiento en vídeo (Track).
- Capacidades declaradas en los tags: detección de PII, detección de alucinaciones, seguridad de contenido, clasificación cero-shot y extracción de información.
- Sin modo de razonamiento explícito, sin generación de texto libre y sin capacidades de audio mencionadas.

## Casos de uso

- Enrutado de modelos y prompts (model routing): usar Choice para decidir a qué modelo o experto enviar cada consulta; al devolver la probabilidad de cada opción, el router puede fijar umbrales de confianza en lugar de depender de un clasificador entrenado aparte.
- Guardrails de contenido y moderación: Yes/No y Score sobre texto o imagen en una sola lectura, con probabilidad calibrada, para bloquear o escalar casos con umbrales ajustables.
- Evaluación automática y señales de recompensa: Verify comprueba si una respuesta está respaldada por su fuente y señala los fragmentos no soportados; útil en pipelines de evaluación de RAG y en entrenamiento con reward models.
- Grounding de RAG: verificar cada frase de la respuesta generada contra los documentos recuperados y marcar las alucinaciones antes de mostrar la salida al usuario.
- Extracción documental: Extract y Span sobre PDFs (hasta 50 páginas) para obtener fechas, importes, campos de formulario y menciones etiquetadas con probabilidad, sin parseo de JSON ni plantillas.
- Privacidad y cumplimiento: mix de detección de PII (tags declarados) y Yes/No para clasificar documentos por régimen de cumplimiento, en lotes de hasta 4.096 preguntas.
- Grafos de conocimiento: Relation asigna uno de 96 tipos de relación entre entidades en corpus de texto o PDF, con probabilidad por relación, para construir o validar un grafo.
- Visión y vídeo: Box localiza objetos descritos en imágenes y páginas de PDF; Track los sigue cuadro a cuadro en vídeos de hasta 10 minutos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Jev Decision Index (suite pública, edición 0.3) | 74,02 ± 0,48 | Medición del autor sobre una mitad reservada |
| Decision Bench bench-v4 | 95,14% (1.019 de 1.071) | Medido con el harness propio de Decision Bench a través de la API pública |
| Calibración (ECE) | 0,03 | Mitad reservada de la suite pública |
| Velocidad | 1.024 respuestas en 2,7 s | Una GPU AMD Instinct, 4.096 preguntas por lectura |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El tamaño del repo es de 60,8 GB en BF16, coherente con los ~28,4B de parámetros; no se debe inferir VRAM del recuento de parámetros sin verificar que aparece en los campos del repo.
- Opciones publicadas por el autor: BF16 (este repo), FP8 (`vllm-sr/mobius-1-FP8`) e INT4 (`vllm-sr/mobius-1-INT4`). Al ser variantes oficiales, FP8 e INT4 son la vía natural para reducir memoria.
- GPU recomendadas: no disponible. El único dato de hardware del autor es una GPU AMD Instinct para el batching de 1.024 respuestas en 2,7 s.
- ¿Cabe en GPU de consumo? no disponible; depende de la cuantización elegida y no hay cifras publicadas.
- Despliegue: librería transformers con `custom_code`, runtime vLLM-SR (necesario para pasar de 128 a 4.096 preguntas por petición) y API pública gratuita en app.vllm-sr.ai. No se indica soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.024 respuestas en 2,7 s por lectura en una GPU AMD Instinct, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOBIUS-1 (vllm-sr) | ~28,4B totales | 65.536 | Modelo de decisión multimodal sin generación, con extensiones | Apache-2.0 | HF, cuantizaciones BF16/FP8/INT4, API pública |
| Modelos VLM generativos de tamaño similar (p. ej. familias Qwen2.5-VL y similares) | ~30B | 32K–128K según variante | Generación autoregresiva multimodal, requiere parseo de salida | Apache-2.0 en la mayoría de variantes | HF, cuantizaciones GGUF/AWQ/GPTQ |
| Clasificadores cero-shot tipo NLI (p. ej. DeBERTa-MNLI) | ~0,1–0,4B | 512–1K | Clasificación texto-texto, sin multimodalidad | MIT/Apache-2.0 | HF, muy ligeros |

No hay datos de rendimiento comparativo con estos modelos en la información disponible. La diferencia funcional es que MOBIUS-1 no genera texto: devuelve directamente probabilidades sobre opciones o etiquetas, lo que evita el parseo de salida y la deriva de formato, a cambio de no servir para tareas de generación libre ni de conversación abierta.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, resúmenes ni conversaciones; las tareas de generación requieren otro modelo junto al que MOBIUS-1 actuaría como evaluador o router.
- Sesgos conocidos: no disponibles. No se publica análisis de sesgo por idioma, género ni dominio.
- Riesgo de alucinación: aunque el propio modelo incluye detección de alucinaciones y la extensión Verify, cualquier salida con etiqueta o extracción debe tratarse como probabilística; las probabilidades no garantizan corrección.
- Idiomas: la model card no declara idiomas soportados; no hay información sobre calidad multilingüe.
- Restricciones de licencia: Apache-2.0, sin restricciones de uso comercial, pero con obligación de mantener avisos de licencia; el código personalizado (`custom_code`) y las extensiones conviene revisarlo antes de producción.
- Límites de entrada: 65.536 posiciones de contexto, PDFs de hasta 50 páginas, vídeos de hasta 10 minutos, imágenes de hasta 1,6 MP y 64 imágenes por petición. Preguntas por encima de 128 requieren el runtime vLLM-SR.
- Ecosistema joven: la familia MOBIUS 1.0 tiene pocos días de vida (repo creado el 22 de diciembre de 2026), sin ecosistema probado de cuantizaciones comunitarias ni soporte confirmado en llama.cpp u Ollama.
- Los benchmarks citados son del autor o de suites propias (Jev Decision Index, Decision Bench); no hay resultados independientes estándar.

## Enlaces

- [Hugging Face: vllm-sr/mobius-1](https://huggingface.co/vllm-sr/mobius-1)
- [Variante FP8](https://huggingface.co/vllm-sr/mobius-1-FP8)
- [Variante INT4](https://huggingface.co/vllm-sr/mobius-1-INT4)
- [Space demo](https://huggingface.co/spaces/vllm-sr/mobius-1)
- [Colección MOBIUS 1.0](https://huggingface.co/collections/vllm-sr/mobius-10-6b29e646abb22c91a84a0556)
- [vLLM Semantic Router](https://vllm-sr.ai/)
- [API pública gratuita](https://app.vllm-sr.ai)
