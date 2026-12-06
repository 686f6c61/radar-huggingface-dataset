# vparkash/gpt2-small-gutenberg.0

## Resumen

gpt2-small-gutenberg.0 es un modelo de lenguaje de tipo GPT-2 small, con 163 millones de parámetros reales en sus pesos (la model card indica 124M, la cifra canónica de la arquitectura original), desarrollado por Vidur Parkash. Se trata de un ajuste fino del GPT-2 small original sobre un corpus de libros en inglés de Project Gutenberg, es decir, literatura de dominio público mayoritariamente del siglo XIX y principios del XX. El modelo se publica con licencia MIT y formato safetensors, listo para su uso con la librería transformers.

Su relevancia es acotada y muy específica: no compite con modelos de gran escala, sino que sirve como referencia de dominio para generación de prosa con estilo literario clásico, y como caso de estudio de ajuste fino sobre corpus históricos. La model card incluye un perfil de evaluación con perplejidades sobre tres conjuntos de datos, lo que permite cuantificar tanto el ajuste al dominio de entrenamiento como la generalización a ficción moderna y a texto enciclopédico.

El contexto, la tokenización y la arquitectura son los del GPT-2 small estándar: transformer decoder-only con 12 capas, 12 cabezas de atención y una ventana de contexto de 1024 tokens. El modelo está entrenado únicamente en inglés y no incorpora alineación por RLHF ni instrucciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 small) |
| Parámetros totales | 163.037.184 (según safetensors); la model card declara 124M |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (estándar de GPT-2) |
| Tipos de cuantización | no disponible en la información proporcionada; compatible con cuantizaciones estándar de transformers/GGUF al ser arquitectura GPT-2 |
| Idiomas soportados | inglés |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Librería | transformers |
| Pipeline | text-generation |
| Tamaño del repositorio | 0,7 GB |
| Descargas | 288 |
| Fecha de creación | 2026-11-14 |
| Última actualización | 2026-12-05 |

## Arquitectura y entrenamiento

La arquitectura es la de GPT-2 small: un transformer decoder-only con 12 capas, 12 cabezas de atención, dimensión de embedding de 768 y 1024 tokens de contexto, con tokenizador BPE byte-level. No hay innovaciones arquitectónicas respecto al modelo original de OpenAI; el interés del modelo reside en el ajuste fino, no en el diseño.

El entrenamiento se realizó sobre un corpus de libros en inglés de Project Gutenberg. La model card no especifica el número de tokens, la composición exacta del dataset, la configuración de hiperparámetros ni si hubo fases de ajuste supervisado o preferencias. Tampoco se documentan técnicas de alineación (RLHF, DPO) ni de decodificación especulativa. La evaluación publicada sugiere que el corpus de entrenamiento solapa con `emozilla/pg19-test`, lo que explica la baja perplejidad en ese conjunto, mientras que los conjuntos `rojagtap/bookcorpus` y `Salesforce/wikitext` se presentan como evaluaciones sin solapamiento.

## Capacidades

- Generación de texto autocompletivo en inglés, con especial fluidez en prosa narrativa y estilo literario decimonónico.
- Continuación de pasajes, diálogos y descripciones con coherencia local dentro de la ventana de 1024 tokens.
- Modelado de lenguaje puro: no está ajustado para seguir instrucciones ni para formato conversacional.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Multilingüe: no; únicamente inglés.
- Sin modo de razonamiento explícito, sin visión y sin audio.

## Casos de uso

