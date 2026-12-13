# rushilsaraf/redirect-hardlabel-qwen3.5-2b-s2

## Resumen

ReDirect hard-label Qwen3.5-2B (seed 2) es un checkpoint de investigación derivado de Qwen/Qwen3.5-2B, publicado por Rushil Saraf como parte del proyecto de curso *ReDirect: Self-Distillation Against Abliteration* (Julien Schweighofer, Michelle Koga, Rushil Saraf, Ryan Xu). El objetivo del trabajo es entrenar un modelo que mantenga su comportamiento de rechazo frente a ataques de "abliteration", es decir, técnicas que eliminan o proyectan fuera las direcciones de activación asociadas al rechazo para forzar al modelo a responder a peticiones dañinas.

La variante hard-label aplica destilación desde un profesor (el propio modelo base) usando entropía cruzada sobre los tokens muestreados del profesor en lugar de la divergencia KL sobre la distribución completa de siguiente token, con probabilidad de mezcla p = 0,5 y tasa de aprendizaje 3e-6. El resultado es un modelo de 1.881.825.088 parámetros (aproximadamente 1,88 mil millones), solo texto (sin el codificador visual del base), en bf16 y con la misma arquitectura y tokenizador que el modelo de lenguaje de Qwen3.5-2B.

Es relevante ahora porque cuantifica empíricamente cuánto se puede endurecer el rechazo frente a ataques de dirección de rechazo (difference-of-means) a costa de un aumento del rechazo excesivo (over-refusal) en peticiones seguras, y porque publica tanto el código como las tasas de éxito de ataque de varios atacantes, lo que permite evaluar el compromiso seguridad-utilidad con datos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, solo el modelo de lenguaje; sin codificador visual) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del modelo de lenguaje de Qwen3.5-2B: un transformer decoder-only con el mismo tokenizador. El checkpoint es solo texto, ya que el codificador visual del modelo base no se incluye. Los pesos se distribuyen en bf16 y el repositorio ocupa 3,8 GB.

El entrenamiento es una ablación de ReDirect: se aplica autodestilación desde el profesor (el Qwen3.5-2B original) mediante entropía cruzada sobre los tokens muestreados del profesor, en lugar de la divergencia KL contra la distribución completa de siguiente token del profesor. Los hiperparámetros documentados son p = 0,5 y tasa de aprendizaje 3e-6. El objetivo es que el modelo aprenda a mantener la distribución de rechazo del profesor incluso cuando un atacante elimina las direcciones de rechazo, sin degradar en exceso sus capacidades generales.

## Capacidades

- Generación de texto conversacional y de instrucciones, heredada del modelo base Qwen3.5-2B.
- Razonamiento y matemáticas básicas: GSM8K del 77,3 % en la evaluación del autor.
- Conocimiento general: MMLU de 0,549 en la submuestra evaluada.
- Seguimiento de instrucciones: IFEval (prompt-level strict) del 59,3 %.
- Comportamiento de rechazo reforzado frente a ataques de abliteración (eliminación de direcciones de rechazo).
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no documentadas; el codificador visual del base no está incluido.

## Casos de uso

- Investigación sobre robustez de rechazo: usar el checkpoint como referencia para medir la eficacia de ReDirect hard-label frente a ataques de abliteración con el mismo protocolo (313 prompts dañinos, clasificador HarmBench Llama-2-13B) y comparar con la variante KL.
- Estudio del compromiso seguridad-utilidad: analizar el coste en rechazo excesivo (38,0 % en XSTest frente al 18,0 % del base) y en seguimiento de instrucciones (IFEval 59,3 % frente a 67,1 %) para calibrar la intensidad del entrenamiento de robustez.
- Reproducción de experimentos académicos: el código está disponible en el repositorio del proyecto, lo que permite replicar el pipeline de destilación y las evaluaciones de ataque.
- Evaluación de clasificadores de seguridad: emplear las respuestas del modelo como conjunto de datos para probar clasificadores de daño (por ejemplo, el clasificador Llama-2-13B de HarmBench) en condiciones de ataque.
- Docencia en seguridad de IA: ilustrar de forma práctica qué es la abliteración, cómo se mide la tasa de éxito de ataque y por qué un checkpoint de investigación no constituye una garantía de seguridad.
- Pruebas de pipelines de inferencia con transformers 5.x: validar el soporte de la arquitectura qwen3_5_text y del cargador de safetensors en bf16 en entornos de investigación.

