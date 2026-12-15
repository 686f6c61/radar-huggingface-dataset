# verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-GGUF

## Resumen

Nanbeige4.3-3B Opus-4.7 Reasoning Distill (GGUF) es una destilación de razonamiento publicada por el usuario verycoololiver sobre el modelo base Nanbeige/Nanbeige4.3-3B, un transformer de 3B parámetros con arquitectura "looped" (`num_loops=2`) y soporte nativo de etiquetas think. El autor transfiere cadenas de razonamiento completas generadas por Claude Opus 4.6 y 4.7 Max a este modelo pequeño mediante LoRA, con el objetivo de mejorar la precisión en tareas de razonamiento matemático y la tasa de cierre correcto de las etiquetas think.

El resultado se distribuye exclusivamente en formato GGUF cuantizado (de IQ4_XS a Q8_0), lo que permite ejecutarlo en equipos de consumo, portátiles e incluso móviles mediante llama.cpp, Ollama, LM Studio o PocketPal. La relevancia actual radica en que demuestra que un modelo de 3B parámetros puede absorber trazas de razonamiento de un modelo frontera cerrado y mejorar de forma medible en GSM8K (+10 puntos porcentuales en un subconjunto de 20 problemas) con un coste de entrenamiento de menos de 3 horas en una Tesla T4.

La licencia es Apache-2.0 y el modelo está orientado a generación de texto conversacional en inglés y chino, aunque la model card declara únicamente inglés en los metadatos de idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (num_loops=2) con soporte nativo de etiquetas think |
| Parametros totales | 4.169.800.704 (según metadatos del Hub; el nombre comercial indica 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (la configuración de ejemplo de Ollama usa num_ctx 8192) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Inglés y chino según la model card; los metadatos del Hub listan solo inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp, commit 1f48d0c2dfbd) |

## Arquitectura y entrenamiento

El modelo base es Nanbeige/Nanbeige4.3-3B, un transformer de 3B parámetros con una innovación estructural denominada "looped": el bloque se aplica dos veces (`num_loops=2`), lo que incrementa la profundidad efectiva sin aumentar el número de parámetros. El modelo base incorpora además soporte nativo para etiquetas think en su plantilla de chat, lo que facilita el ajuste con trazas de razonamiento.

La destilación se realizó con un adaptador LoRA de rango 16 y alpha 32, tasa de aprendizaje 2e-5, una época y 1.350 trazas completas de razonamiento de Claude Opus 4.6 y 4.7 Max, todas ellas no truncadas y con longitud menor o igual a 2048 tokens. El entrenamiento duró 173,6 minutos en una Tesla T4. Las trazas se mapearon byte a byte a la plantilla nativa de pensamiento de Nanbeige4.3. Los datasets utilizados son lordx64/reasoning-distill-claude-opus-4-7-max (4.962 trazas), angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k (4.948 trazas) y nohurry/Opus-4.6-Reasoning-3000x-filtered, todos bajo Apache-2.0. Tras el entrenamiento, el adaptador se fusionó en FP16 y se cuantizó con llama.cpp.

## Capacidades

- Generación de texto conversacional con modo de razonamiento explícito mediante etiquetas think.
- Razonamiento matemático de varios pasos (aritmética, conversión de unidades, problemas verbales tipo GSM8K).
- Cadena de pensamiento comprimida: el ajuste enseña al modelo a evitar reformular el enunciado y pasar directamente al cálculo.
- Cierre limpio de las etiquetas think en la mayoría de las generaciones (70% medido con max_new_tokens=1024).
- Soporte multilingüe limitado a inglés y chino según la model card.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni decodificación especulativa en la información disponible.

## Casos de uso

- Razonamiento matemático en dispositivos de bajos recursos: con la cuantización IQ4_XS (2,24 GB) el modelo cabe en móviles y equipos con poca RAM, permitiendo resolver problemas aritméticos y verbales sin conexión a la nube.
- Asistente educativo local: el modelo puede explicar paso a paso la resolución de problemas de matemáticas de nivel escolar, mostrando la cadena de razonamiento en las etiquetas think antes de dar la respuesta final.
- Prototipado de pipelines de razonamiento en portátiles: la cuantización Q4_K_M (2,40 GB) permite ejecutar el modelo en Ollama o LM Studio en un portátil sin GPU dedicada para validar flujos de chain-of-thought antes de escalar a modelos mayores.
- Evaluación de técnicas de destilación: investigadores pueden reproducir el experimento comparando el modelo base con el destilado usando el archivo eval_results.json incluido, que documenta predicciones por problema y pérdidas de evaluación.
- Generación de datos sintéticos de razonamiento: el modelo puede producir trazas de pensamiento en inglés que sirvan como material de entrenamiento para otros modelos pequeños, aprovechando su licencia Apache-2.0.
- Integración en aplicaciones de chat offline: mediante la etiqueta conversacional y el formato GGUF, se puede desplegar en PocketPal o LM Studio para asistentes personales sin conexión con moderación de costes.
- Análisis de problemas de conversión de unidades y cálculo de diferencias temporales: el ejemplo documentado (GSM8K idx 7) muestra que el destilado corrige errores del base en problemas de comparación de tiempos de viaje.

