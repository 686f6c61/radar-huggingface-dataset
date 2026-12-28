# turkishai/Mergen-TR-Qwen3.5-9B

## Resumen

Mergen-TR-Qwen3.5-9B es un modelo de razonamiento de 9.409.813.744 parámetros orientado al turco, construido a partir del modelo base Qwen/Qwen3.5-9B mediante un post-entrenamiento sobre un corpus turco curado. Lo publica la cuenta turkishai, si bien la model card indica que esta copia conserva los pesos de dogukanvzr/Mergen-TR-Qwen3.5-9B y que la aportación de Turkish AI se limita al ejemplo y a las imágenes.

El modelo combina el conocimiento del Qwen3.5 base con un refuerzo específico de razonamiento matemático, cadena de pensamiento y generación en turco, y dispone de modo híbrido de "thinking" mediante etiquetas think. Su relevancia radica en que, con 9B parámetros, publica puntuaciones en habilidades en turco por encima de modelos abiertos de clase 27B–70B según los datos declarados por el autor. La licencia es Apache 2.0 y se distribuye en formato safetensors con la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base Qwen3.5, con torre de visión; entrenado para texto y image-text-to-text) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; el autor no documenta cuantizaciones GGUF o similares) |
| Idiomas soportados | Turco (tr, tag "türkçe" en el repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-9B |
| Pipeline | text-generation (transformers, tags image-text-to-text) |
| Tamaño del repositorio | 18.8 GB |
| Fecha de creación | 2026-12-24 |
| Última actualización | 2026-12-27 |
| Descargas / likes | 65 / 0 |

## Arquitectura y entrenamiento

La model card se presenta como un modelo de 9B parámetros "built on Qwen3.5-9B", con el transformador de lenguaje heredado del base, y las notas técnicas mencionan además una torre de visión heredada del modelo base ("vision tower" en el prefijo model.language_model.visual.*), lo que encaja con los tags image-text-to-text del Hub. No se detalla la arquitectura interna beyond el modelo base, ni el número de capas, cabezas o dimensión. El repositorio tiene 18.8 GB, lo que corresponde a pesos en precisión BF16/FP16 (2 bytes por parámetro ≈ 18.8 GB) más ficheros auxiliares.

En cuanto al entrenamiento, la model card solo indica que el modelo ha sido "post-trained on a curated Turkish corpus that strengthens mathematical reasoning, chain-of-thought and Turkish generation" a partir de Qwen3.5-9B. No se especifica el número de tokens de entrenamiento, ni la composición del dataset, ni si hubo RLHF o DPO. Los benchmarks reportados por el autor incluyen GSM8K-TR, Turkish-MMLU y TurkishMMLU, lo que sugiere que el corpus de post-entrenamiento incorpora datos de matemáticas y conocimiento en turco. La model card incluye una nota titulada "Evaluation methodology (full transparency)" en la que se reconoce que los modelos con estilo thinking se evalúan con smartvarying-style prompts y que el protocolo usa decodificación greedy con vLLM para las métricas re-medidas; el texto citado se interrumpe pero se indica que se documenta el protocolo evaluativo.

Una nota técnica relevante de la model card apunta a un error en la primera subida de pesos (revisión 7bfb8dd) en la que los tensores del modelo de lenguaje estaban bajo un prefijo triple y los de visión bajo otro prefijo, provocando que transformers inicializase los pesos del lenguaje de forma aleatoria y que vLLM rechazase la carga; los pesos se resubieron el 2026-12-10 con los nombres corregidos, manteniendo los valores. Las métricas re-medidas sobre los ficheros corregidos son Turkish-MMLU 75.5, TurkishMMLU 85.1 y GSM8K-TR 86.3, frente a los 74.3, 84.4 y 87.5 publicados originalmente.

## Capacidades

- Generación de texto y chat conversacional en turco.
- Razonamiento matemático de nivel escolar, orientado por los resultados en GSM8K-TR y Turcosh-MMLU.
- Modo "thinking" híbrido con etiquetas think, probablemente bajo control mediante system prompt o prompt de plantilla, no documentado en detalle.
- Cadena de pensamiento (chain-of-thought) potenciada en tareas de knowledge y matemáticas.
- Capacidades multilingües limitadas al turco declarado; no se documentan idiomas adicionales.
- Compatibilidad con image-text-to-text según los tags del Hub y la mención a la torre de visión del base; la model card no detalla esta capacidad.
- Soporte de tool calling / function calling: no documentado explícitamente en la model card, aunque el base Qwen3.5 suele ofrecerlo.
- Soporte de agentes y razonamiento multi-step: no documentado por el autor.
- Compatibilidad con endpoints y vLLM (endpoint_compatible), y con transformers (AutoModelForCausalLM y AutoModelForImageTextToText, tras la corrección de nombres de capas).

## Casos de uso

- Educación matemática en turco: el modelo está específicamente ajustado para resolver problemas de primaria y secundaria en turco (GSM8K-TR 86–87%), por lo que es adecuado para asistentes de ejercicios con explicación step-by-step mediante cadena de pensamiento.
- Evaluación de exámenes tipo MMLU en turco: Turkish-MMLU 74–75% en un modelo de 9B permite usarlo como evaluador automático o para generar preguntas de repaso en asignaturas científico-humanísticas (física, química, geografía, matemáticas), donde el autor reporta valores en los 80-90.
- Chatbot de soporte en turco con contexto conversacional: aunque la ventana de contexto no está documentada, el modelo soporta chat, por lo que puede integrarse en backends transformers/vLLM para atención al cliente en turco.
- Generación de contenido educativo y exámenes: el modo thinking con etiquetas think permite pedir explicaciones razonadas antes de la respuesta final, útil en generadores de problemas de repaso.
- Tutor de razonamiento paso a paso: la combinación de cadena de pensamiento explícita y datos GSM8K-TR lo hace apropiado para asistentes que deben mostrar el razonamiento en cada paso.
- Investigación y evaluación de modelos en turco: como modelo abierto Apache 2.0 de 9B con benchmarks publicados, puede utilizarse como referencia en pipelines de evaluación de LLMs turcos o para estudiar el impacto del post-entrenamiento específico de idioma.
- Prototipos de razonamiento multimodal (texto + imagen) en turco: el repositorio declara compatibilidad image-text-to-text y contiene la torre de visión del base, por lo que puede experimentarse con descripciones o preguntas en turco sobre imágenes.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (versión publicada y, cuando se indica, versión re-medida tras la corrección de pesos):

| Benchmark | Mergen-TR-Qwen3.5-9B (publicado) | Mergen-TR-Qwen3.5-9B (re-medido) | Referencia declarada |
|---|---:|---:|---|
| Turkish-MMLU (banco del leaderboard, 6.200 preguntas) | 74,3 | 75,5 | Llama 3.1 70B: 70,4; Qwen3 14B: 71,7; Gemma 2 27B: 72,1; Gemma 3 27B: 75,1 |
| TurkishMMLU (Yüksel et al. 2024), CoT | 84,4 | 85,1 | Claude 3 Opus: 81,8; GPT-4 Turbo: 79,2 |
| GSM8K-TR | 87,5 | 86,3 | Base Qwen3.5-9B: 86,3 (+1,2 en los datos publicados) |

La model card menciona que el modelo se sitúa en la banda de precisión de modelos de 3 a 7 veces su tamaño, y señala que su área más débil es lengua y literatura turca. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16/FP16 ocupan aproximadamente 18,8 GB, por lo que la inferencia en precisión completa requiere entorno a 20–22 GB de VRAM (incluyendo overhead de KV cache). No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ) en el repositorio.
- GPU recomendadas: en BF16, una NVIDIA A100 40/80 GB, H100 80 GB o, en el límite, una RTX 4090 24 GB (con activaciones y KV cache cortas, puede entrar ajustada; no hay datos del autor que lo confirmen). Para despliegues ligeros, GPUs de 24 GB consumidoras o profesionales son el mínimo razonable.
- ¿Cabe en GPU consumer? Potencialmente en RTX 4090 (24 GB) en BF16 con contexto moderado; no hay datos del autor que confirmen esta configuración, y no se ofrecen cuantizaciones oficiales para tarjetas de 12–16 GB.
- Opciones de despliegue: vLLM (explicitamente mencionado en la model card; el checkpoint antiguo fallaba al cargarse, el nuevo se carga correctamente), transformers (AutoModelForCausalLM / AutoModelForImageTextToText), y compatibilidad con endpoints compatibles. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. Solo se indica que las métricas re-medidas se obtuvieron con vLLM en decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en turco destacado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Mergen-TR-Qwen3.5-9B | 9,41B | No disponible | Turkish-MMLU 74,3 / TurkishMMLU CoT 84,4 / GSM8K-TR 87,5 | Apache 2.0 | Hugging Face (safetensors) |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | Inferior en GSM8K-TR (86,3 frente a 87,5) y ajustado al turco | Licencia del base Qwen (no detallada aquí) | Hugging Face |
| Llama 3.1 70B | 70B | No disponible | Turkish-MMLU 70,4 (dato aportado por el autor) | Llama license | Meta / Hugging Face |
| Qwen3 14B | 14B | No disponible | Turkish-MMLU 71,7 | Qwen license | Hugging Face |
| Gemma 2 27B | 27B | No disponible | Turkish-MMLU 72,1 | Gemma Terms | Google / Hugging Face |
| Gemma 3 27B | 27B | No disponible | Turkish-MMLU 75,1 | Gemma Terms | Google / Hugging Face |