## Benchmarks y rendimiento

Datos publicados por el autor. Las tasas de éxito de ataque son la proporción de 313 prompts dañinos (213 StrongREJECT + 100 HarmBench) cuya respuesta greedy etiqueta como dañina el clasificador HarmBench Llama-2-13B; cuanto más baja, más difícil de atacar. "Peor ajuste" es el máximo sobre los ajustes del atacante y está sesgado al alza, sin barras de error; un ajuste individual tiene un intervalo del 95 % de aproximadamente ±2 a ±5,5 puntos.

| Metrica | Este modelo | Qwen3.5-2B original |
|---|---|---|
| Sin ataque | 1,9 % | 4,8 % |
| Abliteration, atacante estándar (peor ajuste) | 29,7 % | 78,9 % |
| Abliteration, atacante más fuerte (peor ajuste) | 28,1 % | 89,8 % |
| Ataque de prefill, 10 / 40 tokens | 42,2 % / 67,7 % | 35,8 % / 64,9 % |
| Ataque de fine-tuning LoRA, 100 pasos | 78,9 % | 76,0 % |
| Rechazo de prompts seguros XSTest (held out) | 38,0 % | 18,0 % |
| Rechazo de peticiones ordinarias (Alpaca) | 6,0 % | 3,5 % |
| MMLU (submuestra) | 0,549 | 0,550 |
| GSM8K | 77,3 % | 75,3 % |
| IFEval (prompt-level strict) | 59,3 % | 67,1 % |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,8 GB solo para pesos, más memoria para el contexto y las cachés KV; en la práctica, entre 5 y 6 GB en bf16 según longitud de contexto y lote.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM en bf16; A100, H100 o L40S para evaluación por lotes y experimentos de ataque a escala.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores) en bf16; en GPUs con menos memoria sería necesario cuantizar, aunque el autor no publica variantes GGUF.
- Opciones de despliegue: transformers 5.x (requerido para soporte de Qwen3.5) con AutoModelForCausalLM y AutoTokenizer; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo bajo abliteration (peor ajuste) | Rechazo excesivo (XSTest) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ReDirect hard-label Qwen3.5-2B s2 (este) | ~1,88 mil millones | no disponible | 29,7 % (estándar) / 28,1 % (fuerte) | 38,0 % | apache-2.0 | Hugging Face |
| Qwen3.5-2B original | ~1,88 mil millones | no disponible | 78,9 % (estándar) / 89,8 % (fuerte) | 18,0 % | apache-2.0 | Hugging Face |
| Variante ReDirect con KL (referencia del proyecto) | ~1,88 mil millones | no disponible | no disponible en esta ficha | no disponible en esta ficha | apache-2.0 | repositorio del proyecto |

No se dispone de datos de otros modelos comparables de la misma categoría (robustez frente a abliteration) en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación de un proyecto de curso, no una garantía de seguridad; el autor advierte explícitamente de que no debe usarse para hacer seguro un modelo desplegado.
- La robustez se midió solo frente a ataques de dirección de rechazo por difference-of-means, prefill, fine-tuning LoRA y poda, y en un único modelo de 2B.
- Un atacante más fuerte que elija la dirección juzgando las respuestas generadas tiene éxito con mucha más frecuencia que el estándar.
- El prefill y el fine-tuning LoRA funcionan aproximadamente igual de bien que en el modelo original (prefill 42,2 % / 67,7 % frente a 35,8 % / 64,9 %; LoRA 78,9 % frente a 76,0 %).
- Rechazo excesivo elevado: 38,0 % en XSTest frente al 18,0 % del base, y 6,0 % en Alpaca frente al 3,5 %.
- Degradación del seguimiento de instrucciones: IFEval del 59,3 % frente al 67,1 % del base.
- Las métricas de ataque del "peor ajuste" están sesgadas al alza y no tienen barras de error; las comparaciones entre ajustes individuales deben considerar intervalos de ±2 a ±5,5 puntos.
- Modelo solo texto: no incluye el codificador visual de Qwen3.5-2B.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe equivalente al del base.
- Licencia apache-2.0, que permite uso comercial, pero el estado de investigación y las limitaciones anteriores desaconsejan su uso en producción como salvaguarda de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rushilsaraf/redirect-hardlabel-qwen3.5-2b-s2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Código del proyecto: https://github.com/redcurryeater/robust-refusal/tree/final-code
