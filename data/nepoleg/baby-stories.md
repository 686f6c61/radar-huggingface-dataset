# nepoleg/baby-stories

## Resumen

BabyStories GPT es un modelo de lenguaje de tipo GPT entrenado desde cero por el desarrollador independiente nepoleg, con el objetivo de generar cuentos infantiles breves en inglés. Se trata de un experimento de escala reducida: 25,3 millones de parámetros totales, una ventana de contexto de 512 tokens y un vocabulario BPE de 10.000 entradas. El modelo se presenta como un ejercicio de formación casera ("home-trained"), inspirado explícitamente en el curso "makemore" de Andrej Karpathy y en el artículo de Microsoft Research sobre modelos de lenguaje pequeños (arXiv:2305.07759).

La relevancia del modelo es fundamentalmente didáctica y de investigación sobre eficiencia: demuestra que es posible entrenar un transformer con atención multi-cabeza en bf16 sobre un portátil, aplicando técnicas como el enmascaramiento por historia (cada token solo atiende a tokens de su propio cuento) y un decaimiento coseno del learning rate hasta cero. No está pensado para uso en producción ni para tareas generales, sino como referencia reproducible de un pipeline completo de tokenización, entrenamiento y evaluación de un LM de juguete.

El modelo se distribuye en formato safetensors con código personalizado (`custom_code`) y licencia MIT, lo que permite reutilizarlo libremente, incluido uso comercial, aunque sus capacidades prácticas son muy limitadas por tamaño y dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con multi-head attention (estilo GPT) |
| Parametros totales | 25.323.024 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (entrenado en bf16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | inglés (dominio de cuentos infantiles; no se declaran otros) |
| Licencia | MIT |
| Formato de pesos | safetensors (con `custom_code`; se menciona también `best.pt` como checkpoint de entrenamiento) |

Configuración interna declarada: `vocab 10000`, `context 512`, `n_embd 384`, `n_head 6`, `n_layer 12`, `n_ff 1536`.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atención multi-cabeza estándar, activación GELU en la capa feed-forward (sustituyendo a ReLU en la última ejecución) y tokenizador BPE con vocabulario de 10.000 tokens. La innovación técnica principal es el enmascaramiento por historia: en lugar de una máscara causal pura (`is_causal`), se usa una `attn_mask` que restringe la atención al interior de cada cuento, de modo que cada token solo ve tokens posteriores al último `<|endoftext|>` de la ventana. Esto evita que el modelo mezcle contexto entre historias distintas durante el entrenamiento.

El entrenamiento se realizó en bf16 para permitir su ejecución en un portátil. La ejecución final (run 8) usó decaimiento coseno del learning rate hasta cero partiendo de 1e-4, con un conjunto de validación fijo de las primeras 640 ventanas del fichero de validación (20 lotes de 32, 328k tokens). El entrenamiento se pausó en el paso 46k y se reanudó desde `best.pt` conservando estado del modelo, optimizador y scheduler. La pérdida de validación evolucionó de 1,59 (10k) a 1,1785 en el mejor punto (98k), con una mejora de −0,13 por token respecto a la ejecución anterior (run 7). El entrenamiento cubrió aproximadamente 3,0 épocas con pérdida de entrenamiento (~1,16) muy próxima a la de validación, sin señales claras de sobreajuste. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto narrativo breve en inglés, específicamente cuentos infantiles con estructura típica ("Once upon a time...", personajes, conflicto simple, resolución).
- Coherencia local dentro de una historia de hasta 512 tokens gracias al enmascaramiento por historia.
- Tokenización BPE de 10.000 entradas, adecuada para vocabulario infantil sencillo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe: no disponible; el modelo está entrenado y evaluado únicamente en inglés.
- No dispone de modo thinking, visión, audio ni otras capacidades especiales.

## Casos de uso

- Generación de cuentos infantiles de muestra: el modelo produce historias cortas en inglés con estructura narrativa básica, útil para demos educativas sobre cómo funciona un LM.
- Material didáctico para cursos de NLP: sirve como ejemplo reproducible de un pipeline completo (tokenizador BPE, transformer, bucle de entrenamiento, evaluación con pérdida de validación) que se puede ejecutar en un portátil.
- Experimentación con enmascaramiento por documento: el código y la configuración permiten estudiar cómo afecta la `attn_mask` por historia frente a la máscara causal pura en modelos pequeños.
- Pruebas de técnicas de eficiencia: al entrenarse en bf16 y con 25M de parámetros, es un banco de pruebas para comparar activaciones (ReLU vs GELU), schedulers (coseno a cero) y reanudación de checkpoints.
- Generación de datos sintéticos de dominio acotado: puede producir borradores de cuentos para tareas de aumento de datos o para probar pipelines de filtrado y evaluación de texto narrativo.
- Docencia y talleres: permite ilustrar de forma tangible conceptos como perplejidad, sobreajuste, épocas y tamaño de vocabulario con un modelo que cabe en recursos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta métricas de pérdida de validación durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Val loss (paso 10k) | 1,59 |
| Val loss (paso 50k) | 1,26 |
| Val loss (paso 98k, mejor) | 1,1785 |
| Val loss (paso 100k) | 1,1785 |
| Media val loss 91–100k | 1,179 |
| Train loss aproximada | ~1,16 |
| Epocas | ~3,0 |
| Mejora vs run 7 | −0,13 por token (−0,03 por carácter) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16 (25,3M parámetros × 2 bytes ≈ 50 MB de pesos, más overhead de activaciones y contexto); en fp32 rondaría los 100 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también funciona en CPU.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en portátiles sin GPU dedicada.
- Opciones de despliegue: al usar `custom_code` y safetensors, requiere cargar el código del repositorio (probablemente con `trust_remote_code=True`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; por el tamaño, la inferencia es prácticamente instantánea en cualquier hardware moderno.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas por el autor. Como referencia cualitativa de la categoría de modelos pequeños orientados a investigación:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| BabyStories GPT (nepoleg) | 25,3M | 512 | MIT | Entrenado desde cero en un portátil, dominio de cuentos infantiles |
| TinyStories (Microsoft Research, referencia) | no disponible en esta ficha | no disponible | no disponible | Inspiración declarada del proyecto; orientado a estudiar coherencia en modelos pequeños |
| makemore (Karpathy, referencia didáctica) | no disponible en esta ficha | no disponible | no disponible | Curso de referencia, no un modelo publicado comparable directamente |

No se han encontrado comparaciones cuantitativas con alternativas en la información disponible.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: solo genera cuentos infantiles en inglés; no es adecuado para tareas generales de NLP.
- Riesgo de alucinación y de incoherencia narrativa más allá de la ventana de 512 tokens; las historias largas pueden perder consistencia.
- Sesgos: al entrenarse con un corpus no documentado en la información disponible, no se pueden evaluar sesgos de género, culturales o de otro tipo.
- Limitación idiomática: no se declara soporte de castellano ni de otros idiomas; el uso en español no está garantizado.
- Licencia MIT: permite uso comercial y modificación, pero el modelo se distribuye con `custom_code`, por lo que es necesario revisar y confiar en el código del repositorio antes de desplegarlo.
- No apto para producción: sin benchmarks, sin evaluación de seguridad, sin documentación de dataset de entrenamiento y con solo 74 descargas, debe tratarse como un experimento reproducible, no como un componente listo para sistemas reales.
- El checkpoint `best.pt` mencionado en la model card es un artefacto de entrenamiento; el formato principal distribuido es safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/nepoleg/baby-stories
- Repositorio GitHub: https://github.com/nepoleg/baby-stories
- Paper de referencia (TinyStories, arXiv:2305.07759): https://arxiv.org/abs/2305.07759
- Paper "Attention Is All You Need": https://arxiv.org/abs/1706.03762
- Curso "makemore" de Andrej Karpathy: https://github.com/karpathy/makemore
