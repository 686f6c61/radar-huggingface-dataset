# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.500.2283

## Resumen

scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.500.2283 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un punto intermedio de entrenamiento: concretamente el paso 500 de un total de 2.283 pasos planificados, y solo contiene los pesos del modelo, sin el estado del optimizador. El nombre del repositorio sugiere un entrenamiento orientado a la tarea ScienceWorld (entorno de razonamiento científico en agentes), con tamaño de batch 32 y algún tipo de configuración de bucle interno de razonamiento (ILSR).

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parámetros reales según los pesos en safetensors. Es relevante para quienes investigan ajuste fino de modelos pequeños en entornos de agentes y razonamiento científico, aunque al ser un checkpoint intermedio y sin model card detallada, su utilidad en producción es limitada. No hay información sobre datos de entrenamiento, hiperparámetros completos ni evaluación.

La licencia es llama3.2, la misma que el modelo base, lo que impone las restricciones de uso de la familia Llama. El repositorio ocupa 7,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base soporta 131.072 tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only con atención por grupos (GQA), activaciones SwiGLU y normalización RMSNorm. El checkpoint publicado es el resultado de un ajuste fino supervisado (o algún esquema de entrenamiento con recompensa, a juzgar por las siglas SR) sobre la tarea ScienceWorld, un entorno de texto para agentes que deben resolver problemas científicos mediante experimentación. El nombre incluye "bs32" (batch size 32) y "hB_ILSR.500.2283", que indica que se trata del paso 500 de un schedule de 2.283 pasos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO, ni sobre innovaciones técnicas específicas. El autor solo indica que se publican los pesos sin el estado del optimizador, lo que impide reanudar el entrenamiento desde este punto. No hay datos sobre decodificación especulativa, atención lineal ni otras optimizaciones.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredadas del modelo base Llama 3.2 3B Instruct.
- Razonamiento científico y resolución de tareas en entornos tipo ScienceWorld, presumiblemente reforzado por el ajuste fino, aunque no hay evaluación que lo confirme.
- Soporte de tool calling y function calling: no confirmado para este checkpoint; el modelo base lo soporta parcialmente, pero no hay evidencia de que el ajuste fino lo preserve.
- Capacidades de agente y razonamiento multi-paso: el nombre "ILSR" sugiere un bucle interno de razonamiento, pero no se detalla su funcionamiento.
- Capacidades multilingües: no disponibles; el modelo base soporta varios idiomas, pero no se especifica para este checkpoint.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación en ajuste fino de agentes científicos: el checkpoint permite estudiar cómo evoluciona el comportamiento de un modelo de 3B durante el entrenamiento en ScienceWorld, comparando el paso 500 con el modelo base y con checkpoints posteriores.
- Evaluación de razonamiento multi-paso en entornos de texto: se puede usar para probar si el ajuste fino mejora la planificación en tareas de experimentación científica, aunque sin métricas publicadas.
- Reproducción de experimentos de ajuste fino: al conocer el paso y el batch size, otros investigadores pueden intentar replicar el schedule de 2.283 pasos y comparar resultados intermedios.
- Generación de texto asistida en dominios científicos: el modelo puede producir explicaciones y procedimientos, pero sin garantías de precisión.
- Prototipado de agentes conversacionales de bajo coste: al tener 3,6B parámetros, se puede desplegar en hardware modesto para pruebas de concepto.
- Estudio de la degradación o especialización durante el entrenamiento: al ser un checkpoint intermedio, sirve para analizar cómo cambian las capacidades del modelo base a lo largo del schedule.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 10-12 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: NVIDIA RTX 3090/4090 (24 GB) para FP16 sin problemas; A100/H100 para despliegues con mayor throughput; GPUs consumer de 8 GB pueden funcionar con cuantización 4 bits.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB o superior con FP16, y en GPUs de 8 GB con cuantización.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI, transformers con safetensors. Al no incluir GGUF, habría que convertirlo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.500.2283 | 3,6B | no disponible | llama3.2 | Hugging Face, checkpoint intermedio |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 131.072 tokens | llama3.2 | Hugging Face, modelo oficial |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face |

No hay datos de rendimiento para el modelo evaluado, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Checkpoint intermedio: solo representa el paso 500 de 2.283, por lo que no es un modelo final ni está optimizado para producción.
- Sin estado del optimizador: no se puede reanudar el entrenamiento desde este punto.
- Ausencia de model card detallada: no se documentan datos de entrenamiento, hiperparámetros, evaluación ni sesgos.
- Riesgo de alucinación: inherente a los modelos de 3B, especialmente en dominios científicos donde el ajuste fino puede no haber convergido.
- Limitaciones de contexto e idioma: no confirmadas; se desconoce si el ajuste fino alteró la ventana de contexto o el soporte multilingüe del modelo base.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere atribución; es necesario revisar los términos de Meta antes de cualquier despliegue.
- Sin garantías de tool calling ni de comportamiento agéntico estable: el ajuste fino podría haber degradado estas capacidades del modelo base.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.500.2283
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://llama.meta.com/llama3_2/license/
- ScienceWorld (entorno): no disponible en la información proporcionada.
