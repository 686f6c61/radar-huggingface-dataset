# SLM-Records/liodon-ai__slm-10m

## Resumen

SLM-10M es un modelo de lenguaje causal de 9,97 millones de parámetros entrenado desde cero por Liodon AI (repositorio `liodon-ai/slm-10m`, publicado en el Hub bajo el espacio `SLM-Records/liodon-ai__slm-10m`). Su objetivo declarado es competir en el nivel `<10M` de la Open SLM Leaderboard, una categoría de modelos de lenguaje muy pequenos (SLM) orientada a investigación y despliegue en el borde.

No es un modelo generativo de propósito general: el autor lo define explícitamente como un artefacto de investigación optimizado para tareas de comprensión del lenguaje (NLU) mediante puntuación por verosimilitud, como preguntas de opción múltiple, ranking de continuaciones y evaluación de perplejidad. Con 1.024 tokens de contexto, un vocabulario de 8.192 tokens y 25.000 millones de tokens de entrenamiento, su relevancia actual radica en servir de referencia reproducible para estudios de ablación de arquitectura, recetas de entrenamiento a escala reducida y benchmarking de eficiencia en dispositivos.

La arquitectura es un transformer causal convencional con atención de consultas agrupadas (GQA), SwiGLU, RoPE con theta de 100.000, RMSNorm y QK-Norm, siguiendo las recetas de modelos como Qwen3, Gemma 2 y la familia SmolLM. Se distribuye bajo licencia Apache 2.0 en formato safetensors con código personalizado (`custom_code`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con GQA, QK-Norm, SwiGLU, RoPE (theta=100k) y RMSNorm |
| Parametros totales | 9.968.640 (aproximadamente 10M; 12.065.792 segun metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (el modelo se publica en bfloat16; no se enumeran formatos cuantizados) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con `custom_code` que requiere `trust_remote_code=True` |

Detalles adicionales de arquitectura:

| Componente | Configuracion |
|---|---|
| Hidden size | 256 |
| Capas | 12 |
| Cabezas Q / KV | 8 / 2 (GQA) |
| Dimension de cabeza | 32 |
| Intermedio FFN | 640 |
| Vocabulario | 8.192 tokens |
| Prevision | bfloat16 |
| Amarre de pesos | Embedding compartido con LM head |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 12 capas y dimension oculta 256, con 8 cabezas de consulta y 2 cabezas de clave/valor (GQA), dimension de cabeza 32 y capa de alimentación hacia delante con intermedio de 640 y activación SwiGLU. La normalización usa RMSNorm con promoción a fp32, la codificación posicional es RoPE con theta de 100.000, y la atención incorpora QK-Norm para evitar la explosión de los logits de atención. El autor cita como referencias de diseño GPT-X2 (nomenclatura de la model card), Qwen3 y Gemma 2, además de añadir una pérdida Z que estabiliza el entrenamiento temprano y se desactiva tras 31.000 millones de tokens, y una inicialización escalada de residuos para mantener acotada la varianza del flujo residual. Los pesos del embedding están amarrados con la LM head.

El entrenamiento procesó 25.000 millones de tokens (25B) con una mezcla de FineWeb-Edu (55%), Cosmopedia-v2 (25%), FineWeb-HQ (10%) y FineMath (10%). Se usó AdamW fusionado con lr inicial de 3e-3, lr mínimo de 3e-4, betas (0,9; 0,95), weight decay de 0,1 y grad clip de 1,0; el calendario consistió en 1.000 pasos de warmup, fase estable y decaimiento coseno en el último 15% de los pasos. El lote global fue de 512.000 tokens por paso (micro-lote de 32, acumulación de gradiente de 16 y longitud de secuencia de 1.024). El hardware fue NVIDIA GB10 en bfloat16 con `torch.compile`. No se menciona ajuste posterior con RLHF, DPO ni instrucciones.

## Capacidades

- Puntuación por verosimilitud y ranking de candidatos: el uso principal es calcular la log-verosimilitud de completaciones candidatas y elegir la más alta, tal como muestra el ejemplo de la model card con `cross_entropy`.
- Preguntas de opción múltiple (multiple-choice QA) en formato zero-shot, evaluadas sobre ARC, HellaSwag, PIQA y ArithMark.
- Ranking de continuaciones de texto y de relevancia documental mediante perplejidad.
- Evaluación de perplejidad sobre corpus de texto retenido para medir ajuste del modelo.
- Estudio de ablaciones de arquitectura y eficiencia a escala menor de 10M de parámetros.
- Generación de texto causal técnicamente posible (pipeline `text-generation`), pero no recomendada por el autor: el vocabulario y la capacidad son insuficientes para texto fluido.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no; solo inglés.
- Capacidades de visión, audio o modo de razonamiento explícito (etiquetas think): no disponibles.

## Casos de uso

- Benchmarking de modelos de lenguaje muy pequenos: puntuar candidatos en tareas de opción múltiple (ARC, HellaSwag, PIQA) con el flujo de log-verosimilitud documentado, para reproducir el nivel `<10M` de la Open SLM Leaderboard de forma local.
- Ranking de relevancia documental: comparar la perplejidad de un documento candidato condicionado a una consulta y ordenar resultados en un pipeline de recuperación ligero.
- Estudios de ablación de arquitectura: reentrenar variantes con cambios en GQA, QK-Norm, Z-loss o amarre de pesos manteniendo la receta (25B tokens, 512K tokens/paso) como línea base reproducible en una única GPU NVIDIA GB10.
- Medición de calidad de datos: usar la perplejidad del modelo sobre corpus retenidos para comparar mezclas de datos (fineweb-edu, cosmopedia, finemath) en experimentos de investigación.
- Clasificación por opción múltiple en entornos offline de baja capacidad: ejecutar la puntuación de candidatos en hardware de borde, ya que los pesos ocupan aproximadamente 20 MB en bfloat16 y caben en GPU de consumo, CPU o aceleradores integrados.
- Eficiencia y despliegue en el borde: medir latencia y uso de memoria de transformadores de 10M en dispositivos limitados como referencia para la categoría `edge-ai` del Hub.
- Evaluación educativa en investigación NLP: validar preguntas de aritmética y sentido común con el benchmark ArithMark-2.0 y la puntuación de candidatos del script del autor.

## Benchmarks y rendimiento

Evaluación zero-shot según la model card, sobre los benchmarks de la Open SLM Leaderboard:

| Benchmark | Resultado |
|---|---|
| HellaSwag (acc_norm) | 26,53% |
| ARC-Easy (acc_norm) | 30,47% |
| ARC-Challenge (acc_norm) | 25,00% |
| PIQA (acc_norm) | 50,92% |
| ArithMark-2.0 | 24,32% |
| Media | 32,38% |

La media se define como (HellaSwag + (ARC-Easy + ARC-Challenge) / 2 + PIQA + ArithMark) / 4. Los resultados se obtuvieron con `lm-evaluation-harness` de EleutherAI y el script de evaluación personalizado de ArithMark-2.0. No se publican comparativas directas contra otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20 MB de pesos en bfloat16 (9,97M parámetros) más la memoria de activaciones y caché KV para 1.024 tokens; el modelo cabe sobradamente en cualquier GPU de consumo, en CPU y en dispositivos de borde.
- GPU recomendadas: la información del autor cita NVIDIA GB10 para entrenamiento; para inferencia no se especifica hardware concreto, pero por tamaño cualquier GPU moderna (A100, H100, RTX 4090, e incluso integradas) es suficiente.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con al menos un par de GB de VRAM, y es desplegable en CPU sin cuantización (los pesos en bf16 son del orden de decenas de MB).
- Opciones de despliegue: la model card solo muestra uso con `transformers` (`AutoModelForCausalLM` con `torch.bfloat16` y `trust_remote_code=True`). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI; la presencia de `custom_code` obliga a `trust_remote_code=True` en HF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se publican comparativas directas contra otros modelos en la información disponible. Como referencia de categoría se citan en la model card GPT-X2, Qwen3, Gemma 2 y SmolLM como inspiración de recetas, pero no como pares de comparación con resultados.

| Modelo | Parámetros | Contexto | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| SLM-10M | 9,97M | 1.024 tokens | Apache 2.0 | Media 32,38% en benchmark del autor |
| SmolLM (familia) | no disponible | no disponible | no disponible | no disponible |
| GPT-X2 / Qwen3 / Gemma 2 | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigación, no un modelo de generación libre: el autor advierte que a 10M de parámetros y con vocabulario de 8.192 tokens no produce texto fluido y no es apto para chat, generación abierta ni seguimiento de instrucciones.
- Riesgo de alucinación y salidas incoherentes alto en modo generativo; el uso previsto es de puntuación por verosimilitud, no de generación.
- Solo inglés (`language: en`); no hay soporte multilingüe.
- Ventana de contexto de 1.024 tokens, insuficiente para conversaciones largas, documentos extensos o razonamiento multi-paso.
- Sin ajuste por RLHF, DPO ni instrucciones: no se ha alineado con preferencias humanas ni formato de chat.
- Los resultados del benchmark son bajos en términos absolutos (media 32,38%), que es coherente con la escala del modelo; no deben interpretarse como capacidad de uso productivo en tareas NLU reales sin validación.
- Licencia Apache 2.0 permite uso comercial y modificación, pero no hay garantías ni compromiso de mantenimiento; el repo tiene 0 descargas y 0 likes en el momento de la consulta, y se publicó el 31 de diciembre de 2026.
- Requiere código personalizado (`trust_remote_code=True`), lo que introduce una dependencia no auditada de código del autor al cargar el modelo.
- Discrepancia de parámetros: la model card indica 9.968.640 y los metadatos del Hub indican 12.065.792; conviene verificar al cargarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SLM-Records/liodon-ai__slm-10m
- URL de referencia del autor: https://huggingface.co/liodon-ai/slm-10m
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset ArithMark-2.0: https://huggingface.co/datasets/AxiomicLabs/ArithMark-2.0
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
