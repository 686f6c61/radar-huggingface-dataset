# noMushroom/samrpo-figure4_corrupted_length-saw_p0.1_s43

## Resumen

samrpo-figure4_corrupted_length-saw_p0.1_s43 es un checkpoint de investigacion publicado por el usuario noMushroom, resultado de los experimentos SA-MRPO (un metodo de aprendizaje por refuerzo con multiples recompensas). El modelo parte de Qwen/Qwen2.5-3B-Instruct y se ha entrenado con la variante SAW (una de las configuraciones del estudio) para explorar como afecta una recompensa de longitud corrompida al comportamiento del modelo durante el ajuste por RL.

El checkpoint corresponde concretamente a la Figura 4 del trabajo (recompensa de longitud corrupta) y se entrena con una recompensa de correccion combinada con una recompensa de longitud cuadratica definida en el intervalo (L_min, L_max) = (1000, 4000) tokens, corrompida con probabilidad 0,1. El entrenamiento se realiza durante una epoca (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, learning rate 1e-6 y un limite de 4096 tokens por respuesta.

Se trata de un artefacto de investigacion, no de un modelo listo para produccion: su interes es reproducir y auditar los resultados del estudio SA-MRPO sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.397.103.616 parametros con ventana de contexto nativa de 32.768 tokens (heredada del modelo base). El repositorio contiene los pesos finales en float32 (13,6 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-3B-Instruct; el entrenamiento usa respuestas de hasta 4.096 tokens) |
| Tipos de cuantizacion | no disponible en el repo (pesos en float32); al derivar de Qwen2.5 admite cuantizacion estandar GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | no disponibles (el modelo base Qwen2.5 soporta multiples idiomas, pero la model card no lo declara) |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-3B-Instruct: un transformer decoder-only con atencion por grupos (GQA), RoPE y las innovaciones habituales de la familia Qwen2.5. Sobre esta base, el checkpoint aplica un ajuste por aprendizaje por refuerzo con multiples recompensas (multi-reward RL) bajo el esquema SA-MRPO. La recompensa combina una senal de correccion (correctness) y una recompensa de longitud cuadratica con cotas L_min = 1000 y L_max = 4000 tokens; en esta variante la recompensa de longitud se corrompe con probabilidad 0,1, lo que permite estudiar la robustez del algoritmo frente a senales de recompensa ruidosas.

El entrenamiento se ejecuta durante una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas muestreadas por prompt, 256 prompts por paso, learning rate de 1e-6 y un maximo de 4096 tokens generados por respuesta. La semilla es 43 y la configuracion asociada en el codigo del estudio es `samrpo/configs/figure4_corrupted_length.yaml`. No se documentan en la model card detalles adicionales sobre composicion exacta del dataset, uso de DPO o tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional, heredada de Qwen2.5-3B-Instruct.
- Razonamiento matematico y resolucion de problemas de varios pasos, reforzado por el entrenamiento sobre DeepScaleR-Preview.
- Generacion de codigo y respuesta a instrucciones generales (capacidades del modelo base).
- Soporte de tool calling y function calling (capacidad del modelo base Qwen2.5, no verificada tras el ajuste RL).
- Capacidades multilingues del modelo base (no declaradas explicitamente en la model card).
- Modo de razonamiento extendido orientado a cadenas de pensamiento largas, incentivado por la recompensa de longitud del entrenamiento.

## Casos de uso

- Reproduccion de experimentos SA-MRPO: sirve para replicar la Figura 4 del estudio y comparar el efecto de una recompensa de longitud corrompida frente a variantes no corrompidas.
- Investigacion sobre recompensas de longitud en RL: permite analizar como un modelo de 3B ajusta la extension de sus respuestas cuando la senal de longitud es ruidosa.
- Evaluacion de robustez de algoritmos de RL: util para medir la degradacion (o no) del rendimiento cuando la recompensa tiene un 10 % de corrupcion.
- Estudio de razonamiento matematico en modelos pequenos: al entrenarse sobre DeepScaleR-Preview, es un punto de partida para analizar cadenas de razonamiento en problemas matematicos con modelos de 3B.
- Baseline en comparativas academicas: como checkpoint de investigacion, sirve de referencia frente a otras variantes SA-MRPO y frente al modelo base sin ajuste.
- Analisis de coste computacional en RL: con 149 pasos y 4 respuestas por prompt, el checkpoint permite estudiar el equilibrio entre coste de entrenamiento y mejora de rendimiento.
- Experimentos de destilacion o ajuste posterior: al estar en float32 y ser compatible con transformers, puede usarse como inicializacion para estudios de SFT o DPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en float32: aproximadamente 13,6 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 16-18 GB para inferencia comoda.
- VRAM estimada en bf16/fp16: aproximadamente 6,8 GB para pesos; alrededor de 10-12 GB con cache KV para contextos moderados.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 3,5-4 GB para pesos.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4): aproximadamente 2-2,5 GB para pesos.
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento o evaluacion a gran escala; RTX 4090 (24 GB) para inferencia en fp16 sin problemas.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en fp16 y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (soporte nativo, tal como indica la model card), vLLM y TGI por compatibilidad con arquitectura Qwen2, llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-figure4_corrupted_length-saw_p0.1_s43 | 3,40 B | 32.768 tokens | Checkpoint RL de investigacion | qwen-research | Hugging Face (repo de investigacion) |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens | Modelo instructivo general | qwen-research | Hugging Face (modelo base) |
| Qwen/Qwen2.5-Math-7B-Instruct | 7,62 B | 4.096 tokens (ampliable) | Modelo matematico especializado | qwen-research | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,78 B | 32.768 tokens | Razonamiento destilado | MIT | Hugging Face |

La comparativa con modelos de razonamiento matematico de mayor tamano (Qwen2.5-Math-7B) es solo orientativa: este checkpoint no publica metricas que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Es un artefacto de investigacion: no se ha validado para uso en produccion ni se han publicado evaluaciones de calidad.
- La recompensa de longitud esta deliberadamente corrompida (probabilidad 0,1), por lo que el comportamiento de longitud del modelo puede ser atipico respecto a un ajuste limpio.
- Riesgo de alucinacion inherente a un modelo de 3B ajustado con RL sobre un dataset matematico; puede degradar el rendimiento en tareas generales respecto al modelo base.
- No se declaran idiomas soportados; el ajuste RL sobre DeepScaleR-Preview puede haber sesgado el modelo hacia el ingles en matematicas.
- Licencia qwen-research: restricciones de uso comercial; conviene revisar los terminos de la Qwen Research License antes de cualquier uso fuera de investigacion.
- El entrenamiento es de una sola epoca (149 pasos); el checkpoint puede no representar un optimo estable del algoritmo.
- No se documentan sesgos especificos, pero hereda los del modelo base Qwen2.5-3B-Instruct.
- El repositorio pesa 13,6 GB por almacenar pesos en float32; el despliegue en produccion requeriria conversion a bf16 o cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/noMushroom/samrpo-figure4_corrupted_length-saw_p0.1_s43
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Configuracion del estudio (referenciada en la model card): `samrpo/configs/figure4_corrupted_length.yaml` (no se proporciona URL publica en la informacion disponible)
- Dataset de entrenamiento: DeepScaleR-Preview (no se proporciona URL en la informacion disponible)
