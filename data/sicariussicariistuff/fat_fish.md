# SicariusSicariiStuff/Fat_Fish

## Resumen

Fat_Fish es un modelo de lenguaje experimental desarrollado por el usuario independiente SicariusSicariiStuff, construido a partir de mistralai/Mistral-Nemo-Base-2407. Se trata de un ejercicio de "upscale" arquitectónico combinado con poda (prune): el autor amplió el número de capas de 40 a 56 y los cabezales de atención de 32 a 48, al tiempo que redujo el tamaño intermedio de 14336 a 12608. El resultado es un transformer denso de aproximadamente 16.590 millones de parámetros, frente a los 12.000 millones del Nemo original.

El modelo parte de la premisa de que Mistral Nemo sigue siendo una base densa valiosa y muy receptiva al fine-tuning, en un ecosistema dominado por arquitecturas MoE. Tras una continuación de preentrenamiento (CPT) de unos 3000 millones de tokens, el autor afirma que el modelo mantiene coherencia, sigue instrucciones y ha incorporado conocimiento nuevo, incluyendo hebreo moderno. El proyecto se presenta explícitamente como un paso intermedio y experimental, no como un modelo listo para producción.

La relevancia de Fat_Fish es fundamentalmente metodológica: documenta una aproximación al upscale que no recurre a los "stack merges" habituales de mergekit ni anula las proyecciones down_proj, sino que modifica la arquitectura y la entrena. Su licencia Apache 2.0 y su publicación abierta lo convierten en un banco de pruebas para quienes investigan ampliación de modelos densos y estrategias de fine-tuning selectivo por capas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral Nemo) |
| Parámetros totales | 16.591.672.320 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (base Nemo: 128000 tokens; no confirmado para este modelo) |
| Tipos de cuantización | no especificados por el autor; el modelo se publica en safetensors y el autor indica que se comporta bien bajo cuantización |
| Idiomas soportados | inglés (declarado); el autor menciona incorporación de hebreo moderno en el corpus |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Fat_Fish es un transformer denso con atención multi-cabeza estándar, modificado respecto a Mistral Nemo en cuatro dimensiones: el tamaño oculto se mantiene en 5120, el tamaño intermedio baja de 14336 a 12608, las capas suben de 40 a 56 y los cabezales de atención pasan de 32 a 48. Los cabezales clave/valor se incrementan de 8 a 12, una elección deliberada del autor que reconoce que 12 no es un divisor limpio de 48, pero que en la práctica ofreció un equilibrio entre representación de contexto y coste de memoria y cómputo, manteniéndose estable en entrenamiento, inferencia y cuantización.

El entrenamiento consistió en una continuación de preentrenamiento sobre aproximadamente 3000 millones de tokens con una mezcla declarada: 50 % de contenido escrito por humanos (ensayos, blogs, foros, diálogo natural), 20 % de conocimiento de fandoms y lore (con énfasis en Morrowind, Fallout y Kenshi), 16 % de corpus de hebreo moderno, 4 % de datos instructivos sintéticos y 10 % de fuentes mixtas. El autor inyectó ruido en varias zonas y duplicó tensores para forzar el aprendizaje de material nuevo, sin anular ninguna capa ni proyección down_proj, a diferencia de los upscales convencionales basados en stack merges. No se documentan fases de RLHF ni DPO.

## Capacidades

