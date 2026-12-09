# patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.3000.5312

## Resumen

El modelo `alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.3000.5312` es un fine-tuning del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus` en Hugging Face. Se trata de un checkpoint intermedio (paso 3.000 de un total de 5.312) de un entrenamiento orientado a tareas de tipo ALFWorld, un entorno de referencia para agentes que resuelven tareas de manipulación de objetos mediante instrucciones en lenguaje natural. El nombre del repositorio sugiere el uso de datos "shuffled" (barajados), un batch size de 16 y una estrategia de aprendizaje denominada ILSR (probablemente "Iterative Learning with Self-Reflection" u otra técnica de entrenamiento por refuerzo o imitación, aunque no se detalla en la model card).

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parámetros reales según los pesos en safetensors, y una ventana de contexto de 128.000 tokens heredada del modelo base. Al ser un fine-tuning de un modelo instructivo, se espera que mantenga capacidades generales de generación de texto, razonamiento y tool calling, aunque su especialización principal parece ser la resolución de tareas de agente en entornos tipo ALFWorld.

La relevancia de este modelo es limitada: se publica como un checkpoint de investigación sin métricas de evaluación, sin documentación sobre el dataset de entrenamiento y sin garantías de calidad. Es útil para quien quiera reproducir o inspeccionar un paso intermedio de un entrenamiento de agente, pero no está pensado para uso en producción sin una evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredado del modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al ser safetensors, se puede cuantizar a GGUF/AWQ/GPTQ con herramientas estandar |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención causal estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base fue entrenado por Meta con una combinación de datos públicos, datos sintéticos y anotaciones humanas, e incluye ajuste por instrucciones y preferencias (RLHF/DPO) del que este fine-tuning hereda el comportamiento conversacional.

El fine-tuning se realizó sobre el checkpoint `meta-llama/Llama-3.2-3B-Instruct` durante 5.312 pasos, con un batch size de 16 y una estrategia denominada ILSR en el nombre del repositorio. El checkpoint publicado corresponde al paso 3.000, e incluye únicamente los pesos, sin el estado del optimizador. No se especifica en la model card el dataset exacto, el número de tokens de entrenamiento, la composición de los datos ni si se aplicaron técnicas de RLHF o DPO adicionales. El término "Shuffled" sugiere que los datos de entrenamiento fueron barajados, posiblemente para evitar sesgos de orden en tareas secuenciales de agente.

No se documentan innovaciones técnicas adicionales más allá de las heredadas del modelo base (atención con RoPE, decodificación estándar). No se menciona decodificación especulativa, atención lineal ni arquitecturas híbridas.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Llama 3.2 3B Instruct.
- Resolución de tareas de agente en entornos tipo ALFWorld, con instrucciones en lenguaje natural y acciones sobre objetos.
- Soporte de tool calling y function calling, presumiblemente heredado del modelo base, aunque no se verifica en la model card.
- Capacidades multilingües heredadas del modelo base (principalmente inglés, con soporte limitado de otros idiomas), no documentadas específicamente para este fine-tuning.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Investigación en agentes de manipulación de objetos: el modelo puede usarse para reproducir experimentos de ALFWorld y evaluar la evolución del entrenamiento en el paso 3.000 frente a otros checkpoints.
- Análisis de checkpoints intermedios: útil para estudiar cómo evoluciona el comportamiento de un agente a lo largo del entrenamiento, comparando este paso con el modelo base y con el checkpoint final.
- Generación de trayectorias sintéticas para entornos de agente: el modelo puede producir secuencias de acciones condicionadas a instrucciones, que luego se filtran o se usan como datos de entrenamiento para otros agentes.
- Evaluación de técnicas de entrenamiento (ILSR, shuffling): sirve como referencia para comparar estrategias de entrenamiento en tareas de agente con presupuesto reducido (3B parámetros).
- Prototipado de asistentes conversacionales con capacidad de planificación multi-paso, aprovechando la ventana de 128.000 tokens del modelo base para mantener contexto largo en conversaciones.
- Fine-tuning posterior sobre dominios específicos: al ser un checkpoint intermedio con licencia Llama 3.2, puede servir como punto de partida para ajustes adicionales en tareas de agente o de instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; se recomiendan al menos 10-12 GB de VRAM para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits: alrededor de 2,5 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB para entrenamiento o inferencia con contexto largo; RTX 4090 (24 GB) para inferencia en FP16 con contexto moderado; RTX 3090/4080 (16-24 GB) para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB (cuantización 8 bits), RTX 4060 Ti 16 GB, RTX 4090 24 GB (FP16 con contexto limitado).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama, Transformers con accelerate. Al ser safetensors, requiere conversión a GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para un modelo de 3B en una RTX 4090, se puede esperar un throughput de decenas de tokens por segundo en FP16, pero no se ha medido para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.3000.5312 | 3,6 B | 128.000 | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de fine-tuning para ALFWorld, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | llama3.2 | Hugging Face (ampliamente usado) | Modelo base instructivo, con benchmarks publicados por Meta |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva y buen rendimiento en tareas de agente |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 | MIT | Hugging Face | Alternativa de tamaño similar con licencia permisiva y benchmarks publicados |

## Limitaciones y advertencias

- Modelo de investigación sin evaluación publicada: no hay benchmarks que permitan comparar su rendimiento con el modelo base ni con alternativas.
- Checkpoint intermedio: corresponde al paso 3.000 de 5.312, por lo que no representa el resultado final del entrenamiento y puede tener un rendimiento subóptimo.
- Sin información sobre el dataset de entrenamiento: se desconoce la composición, el número de tokens y si hubo filtrado de datos, lo que impide evaluar sesgos y riesgos de alucinación.
- Licencia Llama 3.2: impone restricciones de uso comercial (requiere cumplir la política de uso aceptable de Meta) y obligaciones de atribución; no es una licencia de código abierto permisiva.
- Idiomas no documentados: se espera un rendimiento principalmente en inglés, con posible degradación en castellano u otros idiomas.
- Riesgo de alucinación y de acciones inválidas en entornos de agente: al ser un fine-tuning para ALFWorld, puede generar acciones no válidas fuera de ese entorno.
- Sin soporte técnico ni mantenimiento: el repositorio tiene 0 descargas y 0 likes, y no se documentan actualizaciones previstas.
- No apto para producción sin evaluación adicional: se recomienda validar en el dominio objetivo antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.3000.5312
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ALFWorld (entorno de referencia): https://alfworld.github.io/
