# RL-Forgetting-Experiments-3/code-q3_1p7b-nobuf

## Resumen

`code-q3_1p7b-nobuf` es un modelo derivado de `Qwen/Qwen3-1.7B-Base` mediante aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) sobre un subconjunto de 320 problemas del dataset MBPP orientados a generación de código. Lo publica el colectivo de investigación RL-Forgetting-Experiments-3 como parte de un estudio sobre olvido catastrófico durante el entrenamiento con RL en tareas de código. La variante "nobuf" corresponde al brazo experimental sin buffer de repetición de experiencias (sin SFT-replay buffer), que se compara con una variante hermana entrenada con un buffer de 128 rollouts pasados y peso lambda=0.1.

El interés del modelo es fundamentalmente metodológico más que práctico: no es un modelo de propósito general afinado para producción, sino un artefacto de investigación que documenta cómo evoluciona el rendimiento en MBPP+ a lo largo de 800 pasos de entrenamiento. El repositorio incluye 27 checkpoints completos en formato Hugging Face, uno por cada paso de la rejilla de evaluación (pasos 30 a 780 en intervalos de 30, más el paso final 800), lo que permite estudiar la dinámica de aprendizaje y el olvido de capacidades previas.

La arquitectura subyacente es la de Qwen3-1.7B-Base, un transformer denso de 1.700 millones de parámetros con licencia Apache 2.0. El modelo resultante hereda esa licencia permisiva, lo que facilita su uso en investigación y en prototipos comerciales, aunque el tamaño del repositorio (109,7 GB) refleja la acumulación de todos los checkpoints y no el tamaño de un único modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-1.7B-Base) |
| Parámetros totales | 1.700 millones (1,7B) |
| Parámetros activos | No aplicable (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible (pesos publicados en safetensors sin cuantización declarada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints completos en subcarpetas `global_step_<N>/`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B-Base`, un transformer decoder-only denso de 1,7B parámetros. Sobre esa base se aplica GRPO, un algoritmo de optimización de política sin crítico que estima la ventaja relativa dentro de un grupo de rollouts generados para el mismo prompt. La configuración declarada es de 8 rollouts por prompt, batch de 64, learning rate del actor de 1e-6 y longitud máxima de respuesta de 3072 tokens. La recompensa es binaria y se calcula ejecutando el programa generado contra las aserciones de la tarea correspondiente.

Los datos de entrenamiento son 320 problemas de MBPP, seleccionados de forma que quedan fuera tanto de MBPP+ (378 problemas) como del split de test canónico de MBPP (276 problemas), de modo que ambos conjuntos siguen siendo evaluables sin contaminación. El brazo "nobuf" no utiliza buffer de repetición: a diferencia de la variante con buffer, que reintroduce 128 rollouts pasados por paso con peso lambda=0.1 muestreados mediante `hard_cooldown`, este modelo entrena únicamente con los rollouts frescos de cada iteración. El entrenamiento se extiende hasta el paso 800, y los checkpoints se guardan en la rejilla de evaluación de paso 30 más el punto final.

## Capacidades

- Generación de código en Python: el modelo está optimizado mediante RL para resolver problemas del estilo MBPP, que consisten en implementar funciones a partir de una descripción en lenguaje natural.
- Razonamiento algorítmico básico: la señal de recompensa por ejecución favorece programas que pasan las aserciones, lo que entrena la resolución correcta de casos límite sencillos.
- Generación de texto general: conserva la capacidad del modelo base Qwen3-1.7B-Base, aunque el estudio se centra en medir su posible degradación.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo base Qwen3-1.7B-Base no incluye visión ni audio.

## Casos de uso

- Estudio del olvido catastrófico: el modelo es un artefacto de investigación diseñado para comparar la curva de rendimiento en MBPP+ con y sin buffer de repetición. Se usaría cargando checkpoints intermedios (`global_step_30` a `global_step_800`) y evaluando cada uno sobre MBPP+ para trazar la evolución del pass@k.
- Reproducción de experimentos de RL para código: la configuración declarada (GRPO, 8 rollouts, batch 64, lr 1e-6, recompensa por ejecución) permite replicar el pipeline y contrastar resultados con el brazo con buffer.
- Análisis de la degradación de capacidades generales: al conservar los pesos del modelo base Qwen3-1.7B, se puede evaluar en tareas de lenguaje general y comparar con el checkpoint original para cuantificar el olvido inducido por el RL.
- Generación de funciones Python en entornos controlados: para prototipos internos donde se necesite completar funciones sencillas a partir de docstrings, el checkpoint final (`global_step_800`) ofrece un modelo de 1,7B parámetros con licencia Apache 2.0 y despliegue ligero.
- Investigación sobre estabilidad del entrenamiento RL: los 27 checkpoints permiten estudiar la varianza entre pasos y detectar colapsos o regresiones durante el entrenamiento.
- Base para experimentos de continuación: al ser un modelo pequeño y con licencia permisiva, sirve como punto de partida para probar otras variantes de RL (DPO, PPO, GRPO con distintas recompensas) en código.

## Benchmarks y rendimiento

La model card describe la metodología de evaluación (MBPP+, 378 problemas, n=160 muestras, temperatura 0.6, top_p 0.95, pass@k no sesgado) y advierte de que puntuar contra la suite completa de MBPP+ es entre 8 y 10 puntos más estricto en pass@1 que las 3 aserciones originales de MBPP. Sin embargo, no se incluyen resultados numéricos de benchmarks en la información proporcionada.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 1,7B parámetros en FP16 requiere aproximadamente 3,4 GB de pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits rondaría 1,7-2 GB y en 4 bits alrededor de 1 GB. Estas cifras son estimaciones por tamaño, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede alojar el modelo en FP16 con contexto moderado; una RTX 4090, A100 o H100 ofrece margen amplio para batches grandes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090, siempre en FP16 o cuantizado.
- Opciones de despliegue: transformers (cargando el subfolder del checkpoint), vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF. El formato publicado es safetensors, por lo que para llama.cpp habría que convertir previamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| code-q3_1p7b-nobuf | 1,7B | No disponible | GRPO sobre MBPP (sin buffer) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B-Base | 1,7B | No disponible | Preentrenamiento base | Apache 2.0 | Hugging Face |
| Variante con buffer del mismo estudio | 1,7B | No disponible | GRPO sobre MBPP con replay buffer | Apache 2.0 | No disponible en la información |

La comparación más directa es con el modelo base Qwen3-1.7B-Base, del que este checkpoint deriva y que sirve como referencia para medir el olvido. La variante hermana con buffer de repetición, mencionada en la model card, es el otro brazo del estudio, pero no se dispone de su identificador ni de sus resultados en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está diseñado ni validado para uso en producción; su propósito es estudiar el olvido durante el RL.
- Riesgo de olvido catastrófico: precisamente el fenómeno que se estudia; es esperable que las capacidades generales del modelo base se hayan degradado tras 800 pasos de GRPO sin buffer de repetición.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada; al heredar el modelo base, puede reproducir sesgos presentes en Qwen3-1.7B-Base.
- Alucinación: no hay evaluación específica de alucinación; en generación de código, el modelo puede producir programas sintácticamente válidos pero incorrectos.
- Dominio limitado: el entrenamiento se restringe a 320 problemas de MBPP, por lo que la generalización a otros estilos de código o lenguajes no está garantizada.
- Idiomas: no se declaran idiomas soportados; el modelo base es multilingüe, pero el ajuste RL se hizo sobre descripciones en inglés de MBPP.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento del modelo en aplicaciones reales.
- Tamaño del repositorio: 109,7 GB por la acumulación de 27 checkpoints; descargar el repo completo es costoso y conviene usar `subfolder` para obtener solo el checkpoint deseado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RL-Forgetting-Experiments-3/code-q3_1p7b-nobuf
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset MBPP: no disponible en la información proporcionada
- Benchmark MBPP+: no disponible en la información proporcionada
- Paper o blog del estudio: no disponible en la información proporcionada
