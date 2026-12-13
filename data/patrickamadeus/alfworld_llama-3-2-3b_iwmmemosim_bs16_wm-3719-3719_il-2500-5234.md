# patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.2500.5234

## Resumen

Este repositorio contiene un checkpoint intermedio de un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. El nombre del modelo revela su propósito: se trata de un experimento de entrenamiento orientado a tareas de tipo ALFWorld (entornos de agente textual con acciones e interacción con objetos), combinando una memoria de "experiencia imaginada" (IWM, imagined world model) con un esquema de entrenamiento por lotes de tamaño 16. El checkpoint corresponde al paso 2.500 de un plan de 5.234 pasos, por lo que es un estado intermedio y no un modelo final.

El modelo hereda la arquitectura y el tokenizador de Llama-3.2-3B-Instruct, un transformer decoder-only de aproximadamente 3.606 millones de parámetros. No se trata de un modelo de propósito general nuevo ni de una versión mejorada oficialmente: es un artefacto de investigación que documenta una fase concreta de un pipeline experimental de entrenamiento con modelado de mundo y memoria.

Su relevancia es limitada fuera del contexto del experimento: no tiene descargas ni interacciones, la model card es mínima y no se publican resultados de evaluación. Resulta útil para reproducir el experimento (el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git) o para estudiar cómo evoluciona el comportamiento de un modelo de 3B durante un ajuste fino orientado a agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama-3.2-3B-Instruct, 128k en el modelo base, no confirmada para este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizable a GGUF/AWQ por ser arquitectura Llama) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only con atención por grupos (GQA) y tokenizador BPE de Llama 3. El checkpoint conserva los 3.606.752.256 parámetros del modelo base, sin cambios estructurales. Sobre esta base se aplicó un ajuste fino cuyo detalle exacto no se describe en la model card, más allá de la referencia al repositorio github.com/patrickamadeus/imagined-experience, rama `repro/srreal`, brazo `IWM` y ejecución `NR_RUN=srralfabmemo`.

El nombre del artefacto sugiere un entrenamiento con modelado de mundo imaginado (IWM) y memoria de simulación sobre el entorno ALFWorld, con tamaño de lote 16 y un plan de 5.234 pasos. El checkpoint publicado corresponde al paso 2.500, es decir, aproximadamente el 48 % del entrenamiento previsto. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o alguna innovación técnica adicional. El estado del optimizador no se incluye en el repositorio; solo los pesos.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama-3.2-3B-Instruct.
- Capacidad esperada de seguir instrucciones y mantener diálogos multi-turno, aunque no verificada en este checkpoint.
- Posible especialización en tareas de agente textual propias de ALFWorld (navegación, manipulación de objetos, acciones secuenciales), derivada del nombre y del pipeline de entrenamiento, no confirmada por evaluación.
- Soporte de tool calling / function calling: no disponible de forma explícita para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: es el área que el experimento parece abordar, sin resultados publicados.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: el directorio `resume/` permite reanudar el entrenamiento desde el paso 2.500 con la configuración exacta, los hashes del dataset y el commit de git, lo que facilita la replicabilidad.
- Estudio de la evolución del ajuste fino: comparar este checkpoint intermedio con el modelo base y con el checkpoint final permite analizar cómo cambia el comportamiento durante el entrenamiento orientado a agentes.
- Evaluación de agentes en ALFWorld: usar el modelo como política de acción en entornos textuales para medir tasas de éxito en tareas de manipulación de objetos.
- Investigación sobre modelado de mundo y memoria: el brazo IWM del experimento sugiere el estudio de mecanismos de "experiencia imaginada"; el checkpoint sirve como punto de partida para analizar dichos mecanismos.
- Base para ajustes finos posteriores: al ser un modelo de 3B con licencia Llama 3.2, puede reutilizarse como inicialización para otros entrenamientos de agentes con requisitos de hardware modestos.
- Docencia y prototipado: un modelo de 3B cabe en GPU de consumo, lo que permite experimentar con pipelines de agentes en entornos educativos o de pruebas sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV (en torno a 8-10 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB; en 4 bits: aproximadamente 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 8/4 bits (RTX 3060 Ti, RTX 4060, RTX 3070, etc.); en fp16 requiere 12 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers, al ser una arquitectura Llama estándar (aunque la conversión a GGUF requiere realizarla manualmente).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_IWM) | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face, muy usado |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face, muy usado |

La comparación de rendimiento con estas alternativas no está disponible, ya que el checkpoint no publica evaluaciones. Frente a ellos, su principal diferencia es su carácter experimental y su orientación a agentes ALFWorld, no la calidad general.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 2.500 de 5.234, por lo que su calidad puede ser inferior a la de un modelo completamente entrenado.
- Sin evaluación publicada: no hay benchmarks, métricas de tarea ni validación de comportamiento, lo que impide garantizar su rendimiento en producción.
- Model card mínima: no se documentan datos de entrenamiento, composición del dataset ni hiperparámetros más allá de la referencia al repositorio.
- Sesgos: hereda los sesgos de Llama-3.2-3B-Instruct, no evaluados en este checkpoint.
- Riesgo de alucinación: inherente a los modelos de 3B y no cuantificado aquí.
- Idiomas: no se especifican; se asume el comportamiento multilingüe del modelo base, sin garantías.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Llama 3.2, que incluyen restricciones y obligaciones de atribución.
- Idoneidad para producción: muy limitada; es un artefacto de investigación, no un modelo listo para despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.2500.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
