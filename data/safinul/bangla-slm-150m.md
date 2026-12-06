# Safinul/Bangla-SLM-150M

## Resumen

Bangla-SLM-150M es un modelo de lenguaje causal de 155,34 millones de parámetros preentrenado desde cero por Md. Safinul Islam (usuario Safinul en Hugging Face) con un enfoque específico en bengalí. Sigue la arquitectura Llama-3 (`LlamaForCausalLM`) con 15 capas, tamaño oculto de 768 y 12 cabezas de atención, y emplea un tokenizador SentencePiece BPE bilingüe propio de 32.000 tokens diseñado para maximizar la eficiencia en bengalí.

El modelo se publica como un checkpoint intermedio (paso 17.000 de 36.000) de una ejecución de preentrenamiento abierta que ha consumido aproximadamente 1.110 millones de tokens de texto web bengalí y Wikipedia. Su relevancia radica en dos aspectos: por un lado, demuestra que un tokenizador especializado puede ser entre 3,5 y 4,4 veces más eficiente en bengalí que los de modelos multilingües mucho mayores; por otro, ofrece un punto de partida ligero y con licencia Apache 2.0 para ajuste fino (SFT/LoRA) en una lengua de bajos recursos.

No es un modelo conversacional ni un asistente alineado: es una base de investigación pensada para continuación de texto y para servir de fundamento a fine-tunings posteriores. Su ventana de contexto es de solo 1.024 tokens y su corpus de entrenamiento es estrictamente bengalí (con inglés incidental), lo que condiciona tanto sus capacidades como sus limitaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, `lm_head` no atado, RMSNorm, RoPE, SDPA) |
| Parámetros totales | 155.344.128 (155,34 M) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/otros no indicadas en la información) |
| Idiomas soportados | Bengalí (bn), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

Otros datos técnicos relevantes: 15 capas, tamaño oculto 768, tamaño intermedio FFN 2.048, 12 cabezas de consulta y 12 cabezas KV (atención multi-cabeza estándar, sin GQA). Tokenizador SentencePiece BPE bilingüe de 32.000 tokens compatible con `AutoTokenizer`. Tamaño del repositorio: 69,6 GB (incluye múltiples checkpoints etiquetados con Git tags).

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo Llama-3 con normalización RMSNorm, embeddings posicionales rotatorios (RoPE) y atención implementada mediante SDPA. La cabeza de salida (`lm_head`) está desacoplada del embedding de entrada (untied), lo que añade parámetros respecto a una configuración atada. No incorpora innovaciones como decodificación especulativa, atención lineal ni mezcla de expertos.

El preentrenamiento se realizó desde cero sobre un corpus compuesto al 85 % por `HuggingFaceFW/fineweb-2` (subconjunto `ben_Beng`) y al 15 % por `wikimedia/wikipedia` (versión `20231101.bn`). El checkpoint v1.0 corresponde al paso 17.000 de un total previsto de 36.000, con 65.536 tokens por paso, lo que suma 1.114.112.000 tokens vistos (≈1,11 B). El entrenamiento usó PyTorch DDP con `no_sync` sobre 2 GPUs Tesla T4 en FP16 con GradScaler, función de pérdida con `z-loss` (1e-4), programación de learning rate coseno de 3e-4 a 3e-5 y 600 pasos de warmup. La pérdida de entropía cruzada en el paso 17.000 era de aproximadamente 3,15. No se menciona RLHF ni DPO: es un modelo base sin alinear.

## Capacidades

- Generación de texto en bengalí: continuación de frases y párrafos coherentes a corto plazo, con el tokenizador especializado como principal ventaja.
- Modelado de lenguaje y perplejidad: útil como base para evaluación y para experimentos de dinámica de entrenamiento.
- Comprensión limitada de inglés: el corpus incluye inglés incidental (code-switching), suficiente para frases sueltas pero no para generación fiable.
- Punto de partida para ajuste fino: pensado explícitamente como base para SFT y LoRA en bengalí.
- Sin soporte de tool calling ni function calling: no se documenta ninguna capacidad de este tipo.
- Sin capacidades de agente ni razonamiento multi-paso: es un modelo base, no un asistente.
- Sin visión, audio ni modo de razonamiento (thinking): no disponible.
- Multilingüismo muy restringido: solo bengalí e inglés, y este último de forma marginal.

## Casos de uso

- Ajuste fino supervisado (SFT) para bengalí: el modelo sirve como base para entrenar un asistente conversacional o un modelo de instrucciones en bengalí con LoRA, aprovechando su tokenizador eficiente y su licencia permisiva.
- Generación de texto bengalí de dominio general: continuación de artículos, párrafos descriptivos o textos breves donde no se requiera precisión factual, con parámetros de muestreo conservadores (repetition_penalty ≥ 1,2).
- Investigación en tokenización de lenguas de bajos recursos: el modelo y su tokenizador permiten reproducir y comparar métricas de fertilidad frente a tokenizadores multilingües mayores.
- Experimentos de dinámica de entrenamiento y scaling: al conservar checkpoints intermedios con Git tags (`revision="step-17000"`), facilita el análisis reproducible de curvas de pérdida y del efecto del annealing del learning rate.
- Evaluación de perplejidad en bengalí: puede usarse como referencia ligera para medir perplejidad sobre corpus bengalíes (Belebele, OPUS-100) en entornos con recursos limitados.
- Prototipado educativo y demos: al caber en GPUs de consumo y ejecutarse vía transformers, es adecuado para talleres, demostraciones y pruebas de concepto de NLP en bengalí.
- Generación de datos sintéticos bengalíes para aumento de corpus: con supervisión humana, puede producir borradores de texto que luego se filtran y corrigen.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del tokenizador y la perplejidad en zero-shot. No hay resultados de MMLU, HumanEval, GSM8K ni similares.