- Generación de prosa de estilo clásico: el modelo puede continuar pasajes con registro literario del siglo XIX, útil para experimentos de escritura asistida con estética victoriana, gracias al ajuste sobre el corpus Gutenberg.
- Aumento de datos para dominios históricos: generar variantes de texto con vocabulario y sintaxis de época para entrenar o evaluar clasificadores de estilo o de época.
- Investigación sobre perplejidad y dominio: su perfil de evaluación publicado (PG-19, BookCorpus, WikiText-2) lo convierte en una línea base reproducible para estudiar la transferencia fuera de dominio en modelos pequeños.
- Prototipado rápido y educativo: con 163M parámetros y 0,7 GB de pesos, se puede cargar y ejecutar en CPU o en GPU de gama baja para demostraciones de generación de texto en cursos y tutoriales.
- Evaluación de técnicas de cuantización: al ser una arquitectura GPT-2 estándar, sirve como banco de pruebas para medir el impacto de cuantizaciones en perplejidad sobre texto literario.
- Generación de texto para entornos con recursos limitados: su tamaño permite desplegarlo en dispositivos edge o en contenedores pequeños donde modelos mayores no caben, aceptando la limitación de calidad y de contexto.
- Análisis de sesgos de corpus históricos: al estar entrenado solo con literatura de dominio público, permite estudiar qué sesgos de época y de selección introduce ese material en un modelo pequeño.

## Benchmarks y rendimiento

Datos publicados en la model card del autor:

| Benchmark | Solapamiento | Dominio | Avg loss | Perplejidad |
|---|---|---|---|---|
| emozilla/pg19-test | En datos de entrenamiento | Libros del siglo XIX | 3,7214 | 41,32 |
| rojagtap/bookcorpus | Sin solapamiento | Ficción moderna | 4,3340 | 76,25 |
| Salesforce/wikitext:wikitext-2-v1 | Sin solapamiento | Wikipedia moderna | 4,8755 | 131,04 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,65 GB solo para pesos; en fp16, unos 0,33 GB. Con caché de atención y overhead de runtime, el consumo real ronda 1-2 GB.
- Cabe holgadamente en cualquier GPU consumer: GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090, así como en Apple Silicon y en CPU.
- GPU de datacenter (A100, H100) no necesarias; el modelo está sobredimensionado para ese hardware en términos de coste.
- Opciones de despliegue: transformers con PyTorch, text-generation-inference (el repo está marcado como compatible con endpoints), llama.cpp u Ollama mediante conversión a GGUF, y vLLM para serving por lotes.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, se espera decodificación en tiempo real en GPU consumer y decenas de tokens por segundo en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt2-small-gutenberg.0 | 163M (declarado 124M) | 1024 | Ajuste fino sobre Project Gutenberg (inglés) | MIT | Hugging Face |
| GPT-2 small original (OpenAI) | 124M | 1024 | WebText (inglés) | MIT | Hugging Face, OpenAI |
| DistilGPT-2 | 82M | 1024 | Destilación de GPT-2 | Apache 2.0 | Hugging Face |
| GPT-Neo 125M (EleutherAI) | 125M | 2048 | The Pile | MIT | Hugging Face |

No se dispone de comparaciones de rendimiento publicadas entre estos modelos y gpt2-small-gutenberg.0 en los mismos benchmarks; la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente con literatura inglesa de dominio público: el vocabulario, los temas y los sesgos reflejan ese corpus, con posible sobrerrepresentación de autores y obras canónicas occidentales.
- Riesgo alto de alucinación factual: es un modelo de continuación de texto sin conocimiento verificado ni alineación; no debe usarse como fuente de información.
- Ventana de contexto de 1024 tokens: insuficiente para documentos largos o conversaciones multi-turno extensas.
- No sigue instrucciones ni mantiene formato conversacional; requiere prompts de continuación.
- Solo inglés; no hay soporte multilingüe documentado.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías del autor.
- La discrepancia entre los parámetros declarados (124M) y los reales en safetensors (163M) conviene verificarla antes de integrarlo en pipelines con presupuestos de memoria ajustados.
- El solapamiento del conjunto de evaluación PG-19 con los datos de entrenamiento invalida esa métrica como indicador de generalización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vparkash/gpt2-small-gutenberg.0
- Project Gutenberg: https://www.gutenberg.org/
- Conjunto de evaluación PG-19: https://huggingface.co/datasets/emozilla/pg19-test
- Conjunto BookCorpus: https://huggingface.co/datasets/rojagtap/bookcorpus
- WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Paper de GPT-2 (OpenAI): https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf
