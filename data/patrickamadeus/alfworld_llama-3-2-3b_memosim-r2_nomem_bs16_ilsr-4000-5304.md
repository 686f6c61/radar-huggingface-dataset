# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.4000.5304

## Resumen

El modelo `alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.4000.5304` es un ajuste fino (fine-tuning) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario de Hugging Face `patrickamadeus`. Por el nombre del repositorio se deduce que se trata de un entrenamiento orientado a tareas del entorno ALFWorld (un benchmark de agentes que resuelven tareas domésticas en texto), con una configuración de "MemoSim" sin memoria ("nomem"), batch size 16 e "ILSR" a un ritmo de aprendizaje concreto. El checkpoint publicado corresponde al paso 4.000 de un total de 5.304 pasos programados.

Se distribuye únicamente como pesos en formato `safetensors` (7,2 GB de repositorio), sin estado del optimizador, y mantiene la licencia `llama3.2` heredada del modelo base. El modelo no incluye model card descriptiva más allá de los metadatos mínimos, y no se han publicado resultados de evaluación, idiomas soportados ni detalles del dataset de entrenamiento.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible (un checkpoint intermedio de un experimento de ajuste fino sobre un modelo pequeño de 3B) más que de un modelo listo para producción. Resulta útil para quien quiera reproducir o inspeccionar el efecto del ajuste fino sobre el comportamiento agéntico de Llama 3.2 3B Instruct en ALFWorld.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino del modelo Instruct de Meta |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; los pesos se publican en safetensors (precision original, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA), activaciones SwiGLU y normalización RMSNorm, con 3.606.752.256 parámetros totales. Sobre esta base se ha realizado un ajuste fino supervisado (el nombre del repositorio sugiere SFT con un esquema de recompensa o "ILSR", probablemente alguna variante de aprendizaje por refuerzo o selección de respuestas) orientado al entorno ALFWorld, un benchmark de agentes textuales con tareas de manipulación de objetos en un hogar simulado.

El checkpoint publicado corresponde al paso 4.000 de un total de 5.304 pasos, con batch size 16 y una configuración "nomem" (sin memoria explícita en el prompt o en el estado del agente). No se incluye el estado del optimizador, por lo que no es posible reanudar el entrenamiento desde este punto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) más allá de las propias del modelo base.

## Capacidades

- Generación de texto y razonamiento en inglés (idioma principal del modelo base, no confirmado para este ajuste).
- Resolución de tareas agénticas de tipo ALFWorld: navegación por habitaciones, manipulación de objetos y cumplimiento de instrucciones en un entorno textual.
- Soporte de instrucciones multi-turno heredado del modelo Instruct original.
- Posible soporte de tool calling y function calling (heredado de Llama 3.2 3B Instruct), aunque no se verifica en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido ("thinking mode").

## Casos de uso

- Investigación en agentes textuales: reproducción de experimentos sobre ALFWorld para comparar el efecto del ajuste fino frente al modelo base Instruct en tareas de planificación doméstica.
- Evaluación de checkpoints intermedios: análisis de la curva de aprendizaje comparando el paso 4.000 con el checkpoint final (5.304) para estudiar la estabilidad del entrenamiento.
- Generación de trayectorias sintéticas: uso del modelo para producir secuencias de acciones en entornos simulados que sirvan como datos de entrenamiento para agentes más grandes.
- Prototipado de asistentes de instrucciones paso a paso: el modelo puede generar planes de acción descompuestos en subtareas, útil en pipelines de automatización de bajo coste.
- Fine-tuning adicional: al ser un modelo de 3B con licencia Llama 3.2, puede servir como punto de partida para ajustes posteriores en dominios específicos con recursos limitados.
- Despliegue en hardware de consumo: con 3,6B parámetros y cuantización a 4 bits (aproximadamente 2 GB), es viable en GPUs consumer para experimentación local con llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB (tamaño del repositorio en safetensors).
- VRAM estimada en cuantización 8 bits: aproximadamente 3,6-4 GB.
- VRAM estimada en cuantización 4 bits: aproximadamente 2-2,5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o inferencia en precisión completa con lotes grandes; RTX 4090, RTX 3090, RTX 4080 o RTX 4070 Ti para inferencia en fp16 o cuantizada.
- Cabe en GPUs consumer: sí, en tarjetas con 8 GB o más de VRAM usando cuantización; en 16 GB o más en fp16.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama, Transformers con bitsandbytes.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.4000.5304 | 3,6B | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | llama3.2 | Hugging Face (oficial) |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens | Apache 2.0 | Hugging Face (oficial) |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face (oficial) |

El modelo comparado es un ajuste fino específico para ALFWorld, por lo que su rendimiento en tareas generales no está documentado y probablemente sea inferior al del modelo base en benchmarks estándar. La comparativa con Qwen2.5-3B y Phi-3.5-mini se ofrece como referencia de tamaño y licencia, no de rendimiento en la tarea objetivo.

## Limitaciones y advertencias

- No se han publicado evaluaciones, por lo que se desconoce su rendimiento real en ALFWorld y en tareas generales.
- El checkpoint es intermedio (paso 4.000 de 5.304), no el modelo final del entrenamiento; puede presentar comportamientos inestables o incompletos.
- No se incluye el estado del optimizador, lo que impide reanudar el entrenamiento.
- Sesgos conocidos: hereda los sesgos del modelo base Llama 3.2 3B Instruct, no documentados en esta ficha.
- Riesgo de alucinación: presente, como en cualquier modelo de lenguaje de 3B, especialmente en tareas de planificación larga.
- Idiomas soportados no confirmados; el ajuste probablemente esté orientado al inglés de ALFWorld.
- Restricciones de licencia: la licencia `llama3.2` impone condiciones de uso comercial (política de uso aceptable de Meta) y requiere atribución; conviene revisar los términos antes de un despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- No se documenta la longitud de contexto efectiva tras el ajuste; podría haberse reducido respecto a los 128.000 tokens del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.4000.5304
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- ALFWorld (benchmark): https://alfworld.github.io/
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
