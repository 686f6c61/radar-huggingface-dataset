# StatsGary/qwen2.5-0.5b-gsm8k-outcome-reward-model

## Resumen
El modelo `StatsGary/qwen2.5-0.5b-gsm8k-outcome-reward-model` es un modelo de recompensa de resultado (*outcome reward model*) desarrollado por StatsGary como parte de su serie de tutoriales de post-entrenamiento *hug-and-tune*. Se construye sobre `Qwen/Qwen2.5-0.5B-Instruct` (arquitectura transformer de Qwen2 con 494.033.664 parámetros) y añade una capa lineal de salida que produce una única puntuación escalar: cuánto más alta, mayor probabilidad de que una solución matemática sea correcta. Está pensado para filtrar y seleccionar respuestas en pipelines de *best-of-N* sobre problemas de aritmética tipo GSM8K.

El modelo toma como entrada un problema de matemáticas en inglés y una solución con el formato `[etiqueta think] razonamiento [/etiqueta think] [answer] número [/answer]`, y devuelve un logit que funciona como recompensa. Se afinó con la pérdida Bradley-Terry sobre 1.555 pares (correcto, incorrecto) generados por un modelo SFT base (`StatsGary/qwen2.5-0.5b-instruct-gsm8k-think-sft`) sobre 1.000 problemas del conjunto de entrenamiento de openai/gsm8k, etiquetados automáticamente mediante un verificador exacto de respuestas.

Su relevancia es doble: por un lado, demuestra de forma reproducible cómo entrenar un verificador de recompensa pequeño (0,5 B) con LoRA y datos etiquetados por reglas; por otro, mide con rigor estadístico sus ganancias frente a voto por mayoría y decodificación greedy en best-of-N. Es, ante todo, material didáctico y un componente de filtrado, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (base Qwen2.5-0.5B-Instruct) con capa lineal de salida de tamaño 1; LoRA de rango 16 fusionada |
| Parametros totales | 494.033.664 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 1.0 GB) |

Parámetros adicionales: pipeline `text-classification`, librería `transformers`, clase `AutoModelForSequenceClassification`, y `dataset` de entrenamiento `openai/gsm8k`.

## Arquitectura y entrenamiento
El modelo reutiliza el backbone de `Qwen2.5-0.5B-Instruct` y sustituye la cabeza de modelado de lenguaje por una capa lineal que colapsa el estado del último token en un único escalar de recompensa. El ajuste se realizó con LoRA de rango 16, posteriormente fusionada en los pesos safetensors. La tarea es de clasificación/regresión sobre pares: dada una pregunta y una respuesta candidata, se puntúa la respuesta completa (modelo de recompensa de *resultado*, no de proceso).

La señal de entrenamiento se construyó con 1.555 pares de intentos (correcto, incorrecto) para las mismas preguntas, generados por `StatsGary/qwen2.5-0.5b-instruct-gsm8k-think-sft` sobre 1.000 problemas del split de entrenamiento de GSM8K y etiquetados con un comprobador exacto de la respuesta final. La pérdida empleada es Bradley-Terry sobre la diferencia de recompensas, `-log σ(r_correcto - r_incorrecto)`, de modo que el modelo aprende únicamente una preferencia ordinal relativa entre dos respuestas a la misma pregunta. No se reporta uso de RLHF adicional ni de DPO; la RLHF/DPO no figura en la información disponible.

## Capacidades
- Puntuación de recompensa de resultado: emite un único logit escalar por respuesta, interpretable solo de forma relativa entre respuestas a la misma pregunta.
- Verificación de soluciones matemáticas en formato estructurado con etiquetas think y bloque `[answer] número [/answer]`.
- Filtrado y selección en pipelines de *best-of-N* (generar N candidatos y elegir el de mayor puntuación).
- Clasificación de formatos de respuesta: penaliza implícitamente respuestas sin número final o con formato inconsistente, al haber sido entrenado solo con pares bien formados.
- Soporte multilingüe: limitado al inglés (`en`).
- Tool calling / function calling: no disponible; el modelo no genera texto ni llama a herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible como tal; evalúa razonamientos completos, no pasos individuales.
- Capacidades especiales: ninguna de visión, audio ni *thinking mode* de generación; la única "salida especial" es el score numérico.

## Casos de uso
- Filtrado de candidatos en best-of-N para problemas de aritmética escolar: generar 4 u 8 soluciones con el modelo de política, puntuarlas con este RM y elegir la de mayor score. En la model card, con N=4 se obtiene 0.393 de exactitud frente a 0.356 de mayoría y 0.287 de un único intento; con N=8, 0.431 frente a 0.433 de mayoría.
- Selección frente a decodificación greedy: con N=16 la exactitud pasa de 0.360 (greedy) a 0.437 con best-of-N sobre el RM, mejora de +0.077 (IC 95 %: +0.020 a +0.133), útil cuando se prioriza calidad sobre coste computacional.
- Tutoría automática de matemáticas en inglés: dada una solución de alumno con su número final, el score sirve para ordenar respuestas candidatas antes de mostrar una explicación al usuario.
- Benchmark interno de modelos pequeños: usar el RM como evaluador barato (0,5 B, ~1 GB en fp16) para comparar checkpoints de política en tareas GSM8K sin desplegar un juez LLM grande.
- Validación de pipelines de RL/síntesis: como reward model en entornos de entrenamiento por refuerzo o en generación de datos sintéticos, aplicando el RM antes de enviar respuestas a un comprobador exacto.
- Demostración didáctica de reward hacking: el notebook asociado (`PT02_reward_models_best_of_n.ipynb`) usa el modelo para ilustrar cómo un juez aprendido puede ser engañado y por qué un verificador exacto es más fiable en aritmética.
- Investigación sobre calibración de verificadores: los intervalos de confianza publicados (0.724 sobre 174 pares, IC 95 % 0.655 a 0.793) permiten reproducir experimentos de fiabilidad de verificadores pequeños.

