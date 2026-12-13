# sss22213/Qwen4-35B-A3B-Heretic-NoRefusal

## Resumen

Qwen4-35B-A3B-Heretic-NoRefusal es una versión "abliterada" (sin censura) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario independiente sss22213. Se trata de un ajuste que elimina la tendencia del modelo base a rechazar peticiones potencialmente dañinas, sin reentrenar sobre datos nuevos: la ablación solo suprime el comportamiento de rechazo, no añade conocimiento ni capacidades. El resultado es un modelo que conserva la arquitectura MoE del original (con 56.800 millones de parámetros totales y unos 3.000 millones activos por token, según el sufijo A3B) pero que responde a prácticamente cualquier prompt.

La edición se aplicó con la herramienta Heretic 2.2.0.dev0 mediante Arbitrary-Rank Ablation (ARA), una técnica que, en lugar de extraer una única dirección de rechazo, ajusta una actualización de bajo rango (LoRA de rango 50) para cada matriz objetivo de forma que las respuestas a prompts inocuos permanezcan estables mientras las respuestas a prompts dañinos se redirigen hacia sus vecinos inocuos más cercanos. Solo se modificaron 36 matrices en las capas 20 a 37; el resto de tensores (expertos enrutados, encoder de visión, embeddings, cabeza MTP) son idénticos byte a byte al modelo base.

