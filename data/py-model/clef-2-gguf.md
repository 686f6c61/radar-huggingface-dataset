# py-model/clef-2-GGUF

## Resumen

Clef 2 GGUF es la conversion a formato GGUF, realizada por PyModel, del modelo Cloudflare/clef-2. Se trata de un modelo de decision multimodal (pipeline `image-text-to-text`) construido sobre el backbone Qwen4-35B-A3B con una cabeza de decision conjunta (joint decision head). En lugar de generar texto conversacional, el modelo puntua en una sola pasada las respuestas candidatas a un conjunto de preguntas sobre texto, JSON e imagenes, devolviendo probabilidades a traves de la Decisions API de Verdict.

El modelo cuenta con 55.627.241.604 parametros totales en los metadatos del Hub y una arquitectura de mezcla de expertos (MoE) heredada de Qwen4-35B-A3B. Su relevancia actual radica en que ofrece una alternativa especializada a los LLM generativos para tareas de clasificacion y evaluacion estructurada: en vez de pedir al modelo que "responda", se le pide que asigne probabilidades a opciones predefinidas, lo que reduce la variabilidad de la salida y facilita la integracion en pipelines de decision automatizados.

La distribucion esta pensada exclusivamente para Apple silicon (macOS 14+) mediante la aplicacion Verdict 0.17.0 o superior, que incluye un `llama-server` parcheado. Las builds estandar de `llama.cpp` no incorporan los parches necesarios para Clef 2, por lo que el modelo no es ejecutable con el runtime generico sin modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza de decision conjunta (joint decision head), backbone Qwen4-35B-A3B |
| Parametros totales | 55.627.241.604 |
| Parametros activos | no disponible (el backbone se denomina Qwen4-35B-A3B, pero no se detalla el numero exacto de parametros activos) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa un batch de 32.768 tokens) |
| Tipos de cuantizacion | Q4_K_M (expertos enrutados), IQ4_NL (tabla PLE), Q8_0 (expertos compartidos, atencion y embeddings), BF16 (cabeza de decision y proyector de vision); variante experimental IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + proyector de vision GGUF separado (mmproj) |

## Arquitectura y entrenamiento

Clef 2 se basa en el backbone Qwen4-35B-A3B, un modelo de mezcla de expertos, al que Cloudflare anade una cabeza de decision conjunta que evalua simultaneamente todas las preguntas planteadas en una unica pasada. El modelo no genera texto libre: produce probabilidades para las respuestas permitidas de cada pregunta, lo que lo convierte en un "decision model" orientado a clasificacion y evaluacion estructurada. La conversion de PyModel mantiene la cabeza de decision y el proyector de vision en BF16, cuantiza los expertos enrutados a Q4_K_M, la tabla PLE (per-layer token embedding, de 11 GB y carga perezosa) a IQ4_NL, y deja los expertos compartidos, la atencion y los embeddings de tokens en Q8_0.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales mas alla de la propia cabeza de decision conjunta y del uso de una tabla PLE con carga perezosa para reducir el consumo de memoria en el despliegue.

## Capacidades

- Evaluacion conjunta de multiples preguntas en una sola pasada, devolviendo probabilidades por respuesta candidata.
- Procesamiento multimodal: texto, JSON e imagenes mediante el proyector de vision incluido (mmproj-clef-2-BF16.gguf).
- Clasificacion y tareas de decision estructurada (tipos de pregunta como `noul`, segun el ejemplo de la model card).
- Soporte de entrada en JSON para preguntas y estado de la conversacion.
- No genera chat completions: el modelo esta disenado para la Decisions API de Verdict.
- Capacidades multilingues: no disponible.
- Tool calling, agentes y razonamiento multi-paso: no disponible (no es el proposito del modelo).

## Casos de uso