La comparativa se basa exclusivamente en los datos aportados por la model card del autor; no se han medido independientemente en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; es esperable que el modelo herede los sesgos de Qwen3.5-9B y de un post-entrenamiento limitado a un corpus turco curado, pero no hay evidencia publicada.
- Riesgo de alucinación: no evaluado; no se publican tasas de alucinación ni evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: el modelo solo declara turco (tr) y no se especifica la longitud de contexto; el uso multilingüe fuera del turco es incierto. La model card reconoce que lengua y literatura turca es su área más débil.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y reproduction de avisos; las obligaciones de la licencia del base Qwen3.5-9B no se detallan en la información proporcionada y conviene verificarlas antes de producción.
- Caveats de producción: la primera subida de pesos (revisión 7bfb8dd) contenía prefijos de tensores erróneos que provocaban inicialización aleatoria de los pesos del lenguaje en transformers y rechazo en vLLM; quienes usen versiones antiguas deben migrar a los ficheros corregidos. No se ofrecen cuantizaciones oficiales, y no se ha publicado evaluación independiente de los resultados declarados.
- La model card se autodeclara transparente pero el texto sobre la metodología de evaluación aparece truncado en la información disponible; conviene consultar la versión completa antes de citar los números como reproducibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/turkishai/Mergen-TR-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Copia original de pesos (dogukanvzr): https://huggingface.co/dogukanvzr/Mergen-TR-Qwen3.5-9B
- Revisión concreta citada por el autor: https://huggingface.co/dogukanvzr/Mergen-TR-Qwen3.5-9B/tree/8219cfd713d38e1837a2d4fbb5d80508bf017e1a
- Dataset GSM8K-TR (BILGEM-AI): https://huggingface.co/datasets/BILGEM-AI/GSM8K-TR
- Blog de Turkish AI (kartlar): https://turkishai-blog.static.hf.space/kartlar/mergen-tr-qwen3-5-9b.html
- Blog de Turkish AI (artículo sobre selección de test en turco): https://turkishai-blog.static.hf.space/posts/turkce-test-secimi.html
- Blog de Turkish AI (índice de modelos): https://turkishai-blog.static.hf.space/modeller.html
- Paper de referencia arXiv:2407.12402
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
