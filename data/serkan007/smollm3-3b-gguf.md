# Serkan007/SmolLM3-3B-GGUF

## Resumen

SmolLM3-3B-GGUF es la versión cuantizada en formato GGUF de SmolLM3-3B, un modelo de lenguaje de 3.075 millones de parámetros desarrollado por Hugging Face (HuggingFaceTB) y empaquetado por el usuario Serkan007. Se trata de un transformer decoder-only con atención GQA y NoRoPE, entrenado desde cero sobre 11,2 billones de tokens con un currículo por etapas de datos web, código, matemáticas y razonamiento. Su objetivo es ofrecer un rendimiento competitivo en la franja de 3B-4B manteniendo pesos y detalles de entrenamiento completamente abiertos.

La relevancia de esta ficha radica en que la versión GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama o motores compatibles, algo crítico para desarrolladores que necesitan inferencia local sin GPU de datacenter. El modelo soporta razonamiento híbrido (modo thinking activable con `--jinja`), contexto largo de hasta 128k tokens mediante extrapolación YaRN y ocho idiomas en los metadatos del Hub (aunque la model card declara seis nativos).

La licencia Apache 2.0 y la naturaleza totalmente abierta del proyecto (pesos, mezcla de datos y configuraciones de entrenamiento públicos) lo convierten en una opción atractiva para investigación reproducible y despliegues comerciales sin restricciones de uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA y NoRoPE |
| Parámetros totales | 3.075.098.624 (aproximadamente 3,07B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Entrenado en 64k; soporta hasta 128k mediante extrapolación YaRN |
| Tipos de cuantización | GGUF (diversas cuantizaciones; el repo ocupa 5,2 GB en total) |
| Idiomas soportados | Metadatos Hub: en, fr, es, it, pt, zh, ar, ru. Model card: 6 nativos (inglés, francés, español, alemán, italiano, portugués) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); el modelo base original está en safetensors |

## Arquitectura y entrenamiento

SmolLM3-3B es un transformer decoder-only que emplea Grouped Query Attention (GQA) y NoRoPE (una variante sin codificación posicional rotatoria clásica). El preentrenamiento abarcó 11,2 billones de tokens con un currículo por etapas que progresivamente introduce datos web, código, matemáticas y razonamiento. El post-entrenamiento incluyó una fase de midtraining sobre 140.000 millones de tokens de razonamiento, seguida de supervised fine-tuning (SFT) y alineación mediante Anchored Preference Optimization (APO), una alternativa a DPO/RLHF.

La innovación destacable es el modo de razonamiento híbrido: el modelo puede alternar entre respuestas directas y cadenas de pensamiento internas (etiquetas think), activables en llama.cpp mediante el flag `--jinja`. Además, el soporte de contexto largo se logra combinando entrenamiento nativo a 64k con extrapolación YaRN hasta 128k, lo que permite tareas de recuperación de información en documentos extensos sin reentrenamiento. La model card subraya que el modelo es "fully open", con mezcla de datos pública y configuraciones de entrenamiento disponibles.

## Capacidades

- Generación de texto en modo conversacional e instructivo.
- Razonamiento híbrido: modo thinking activable con `--jinja` en llama.cpp, útil para problemas matemáticos y lógicos multi-paso.
- Generación de código y matemáticas (HumanEval+, MBPP+, MATH, GSM8K evaluados en la model card).
- Contexto largo de hasta 128k tokens con YaRN, apto para resúmenes de documentos extensos y RAG.
- Multilingüe en seis idiomas nativos según la model card (inglés, francés, español, alemán, italiano, portugués); los metadatos del Hub añaden chino, árabe y ruso.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente cubierto por el modo thinking, pero sin confirmación explícita de framework de agentes.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente de razonamiento local en portátil: con cuantización Q4_K_M (aproximadamente 2 GB), el modelo cabe en una GPU de consumo de 6-8 GB y permite activar el modo thinking para resolver problemas matemáticos o de lógica sin conexión a la nube.
- Generación de código en editor local: el modelo obtiene 30,48 en HumanEval+ y 52,91 en MBPP+ en su versión base, suficiente para autocompletado y explicación de fragmentos en entornos de desarrollo con privacidad de datos.
- RAG sobre documentación extensa: los 128k tokens de contexto con YaRN permiten ingerir manuales técnicos completos y responder preguntas con citas, reduciendo la necesidad de chunking agresivo.
- Atención al cliente multilingüe: los seis idiomas nativos (incluido español) y el modo conversacional lo hacen adecuado para chatbots de soporte en mercados europeos con requisitos de soberanía de datos.
- Clasificación y extracción de información estructurada: con prompts de few-shot y contexto largo, puede procesar contratos o informes y devolver campos extraídos, ejecutándose en infraestructura propia.
- Educación y tutoría: el modo thinking permite mostrar el razonamiento paso a paso en explicaciones de matemáticas o ciencias, útil en plataformas educativas que necesitan transparencia en las respuestas.
- Prototipado de agentes con tool calling: aunque no hay confirmación explícita, el formato conversacional y el soporte de plantillas Jinja en llama.cpp permiten integrarlo en pipelines con funciones externas mediante prompting estructurado.

## Benchmarks y rendimiento

La model card incluye resultados del modelo base (no del instruct) evaluados con lighteval en modo zero-shot salvo indicación. Se comparan con Qwen2.5-3B, Llama3.2-3B, Qwen3-1.7B-Base y Qwen3-4B-Base.