- Clasificacion de incidencias de soporte: el modelo puede evaluar un texto de queja o ticket y devolver la probabilidad de que exista un defecto de producto, como muestra el ejemplo de la model card (probabilidad aproximada de 0.93 en la prueba con Q4_K_M).
- Moderacion de contenido estructurado: dado un JSON con campos de un envio, el modelo puntua en una pasada si cumple una serie de criterios definidos como preguntas, lo que simplifica pipelines de validacion.
- Revision documental con imagenes: al incluir proyector de vision, puede evaluar documentos escaneados o capturas y responder preguntas de verificacion sobre ellos.
- Enrutamiento de decisiones en aplicaciones locales: en un entorno Apple silicon, Verdict expone un servidor local (puerto 8012 por defecto) que permite integrar el modelo en flujos de decision sin depender de la nube.
- Evaluacion de respuestas candidatas: util para seleccionar entre varias respuestas generadas por otro modelo, asignando probabilidades a cada opcion.
- Analisis de calidad de datos: puntuar registros de un dataset respecto a criterios predefinidos (por ejemplo, si contienen informacion sensible) mediante preguntas conjuntas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mediciones de latencia y huella de memoria en un Apple M5 Max (128 GB de memoria unificada) con el `llama-server` de Verdict, 40 capas, un slot y un batch de 32.768 tokens, pero los valores concretos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada: al menos 36 GB de memoria unificada para la variante Q4_K_M con vision (48 GB recomendados); 34 GB de espacio libre en disco para los dos archivos (Q4_K_M de 33,08 GB y proyector de vision de 0,90 GB).
- Variante experimental IQ1_M: 22,04 GB de pesos, solo para texto y JSON.
- GPU recomendadas: Apple silicon con macOS 14+ (medido en Apple M5 Max con 128 GB). No se indica soporte para GPU NVIDIA, AMD ni otros aceleradores.
- Cabe en GPU de consumo: si, en equipos Apple silicon con memoria unificada suficiente (36-48 GB); no se documenta compatibilidad con GPUs de consumo tipo RTX.
- Opciones de despliegue: aplicacion Verdict 0.17.0 o superior (macOS 14+, Apple silicon) o el `llama-server` parcheado de Verdict compilado desde fuente. Las builds estandar de `llama.cpp` no son compatibles.
- Latencia y throughput: no disponible (la model card referencia una grafica de latencia y huella en M5 Max, pero sin cifras en el texto proporcionado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef 2 GGUF (este) | 55,6 B totales (MoE) | no disponible | Decision multimodal con probabilidades | Apache 2.0 | GGUF para Verdict en Apple silicon |
| Cloudflare/clef-2 | no disponible | no disponible | Modelo original de decision multimodal | Apache 2.0 | Pesos originales en Hugging Face |
| Decider Flash v1.3 GGUF | no disponible | no disponible | Modelo de decision para Verdict | no disponible | GGUF para Verdict (py-model) |
| Qwen4-35B-A3B | 35 B (A3B, MoE) | no disponible | LLM generativo base | no disponible | Pesos en Hugging Face |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo no genera chat completions; solo produce probabilidades a traves de la Decisions API de Verdict. No es adecuado para tareas generativas.
- Requiere Verdict 0.17.0 o superior y Apple silicon con macOS 14+; las builds estandar de `llama.cpp` no funcionan sin los parches de Verdict.
- El consumo de memoria es elevado: al menos 36 GB de memoria unificada (48 GB recomendados) para la variante Q4_K_M con vision.
- La variante IQ1_M es experimental y solo cubre texto y JSON, sin vision.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico; al tratarse de un modelo de probabilidades, el riesgo se traslada a la calibracion de las puntuaciones.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia del runtime Verdict y de Apple silicon limita el despliegue en infraestructura estandar.
- No hay datos publicados de benchmarks que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/py-model/clef-2-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Snapshot de pesos originales: https://huggingface.co/Cloudflare/clef-2/tree/0fe0dd34811ce7402715d7f37ea48ae3147394df
- Backbone Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos Q4_K_M: https://huggingface.co/py-model/clef-2-GGUF/blob/main/clef-2-Q4_K_M.gguf
- Proyector de vision: https://huggingface.co/py-model/clef-2-GGUF/blob/main/mmproj-clef-2-BF16.gguf
- Modelo relacionado (Decider Flash v1.3 GGUF): https://huggingface.co/py-model/pplx-decider-flash-v1.3-GGUF
- Descarga de Verdict para Mac: https://verdict.pymodel.com/download
- Web de Verdict: https://verdict.pymodel.com/
- Repositorio de Verdict en GitHub: https://github.com/PyModel/verdict
- Releases de Verdict: https://github.com/PyModel/verdict/releases/latest
- Release Verdict 0.17.0: https://github.com/PyModel/verdict/releases/tag/v0.17.0
- Referencia de Verdict: https://github.com/PyModel/verdict/blob/main/REFERENCE.md
