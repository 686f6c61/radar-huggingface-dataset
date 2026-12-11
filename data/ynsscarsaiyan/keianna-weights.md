# YNSScarSaiyan/keianna-weights

## Resumen

Keianna es un modelo de energía (energy-based model, EBM) con 458,4 millones de parámetros, publicado por el usuario YNSScarSaiyan en Hugging Face bajo el identificador `YNSScarSaiyan/keianna-weights`. El repositorio contiene únicamente pesos y metadatos: según la model card, todo el código de entrenamiento, arquitectura y evaluación reside en un repositorio Git externo que no se enlaza en la información disponible. La implementación está etiquetada como JAX, lo que sugiere que los checkpoints están pensados para ejecutarse con ese framework.

La propuesta técnica se describe como un "Lyapunov-Projected Energy-Descent Loop", es decir, un bucle de descenso de energía con proyección de Lyapunov, con dos checkpoints publicados: `ckpt-27300` (serie R8, con amortiguación de región de confianza y `rho_t` autónomo, `max_loops=96`) y `ckpt-24300` (serie R7-d96, línea base sin amortiguar con profundidad 96). Los ficheros son `weights.npz` de aproximadamente 1,83 GB cada uno, lo que concuerda con el tamaño del repositorio (25,7 GB), probablemente por el histórico de versiones.

La relevancia de esta ficha es limitada: el modelo no declara licencia, idiomas, pipeline ni resultados de benchmarks, y no tiene descargas ni interacciones. Se trata de un artefacto de investigación en fase muy temprana, sin model card funcional ni documentación de uso, por lo que cualquier evaluación práctica exige acceso al código externo no enlazado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Energy-based model con bucle de descenso de energía y proyección de Lyapunov (implementación JAX) |
| Parametros totales | 458,4 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en formato `.npz`) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | NumPy `.npz` (un fichero `weights.npz` por checkpoint) |

## Arquitectura y entrenamiento

La arquitectura se describe como un energy-based model organizado en torno a un "Lyapunov-Projected Energy-Descent Loop". El checkpoint `ckpt-27300` corresponde a la serie R8, que incorpora amortiguación de región de confianza y un parámetro `rho_t` autónomo con un máximo de 96 iteraciones del bucle (`max_loops=96`). El checkpoint `ckpt-24300` pertenece a la serie R7-d96, descrita como línea base sin amortiguar con profundidad 96 y con "7/7 R7 bars green", lo que sugiere que superó siete criterios de validación internos de la serie R7.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones adicionales más allá de la proyección de Lyapunov y el esquema de amortiguación. La model card indica explícitamente que no se almacena código fuente en el repositorio, por lo que no es posible verificar detalles de implementación, inicialización, función de pérdida ni procedimiento de optimización a partir de la información disponible.

## Capacidades

- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas o visión en la información disponible.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso en el sentido habitual de los LLM; el "bucle" del modelo es un mecanismo interno de descenso de energía, no un orquestador de agentes.
- No se declaran capacidades multilingües ni idiomas soportados.
- No se declara modo de pensamiento (thinking), visión, audio ni ninguna otra modalidad.
- La única capacidad verificable es la existencia de dos checkpoints de pesos con hashes SHA-256 publicados, lo que permite verificar la integridad de la descarga.

## Casos de uso

- Investigación en modelos basados en energía: el modelo puede servir como referencia reproducible para estudiar bucles de descenso de energía con proyección de Lyapunov, comparando los checkpoints R7-d96 y R8 con amortiguación.
- Reproducción de experimentos en JAX: al estar los pesos en `.npz` y etiquetados como JAX, un equipo con acceso al código externo podría cargar los checkpoints y replicar las curvas de entrenamiento de las series R7 y R8.
- Estudio de estabilidad de optimización: la comparación entre la línea base sin amortiguar (`ckpt-24300`) y la variante con amortiguación de región de confianza (`ckpt-27300`) permite analizar el efecto del damping y del `rho_t` autónomo sobre la convergencia.
- Verificación de integridad de artefactos: los hashes SHA-256 publicados permiten integrar los checkpoints en pipelines de CI que validen la descarga antes de su uso en experimentos.
- Docencia y formación: como ejemplo de repositorio "weights-only" con separación estricta entre pesos y código, útil para discutir buenas prácticas de publicación de artefactos de investigación.
- Análisis de coste de almacenamiento: el tamaño del repositorio (25,7 GB) frente al tamaño de cada checkpoint (1,83 GB) permite estudiar políticas de versionado y retención de artefactos en Hugging Face.

No se recomienda su uso en aplicaciones de producción de generación de texto, atención al cliente, generación de código ni tareas similares, ya que no hay evidencia de que el modelo las soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona "7/7 R7 bars green" para el checkpoint `ckpt-24300`, pero no se especifica qué métricas componen esas "bars" ni sus valores, por lo que no es posible presentar una tabla de resultados verificables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 458,4 millones de parámetros, una estimación en precisión FP32 rondaría los 1,8 GB de pesos, pero el bucle de 96 iteraciones y el estado interno del EBM pueden requerir memoria adicional no documentada.
- GPU recomendadas: no disponible. Al tratarse de una implementación JAX, sería compatible con GPUs NVIDIA (A100, H100, RTX 4090) y TPUs siempre que el código externo lo soporte, pero no se confirma.
- ¿Cabe en GPU de consumo? Por tamaño de pesos, sí en GPUs con 8 GB o más de VRAM en FP32; sin embargo, la viabilidad real depende del código de inferencia no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El formato `.npz` no es directamente compatible con estos servidores; requeriría una capa de conversión propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma categoría (EBM con proyección de Lyapunov y bucle de descenso de energía) con parámetros, contexto y licencia verificables en la información proporcionada. La comparación con LLM transformer de tamaño similar (por ejemplo, modelos de 400-500 millones de parámetros) no sería metodológicamente válida al tratarse de paradigmas distintos y sin benchmarks publicados.

## Limitaciones y advertencias

- Ausencia total de licencia: no se especifica si el uso comercial está permitido, lo que impide su adopción en producción sin aclaración previa del autor.
- Sin idiomas declarados: no hay evidencia de soporte multilingüe ni de calidad en ningún idioma concreto.
- Sin benchmarks ni evaluación publicada: no es posible estimar calidad, sesgos o robustez.
- Sin código de inferencia en el repositorio: la model card indica que el código vive en Git, pero no se enlaza, por lo que el modelo no es utilizable de forma autónoma tal como se publica.
- Riesgo de alucinación: no evaluable, al no documentarse tareas de generación.
- Repositorio sin tracción: 0 descargas y 0 likes en la fecha de consulta, lo que reduce la probabilidad de validación por terceros.
- Fecha de creación futura (2026-12-02) en los metadatos: conviene verificar la coherencia temporal del repositorio antes de confiar en él.
- El tamaño del repositorio (25,7 GB) frente a los ~1,83 GB por checkpoint sugiere historial de versiones pesado; la descarga completa puede ser costosa e innecesaria.
- No se documenta el estado interno del bucle (`max_loops=96`): el coste computacional real por inferencia podría ser muy superior al de un forward pass convencional de 458 millones de parámetros.

## Enlaces

- Hugging Face: https://huggingface.co/YNSScarSaiyan/keianna-weights
- Repositorio Git con código de entrenamiento, arquitectura y evaluación: no disponible (la model card lo menciona pero no lo enlaza).
- Paper, blog o demo: no disponible.