| Categoría | Métrica | SmolLM3-3B | Qwen2.5-3B | Llama3.2-3B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Razonamiento | HellaSwag | 76,15 | 74,19 | 75,52 | 60,52 | 74,37 |
| Razonamiento | ARC-CF (media) | 65,61 | 59,81 | 58,58 | 55,88 | 62,11 |
| Razonamiento | Winogrande | 58,88 | 61,41 | 58,72 | 57,06 | 59,59 |
| Razonamiento | CommonsenseQA | 55,28 | 49,14 | 60,60 | 48,98 | 52,99 |
| Conocimiento | MMLU-CF (media) | 44,13 | 42,93 | 41,32 | 39,11 | 47,65 |
| Conocimiento | MMLU Pro CF | 19,61 | 16,66 | 16,42 | 18,04 | 24,92 |
| Conocimiento | MMLU Pro MCF | 32,70 | 31,32 | 25,07 | 30,39 | 41,07 |
| Conocimiento | PIQA | 78,89 | 78,35 | 78,51 | 75,35 | 77,58 |
| Conocimiento | OpenBookQA | 40,60 | 40,20 | 42,00 | 36,40 | 42,40 |
| Conocimiento | BoolQ | 78,99 | 73,61 | 75,33 | 74,46 | 74,28 |
| Código | HumanEval+ | 30,48 | 34,14 | 25,00 | 43,29 | 54,87 |
| Código | MBPP+ | 52,91 | 52,11 | 38,88 | 59,25 | 63,75 |
| Matemáticas | MATH (4-shot) | 46,10 | 40,10 | 7,44 | 41,64 | 51,20 |
| Matemáticas | GSM8K (5-shot) | 67,63 | 70,13 | 25,92 | 65,88 | 74,14 |
| Contexto largo | Ruler 32k | 76,35 | 75,93 | 77,58 | 70,63 | 83,98 |
| Contexto largo | Ruler 64k | 67,85 | 64,90 | 72,93 | 57,18 | 60,29 |

En multilingüe, SmolLM3-3B destaca en MLMM Hellaswag para francés (63,94), español (65,85), alemán (59,56) e italiano (62,49), superando a Qwen2.5-3B y Llama3.2-3B en esas métricas, aunque queda por detrás de Qwen3-4B-Base en Global MMLU y Belebele. En Flores-200 (5-shot), el alemán alcanza 56,60, el mejor de la comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en Q4_K_M, 2,5-3 GB en Q5_K_M, 3,5-4 GB en Q8_0, y alrededor de 6-7 GB en FP16 (sin contar overhead de contexto KV).
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para cuantizaciones Q4-Q8 (RTX 3060, RTX 4060, RTX 4070); A100/H100 solo si se requiere contexto de 128k con lote grande o FP16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superior con cuantización Q4-Q8; también en Apple Silicon vía MLX.
- Opciones de despliegue: llama.cpp (recomendado para GGUF, con `--jinja` para thinking), Ollama, vLLM (usando el modelo base en safetensors), TGI, MLX, MLC y ONNX.
- Latencia y throughput: no disponibles en la información proporcionada; dependen de la cuantización y del hardware. En una RTX 4090 con Q4 se espera un throughput alto, pero no hay cifras oficiales en la ficha.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Puntos fuertes | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM3-3B-GGUF | 3,07B | 64k nativo / 128k YaRN | Apache 2.0 | Razonamiento híbrido, multilingüe europeo, totalmente abierto | GGUF en Hub, safetensors base |
| Qwen2.5-3B | 3B | 32k (extrapolable) | Apache 2.0 | Buen equilibrio general, ecosistema amplio | safetensors, GGUF comunitario |
| Llama3.2-3B | 3,2B | 128k | Llama 3.2 Community License | Contexto largo nativo, ecosistema Meta | safetensors, GGUF oficial |
| Qwen3-4B-Base | 4B | 32k (extrapolable) | Apache 2.0 | Mejor rendimiento bruto en la mayoría de benchmarks | safetensors, GGUF comunitario |

SmolLM3-3B se sitúa entre Qwen2.5-3B y Qwen3-4B en rendimiento general, con ventaja clara en multilingüe europeo y en transparencia de entrenamiento. Frente a Llama3.2-3B, ofrece mejor MMLU y matemáticas, aunque Llama3.2 mantiene ventaja en Ruler 64k y en contexto nativo de 128k sin extrapolación.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse con datos web, es esperable sesgo de género, raza y sesgo cultural occidental, pero no hay análisis publicado en la ficha.
- Riesgo de alucinación: presente como en cualquier LLM de 3B; el modo thinking puede mitigarlo en tareas de razonamiento, pero no lo elimina en preguntas factuales.
- Limitaciones de contexto: los 128k tokens requieren extrapolación YaRN; el rendimiento en Ruler 64k cae a 67,85, por debajo de Llama3.2-3B (72,93). No se recomienda asumir calidad uniforme en todo el rango.
- Limitaciones de idioma: la model card declara seis idiomas nativos; los metadatos del Hub añaden chino, árabe y ruso, pero no hay benchmarks que respalden calidad en esos tres idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones, pero el repo GGUF es un empaquetado comunitario de Serkan007; conviene verificar que las cuantizaciones mantengan la licencia original y citar al autor del modelo base.
- Caveats para producción: la versión GGUF es una cuantización no oficial; para thinking es obligatorio `--jinja` en llama.cpp, y sin ese flag el modo razonamiento no se activa. El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación comunitaria de esta cuantización concreta.

## Enlaces

- Repo GGUF: https://huggingface.co/Serkan007/SmolLM3-3B-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Repo GGUF de referencia (ggml-org): https://huggingface.co/ggml-org/SmolLM3-3B-GGUF
- lighteval (herramienta de evaluación): https://github.com/huggingface/lighteval
- Blog post del modelo: no disponible (la model card indica "TODO")
