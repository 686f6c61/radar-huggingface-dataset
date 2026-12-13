# noMushroom/samrpo-table6_adaptive-samrpo_g1_s43

## Resumen

samrpo-table6_adaptive-samrpo_g1_s43 es un checkpoint de investigacion publicado por el usuario noMushroom, resultado de un experimento de ajuste fino con refuerzo (RL) sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-7B. El modelo aplica el metodo SA-MRPO (una variante de optimizacion de politica con multiples recompensas) con un objetivo de razonamiento adaptativo: se premia la correccion de la respuesta y se aplica una recompensa cuadratica sobre la longitud, acotada entre 1024 y 2048 tokens. Este checkpoint concreto corresponde a la configuracion gamma = 1, semilla 43, y se identifica como el resultado de la Tabla 6 y la Figura 2 (izquierda) del trabajo asociado.

Se trata, por tanto, de un artefacto de investigacion mas que de un modelo listo para produccion. Su interes radica en que permite reproducir y auditar un resultado concreto del estudio SA-MRPO, y en que demuestra como un modelo de 7.600 millones de parametros derivado de Qwen2 puede ajustarse para controlar la longitud de sus razonamientos sin perder precision en tareas matematicas. La arquitectura subyacente es la del transformer decoder-only de Qwen2, con 7.615.616.512 parametros y pesos en float32.

El modelo resuelve el problema de equilibrar coste de inferencia y calidad en modelos de razonamiento: en lugar de generar cadenas de pensamiento arbitrariamente largas, el entrenamiento con recompensa de longitud empuja al modelo a producir respuestas correctas dentro de una ventana objetivo. Es relevante para investigadores que trabajen en RLHF/RLVR, en control de verbosidad y en destilacion de razonamiento sobre modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limite de respuesta entrenado: 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-7B |
| Metodo de entrenamiento | SA-MRPO (gamma = 1), semilla 43 |
| Tamano del repositorio | 30,5 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del DeepSeek-R1-Distill-Qwen-7B, es decir, un transformer decoder-only de la familia Qwen2 con 7.615.616.512 parametros. Sobre esa base se aplico un ajuste fino con RL mediante SA-MRPO durante una epoca (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y un limite de respuesta de 4096 tokens. El checkpoint publicado contiene la politica final en float32.

La innovacion tecnica reside en la funcion de recompensa: un termino de correccion combinado con una recompensa cuadratica de longitud con cotas (L_min, L_max) = (1024, 2048) tokens. Esto incentiva al modelo a razonar dentro de una banda de longitud concreta, penalizando tanto respuestas demasiado cortas como demasiado largas. La configuracion exacta esta en `samrpo/configs/table6_adaptive.yaml` del codigo liberado. No se especifica en la informacion disponible si hubo fases adicionales de DPO o RLHF mas alla de este entrenamiento con recompensas.

## Capacidades

- Generacion de texto y razonamiento matematico de varios pasos, heredado de la destilacion de DeepSeek-R1.
- Razonamiento adaptativo con control de longitud: el entrenamiento empuja a producir cadenas de pensamiento dentro de la banda de 1024 a 2048 tokens.
- Resolucion de problemas de competicion (AIME, AMC, MATH, Minerva).
- Generacion de cadenas de razonamiento estilo R1 (etiquetas think).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no documentadas de forma especifica; el razonamiento multi-paso matematico esta cubierto por el entrenamiento.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: si, por herencia del modelo base R1-Distill.

## Casos de uso

- Investigacion en RL para LLM: sirve como checkpoint de referencia para reproducir la Tabla 6 y la Figura 2 (izquierda) del estudio SA-MRPO y comparar variantes de recompensa de longitud.
- Control de coste de inferencia en matematicas: al limitar la longitud de razonamiento a una banda objetivo, reduce tokens generados (955 de media) frente a modelos de razonamiento sin control de verbosidad, lo que abarata el despliegue en tareas de resolucion de problemas.
- Evaluacion comparativa de metodos de RL: util como punto de comparacion frente a otros checkpoints de la misma familia (distintas semillas y valores de gamma) para medir varianza del entrenamiento.
- Generacion de soluciones paso a paso en entornos educativos: el modelo produce razonamientos matematicos estructurados con longitud acotada, adecuado para tutoria automatica de problemas de nivel secundaria y competicion.
- Base para destilacion adicional: al ser un modelo de 7.600 millones de parametros con licencia MIT, puede servir como profesor o alumno en pipelines de destilacion de razonamiento.
- Experimentacion academica con decodificacion greedy: el checkpoint esta pensado para evaluacion con decodificacion greedy y limite de 4096 tokens, lo que facilita la reproducibilidad de resultados.

## Benchmarks y rendimiento

Resultados de evaluacion externa con decodificacion greedy y limite de 4096 tokens, segun la model card:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 30,00 | 1618 |
| AMC23 | 83 | 63,86 | 1017 |
| MATH500 | 500 | 75,80 | 635 |
| Minerva | 272 | 27,57 | 550 |
| Media | - | 49,31 | 955 |

No se han publicado en la informacion disponible resultados comparativos directos frente a otros metodos ni frente al modelo base sin ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica requiere GPUs de 40 GB o mas (A100 40GB, A100 80GB, H100).
- En bfloat16 (recomendado para uso real, aunque el checkpoint se publica en float32): en torno a 15-16 GB de pesos, cabe en una RTX 4090 (24 GB) o L40S.
- En cuantizacion de 8 bits: aproximadamente 8 GB; en 4 bits: aproximadamente 4-5 GB, lo que permite ejecucion en GPUs consumer de gama media (RTX 3060 12GB, RTX 4070).
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (el modelo esta etiquetado como endpoints_compatible), y previsiblemente vLLM y llama.cpp/Ollama tras conversion a GGUF, aunque la informacion disponible no confirma estos ultimos.
- Latencia y throughput: no disponibles. El limite de respuesta de 4096 tokens y la media de 955 tokens por respuesta condicionan el coste por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-samrpo_g1_s43 | 7,6 B | no disponible | Media 49,31 % en AIME24/AMC23/MATH500/Minerva | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6 B | no disponible | no disponible en la informacion | MIT | Hugging Face |
| Qwen2.5-Math-7B | 7,6 B | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Es un checkpoint de investigacion, no un modelo afinado para produccion; no se documentan fases de alineacion adicionales.
- Riesgo de alucinacion en razonamientos matematicos fuera de distribucion; los benchmarks reportados son de competicion y no cubren dominios generales.
- Idiomas soportados no documentados; se desconoce el comportamiento multilingue.
- La longitud de contexto no esta especificada; el limite de 4096 tokens corresponde al entrenamiento de respuestas, no necesariamente a la ventana de contexto total.
- El control de longitud puede degradar la precision en problemas que requieran razonamientos muy largos, ya que la recompensa penaliza superar L_max = 2048 tokens.
- Los pesos se publican en float32 (30,5 GB), lo que complica el despliegue sin conversion previa.
- Licencia MIT permite uso comercial, pero se heredan las condiciones del modelo base; conviene verificar la licencia del DeepSeek-R1-Distill-Qwen-7B original.
- No se documentan sesgos especificos; al derivar de Qwen2 y DeepSeek-R1, puede heredar los sesgos de sus datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-samrpo_g1_s43
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Codigo de evaluacion: `python -m samrpo.evaluate --model noMushroom/samrpo-table6_adaptive-samrpo_g1_s43` (repositorio samrpo, referencia en la model card)
- Configuracion del experimento: `samrpo/configs/table6_adaptive.yaml` (referencia en la model card)
