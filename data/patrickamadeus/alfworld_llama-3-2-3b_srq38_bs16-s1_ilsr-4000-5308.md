# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.4000.5308

## Resumen

`alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.4000.5308` es un ajuste fino (fine-tuning) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario `patrickamadeus`. Se trata de un checkpoint intermedio: concretamente, los pesos correspondientes al paso 4.000 de un entrenamiento planificado de 5.308 pasos, dentro de una ejecución identificada como `srralfq38_s1` (rama `repro/srreal` del repositorio `imagined-experience`). El nombre del modelo hace referencia a ALFWorld, un entorno de referencia para agentes que resuelven tareas de manipulación de objetos mediante texto en entornos domésticos simulados.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original (3.606.752.256 parámetros según los pesos en safetensors), por lo que hereda sus capacidades generales de generación de texto, razonamiento y seguimiento de instrucciones, pero ha sido reentrenado con un objetivo específico de aprendizaje por refuerzo o ajuste supervisado orientado a tareas de agente (el sufijo ILSR sugiere *Imitation Learning / Self-Refinement* o similar, aunque el autor no lo detalla en la model card).

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de investigación reproducible, no de un modelo listo para producción. No tiene descargas ni interacciones, no incluye resultados de evaluación y la información pública es mínima. Aun así, resulta útil para quien quiera reproducir el experimento o inspeccionar el estado intermedio de un entrenamiento sobre ALFWorld.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Llama-3.2-3B-Instruct soporta 131.072 tokens) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible (heredados del modelo base, sin confirmar por el autor) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 4.000 de 5.308 |
| Identificador de ejecucion | srralfq38_s1 (rama repro/srreal) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, tal como se distribuye en el modelo base de Meta. El checkpoint publicado no modifica la arquitectura, solo los pesos. El tamaño en disco (7,2 GB) es coherente con pesos en precisión de 16 bits para 3.600 millones de parámetros.

El entrenamiento se realizó sobre el entorno ALFWorld, un conjunto de tareas de agente en el que el modelo debe interactuar con un simulador de hogar mediante comandos de texto. El autor indica que los pesos corresponden al paso 4.000 de una programación de 5.308 pasos, con un tamaño de lote de 16 (bs16) y una ejecución denominada `SRq38`. El repositorio `imagined-experience` (rama `repro/srreal`) contiene la configuración exacta, los hashes del dataset y el commit de git, aunque esa información no se incluye en la model card. No se especifica el número total de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF, DPO o aprendizaje por imitación. Tampoco se documentan innovaciones técnicas adicionales.

## Capacidades

- Generación de texto y seguimiento de instrucciones heredados del modelo base Llama-3.2-3B-Instruct.
- Razonamiento multi-paso orientado a tareas de agente en entornos textuales (presumiblemente ALFWorld, según el nombre del checkpoint).
- Capacidad de interacción con un entorno simulado mediante comandos de texto, si el entrenamiento ha convergido correctamente.
- Soporte de tool calling y function calling: no confirmado para este checkpoint; el modelo base lo soporta parcialmente, pero el fine-tuning puede haber alterado ese comportamiento.
- Capacidades multilingües: no confirmadas; el modelo base es principalmente inglés.
- Modo de razonamiento explícito (thinking): no disponible.
- Visión o audio: no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite inspeccionar el estado intermedio de un entrenamiento sobre ALFWorld y comparar curvas de aprendizaje con otros pasos de la misma ejecución.
- Estudio de dinámicas de ajuste fino: al ser un paso intermedio (4.000 de 5.308), sirve para analizar cómo evolucionan los pesos y las capacidades antes de la convergencia final.
- Evaluación de agentes en entornos textuales: se puede desplegar en un simulador ALFWorld para medir la tasa de éxito en tareas domésticas de manipulación de objetos.
- Docencia y formación: útil como ejemplo práctico de fine-tuning de un modelo de 3B parámetros sobre una tarea de agente, con configuración y dataset documentados en el repositorio del autor.
- Comparación de estrategias de entrenamiento: al existir una rama `repro/srreal`, permite contrastar la reproducibilidad de la ejecución con otras ramas del mismo proyecto.
- Pruebas de infraestructura de despliegue: su tamaño (3,6B parámetros, 7,2 GB) permite validar pipelines de inferencia en GPU de consumo antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de ALFWorld, MMLU, HumanEval ni de ningún otro conjunto de evaluación, ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (aunque no se publican versiones GGUF ni cuantizadas oficiales).
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A10G, L4 o superiores para FP16; A100 o H100 si se necesita throughput alto o contextos largos.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070 o superiores, siempre que se use FP16 o cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere convertir los pesos a GGUF), Ollama (tras conversión) y Transformers con `device_map="auto"`.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38 (este) | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 131.072 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base, evaluación pública extensa |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face | Alternativa con licencia permisiva y buen rendimiento en razonamiento |

La comparación con el modelo base es la más directa: este checkpoint parte de Llama-3.2-3B-Instruct y solo difiere en el ajuste fino sobre ALFWorld. No hay datos de rendimiento que permitan afirmar que mejora o empeora respecto al base en tareas generales.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 4.000 de 5.308), no el modelo final; su rendimiento puede ser inferior al de un entrenamiento completado.
- No se han publicado evaluaciones, por lo que se desconoce si el fine-tuning ha mejorado o degradado las capacidades del modelo base.
- Riesgo de alucinación inherente a los modelos de 3B parámetros, especialmente en tareas de razonamiento complejo o contextos largos.
- Sesgos heredados del modelo base y del dataset de entrenamiento, no documentados por el autor.
- Idiomas soportados no confirmados; probablemente esté optimizado para inglés debido al modelo base y a ALFWorld.
- Licencia llama3.2: impone restricciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; no es una licencia de código abierto permisiva.
- El autor no publica el estado del optimizador ni los datos de entrenamiento en el repositorio de Hugging Face; solo la configuración y los hashes en el repositorio de GitHub.
- No hay versiones cuantizadas oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto sin conversión manual.
- El modelo está pensado para investigación en agentes textuales; no se recomienda su uso en producción sin una evaluación previa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.4000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del autor: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ALFWorld (entorno de referencia): no disponible en la información proporcionada.