## Benchmarks y rendimiento
Los únicos resultados publicados en la model card son los del propio RM y su uso en best-of-N; no se reportan MMLU, HumanEval ni benchmarks estándar del modelo. Se muestran tal cual aparecen:

| Métrica | Valor |
|---|---|
| Precisión de ranking en pares held-out | 0.724 (174 pares; IC 95 %: 0.655 a 0.793) |
| Exactitud best-of-N a N=1 | 0.285 |
| Exactitud best-of-N a N=2 | 0.344 (mayoría: 0.281; techo: 0.406) |
| Exactitud best-of-N a N=4 | 0.393 (mayoría: 0.356; techo: 0.537) |
| Exactitud best-of-N a N=8 | 0.431 (mayoría: 0.433; techo: 0.661) |
| Exactitud best-of-N a N=16 | 0.437 (mayoría: 0.484; techo: 0.750) |
| Exactitud de decodificación greedy | 0.360 |
| Diferencia best-of-N N=16 vs. mayoría | -0.048 (IC 95 %: -0.093 a -0.003) |
| Diferencia best-of-N N=16 vs. greedy | +0.077 (IC 95 %: +0.020 a +0.133) |

Metodología: 300 problemas del split de test de GSM8K, 16 intentos muestreados por problema con temperatura 0.8, y cada N promediado sobre 20 subconjuntos aleatorios.

## Requisitos de hardware
- VRAM estimada: unos 1 GB en safetensors fp16 (~494 M parámetros × 2 bytes); en bf16/fp16 completos el footprint de pesos es ~0,99 GB.
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM; no requiere modelos de datacenter.
- Cabe en GPU de consumo: sí, en GTX 1060 3 GB o superiores, RTX 2060/3050/3060, RTX 4060/4070/4080/4090.
- CPU: viable en CPU (modelo muy pequeño) mediante `transformers`; latencia dependiente del número de tokens del prompt (problema + solución).
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` (uso de referencia de la model card); compatibilidad declarada con `text-embeddings-inference` y endpoints compatibles en la metadata del Hub.
- Latencia y throughput: no disponible; no se publican cifras de tokens/s ni de latencia. No hay variantes GGUF publicadas para llama.cpp u Ollama.

## Comparativa con modelos similares
No se han publicado comparativas en la información proporcionada entre este RM y otros verificadores (por ejemplo, modelos de recompensa basados en Math-Verify o PRMs). Se indica "no disponible" para las filas no documentadas.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StatsGary/qwen2.5-0.5b-gsm8k-outcome-reward-model | 494 M | no disponible | Outcome RM para GSM8K | Apache 2.0 | Hugging Face |
| StatsGary/qwen2.5-0.5b-instruct-gsm8k-think-sft | base Qwen2.5-0.5B | no disponible | Política SFT (generador) | Apache 2.0 (según metadata) | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | ~0.49 B | no disponible | Modelo de lenguaje instruct | Apache 2.0 | Hugging Face |
| Verificadores simbólicos (p. ej. comprobador exacto de respuesta) | n/a | n/a | Verificación determinista | n/a | Librerías de terceros |

Nota: la comparativa es estructural; no hay datos de benchmark cruzados publicados para el RM frente a alternativas.

## Limitaciones y advertencias
- Dominio restringido: entrenado exclusivamente con intentos de un único modelo pequeño (Qwen2.5-0.5B SFT) sobre matemáticas escolares en inglés; será menos fiable con estilos de escritura de otros modelos y con otros tipos de problema.
- Es un juez de resultado, no de proceso: puntúa la respuesta completa y no verifica pasos individuales de razonamiento.
- Los scores solo son comparables entre respuestas a la misma pregunta; no tienen significado absoluto ni calibración de probabilidad.
- Riesgo de reward hacking: un juez aprendido puede ser engañado; la propia model card señala que, cuando el número final puede comprobarse exactamente, el comprobador determinista es más fiable que el RM.
- Rendimiento en best-of-N inferior al voto por mayoría con N=16 (-0.048, IC 95 %: -0.093 a -0.003); no conviene sustituir la mayoría sin evaluar en el caso concreto.
- Idiomas: solo inglés; no se garantiza comportamiento en castellano u otros idiomas.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; incluir aviso de cambios. No se imponen restricciones adicionales conocidas.
- En producción: para matemáticas con respuesta exacta verificable, usar un comprobador determinista como primera línea; reservar el RM para casos sin verificador o para ordenar candidatos cuando el verificador no es aplicable.
- Descargas y likes en el Hub: 0 en el momento de la consulta (creado y actualizado el 2026-12-23), lo que indica un modelo recién publicado y sin validación comunitaria amplia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/StatsGary/qwen2.5-0.5b-gsm8k-outcome-reward-model
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo SFT generador de los intentos: https://huggingface.co/StatsGary/qwen2.5-0.5b-instruct-gsm8k-think-sft
- Repositorio de la serie de tutoriales: https://github.com/StatsGary/hug-and-tune
- Notebook asociado: `PT02_reward_models_best_of_n.ipynb` en el repositorio anterior
- Dataset: openai/gsm8k (referenciado en la metadata del Hub)