Eficiencia del tokenizador (fertilidad, 1.000 frases paralelas bn-en de OPUS-100, test):

| Tokenizador | Vocabulario | Fertilidad BN ↓ | Caracteres/token BN ↑ | Fertilidad EN ↓ |
|---|---|---|---|---|
| Bangla-SLM-150M (propio) | 32.000 | 1,710 | 3,380 | 1,467 |
| Qwen2.5 (multilingüe) | 151.665 | 6,122 | 0,944 | 1,298 |
| TinyLlama-1.1B (Llama-2) | 32.000 | 7,465 | 0,774 | 1,477 |

Perplejidad zero-shot (FP32, contexto 1.024, stride 512):

| Checkpoint | Tokens vistos | Belebele BN ↓ | OPUS-100 BN ↓ | WikiText-2 EN ↓ |
|---|---|---|---|---|
| step-17000 (v1.0) | 1,11 B | 67,21 | 109,53 | 185,72 |

La perplejidad elevada en WikiText-2 en inglés es esperada, según el autor, porque el corpus de preentrenamiento es estrictamente bengalí con inglés incidental.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, los 155,34 M de parámetros ocupan aproximadamente 0,31 GB; con overhead de activaciones y contexto de 1.024 tokens, el consumo real ronda 0,5–1 GB. En FP32, unos 0,62 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor entrenó sobre 2× Tesla T4, lo que da una idea del perfil de recursos.
- GPU de consumo: cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y en GPUs integradas con suficiente memoria compartida; también puede ejecutarse en CPU para pruebas.
- Opciones de despliegue: transformers (referencia), text-generation-inference (el tag `text-generation-inference` está presente), y en principio llama.cpp/Ollama si se generan pesos GGUF, aunque la información no confirma que existan conversiones publicadas.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, se espera generación en tiempo real en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Bangla-SLM-150M | 155,34 M | 1.024 | bn, en | Apache 2.0 | Tokenizador bengalí de 32K, preentrenado desde cero, checkpoint intermedio |
| TinyLlama-1.1B | 1,1 B | 2.048 | en (principalmente) | Apache 2.0 | Mayor tamaño y contexto, pero fertilidad bengalí 4,37× peor según el autor |
| Qwen2.5 (versión pequeña) | varía (no disponible en la información) | no disponible | multilingüe | según variante | Tokenizador de 151K con fertilidad bengalí 3,58× peor según el autor |

La comparación con alternativas específicas para bengalí de tamaño similar no está disponible en la información proporcionada. Los datos de fertilidad permiten situar al modelo frente a TinyLlama y Qwen2.5, pero no hay benchmarks de calidad de generación comparables.

## Limitaciones y advertencias

- Modelo base sin alinear: no es un asistente conversacional; responde mejor a continuación de texto que a instrucciones.
- Checkpoint intermedio: en el paso 17.000 de 36.000, el learning rate aún no ha terminado de annealear; se recomienda `repetition_penalty >= 1.2` y `no_repeat_ngram_size=3` para evitar bucles de frases.
- Tokenización de saltos de línea: al entrenarse el tokenizador con `byte_fallback=False`, los caracteres de nueva línea se mapean a `<unk>`; `generation_config.json` suprime `<unk>` durante el muestreo (`suppress_tokens=[0]`), pero esto puede afectar al formato del texto generado.
- Alucinación factual: con 155 M de parámetros y 1,11 B de tokens, puede inventar hechos, fechas y entidades nombradas.
- Contexto corto: 1.024 tokens limita tareas de contexto largo, resumen de documentos extensos y conversaciones multi-turno prolongadas.
- Dominio lingüístico restringido: el inglés es incidental; no debe usarse para generación fiable en inglés.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse sobre web bengalí y Wikipedia puede heredar sesgos de esas fuentes; no hay evaluación de sesgos publicada.
- Licencia: Apache 2.0 permite uso comercial, pero al ser un modelo base conviene validar el comportamiento antes de desplegarlo en producción.
- Tamaño del repositorio: 69,6 GB por la conservación de múltiples checkpoints; la descarga completa es costosa si solo se necesita un checkpoint (usar `revision="step-17000"`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Safinul/Bangla-SLM-150M
- Checkpoint concreto: https://huggingface.co/Safinul/Bangla-SLM-150M/tree/step-17000
- Dataset de preentrenamiento (web): https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset de preentrenamiento (Wikipedia): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset de evaluación del tokenizador (OPUS-100): https://huggingface.co/datasets/Helsinki-NLP/opus-100
- Dataset de evaluación de perplejidad (Belebele): https://huggingface.co/datasets/facebook/belebele
