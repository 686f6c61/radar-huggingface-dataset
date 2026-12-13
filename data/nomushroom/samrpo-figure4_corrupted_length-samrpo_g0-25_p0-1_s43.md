# noMushroom/samrpo-figure4_corrupted_length-samrpo_g0.25_p0.1_s43

## Resumen

samrpo-figure4_corrupted_length-samrpo_g0.25_p0.1_s43 es un checkpoint experimental de investigacion publicado por el usuario noMushroom en Hugging Face. Se trata de un ajuste fino por aprendizaje por refuerzo del modelo Qwen2.5-3B-Instruct, entrenado con el metodo SA-MRPO (multi-reward reinforcement learning) con un factor gamma de 0.25 y semilla 43. No es un modelo pensado para produccion, sino un artefacto reproducible asociado a un articulo o release de codigo sobre entrenamiento con recompensas multiples.

El checkpoint corresponde a la Figura 4 del estudio, centrada en el efecto de corromper la recompensa de longitud con probabilidad 0.1. La recompensa combina correccion de la respuesta y una penalizacion cuadratica de longitud con cotas de 1000 y 4000 tokens. El entrenamiento se realizo durante una epoca (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt y 256 prompts por paso.

Su relevancia es fundamentalmente metodologica: permite reproducir y auditar los resultados de un experimento de RL sobre razonamiento matematico, no ofrece una mejora de capacidades frente al modelo base. La arquitectura subyacente es la de Qwen2.5-3B-Instruct, un transformer decoder-only de 3.397 millones de parametros con contexto nativo de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.397.103.616 (3,4 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2.5-3B-Instruct); entrenamiento con limite de respuesta de 4.096 tokens |
| Tipos de cuantizacion | no disponible en el repositorio (pesos en float32); compatible con cuantizacion estandar de transformers/llama.cpp al derivar de Qwen2 |
| Idiomas soportados | no disponible (el modelo base Qwen2.5 soporta multiples idiomas, pero la model card no lo detalla) |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso con atencion de causal estandar, RoPE y normalizacion RMSNorm, sin mezcla de expertos. Sobre esa base se aplica un ajuste fino por aprendizaje por refuerzo con el algoritmo SA-MRPO, que combina multiples senales de recompensa: correccion de la respuesta final y una recompensa de longitud de forma cuadratica con intervalo objetivo de 1000 a 4000 tokens. En esta variante concreta, la recompensa de longitud se corrompe con probabilidad 0.1, lo que permite estudiar la robustez del metodo frente a senales ruidosas.

El entrenamiento se ejecuta durante una sola epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas muestreadas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un limite de generacion de 4096 tokens. El checkpoint publicado es la politica final en float32. No se documentan en la model card detalles sobre el volumen total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas adicionales de alineamiento mas alla del RL.

## Capacidades

- Generacion de texto conversacional heredada de Qwen2.5-3B-Instruct.
- Razonamiento matematico y resolucion de problemas de varios pasos, reforzado durante el entrenamiento con recompensa de correccion.
- Generacion de cadenas de razonamiento extensas, con control implicito de longitud derivado de la recompensa cuadratica.
- Soporte de conversaciones multi-turno mediante la plantilla de chat de Qwen2.5.
- Capacidad multilingue heredada del modelo base (no verificada especificamente en este checkpoint).
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Reproduccion de experimentos de RL: el checkpoint permite replicar la Figura 4 del estudio SA-MRPO y comparar el efecto de corromper la recompensa de longitud, usando el script `samrpo.evaluate` del release de codigo.
- Investigacion sobre recompensas de longitud: util para analizar como un modelo ajusta la extension de sus razonamientos cuando la senal de longitud es ruidosa, midiendo distribuciones de longitud de respuesta.
- Estudio de robustez de multi-reward RL: sirve como punto de comparacion frente a checkpoints con otras probabilidades de corrupcion o valores de gamma.
- Evaluacion de tecnicas de RL sobre modelos pequenos: al ser un modelo de 3,4 B, se puede entrenar y evaluar en un unico nodo con GPUs de gama alta, facilitando barridos de hiperparametros.
- Docencia y formacion: ejemplo didactico de pipeline completo (base instruct, dataset de matematicas, RL con recompensas multiples, evaluacion).
- Auditoria de sesgos de entrenamiento: permite estudiar como el sesgo hacia respuestas mas cortas o mas largas se manifiesta cuando la recompensa de longitud esta parcialmente corrupta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en float32: aproximadamente 13,6 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 24 GB para inferencia comoda.
- VRAM estimada en bf16/fp16: unos 7 GB de pesos; en cuantizacion de 8 bits alrededor de 3,5 GB y en 4 bits alrededor de 2 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) o RTX 3090 para inferencia en fp16 sin problemas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizacion de 8 o 4 bits (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070).
- Opciones de despliegue: transformers (referencia oficial), vLLM, TGI y llama.cpp/Ollama mediante conversion a GGUF, al estar basado en Qwen2.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-figure4 (este) | 3,4 B | 32.768 | RL multi-reward sobre matematicas | qwen-research | Hugging Face |
| Qwen2.5-3B-Instruct | 3,4 B | 32.768 | Instruct generalista | qwen-research | Hugging Face |
| Qwen2.5-Math-7B-Instruct | 7,6 B | 4.096 | Especializado en matematicas | qwen-research | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | 32.768 | Razonamiento por destilacion | MIT | Hugging Face |

La comparacion con Qwen2.5-3B-Instruct es la mas directa, ya que este checkpoint es un ajuste fino del mismo. Frente a modelos especializados en matematicas de mayor tamano, el checkpoint SA-MRPO no busca superarlos en rendimiento, sino servir como artefacto de investigacion reproducible.

## Limitaciones y advertencias

- Modelo experimental de investigacion: no ha pasado por un proceso de alineamiento orientado a produccion ni por evaluaciones de seguridad.
- Riesgo elevado de alucinacion en dominios fuera de matematicas, dado el entrenamiento corto y especifico.
- La corrupcion deliberada de la recompensa de longitud (probabilidad 0.1) puede inducir comportamientos anomalos en la extension de las respuestas.
- No se documentan idiomas soportados ni evaluaciones multilingues especificas de este checkpoint.
- Licencia qwen-research: restringe el uso comercial; es necesario revisar los terminos de la Qwen Research License antes de cualquier despliegue.
- Entrenamiento de una sola epoca y 149 pasos: posible sobreajuste limitado pero tambien capacidad general reducida frente al base.
- No se proporcionan datos de benchmarks, por lo que no se puede afirmar ninguna mejora cuantitativa sobre el modelo base.
- El checkpoint esta en float32, lo que incrementa el coste de almacenamiento y de inferencia si no se cuantiza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-figure4_corrupted_length-samrpo_g0.25_p0.1_s43
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
