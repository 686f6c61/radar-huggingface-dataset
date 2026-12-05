# shubhamrgandhi/teacher-guided-vlm-rl-sweep-luffy27-lr1e-6-kl0.04-s512

## Resumen

`teacher-guided-vlm-rl-sweep-luffy27-lr1e-6-kl0.04-s512` es un ajuste fino completo del modelo vision-lenguaje `Qwen/Qwen3.5-2B`, desarrollado por el autor de Hugging Face `shubhamrgandhi` como parte de un proyecto de investigacion de curso sobre aprendizaje por refuerzo guiado por profesor (teacher-guided RL) para modelos vision-lenguaje pequenos. El modelo resuelve problemas de matematicas y razonamiento logico a partir de imagenes, y se entrena sobre el conjunto DeepVision-103K con el metodo LUFFY, usando `Qwen3.5-27B` como profesor.

El modelo parte del checkpoint `sweep-luffy27-lr1e-6-kl0.04` en el paso 256 y continua el entrenamiento hasta el paso 512, con un total de 2.213.241.664 parametros. Se trata de un artefacto de investigacion de un unico seed, disenado para evaluar la eficacia de la destilacion por RL con penalizacion KL sobre modelos pequenos de 2B parametros.

Es relevante ahora porque explora si tecnicas de RL guiado por profesor pueden mejorar el razonamiento matematico multimodal en modelos que caben en hardware de consumo, un area donde los modelos grandes dominan pero los pequenos aun tienen margen de mejora. Los resultados, sin embargo, muestran mejoras marginales frente al modelo base en el conjunto agregado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3.5), encoder de vision congelado, language model y aligner entrenados |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (remite a la licencia de `Qwen/Qwen3.5-2B`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de `Qwen/Qwen3.5-2B`, un transformer vision-lenguaje con encoder de vision congelado durante el entrenamiento; solo se entrenan el language model y el aligner. La arquitectura y la plantilla de chat no se modifican respecto al modelo base, por lo que se carga igual que `Qwen/Qwen3.5-2B`.

El entrenamiento usa el metodo LUFFY con `Qwen3.5-27B` como profesor sobre 8.000 problemas de matematicas del split `train_8k` de DeepVision-103K. Se generan 16.384 respuestas (8.192 en esta etapa), con 32 respuestas por paso, 4 respuestas por problema, temperatura 1.0, top_p 0.8, top_k 20 y un maximo de 8.192 tokens nuevos. Se aplica una penalizacion KL de 0.04 respecto al checkpoint inicial, con learning rate constante de 1e-6. El entrenamiento cubre los pasos 257 a 512 con el trainer `ms-swift 4.6.1` (`swift rlhf --rlhf_type grpo`), seed 20261122. Los pasos 257 a 385 se ejecutaron en un cluster y los pasos 385 a 512 en otra maquina desde `checkpoint-384`. El modelo se entreno y evaluo en modo non-thinking, con la respuesta final en `\boxed{...}`.

## Capacidades

- Generacion de texto y razonamiento multimodal: responde preguntas de matematicas y logica a partir de imagenes.
- Razonamiento matematico: entrenado especificamente sobre problemas de matematicas de DeepVision-103K.
- Razonamiento logico-visual: evaluado en LogicVista.
- Entrada image-text-to-text: acepta imagenes y texto como entrada.
- Modo non-thinking: el modelo fue entrenado y evaluado en modo non-thinking (sin etiquetas think).
- Respuesta final estructurada en `\boxed{...}`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en RL para modelos pequenos: sirve como punto de comparacion en experimentos sobre destilacion por RL guiado por profesor en modelos de 2B parametros, ya que el autor publica todos los logs y checkpoints intermedios.
- Evaluacion de tecnicas de penalizacion KL: util para estudiar el efecto de distintos pesos KL (aqui 0.04) sobre el rendimiento en tareas de matematicas visuales.
- Reproducibilidad de experimentos: el repositorio incluye `checkpoint-320` y `checkpoint-384`, lo que permite analizar la evolucion del modelo a lo largo del entrenamiento.
- Benchmarking de modelos vision-lenguaje pequenos: sus resultados en 7 benchmarks de matematicas y logica permiten situarlo frente al modelo base y otros ajustes del mismo proyecto.
- Analisis de modos de fallo en razonamiento multimodal: la tasa de truncamiento (hasta 31,1% en MathVision) es un dato util para estudiar limites de generacion en modelos pequenos.
- Docencia y formacion: como ejemplo practico de pipeline completo de RLHF/GRPO multimodal con `ms-swift`, incluyendo configuracion, logs y evaluacion.

## Benchmarks y rendimiento

Pass@1 sobre 3 respuestas muestreadas por pregunta (temperatura 0.7, modo non-thinking, maximo 8.192 tokens nuevos). Valores en porcentaje.

| Benchmark | Preguntas | Pass@1 | Pass@3 | Pass^3 | Truncado | Base Qwen3.5-2B pass@1 |
|---|---|---|---|---|---|---|
| DV val | 500 | 38,4 ± 1,7 | 57,4 | 21,0 | 23,4 | 32,7 |
| DV test | 1.000 | 38,3 ± 0,7 | 58,9 | 18,9 | 24,7 | 34,4 |
| MathVerse | 788 | 54,9 ± 0,6 | 71,2 | 38,3 | 9,6 | 57,8 |
| MathVision | 3.040 | 34,1 ± 0,3 | 52,8 | 17,7 | 31,1 | 33,2 |
| WeMath | 1.740 | 68,4 ± 1,4 | 86,8 | 47,5 | 5,1 | 70,6 |
| LogicVista | 448 | 50,9 ± 0,6 | 71,2 | 31,0 | 7,7 | 50,1 |
| MMK12 | 500 | 69,1 ± 1,0 | 84,2 | 51,8 | 12,9 | 69,4 |
| Todos (8.016 preguntas) | 8.016 | 47,5 ± 0,4 | no disponible | no disponible | no disponible | 47,1 |

El modelo mejora al base en DV val (+5,7 puntos), DV test (+3,9), MathVision (+0,9) y LogicVista (+0,8), pero empeora en MathVerse (-2,9), WeMath (-2,2) y MMK12 (-0,3). En el agregado la mejora es de solo +0,4 puntos. El autor advierte que la tabla de resultados del proyecto lista otro valor agregado (48,3) que no coincide con los ficheros de evaluacion guardados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano (2,2B parametros) se situa en el rango de modelos de 2B, pero no se publican cifras concretas.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado por el autor; por tamano es plausible, pero no hay datos publicados.
- Opciones de despliegue: transformers (libreria indicada en la model card); compatible con endpoints. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no confirmadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 agregado (8.016 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (sweep-luffy27-s512) | 2,21B | no disponible | 47,5 | no disponible (remite al base) | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2,21B aprox. | no disponible | 47,1 | la del modelo base | Hugging Face |
| Checkpoints intermedios del proyecto (paso 320 y 384) | 2,21B | no disponible | no disponible | no disponible | Hugging Face (mismo repo) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion de un proyecto de curso: solo se probo en 7 benchmarks de matematicas y logica.
- Un unico seed de entrenamiento: el autor advierte que las diferencias pequenas de puntuacion entre ejecuciones no son fiables.
- Mejora marginal en el agregado (+0,4 puntos sobre el base) y empeoramiento en 3 de los 7 benchmarks individuales.
- Tasa de truncamiento elevada en algunos benchmarks (31,1% en MathVision, 24,7% en DV test), lo que indica que muchas respuestas agotan el limite de 8.192 tokens sin concluir.
- Discrepancia entre las cifras de la model card y la tabla de resultados del proyecto (48,3 frente a 47,5 en el agregado).
- Licencia y terminos de uso no especificados en la model card; se remite a la licencia de `Qwen/Qwen3.5-2B`, que debe consultarse antes de cualquier uso comercial.
- Idiomas soportados no declarados.
- Modo non-thinking unicamente; no se entreno ni evaluo con etiquetas think.
- Riesgo de alucinacion y sesgos: no documentados por el autor.
- No se publican estados del optimizador, del scheduler ni del generador de numeros aleatorios, lo que limita la reproduccion exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shubhamrgandhi/teacher-guided-vlm-rl-sweep-luffy27-lr1e-6-kl0.04-s512
- Dataset card con catalogo de ejecuciones, resultados y estructura de ficheros: https://huggingface.co/datasets/shubhamrgandhi/teacher-guided-vlm-rl-eval-logs
- Codigo del proyecto: https://github.com/shubhamrgandhi/teacher-guided-vlm-rl
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
