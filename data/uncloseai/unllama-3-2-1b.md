# uncloseai/unLlama-3.2-1B

## Resumen

unLlama-3.2-1B es una adaptación de profundidad recurrente (depth-recurrent) del modelo denso meta-llama/Llama-3.2-1B (16 capas), desarrollada por uncloseai. La propuesta consiste en reutilizar un bloque de dos capas (L07–L08) mediante pasadas recurrentes amortiguadas (alpha = 0.5, reentrada beta = 0.25), sin añadir ningún parámetro nuevo al modelo base. De este modo, cada pasada adicional incrementa la profundidad efectiva en un 12,5 % (de 16L a 18L con K = 2 y a 20L con K = 3).

El modelo mantiene compatibilidad total con la inferencia nativa de Llama-3.2-1B cuando K = 1, por lo que puede usarse como reemplazo directo, y ofrece ganancias de precisión en tareas de opción múltiple cuando se ejecuta en modo looped con K = 2 o K = 3. Su relevancia radica en que explora una vía de escalado en tiempo de cómputo (test-time compute) sin aumentar el número de parámetros, un enfoque útil para modelos pequeños desplegados en entornos con recursos limitados.

El modelo tiene 1.235.814.400 parámetros, está entrenado únicamente en inglés y se distribuye bajo la licencia llama3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2) con adaptación depth-recurrent / looped-transformer en el bloque L07–L08 |
| Parametros totales | 1.235.814.400 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama-3.2-1B soporta 128K tokens, pero la model card no lo confirma para esta adaptación) |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos en safetensors; la model card no detalla cuantizaciones publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura parte de Llama-3.2-1B, un transformer denso de 16 capas con aproximadamente 1.236 millones de parámetros. La innovación de unLlama-3.2-1B es una adaptación depth-recurrent: el bloque de capas L07–L08 se ejecuta de forma recurrente mediante un mecanismo de refinamiento amortiguado con alpha = 0.5 y reentrada beta = 0.25. Con K = 1 el modelo se comporta exactamente como el original; con K = 2 la profundidad efectiva pasa a 18 capas y con K = 3 a 20 capas, todo ello sin incorporar parámetros adicionales.

La model card no detalla el procedimiento de entrenamiento (número de tokens, composición del dataset, si hubo ajuste fino con RLHF/DPO o solo adaptación de los pesos del bloque recurrente). Se indica que el modelo deriva de meta-llama/Llama-3.2-1B bajo la licencia llama3.2 y que incluye un archivo NOTICE con la atribución correspondiente. La inferencia looped se realiza mediante el módulo unloop_runtime incluido en el repositorio, con la función generate_looped(model, tok, prompt, k, alpha, beta, max_new_tokens).

## Capacidades

- Generación de texto en inglés con el mismo comportamiento que Llama-3.2-1B en modo nativo (K = 1).
- Razonamiento y respuesta a preguntas de opción múltiple (evaluado en ARC-Easy, ARC-Challenge, PIQA y HellaSwag).
- Mejora de precisión mediante cómputo adicional en tiempo de inferencia (K = 2, K = 3) sin aumentar parámetros.
- Compatibilidad drop-in con el pipeline estándar de transformers (AutoModelForCausalLM, AutoTokenizer) para K = 1.
- Inferencia looped mediante el runtime incluido (unloop_runtime.generate_looped).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidad multilingüe limitada al inglés según los metadatos del modelo.

## Casos de uso

- Evaluación de técnicas de test-time compute: el modelo permite comparar directamente K = 1, K = 2 y K = 3 sobre el mismo conjunto de pesos, lo que lo hace adecuado para experimentos académicos sobre escalado en profundidad sin coste adicional de parámetros.
- Clasificación y respuesta a preguntas de opción múltiple: en tareas tipo ARC, PIQA o HellaSwag, el modo K = 3 mejora la precisión normalizada (577/1000 frente a 566/1000 del modelo base), por lo que puede usarse en pipelines de evaluación de comprensión lectora y sentido común.
- Prototipado de modelos pequeños en GPU de consumo: con 1,2B parámetros en bfloat16 cabe en tarjetas como RTX 4090 o incluso RTX 3090, lo que facilita experimentar con inferencia recurrente en entornos de desarrollo locales.
- Investigación sobre arquitecturas looped-transformer: sirve como referencia reproducible para estudiar el impacto de la profundidad efectiva en modelos densos pequeños, dado que el código de inferencia looped está incluido en el repositorio.
- Generación de texto en inglés con requisitos de latencia moderados: en modo K = 1 el modelo es indistinguible de Llama-3.2-1B, por lo que puede sustituirlo en aplicaciones de generación de texto general sin cambios en el código de despliegue.
- Benchmarking de modelos de lenguaje pequeños: al publicar resultados detallados con n = 1.000 preguntas y BPB en Wikipedia, el modelo puede integrarse en suites comparativas de modelos de menos de 2B parámetros.

## Benchmarks y rendimiento

Evaluación sobre 1.000 preguntas held-out de opción múltiple (250 de ARC-Easy, 250 de ARC-Challenge, 250 de PIQA y 250 de HellaSwag, índices 600..849) más 4 extractos de prosa limpia de Wikipedia (BPB, menor es mejor):

