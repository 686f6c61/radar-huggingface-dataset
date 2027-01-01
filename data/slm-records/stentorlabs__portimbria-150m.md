# SLM-Records/StentorLabs__Portimbria-150M

## Resumen

Portimbria-150M es un modelo de lenguaje causal de tipo base (next-token predictor) desarrollado por StentorLabs, con aproximadamente 151 millones de parámetros y entrenado desde cero sobre unos 6.000 millones de tokens. Emplea una arquitectura transformer tipo Llama con Grouped Query Attention (6 cabezas de consulta y 2 de clave/valor), un vocabulario BPE estándar de Mistral de 32.768 tokens y una ventana de contexto de 4.096 tokens, la más larga de la línea de modelos de StentorLabs hasta la fecha.

Su relevancia radica en que demuestra que es posible entrenar un modelo de 150M con contexto de 4K utilizando únicamente cuota gratuita de Kaggle con un TPU v5e-8 (ocho chips), en aproximadamente 8 horas y con un coste declarado de cero dólares. El modelo se publica como artefacto de investigación y base para ajuste fino, cuantización, destilación o decodificación especulativa, no como asistente conversacional listo para producción.

El modelo está publicado con licencia Apache 2.0 en el Hub de Hugging Face, en formato safetensors y compatible con la librería `transformers` (arquitectura `llama`), lo que facilita su integración en el ecosistema estándar de inferencia y ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama con Grouped Query Attention (GQA) |
| Parametros totales | 151M (176.192.256 según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; conversión a GGUF no documentada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,7 GB) |

## Arquitectura y entrenamiento

Portimbria-150M es un transformer causal denso de tipo Llama con Grouped Query Attention: 6 cabezas de consulta y 2 cabezas de clave/valor, lo que reduce el tamaño de la caché KV y acelera la inferencia sin pérdida de calidad según el autor. El vocabulario es el BPE estándar de Mistral (32.768 tokens), lo que garantiza compatibilidad directa con `AutoTokenizer` y con el ecosistema habitual de herramientas. El contexto máximo es de 4.096 tokens, cuatro veces superior al de Stentor2-12M.

El entrenamiento se realizó íntegramente desde cero sobre aproximadamente 6.000 millones de tokens con un currículo que combina web, código y matemáticas, a partir de los conjuntos `epfml/FineWeb-HQ`, `HuggingFaceTB/finemath` y `bigcode/starcoderdata`. La infraestructura fue un TPU v5e-8 en cuota gratuita de Kaggle, con un tiempo de entrenamiento aproximado de 8 horas. El autor no documenta fases de instrucción, RLHF ni DPO: es un modelo base puro de predicción del siguiente token. Como innovación destacable, el autor señala que la escala de 151M permitió absorber sin problemas la inestabilidad de entrenamiento que la GQA había provocado a 12M de parámetros.

## Capacidades

- Generación de texto por continuación de prompt (next-token prediction): artículos, explicaciones técnicas, narrativa y textos científicos.
- Continuación de código, entrenado con `bigcode/starcoderdata` (ejemplo de la model card: continuación de una función `quicksort`).
- Razonamiento básico y matemáticas elementales por la inclusión de `finemath` en el corpus.
- Completado de texto en inglés con ventana de 4.096 tokens.
- Uso como modelo borrador o verificador en esquemas de decodificación especulativa (etiqueta `speculative-decoding`).
- Base para ajuste fino con LoRA, cuantización, conversión a otros formatos y destilación.
- No dispone de tool calling, function calling, modo de razonamiento explícito (etiquetas think), visión, audio ni capacidades de agente; la model card lo describe explícitamente como predictor de siguiente token, no como asistente.

## Casos de uso

- Investigación en leyes de escalado en modelos pequeños: permite estudiar cómo se comporta un transformer de 151M con 4K de contexto y GQA frente a alternativas como SmolLM2-135M, usando el conjunto comparativo publicado por el autor.
- Decodificación especulativa: por su tamaño reducido (151M) y su compatibilidad con la arquitectura Llama, puede actuar como modelo borrador que propone tokens rápidamente para un modelo mayor, reduciendo la latencia de generación.
- Ajuste fino específico de dominio con LoRA: al ser un modelo base Apache 2.0 y de 0,7 GB en disco, se puede adaptar a tareas concretas (clasificación, generación de informes, extracción) en una sola GPU de consumo.
- Clasificación y etiquetado de texto por continuación de prompt: tareas de moderación de contenido, análisis de sentimiento o detección de temas mediante prompting de continuación, evaluando la probabilidad de tokens candidatos.
- Prototipado de infraestructura de inferencia: con 151M de parámetros y 4K de contexto, es un banco de pruebas barato para validar despliegues con vLLM, TGI, llama.cpp u Ollama antes de escalar a modelos mayores.
- Educación y docencia sobre entrenamiento de LLM: el autor documenta el proceso completo (TPU v5e-8, cuota gratuita, ~6B tokens, ~8 horas) y publica el análisis comparativo, lo que lo convierte en un caso de estudio reproducible para explicar tetas de entrenamiento, GQA y tokenización BPE.
- Generación de texto ligero en entornos de recursos limitados (edge): su tamaño permite ejecutarlo en CPU o en GPU de gama media para tareas de autocompletado técnico o documentación, siempre que el resultado se revise.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados por un tercero):

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| Portimbria-150M | epfml/FineWeb-HQ (validación) | Best Validation Loss | 2,8906 |
| Portimbria-150M | epfml/FineWeb-HQ (validación) | Best Perplexity | 18,00 |