## Benchmarks y rendimiento

| Metrica | Base (Nanbeige4.3-3B) | Opus-4.7 Distill | Delta |
|---|---:|---:|---:|
| Precisión exact-match en GSM8K (subconjunto de 20 problemas) | 70,0% (14/20) | 80,0% (16/20) | +10,0% |
| Tasa de cierre limpio de etiquetas think (max_new_tokens=1024) | 65,0% | 70,0% | +5,0% |
| Pérdida de evaluación en razonamiento Opus 4.6/4.7 (81 filas) | 2,0170 | 1,4887 | -0,5283 |

No se han publicado resultados de MMLU, HumanEval, HellaSwag ni otros benchmarks estándar en la información disponible. Las métricas anteriores provienen del archivo eval_results.json del propio repositorio y se basan en subconjuntos pequeños (20 problemas para GSM8K, 81 filas para la pérdida de evaluación), por lo que deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,24 GB (IQ4_XS) y 4,13 GB (Q8_0) solo para los pesos; hay que añadir el espacio del contexto KV, que crece con num_ctx (la configuración de ejemplo usa 8192 tokens).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones 4-bit; una Tesla T4 (16 GB) fue la GPU usada para el entrenamiento y es suficiente para inferencia holgada. GPU de gama alta como A100 o H100 no son necesarias.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 y similares; también en Apple Silicon con memoria unificada de 8 GB o más.
- Opciones de despliegue: llama.cpp (llama-cli con -hf), Ollama (ollama run hf.co/verycoololiver/...:Q4_K_M), LM Studio y PocketPal. No se documenta soporte de vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El tiempo de entrenamiento fue de 173,6 minutos en una Tesla T4, pero no se reportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B (base) | ~3B (4,17B en metadatos) | No disponible | Apache-2.0 | Safetensors y GGUF | Modelo base sin destilación; 70% en GSM8K (20 problemas) |
| Nanbeige4.3-3B Opus-4.7 Distill (este) | ~3B (4,17B en metadatos) | No disponible | Apache-2.0 | GGUF | 80% en GSM8K (20 problemas); cierre de etiquetas think 70% |
| Qwen2.5-3B | 3,09B | 32.768 tokens | Apache-2.0 | Safetensors, GGUF | Alternativa popular de 3B; sin datos de comparación directa en la información disponible |
| Llama 3.2 3B | 3,21B | 128.000 tokens | Llama 3.2 Community License | Safetensors, GGUF | Alternativa de 3B con contexto muy largo; licencia no Apache-2.0 |

La comparación con Qwen2.5-3B y Llama 3.2 3B se ofrece como referencia de categoría; no se dispone de resultados de benchmarks directos entre estos modelos y el destilado en la información proporcionada.

## Limitaciones y advertencias

- Las métricas de evaluación se basan en subconjuntos muy pequeños (20 problemas de GSM8K, 81 filas de pérdida de evaluación), por lo que la mejora de +10 puntos porcentuales tiene alta varianza y no es extrapolable sin validación adicional.
- La tasa de cierre limpio de etiquetas think es solo del 70%; un 30% de las generaciones no cierran correctamente la etiqueta dentro de 1024 tokens, lo que puede romper parsers en producción.
- El modelo está ajustado específicamente para razonamiento matemático y trazas de estilo Opus; su rendimiento en otras tareas (código, razonamiento general, conversación abierta) no está documentado y podría degradarse respecto al base.
- Sesgos conocidos: no se documentan sesgos específicos, pero al ser un modelo pequeño destilado de un modelo frontera cerrado, puede heredar sesgos de los datos de destilación y presentar alucinaciones en temas fuera de su dominio de ajuste.
- Limitaciones de idioma: la model card declara inglés y chino, pero los metadatos del Hub listan solo inglés; no hay evaluación multilingüe publicada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo destila trazas de Claude Opus, un modelo propietario de Anthropic; el usuario debe evaluar si los términos de uso de Anthropic permiten este tipo de destilación en su jurisdicción y contexto.
- El repositorio ocupa 15,9 GB por incluir múltiples cuantizaciones; descargar solo el archivo GGUF deseado evita consumir espacio innecesario.
- No se documenta soporte de tool calling, agentes ni contexto largo verificado; la configuración de ejemplo de Ollama usa num_ctx 8192, pero no se confirma la longitud máxima real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Adaptador LoRA: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-LoRA
- Dataset lordx64/reasoning-distill-claude-opus-4-7-max: https://huggingface.co/datasets/lordx64/reasoning-distill-claude-opus-4-7-max
- Dataset angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k: https://huggingface.co/datasets/angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k
- Dataset nohurry/Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Sitio del autor: https://obstudio.org