- Generación de texto coherente y seguimiento de instrucciones, según la validación cualitativa del autor.
- Conocimiento de dominio específico en lore de videojuegos (Morrowind, Fallout, Kenshi) gracias al 20 % del corpus dedicado a fandoms.
- Comprensión y generación en hebreo moderno, incorporado vía el 16 % del corpus de entrenamiento.
- Capacidad de continuación de texto y respuesta a prompts instructivos, aunque el modelo se distribuye como base y no como modelo afinado para instrucciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a inglés y hebreo según el corpus declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación sobre upscale de modelos densos: sirve como referencia reproducible para estudiar cómo afectan el aumento de capas y cabezales a la coherencia y a la convergencia, comparando con el Nemo original bajo el mismo pipeline de evaluación.
- Fine-tuning selectivo por capas: el autor recomienda análisis de similitud entre capas y entrenar solo las más redundantes manteniendo el resto congeladas; es un escenario idóneo para experimentar con técnicas de PEFT y congelación parcial.
- Base para modelos de rol y narrativa de videojuegos: el corpus de lore de Morrowind, Fallout y Kenshi lo hace adecuado como punto de partida para fine-tunes de ambientación, siempre que se valide la fidelidad factual.
- Desarrollo de modelos en hebreo: la inclusión de un 16 % de hebreo moderno lo convierte en una base poco habitual para fine-tunes orientados a ese idioma, aunque requiere evaluación específica.
- Experimentación con cuantización: el autor reporta estabilidad bajo cuantización con 12 cabezales KV, lo que permite probar GGUF y otros formatos en hardware de consumo para estudiar la degradación.
- Benchmarking de metodologías de poda y expansión: útil en entornos académicos para contrastar la hipótesis de que el upscale con entrenamiento supera a los stack merges con down_proj anulada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas cuantitativas (MMLU, HumanEval, GSM8K ni otras) y basa sus afirmaciones en observación cualitativa: coherencia, seguimiento de instrucciones y adquisición de conocimiento nuevo.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 33 GB solo para pesos, más overhead de activaciones y caché KV; requiere GPUs de 40 GB o más (A100 40 GB, A100 80 GB, H100).
- Cuantización a 8 bits: aproximadamente 17 GB de pesos, viable en RTX 4090 (24 GB) y A6000 (48 GB).
- Cuantización a 4 bits: aproximadamente 9-10 GB de pesos, cabe en RTX 3090, RTX 4090, RTX 4080 y GPUs consumer de 12-16 GB con contexto reducido.
- GPUs recomendadas: A100/H100 para FP16 y servicio concurrente; RTX 4090 o A6000 para 8 bits; RTX 3090/4090 para 4 bits.
- Opciones de despliegue: vLLM y TGI para FP16 en servidor; llama.cpp y Ollama para GGUF cuantizado en local; transformers para fine-tuning e investigación.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Cabezales (KV) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Fat_Fish | 16,59 B | 56 | 48 (12) | no disponible | Apache 2.0 | Hugging Face |
| Mistral-Nemo-Base-2407 | 12 B | 40 | 32 (8) | 128000 | Apache 2.0 | Hugging Face |
| Mistral-Small-24B | 24 B | no disponible | no disponible | 128000 (según versión) | Apache 2.0 | Hugging Face |
| Gemma 2 9B | 9 B | no disponible | no disponible | 8192 | Gemma license | Hugging Face |

La comparación con Mistral-Small-24B y Gemma 2 9B es aproximada: no se dispone de datos de rendimiento de Fat_Fish que permitan contrastar calidad. La diferencia principal frente a Nemo es el aumento de profundidad y anchura de atención a costa de reducir el tamaño intermedio de las capas feed-forward.

## Limitaciones y advertencias

- Modelo explícitamente experimental e intermedio: el autor advierte que "no está hecho para consumo humano tal cual" y que necesita más trabajo.
- No es un modelo afinado para instrucciones ni para chat; su uso directo en producción requiere fine-tuning previo.
- Riesgo elevado de alucinación y de inconsistencias factuales, especialmente en el conocimiento de lore y en hebreo, donde no hay evaluación publicada.
- El autor declara que el modelo "no es muy seguro" y lo compara con un cuchillo; no se documentan filtros de seguridad ni evaluaciones de sesgo.
- Cobertura lingüística limitada: inglés declarado y hebreo añadido, sin garantías de calidad en otros idiomas.
- Los 12 cabezales KV, aunque estables según el autor, no son un divisor limpio de 48 cabezales de atención, lo que puede complicar optimizaciones específicas en algunos frameworks.
- No hay benchmarks ni métricas reproducibles; cualquier afirmación de calidad es cualitativa.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de evaluaciones de seguridad y sesgo traslada al desplegador toda la responsabilidad de validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SicariusSicariiStuff/Fat_Fish
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Base-2407
- Paper de referencia citado (arXiv:2407.14679): https://arxiv.org/abs/2407.14679
- Paper de referencia citado (arXiv:2408.11796): https://arxiv.org/abs/2408.11796
