# noMushroom/samrpo-table6_adaptive-dvao_s43

## Resumen

samrpo-table6_adaptive-dvao_s43 es un ajuste fino por aprendizaje por refuerzo del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, publicado por el usuario noMushroom. Se trata de un checkpoint experimental de la familia SA-MRPO, orientado a mejorar el razonamiento matematico mediante una recompensa multiple que combina correccion de la respuesta con una penalizacion cuadratica sobre la longitud de la respuesta. El objetivo es reducir la verbosidad del modelo base sin sacrificar precision en tareas de matematicas.

El modelo conserva la arquitectura Qwen2 del modelo base, con 7.615.616.512 parametros (aproximadamente 7,6 mil millones) en un transformer denso. El entrenamiento se realizo durante una sola epoca (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un limite de 4.096 tokens por respuesta. El ajuste se enmarca en un regimen de razonamiento adaptativo con un objetivo de longitud entre 1.024 y 2.048 tokens.

La relevancia de esta publicacion es principalmente metodologica: sirve como evidencia reproducible de los experimentos SA-MRPO (tablas 4 y 6, figuras 2-3 del articulo asociado) y como checkpoint de referencia para quienes investigan tecnicas de control de longitud en modelos de razonamiento. No es un modelo pensado para produccion generalista, sino un artefacto de investigacion con resultados de evaluacion externa publicados y una licencia permisiva (MIT) heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el modelo base DeepSeek-R1-Distill-Qwen-7B soporta 128K tokens; no confirmado en esta ficha) |
| Tipos de cuantizacion | No disponible en la model card; el checkpoint se distribuye en float32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del DeepSeek-R1-Distill-Qwen-7B, que a su vez es un destilado de razonamiento de DeepSeek-R1 sobre la arquitectura Qwen2. Por tanto, hereda un transformer decoder-only denso con atencion multi-cabeza estandar y sin mecanismos de mezcla de expertos. El checkpoint se publica en float32, lo que explica el tamano del repositorio (30,5 GB) frente a los aproximadamente 15 GB que ocuparian los mismos pesos en bfloat16.

El entrenamiento emplea aprendizaje por refuerzo con recompensa multiple (multi-reward) bajo el metodo SA-MRPO, en la variante DVAO, con semilla 43. La recompensa combina la correccion de la respuesta con una penalizacion cuadratica sobre la longitud, con cotas (L_min, L_max) = (1024, 2048) tokens. Se entreno durante una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y limite de 4.096 tokens por respuesta. La configuracion exacta esta en `samrpo/configs/table6_adaptive.yaml` del repositorio de codigo asociado. No se documentan en la model card detalles sobre la composicion del dataset mas alla de su nombre, ni sobre el uso de RLHF/DPO adicional.

## Capacidades

- Generacion de texto y razonamiento matematico: el modelo esta especializado en resolver problemas de matematicas con cadenas de razonamiento, heredando la capacidad del DeepSeek-R1-Distill-Qwen-7B.
- Razonamiento de multiples pasos con control de longitud: el entrenamiento con recompensa de longitud cuadratica busca respuestas mas concisas (media de 504 tokens en la evaluacion externa).
- Generacion de codigo y matematicas: capacidades heredadas del modelo base, aunque no se documentan evaluaciones especificas en la model card.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente.
- Capacidades multilingues: no documentadas; los idiomas no estan disponibles en la ficha.
- Capacidad especial: modo de razonamiento adaptativo con objetivo de longitud entre 1024 y 2048 tokens.

## Casos de uso

- Investigacion en RL para modelos de razonamiento: el checkpoint sirve como referencia reproducible de los experimentos SA-MRPO (tablas 4 y 6, figuras 2-3), util para validar implementaciones propias del metodo.
- Estudio del control de longitud en cadenas de razonamiento: permite analizar el efecto de la penalizacion cuadratica sobre la verbosidad y la precision en tareas de matematicas.
- Evaluacion comparativa de tecnicas de recompensa multiple: al ser un checkpoint con semilla y configuracion documentadas, facilita la reproducibilidad de experimentos academicos.
- Generacion de soluciones matematicas concisas: para entornos donde se prioriza brevedad (media de 504 tokens) frente a explicaciones largas, como resumenes de resoluciones paso a paso.
- Base para ajustes posteriores: al estar bajo licencia MIT y en float32, puede servir como punto de partida para nuevos entrenamientos por refuerzo o destilaciones.
- Prototipado de pipelines de evaluacion: el repositorio incluye un comando de evaluacion (`python -m samrpo.evaluate`) que facilita integrar el modelo en flujos de validacion automatizada.

## Benchmarks y rendimiento

Resultados de evaluacion externa publicados en la model card (decodificacion greedy, limite de 4.096 tokens):

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 6,67 | 633 |
| AMC23 | 83 | 46,99 | 535 |
| MATH500 | 500 | 71,80 | 421 |
| Minerva | 272 | 25,74 | 425 |
| Media | | 37,80 | 504 |

No se proporcionan resultados comparativos con el modelo base ni con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint se distribuye en float32 (unos 30,5 GB), por lo que en precision completa requiere aproximadamente 30-32 GB de VRAM. En bfloat16 o float16 se reduce a unos 15-16 GB.
- GPU recomendadas: A100 (40/80 GB), H100, o GPUs consumer de gama alta con 16-24 GB para versiones en media precision (RTX 4090, RTX 3090, A6000).
- Cabe en GPU consumer: si, en cuantizacion de 8 bits o en bfloat16 en GPUs con 16 GB o mas; en float32 requiere GPUs profesionales.
- Opciones de despliegue: transformers (soporte nativo, con `device_map="auto"`), ademas de vLLM, llama.cpp u Ollama si se generan cuantizaciones GGUF (no incluidas en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento matematico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-dvao_s43 | 7,6 B | No disponible | Media 37,80 % en AIME24/AMC23/MATH500/Minerva | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6 B | 128K (segun modelo base) | No disponible en esta ficha | MIT | Hugging Face |
| Qwen2.5-7B-Instruct | 7,6 B | 128K | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a un modelo de tamano similar de la familia Qwen2; no se dispone de resultados de benchmarks de los alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint experimental de investigacion, no un modelo validado para produccion; la model card lo describe como parte de los experimentos SA-MRPO.
- Precision baja en AIME24 (6,67 %), lo que limita su uso en problemas de competicion de alta dificultad.
- Sesgos conocidos: no documentados en la model card; al heredar del modelo base, puede arrastrar los sesgos de este.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; no se documentan mitigaciones especificas.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; el contexto maximo no se especifica en la ficha (el modelo base soporta 128K, pero no se confirma para este checkpoint).
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, aunque el autor no ofrece garantias.
- Caveat para produccion: el checkpoint se distribuye en float32 (30,5 GB), lo que encarece el despliegue; se recomienda convertir a bfloat16 o cuantizar antes de usarlo en entornos con recursos limitados.
- El entrenamiento se realizo en una sola epoca (149 pasos) sobre un unico dataset, lo que reduce la diversidad de dominio del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-dvao_s43
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio de codigo asociado (referenciado en la model card): configuracion `samrpo/configs/table6_adaptive.yaml` y comando `python -m samrpo.evaluate` (URL del repositorio no disponible en la informacion proporcionada).