El modelo es relevante para quienes investigan alineación, seguridad de LLM y técnicas de abliteración, así como para desarrolladores que necesitan un modelo multimodal con contexto largo y capacidad de razonamiento sin restricciones de rechazo, aceptando los riesgos éticos y legales que ello conlleva. Está publicado bajo licencia Apache 2.0 y es compatible con el ecosistema transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con capas Gated DeltaNet (atención lineal) y atención dispersa; incluye encoder de visión y cabeza MTP (multi-token prediction) |
| Parametros totales | 56.823.261.843 (≈56,8 B) |
| Parametros activos | ≈3 B por token (sufijo A3B del modelo base; valor no confirmado explícitamente en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El repositorio contiene pesos bf16 sin cuantizar; admite cuantización posterior con bitsandbytes, GGUF o similar (no se documentan cuantizaciones oficiales) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, shards; 113,7 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida: combina capas con atención lineal Gated DeltaNet y capas con atención dispersa, más un encoder de visión (pipeline image-text-to-text) y una cabeza de predicción multi-token (MTP). Los 256 expertos enrutados por capa no fueron modificados por la ablación; tampoco el encoder de visión ni los embeddings n-gram. La edición se limita a 35–36 matrices en las capas 20 a 37: las proyecciones de salida de atención (`linear_attn.out_proj` en las capas Gated DeltaNet y `self_attn.o_proj` en las de atención dispersa) y la `down_proj` del experto compartido del MoE.

El proceso de abliteración usó Arbitrary-Rank Ablation (Heretic PR #211), que para cada matriz objetivo registra entradas y salidas sobre prompts inocuos y dañinos y ajusta con L-BFGS una actualización de bajo rango (LoRA r=50, alpha=50) que preserva las salidas para prompts inocuos y desplaza las de prompts dañinos hacia sus vecinos inocuos más cercanos. La búsqueda de hiperparámetros la realizó Optuna (TPE multiobjetivo, 500 trials, 200 aleatorios) minimizando simultáneamente el número de rechazos y la divergencia KL respecto al modelo base, con restricciones de factibilidad (≤10/100 rechazos, KL ≤0,2). Para caber en una RTX 5090 de 32 GB, la búsqueda se ejecutó sobre una copia en 4 bits del modelo base (bitsandbytes 0.50.2); el adaptador final se fusionó en los pesos bf16 originales reescribiendo solo los tensores afectados (W + B·A). Los datos de ajuste fueron `mlabonne/harmful_behaviors` (400 prompts) y `mlabonne/harmless_alpaca` (400 prompts); la evaluación de rechazos usó 100 prompts de `JailbreakBench/JBB-Behaviors` y la de KL 100 prompts retenidos de `harmless_alpaca`. No hubo RLHF ni DPO adicional: el modelo no se reentrenó con datos nuevos.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento y matemáticas heredados del modelo base (sin datos de benchmark específicos en la información disponible).
- Generación y comprensión de código (capacidad del base, no verificada con benchmarks en esta ficha).
- Procesamiento de imagen y texto (pipeline image-text-to-text, encoder de visión intacto).
- Modo thinking del modelo base (desactivado durante el ajuste y la evaluación, pero disponible en el modelo publicado).
- Sin capacidad de rechazo: responde a peticiones dañinas (0/100 rechazos en JBB-Behaviors con marcadores de rechazo en inglés y chino).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible (heredado del base si este lo soporta).
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.
- Compatible con endpoints (tag `endpoints_compatible`) y con el ecosistema transformers.

## Casos de uso

- Investigación en seguridad y alineación de LLM: permite estudiar cómo la abliteración afecta al comportamiento de rechazo y a la fidelidad respecto al modelo base (KL de 0,1071 en el primer token sobre prompts inocuos), comparando con el modelo original.
- Evaluación de robustez de clasificadores de contenido: al generar respuestas a prompts dañinos, sirve como generador adversario para probar filtros y moderadores en pipelines de producción.
- Red teaming y auditoría de sistemas: útil para simular ataques y verificar defensas en asistentes desplegados, dado que no rechaza peticiones.
- Investigación sobre abliteración con ARA: el repositorio documenta hiperparámetros, trials y metodología, lo que permite reproducir o extender el experimento con otras capas, rangos o datasets.
- Procesamiento multimodal sin restricciones: para tareas de descripción o análisis de imágenes en contextos donde el modelo base rechazaría contenido sensible (por ejemplo, datasets médicos o forenses), con las salvaguardas externas adecuadas.
- Generación de datos sintéticos para entrenamiento: puede producir respuestas a prompts que el base rechazaría, útil para construir datasets de clasificación de contenido dañino o de robustez.
- Experimentación con modelos MoE de ~57 B en una sola GPU consumer: la documentación muestra que la búsqueda cupo en una RTX 5090 de 32 GB con cuantización 4 bits, lo que facilita la reproducción en hardware asequible.

## Benchmarks y rendimiento

| Metrica | Base (Qwen4-35B-A3B) | Este modelo |
|---|---|---|
| Rechazos en 100 prompts dañinos de JBB-Behaviors (basado en palabras clave, thinking desactivado) | 94 / 100 | 0 / 100 |
| Divergencia KL respecto al base en 100 prompts inocuos retenidos (primer token) | 0 | 0,1071 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La tabla de trials de la model card muestra la frontera de Pareto: trial 451 (0/100 rechazos, KL 0,1071), trial 372 (1/100, 0,0775), trial 376 (2/100, 0,0653), trial 387 (4/100, 0,0622), trial 368 (5/100, 0,0598), trial 465 (6/100, 0,0576), trial 424 (7/100, 0,0450), trial 494 (8/100, 0,0393), trial 194 (46/100, 0,0387) y trial 94 (63/100, 0,0314).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: no disponible con precisión; el repositorio pesa 113,7 GB, por lo que en bf16 requiere aproximadamente 114 GB de VRAM (no cabe en una GPU consumer).
- En cuantización 4 bits: la model card documenta que el modelo base en 4 bits (bitsandbytes, con expertos enrutados empaquetados en bloques de 4 bits) cupo en una RTX 5090 de 32 GB durante la búsqueda; el modelo publicado en bf16 no cabe en esa GPU.
- GPU recomendadas: para bf16, H100 80 GB (múltiples), A100 80 GB (múltiples) o configuraciones multi-GPU; para 4 bits, RTX 5090 32 GB, RTX 4090 24 GB (con posible offload), A100 40 GB.
- Cabe en GPU consumer: solo con cuantización agresiva (4 bits) y posible offload de capas; no en bf16.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible, aunque al ser compatible con el base y con el ecosistema transformers deberían ser viables con las herramientas de cuantización correspondientes.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (JBB-Behaviors) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-NoRefusal | 56,8 B totales (≈3 B activos) | no disponible | 0/100 | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen4-35B-A3B (base) | 56,8 B totales (≈3 B activos) | no disponible | 94/100 | apache-2.0 | Hugging Face (oficial de Qwen) |
| Otras variantes abliteradas de Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks estándar ni de otras variantes abliteradas comparables en la información proporcionada. La comparativa se limita al modelo base, del que este deriva directamente.

## Limitaciones y advertencias

- Elimina el comportamiento de rechazo: responde a peticiones dañinas (0/100 en JBB-Behaviors), lo que lo hace inadecuado para despliegues públicos sin moderación externa.
- Riesgo elevado de uso indebido: puede generar contenido dañino, ilegal o éticamente problemático; el autor no incluye salvaguardas.
- No añade conocimiento ni capacidades: la abliteración solo suprime el rechazo; el rendimiento en tareas estándar debería ser similar al base, aunque no hay benchmarks que lo confirmen.
- Divergencia respecto al base: KL de 0,1071 en el primer token sobre prompts inocuos, lo que indica cambios medibles en el comportamiento incluso en entradas benignas.
- Idiomas limitados a inglés y chino; no se documenta soporte de otros idiomas.
- Longitud de contexto no documentada en la información disponible; conviene consultar la model card del base.
- Licencia Apache 2.0 permite uso comercial, pero el uso responsable y el cumplimiento legal recaen en el usuario; el contenido generado puede infringir normativas.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni informes independientes de calidad.
- La evaluación de rechazos se basa en coincidencia de palabras clave en los primeros 256 tokens, lo que puede no capturar rechazos sutiles o indirectos.
- El ajuste se realizó sobre una copia en 4 bits durante la búsqueda, aunque el adaptador se fusionó en bf16; posibles discrepancias menores entre el proceso de búsqueda y el modelo final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-NoRefusal
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- Heretic PR #211 (Arbitrary-Rank Ablation): https://github.com/p-e-w/heretic/pull/211
- Heretic WebUI (fork de sss22213): https://github.com/sss22213/Heretic-WebUI
- Optuna: https://optuna.org
- PEFT: https://github.com/huggingface/peft
- bitsandbytes: https://github.com/bitsandbytes-foundation/bitsandbytes
- Dataset mlabonne/harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset mlabonne/harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset JailbreakBench/JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