El autor publica además un análisis comparativo frente a SmolLM2-135M en el conjunto de datos `StentorLabs/Portimbria-150M-Vs.-SmolLM2-135M`, pero los resultados numéricos de esa comparativa no están disponibles en la información proporcionada. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): unos 0,7 GB de pesos (176M parámetros), más la caché KV para 4.096 tokens con GQA (6 cabezas de consulta, 2 de clave/valor), que es reducida.
- En fp16/bf16: aproximadamente 350 MB de pesos, más caché KV; cabe con holgura en cualquier GPU de consumo a partir de 2-4 GB.
- GPU recomendadas: cualquier GPU de consumo moderna (GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090) e incluso equipos con GPU integrada o CPU; para entrenamiento o ajuste fino, una RTX 3090/4090 o superior es suficiente. El entrenamiento original usó un Google Cloud TPU v5e-8.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (endpoints compativles según los tags del Hub), vLLM y llama.cpp/Ollama si se convierte a GGUF (la conversión no está documentada por el autor).
- Latencia y throughput estimados: no disponible. El tamaño reducido y la GQA apuntan a una inferencia muy rápida, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento / notas |
|---|---|---|---|---|
| Portimbria-150M | ~151M (176M según metadatos) | 4.096 | Apache 2.0 | Perplexity 18,00 en FineWeb-HQ (validación, dato del autor); comparativa publicada frente a SmolLM2-135M |
| SmolLM2-135M | 135M | No disponible en la información proporcionada | No disponible en la información proporcionada | Referencia de comparación del propio autor; valores no disponibles |
| Stentor2-12M (StentorLabs) | 12,3M | 1.024 | Apache 2.0 (según la línea StentorLabs) | 12 veces menos parámetros, contexto 4 veces menor y tokenizador compacto |
| Qwen2.5-0.5B | 0,5B | No disponible en la información proporcionada | No disponible en la información proporcionada | Alternativa de mayor tamaño; datos no disponibles |

El análisis detallado y los datos de la comparativa frente a SmolLM2-135M se encuentran en `StentorLabs/Portimbria-150M-Vs.-SmolLM2-135M`, no incluido en la información disponible.

## Limitaciones y advertencias

- Es un modelo base, no un asistente: no sigue instrucciones de forma fiable, carece de ajuste de seguridad y no debe desplegarse en aplicaciones de cara al usuario sin ajuste fino previo.
- Sesgos: al entrenarse sobre datos web (FineWeb-HQ) y código, puede reproducir sesgos presentes en esas fuentes; el autor no documenta análisis de sesgo.
- Riesgo de alucinación: como todo modelo de 151M entrenado con ~6B de tokens, la fidelidad factual es limitada y no debe usarse como fuente de verdad.
- Idioma: solo inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Métricas no verificadas: la pérdida y la perplejidad (2,8906 y 18,00) están declaradas por el autor y marcadas como no verificadas en el model-index.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribución, pero el autor advierte explícitamente del riesgo de desplegarlo sin ajuste.
- Contexto limitado a 4.096 tokens: no es adecuado para documentos largos ni conversaciones extensas.
- El dato de parámetros presenta una discrepancia: la model card indica ~151M y los metadatos del Hub 176.192.256; conviene verificar el recuento real antes de calcular requisitos de memoria.
- No hay soporte documentado de tool calling, agentes, visión ni modos de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/StentorLabs__Portimbria-150M
- Organización en Hugging Face: https://huggingface.co/StentorLabs
- Análisis comparativo Portimbria-150M vs. SmolLM2-135M: https://huggingface.co/datasets/StentorLabs/Portimbria-150M-Vs.-SmolLM2-135M
- Dataset FineWeb-HQ: https://huggingface.co/datasets/epfml/FineWeb-HQ
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset StarCoderData: https://huggingface.co/datasets/bigcode/starcoderdata
- Miniaturas del modelo: https://huggingface.co/StentorLabs/Portimbria-150M/resolve/main/thumbnail.png
- Papers referenciados en los tags (arXiv): 2001.08361, 2203.15556, 2305.13245, 2104.09864, 2302.13971, 2304.01373 y 2211.17192