| Modelo | Política | Profundidad efectiva | 4-Task Raw (n=1000) | 4-Task Norm (n=1000) | Wikipedia BPB |
|---|---|---:|---:|---:|---:|
| meta-llama/Llama-3.2-1B (base) | K = 1 (nativo) | 16L | 51,20 % (512/1000) | 56,60 % (566/1000) | 0,3962 |
| unLlama-3.2-1B | K = 1 (nativo) | 16L | 51,00 % (510/1000) | 56,70 % (567/1000) | 0,3955 |
| unLlama-3.2-1B | K = 2 (looped) | 18L | 50,80 % (508/1000) | 56,70 % (567/1000) | 0,4356 |
| unLlama-3.2-1B | K = 3 (looped) | 20L | 51,30 % (513/1000) | 57,70 % (577/1000) | 0,4314 |

Añadido con prefijos activity_label: en HellaSwag y Question:/Answer: en PIQA (n = 1.000, índices 600..849, BOS nativo):

| Configuración | Raw (/1000) | Normalizado por longitud (/1000) | BPB Wikipedia limpia |
|---|---:|---:|---:|
| Base sin cambios (K = 1) | 519 | 580 | 0,3957 |
| Pesos publicados (K = 1) | 518 | 580 | 0,3956 |
| Pesos publicados (K = 2) | 516 | 575 | 0,4350 |
| Pesos publicados (K = 3) | 521 | 580 | 0,4315 |
| Pesos publicados (K = 4) | 520 | 575 | 0,4416 |

Observaciones destacadas por el autor: el bloque recurrente L07–L08 mejora el K = 1 sobre el base tanto en MCQA normalizado (567 frente a 566) como en BPB de Wikipedia (0,3955 frente a 0,3962), y en K = 3 alcanza 577 normalizado (+11 sobre el base). El BPB empeora en modo looped (0,43–0,44 frente a 0,39 del base), lo que indica que la mejora se concentra en tareas de opción múltiple y no en modelado de lenguaje libre.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,5 GB para los pesos (1,24B parámetros × 2 bytes) más overhead de activaciones y caché KV; en la práctica, entre 3 y 4 GB según la longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,5–2 GB; en 4 bits: alrededor de 1 GB (no se publican cuantizaciones oficiales, por lo que habría que generarlas con herramientas estándar).
- GPU recomendadas: cualquier GPU con al menos 4–6 GB de VRAM para bfloat16, como RTX 3060, RTX 4060, RTX 3090 o RTX 4090. En entornos de servidor, A100 o H100 son sobredimensionadas para un modelo de 1,2B.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más en bfloat16 y en tarjetas con 2 GB o más en cuantización de 4 bits.
- Opciones de despliegue: transformers (nativo para K = 1 y mediante unloop_runtime para K > 1). No se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI, aunque al ser pesos safetensors compatibles con Llama-3.2-1B podrían convertirse a GGUF con herramientas estándar (no confirmado por el autor).
- Latencia y throughput: no disponibles en la información proporcionada. Cabe esperar que K = 2 y K = 3 multipliquen el coste de cómputo del bloque recurrente en proporción al número de pasadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento MCQA (4 tareas, n=1000) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| meta-llama/Llama-3.2-1B | 1,24B | 128K (según model card oficial) | 56,60 % normalizado (566/1000) | llama3.2 | Hugging Face |
| unLlama-3.2-1B (K = 3) | 1,24B | No disponible | 57,70 % normalizado (577/1000) | llama3.2 | Hugging Face |
| uncloseai/unQwen3-0.6B-Base | ~0,6B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| uncloseai/unSmolLM2-360M | ~0,36B | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparativa directa más relevante es con el propio Llama-3.2-1B: unLlama-3.2-1B iguala o supera ligeramente al base en K = 1 y mejora en K = 3 en MCQA normalizado, a costa de un mayor coste de inferencia y de un empeoramiento del BPB en texto libre. Los otros modelos de la familia uncloseai (unQwen3-0.6B-Base, unSmolLM2-360M, unANDREA-460M, unOLMoE-1B-7B-0924) son alternativas de menor o similar tamaño con la misma técnica, pero no se publican resultados comparativos en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de Llama-3.2-1B, hereda los sesgos del modelo base; la model card no documenta evaluaciones de sesgo específicas.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasas de alucinación; al ser un modelo de 1,2B, el riesgo es comparable al de Llama-3.2-1B.
- Limitaciones de idioma: el modelo está entrenado y etiquetado únicamente en inglés; el rendimiento en otros idiomas no está garantizado.
- Limitaciones de contexto: la model card no especifica la longitud de contexto soportada; no debe asumirse que la adaptación looped conserve los 128K tokens del modelo base sin verificación.
- Modo looped (K > 1): el BPB en Wikipedia empeora notablemente (0,43–0,44 frente a 0,39), por lo que el modo recurrente no es recomendable para generación de texto libre sin validación previa. Además, requiere el módulo unloop_runtime incluido en el repositorio, lo que añade una dependencia de código no estándar.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso (incluida la política de uso aceptable de Llama); es necesario revisar los términos antes de un despliegue comercial.
- Caveats para producción: el modelo tiene 72 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria. No se documentan pruebas de robustez, seguridad ni despliegue a escala.
- El repositorio ocupa 5,0 GB, un tamaño desproporcionado para un modelo de 1,2B parámetros en bfloat16 (que rondaría los 2,5 GB), probablemente por incluir múltiples formatos o artefactos adicionales; conviene revisar el contenido antes de descargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uncloseai/unLlama-3.2-1B
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- uncloseai/unQwen3-0.6B-Base: https://huggingface.co/uncloseai/unQwen3-0.6B-Base
- uncloseai/unANDREA-460M: https://huggingface.co/uncloseai/unANDREA-460M
- uncloseai/unSmolLM2-360M: https://huggingface.co/uncloseai/unSmolLM2-360M
- uncloseai/unOLMoE-1B-7B-0924: https://huggingface.co/uncloseai/unOLMoE-1B-7B-0924
