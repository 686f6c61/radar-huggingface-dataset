# Sameer0313/uqab-0.1

## Resumen

Uqab 0.1 (عُقاب 0.1) es un modelo de lenguaje bilingüe kashmiri-inglés desarrollado por Sameer0313, obtenido mediante ajuste fino supervisado (SFT) y preentrenamiento continuado (CPT) con LoRA sobre el modelo base Qwen/Qwen3.5-4B. El modelo emplea la arquitectura `Qwen3_5ForCausalLM` de tipo texto, con aproximadamente 4.206B parámetros y licencia Apache 2.0. Su propósito es cubrir la brecha de recursos para el kashmiri en escritura perso-árabe (کٲشُر), un idioma de bajos recursos con escasa representación en los grandes modelos multilingües.

La relevancia de este checkpoint radica en que es un experimento temprano (v0.1) que demuestra que es viable adaptar un modelo base de 4B parámetros a un idioma de bajos recursos con un corpus limpio relativamente pequeño (~2.14M palabras en kashmiri) y una pipeline de dos etapas con LoRA. El autor lo presenta explícitamente como un checkpoint experimental, adecuado para identidad, saludos, traducción corta EN↔KS y gramática básica, pero limitado en prosa larga o preguntas factuales especializadas exclusivamente en kashmiri.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo `Qwen3_5ForCausalLM` (Gated DeltaNet + capas de atención) |
| Parametros totales | 4.206B (según model card del autor; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente bf16/fp32) |
| Idiomas soportados | Kashmiri (ks, perso-árabe) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-4B, un transformer de tipo `Qwen3_5ForCausalLM` que combina capas Gated DeltaNet con capas de atención clásicas. El ajuste se realizó con LoRA de rango 64 y alpha 128 sobre 12 proyecciones lineales de texto, con pesos maestros en fp32 y autocast en bf16, enmascaramiento de pérdida solo en el turno del asistente y `enable_thinking=False`. El entrenamiento se ejecutó en Modal sobre una A100-80GB.

El proceso constó de dos etapas. La primera, preentrenamiento continuado (CPT), usó 3.878 bloques empaquetados de 2.048 tokens (~7.94M tokens, 2.14M palabras limpias en kashmiri, 0.54 marcas por palabra) durante 242 pasos con lr=1e-4 coseno, reduciendo la pérdida de 3.4815 a 1.9183 y la val_loss de 2.9714 (base) a 1.9491. La segunda, SFT, empleó 24.497 ejemplos curados (1.281 en validación, 0.798 marcas por palabra) durante 1.530 pasos (2 épocas) con lr=5e-5 coseno, alcanzando una val_loss mínima de 0.9721 en el paso 1.528 (una reducción del 67,3% respecto al base). Se excluyeron estrictamente del entrenamiento FLORES+ devtest, FLORES+ dev, ud-kashmiri-zaan y sondas de gramática/errores reservadas.

## Capacidades

- Generación de texto conversacional bilingüe kashmiri-inglés con etiquetas think desactivadas (`enable_thinking=False`).
- Identidad y saludos en kashmiri (perso-árabe) e inglés.
- Traducción corta EN↔KS y KS→EN.
- Gramática básica del kashmiri y conversión de escritura (perso-árabe).
- Vocabulario central del kashmiri con diacríticos correctos.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional bilingüe para hablantes de kashmiri: el modelo puede mantener diálogos multi-turno cortos en kashmiri e inglés, útil como primer prototipo de chatbot para una comunidad con escasos recursos lingüísticos, siempre que se validen las respuestas.
- Traducción de frases cortas EN↔KS en aplicaciones de mensajería o atención al ciudadano: adecuado para textos breves (saludos, instrucciones simples) gracias a su entrenamiento SFT en pares bilingües, aunque con calidad limitada (28,39 chrF++ EN→KS en FLORES+ dev).
- Generación de contenido educativo básico en kashmiri: puede producir explicaciones cortas, listas de vocabulario y ejercicios de gramática elemental, aprovechando el corpus CPT de ~2.14M palabras.
- Normalización y conversión de escritura perso-árabe: útil para pipelines de preprocesamiento de texto kashmiri que requieran añadir diacríticos o estandarizar la ortografía.
- Prototipado de investigación en NLP de bajos recursos: sirve como línea base reproducible (Apache 2.0, LoRA fusionado) para comparar estrategias de CPT+SFT en idiomas con corpus limitados.
- Filtrado y clasificación de textos bilingües: puede etiquetar o resumir brevemente documentos en kashmiri/inglés en tareas de moderación o curación de datasets, con supervisión humana.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| FLORES+ dev (EN → KS, n=80, greedy) | chrF++ | 28,39 |
| FLORES+ dev (EN → KS, n=80, greedy) | BLEU | 4,67 |
| FLORES+ dev (KS → EN, n=80, greedy) | chrF++ | 54,56 |
| FLORES+ dev (KS → EN, n=80, greedy) | BLEU | 27,87 |
| Val loss (base → post-CPT → mejor SFT) | loss | 2,9714 → 1,9491 → 0,9721 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repo es de 8,4 GB, lo que sugiere pesos en bf16/fp32 y una huella de inferencia del orden de 8-16 GB según cuantización.
- GPU recomendadas: no disponible; el entrenamiento se realizó en A100-80GB, pero no se documentan requisitos de inferencia.
- Cabe en GPU de consumo: no disponible (el tamaño del repo de 8,4 GB sugiere que podría caber en GPUs de 16-24 GB en bf16, pero no está confirmado).
- Opciones de despliegue: `transformers >= 5.0` con `AutoModelForCausalLM` y `device_map="auto"` (documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Uqab 0.1 | 4.206B | No disponible | ks, en | Apache 2.0 | Fine-tune LoRA de Qwen3.5-4B, v0.1 experimental |
| Qwen/Qwen3.5-4B (base) | 4.206B | No disponible | Multilingüe (no detallado) | Apache 2.0 | Modelo base sin adaptación al kashmiri |
| Sameer0313/kashmiri-rotary-it2-1b-en2ks | No disponible | No disponible | ks, en | No disponible | Especialista EN→KS recomendado por el autor para traducción de mayor precisión |
| Sameer0313/kashmiri-rotary-it2-1b-ks2en | No disponible | No disponible | ks, en | No disponible | Especialista KS→EN recomendado por el autor |

## Limitaciones y advertencias

- Checkpoint experimental v0.1: el propio autor advierte de que es un modelo temprano y que las salidas importantes deben verificarse siempre.
- Deslizamientos de vocabulario ocasionales en palabras cotidianas poco frecuentes (por ejemplo, "thank you" en algunos prompts), previstos para corregir en Uqab 0.2.
- Rendimiento limitado en prosa larga o preguntas factuales especializadas exclusivamente en kashmiri, debido al tamaño reducido del corpus limpio (~2.14M palabras).
- Riesgo de deriva hacia urdu o devanagari cuando se solicita kashmiri; el system prompt del autor incluye instrucciones explícitas para evitarlo.
- Mejores resultados con `enable_thinking=False` y `repetition_penalty` entre 1.05 y 1.10.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B también es Apache 2.0 según la model card.
- No se documentan sesgos específicos ni evaluación de seguridad; al ser un modelo de bajos recursos, la cobertura factual y cultural puede ser sesgada o incompleta.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Sameer0313/uqab-0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Especialista EN→KS: https://huggingface.co/Sameer0313/kashmiri-rotary-it2-1b-en2ks
- Especialista KS→EN: https://huggingface.co/Sameer0313/kashmiri-rotary-it2-1b-ks2en
