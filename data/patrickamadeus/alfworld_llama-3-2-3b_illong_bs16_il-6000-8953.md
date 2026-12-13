# patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.6000.8953

## Resumen

alfworld_Llama-3.2-3B_ILlong_bs16_IL.6000.8953 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento orientado al entorno ALFWorld, un benchmark de agentes embodied que requiere que el modelo ejecute secuencias de acciones en un mundo textual de tareas domésticas. El nombre codifica el régimen de entrenamiento: arm "IL" (imitation learning), batch size 16, variante "long" y paso 6.000 de una programación total de 8.953 pasos.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct (transformer decoder-only denso con 3.606.752.256 parámetros) y únicamente se han publicado los pesos, sin estado del optimizador. El repositorio incluye una carpeta `resume/` con la configuración exacta de entrenamiento, hashes del dataset y el commit de git del repositorio github.com/patrickamadeus/imagined-experience, lo que lo convierte en un artefacto reproducible de investigación más que en un modelo listo para producción.

Su relevancia es acotada: no es un modelo generalista nuevo, sino un checkpoint experimental de investigación sobre aprendizaje por imitación en agentes. Resulta útil para quienes estudian el ajuste fino de modelos pequeños para tareas de planificación y ejecución de acciones, y para reproducir o auditar el pipeline de entrenamiento del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, dato no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision original) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (tamano del repo: 7,2 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, entrenado originalmente por Meta con alineación mediante RLHF y DPO. Este checkpoint no modifica la arquitectura, solo los pesos.

El ajuste fino se realizó sobre el entorno ALFWorld con aprendizaje por imitación (arm "IL"), batch size 16 y una variante etiquetada como "long". El checkpoint corresponde al paso 6.000 de un total de 8.953, por lo que es un estado intermedio y no el modelo final de la programación. La model card indica que la carpeta `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git, lo que permite reproducir el entrenamiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas adicionales de RLHF o DPO específicas para esta tarea.

## Capacidades

- Generación de texto y razonamiento en el dominio del modelo base Llama 3.2 3B Instruct, potencialmente desplazado hacia tareas de agentes y ejecución de acciones por el ajuste fino.
- Ejecución de secuencias de acciones en entornos textuales tipo ALFWorld (planificación y manipulación de objetos en un mundo simbólico).
- Aprendizaje por imitación: el modelo ha sido entrenado para replicar trayectorias de experto, no para exploración autónoma.
- Soporte de tool calling y function calling: heredado del modelo base Instruct, aunque no verificado en este checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada; se desconoce el efecto del ajuste fino sobre idiomas distintos del inglés.
- Modo thinking o vision: no disponible.

## Casos de uso

- Investigación en agentes embodied: el modelo sirve como checkpoint de referencia para estudiar cómo el aprendizaje por imitación desplaza el comportamiento de un LLM pequeño hacia políticas de acción en ALFWorld. Adecuado por su trazabilidad (config, hashes y commit incluidos).
- Reproducción de experimentos: al publicar los pesos en el paso 6.000 de 8.953, permite comparar estados intermedios y analizar la curva de aprendizaje del pipeline `imagined-experience`.
- Evaluación de generalización en entornos textuales: útil para medir si un modelo de 3B ajustado por imitación generaliza a variantes del entorno o a tareas no vistas.
- Base para ajustes posteriores: punto de partida para fine-tuning adicional con RL o DPO sobre tareas de planificación de acciones.
- Docencia y formación: ejemplo práctico de cómo se estructura un checkpoint intermedio de un entrenamiento de agentes con metadatos reproducibles.
- Auditoría de pipelines de entrenamiento: la carpeta `resume/` facilita verificar la configuración y los datos empleados en el ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 10-12 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para inferencia en precisión completa con lotes grandes; RTX 4090, RTX 3090 o RTX 4080 para FP16 con lotes pequeños.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 8 bits, y en tarjetas con 6 GB o más en 4 bits (estimación, no verificada en la información disponible).
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI son compatibles con el formato safetensors de Llama 3.2; requiere conversión a GGUF para llama.cpp y Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_ILlong_bs16_IL.6000.8953 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de ajuste fino para ALFWorld |
| meta-llama/Llama-3.2-3B-Instruct | 3.210.000.000 aprox. | 128.000 tokens | llama3.2 | Hugging Face (ampliamente usado) | Modelo base generalista con alineación RLHF/DPO |
| meta-llama/Llama-3.2-1B-Instruct | 1.240.000.000 aprox. | 128.000 tokens | llama3.2 | Hugging Face | Alternativa más ligera para entornos con pocos recursos |
| Qwen2.5-3B-Instruct | 3.090.000.000 aprox. | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 6.000 de 8.953, por lo que no representa el estado final del entrenamiento y su rendimiento puede ser inferior al del modelo completado.
- Dominio restringido: el ajuste fino está orientado a ALFWorld; su comportamiento fuera de ese entorno puede degradarse respecto al modelo base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas generales ni en el propio benchmark ALFWorld.
- Idiomas no especificados: se desconoce si el ajuste fino ha afectado al multilingüismo del modelo base.
- Riesgo de alucinación: inherente a los modelos Llama 3.2; el ajuste por imitación puede reforzar patrones de acción incorrectos si las trayectorias de experto contienen ruido.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de Meta antes de cualquier despliegue en producción.
- Sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin el estado guardado en la máquina de entrenamiento.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.6000.8953
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
