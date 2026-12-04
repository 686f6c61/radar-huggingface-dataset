# patrickamadeus/textcraft_Llama-3.2-3B_SR_bs32-ciai_ILSR.50.187

## Resumen

textcraft_Llama-3.2-3B_SR_bs32-ciai_ILSR.50.187 es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` orientado a comportamiento de agente en el entorno TextCraft. Lo publica el usuario de Hugging Face patrickamadeus como parte de una línea de experimentos sobre "early experience" (aprendizaje por experiencia temprana), siguiendo el método descrito por Zhang et al. en el artículo arXiv 2510.08558 y utilizando el conjunto de datos `osunlp/early-experience`.

El modelo no es un modelo base de propósito general, sino un checkpoint intermedio de un entrenamiento supervisado de 187 actualizaciones, del que se publican los pesos correspondientes a la actualización 50 (aproximadamente 0,27 épocas sobre 5.967 filas de entrenamiento). Su interés radica en que documenta de forma reproducible una receta de ajuste fino para agentes que combinan trayectorias expertas con filas de autorreflexión, y reporta una tasa de éxito del 44,7 % en un conjunto de test de 170 objetivos de TextCraft.

Arquitectura y tamaño heredan directamente de Llama 3.2 3B Instruct: un transformer decoder-only denso de 3.606.752.256 parámetros reales según los safetensors, con ventana de contexto de 128.000 tokens en el modelo base. La licencia es Llama 3.2, con las restricciones que esta implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.2), ajustado con LlamaFactory |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens en el modelo base; el entrenamiento uso maximo 4.096 tokens |
| Tipos de cuantizacion | no disponible en el repo (solo pesos safetensors en bf16); el modelo base admite cuantizaciones estandar de la comunidad (GGUF, AWQ, GPTQ) |
| Idiomas soportados | no disponible (el modelo base Llama 3.2 soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (repo de 7,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B Instruct, un transformer decoder-only denso con atención por grupos (GQA) y RoPE, y se somete a un ajuste fino completo de todos los parámetros en bf16 con gradient checkpointing, usando LlamaFactory y DeepSpeed ZeRO-2 sobre 4 GPU A100 de 40 GB. El optimizador es paged AdamW de 8 bits con learning rate 5e-06, schedule coseno con 3 % de warmup y semilla 0. El lote es de 32 filas por actualización (8 por GPU) con longitud máxima de 4.096 tokens, y la pérdida se calcula sobre cada turno del asistente en filas multiturno.

Los datos proceden del conjunto `osunlp/early-experience` (carpeta `textcraft/`): 374 trayectorias expertas de AgentTraj-L de AgentGym, convertidas en una fila por paso, lo que da 2.992 pasos expertos y 2.975 filas de autorreflexión del propio release. El checkpoint publicado corresponde a la actualización 50 de un total de 187, es decir, 0,27 épocas sobre 5.967 filas. El conjunto de test son 170 objetivos de TextCraft sin trayectoria de entrenamiento liberada, evaluados en un episodio por objetivo, con un máximo de 20 rondas, temperatura 0,4 y top-p 1,0. No hay conjunto de validación separado: los checkpoints se comparan sobre el mismo test, por lo que la puntuación del mejor checkpoint es optimista.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en el entorno TextCraft: interpretación de observaciones, selección de comandos y planificación multirronda.
- Autorreflexión: el entrenamiento mezcla filas expertas con filas de reflexión del release, de modo que el modelo aprende a producir razonamientos sobre sus propios pasos.
- Seguimiento de instrucciones conversacionales multiturno, con pérdida supervisada en cada respuesta del asistente.
- Soporte de tool calling y function calling: no documentado de forma explícita en la model card; el modelo base Llama 3.2 Instruct sí lo soporta, pero este ajuste no lo garantiza.
- Capacidades multilingües: no evaluadas en este checkpoint; dependen del modelo base.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Investigación en aprendizaje de agentes: reproducir la receta de "early experience" sobre TextCraft y comparar checkpoints intermedios frente al modelo base para medir la curva de aprendizaje.
- Evaluación de autorreflexión: analizar si las filas de reflexión mejoran la tasa de éxito en tareas de manipulación de objetos descritas en lenguaje natural dentro de TextCraft.
- Baseline para ajustes finos de agentes: servir como punto de partida para experimentos con otros entornos de AgentGym manteniendo el mismo pipeline de LlamaFactory.
- Generación de trayectorias sintéticas: usar el modelo para producir pasos candidatos en TextCraft que luego se filtren y se añadan al conjunto de entrenamiento de un agente mayor.
- Estudio de estabilidad de entrenamiento: al publicarse un checkpoint intermedio (actualización 50 de 187), permite analizar degradación o mejora de capacidades generales durante el SFT de agente.
- Prototipado de asistentes de resolución de tareas paso a paso: con contexto de 4.096 tokens durante el entrenamiento, es adecuado para episodios cortos de hasta 20 rondas como los del protocolo de evaluación.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| TextCraft (170 objetivos held-out, 1 episodio, max. 20 rondas, temp. 0,4, top-p 1,0) | 44,7 % de tasa de éxito | Checkpoint en la actualización 50 de 187; sin conjunto de validación separado, puntuación optimista |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar para este checkpoint.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y KV cache; cómodo en GPU de 16 GB o más.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2,5 GB.
- GPU recomendadas: A100 40 GB u H100 para reproducir el entrenamiento (4 x A100 40 GB con ZeRO-2); para inferencia basta una RTX 4090, RTX 3090, L40S o similar.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y en tarjetas con 12-16 GB usando cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y Transformers con `device_map="auto"`; al ser un Llama 3.2 3B estándar, los convertidores de GGUF de la comunidad deberían funcionar sin cambios.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_SR_bs32-ciai_ILSR.50.187 | 3,6 B | 128.000 (entrenado a 4.096) | SFT de agente en TextCraft con reflexión | Llama 3.2 | Hugging Face, 32 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | Instrucción general | Llama 3.2 | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 | Instrucción general multilingüe | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 | Instrucción general | MIT | Hugging Face |

La comparación de rendimiento frente a estas alternativas no está disponible: el único dato publicado para este checkpoint es la tasa de éxito en TextCraft, y el modelo base no ha sido evaluado con el mismo protocolo en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (actualización 50 de 187), no el modelo final de la receta; su rendimiento puede no representar el del entrenamiento completo.
- La evaluación se hizo sin conjunto de validación separado y comparando checkpoints sobre el mismo test, por lo que el 44,7 % es una estimación optimista.
- El protocolo de test (temperatura 0,4, top-p 1,0, 20 rondas) no proviene del artículo original, que no incluye TextCraft; los resultados no son directamente comparables con otros trabajos.
- Riesgo de alucinación y de comandos inválidos en el entorno TextCraft, especialmente fuera de la distribución de objetivos vistos.
- El ajuste está especializado en TextCraft; puede degradar capacidades generales de conversación o código respecto al modelo base.
- Idiomas no documentados para este checkpoint; el ajuste se hizo sobre datos en inglés.
- Licencia Llama 3.2: uso comercial permitido con las condiciones de Meta (incluida la política de uso aceptable y la obligación de atribución "Built with Llama"); no es una licencia de código abierto tipo Apache o MIT.
- No se incluye el estado del optimizador, por lo que no es posible reanudar el entrenamiento desde este checkpoint de forma exacta.
- Sin pipeline declarado ni datos de descargas relevantes (32 descargas, 0 likes), lo que limita la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_SR_bs32-ciai_ILSR.50.187
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Conjunto de datos: https://huggingface.co/datasets/osunlp/early-experience
- Artículo del método (Early Experience, Zhang et al.): https://arxiv.org/abs/2510.08558
- AgentGym / AgentTraj-L: no disponible en la información proporcionada
- LlamaFactory: no disponible en la información proporcionada
- Demo o espacio asociado: no disponible
