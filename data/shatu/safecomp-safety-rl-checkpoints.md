# shatu/safecomp-safety-rl-checkpoints

## Resumen

`shatu/safecomp-safety-rl-checkpoints` es una colección de checkpoints de un modelo afinado mediante refuerzo (reinforcement learning) sobre el modelo base `allenai/tmax-4b`, orientado a tareas de agente de terminal y evaluaciones de seguridad. El repositorio lo publica el usuario `shatu` y está etiquetado con la arquitectura `qwen3_5` (familia Qwen 3.5) junto al pipeline `reinforcement-learning`.

El propósito aparente es proporcionar checkpoints intermedios o finales de un proceso de RL aplicado a un modelo de 4.000 millones de parámetros, pensados para probar el comportamiento del agente en entornos de terminal con restricciones de seguridad. Con un tamaño de repositorio de 84,1 GB, contiene múltiples puntos de control del proceso de entrenamiento, lo que resulta útil para investigar cómo evoluciona el modelo a lo largo del RL.

El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo cual es coherente con el dominio de seguridad del conjunto. La licencia y los idiomas soportados no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según etiquetas del repositorio) |
| Parametros totales | no disponible (el modelo base se denomina tmax-4b; el recuento no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se enumeran variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre `allenai/tmax-4b`, un modelo base de 4.000 millones de parámetros de la familia tmax de AllenAI. La etiqueta `qwen3_5` sugiere una arquitectura de tipo transformer decoder-only derivada de la familia Qwen 3.5, aunque el repositorio no detalla la configuración concreta (número de capas, dimensión oculta, cabezas de atención ni mecanismos de atención especiales).

El entrenamiento se describe como reinforcement learning aplicado al modelo base, con foco en `terminal-agent` y `safety`. El repositorio almacena varios checkpoints del proceso (de ahí el sufijo `-checkpoints` y los 84,1 GB de tamaño). No se dispone de información sobre el corpus de entrenamiento, el número de tokens, la composición de los datos, la recompensa utilizada ni si hubo fases adicionales de SFT, DPO o RLHF. Sobre capacidades especiales como etiquetas think o decodificación especulativa, la información es no disponible.

## Capacidades

- Ejecución de tareas propias de un agente de terminal, según la etiqueta `terminal-agent`.
- Comportamiento reforzado orientado a seguridad, según la etiqueta `safety`.
- Generación de texto como modelo transformer de la familia Qwen 3.5 (inferido de la etiqueta de arquitectura).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multietapa: parcialmente indicado por las etiquetas `terminal-agent` y `reinforcement-learning`; sin detalles de implementación.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo pensamiento, visión, audio): no disponible.

## Casos de uso

- Evaluación de seguridad en agentes de terminal: cargar los distintos checkpoints para comparar cómo el modelo varía su comportamiento adversarial o inseguro a lo largo del entrenamiento por refuerzo y medir métricas de seguridad en cada punto.
- Investigación en aprendizaje por refuerzo: usar la secuencia de checkpoints para estudiar dinámicas de entrenamiento (deriva de política, recompensa frente a seguridad) sin tener que reproducir el pipeline completo.
- Auditoría de políticas de agentes: ejecutar tareas de agente de terminal en entornos aislados y registrar las acciones del modelo para validar que respeta límites operativos.
- Desarrollo de salvaguardas y filtros: generar trayectorias de agente con el modelo como referencia para entrenar o calibrar clasificadores de riesgo en acciones de terminal.
- Pruebas de regresión en pipelines de seguridad: integrar los checkpoints como referencia en suites de evaluación que detectan comportamientos indeseados antes de desplegar un agente.
- Comparación de polos de entrenamiento: contrastar el modelo base `allenai/tmax-4b` con las versiones reforzadas para cuantificar el impacto del RL en la seguridad y la capacidad de seguir instrucciones.
- Exploración académica del comportamiento de modelos de 4B: servir como objeto de estudio en trabajos sobre seguridad en modelos pequeños de código abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el modelo base se denomina tmax-4b y los pesos están en safetensors a precisión completa. Como orientación general para modelos de ~4.000 millones de parámetros, la inferencia en bf16 suele rondar los 8-10 GB de VRAM, y en cuantización de 8 bits o 4 bits puede bajar a ~4-6 GB y ~3-4 GB respectivamente. Estas cifras son estimaciones de categoría, no datos del repositorio.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría esperar que modelos de 4B se ejecuten en GPU de consumo tipo RTX 4090, RTX 3090 o RTX 4080 con cuantización, y en GPU de centro de datos (A100, H100) sin problemas; el repositorio no confirma estos requisitos.
- Cabe en consumer GPU: probable por tamaño (estimación), pero no disponible de forma explícita. El repositorio ocupa 84,1 GB en disco por contener varios checkpoints, no por un único peso de inferencia.
- Opciones de despliegue: no disponibles en la información proporcionada. Al estar en formato safetensors, sería compatible con vLLM, TGI o transformers tras convertirlo a GGUF para llama.cpp u Ollama; no se documentan integraciones oficiales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shatu/safecomp-safety-rl-checkpoints | no disponible (base tmax-4b) | no disponible | RL para agente de terminal y seguridad | no disponible | Hugging Face, acceso restringido (gated) |
| allenai/tmax-4b (base) | ~4B (según nombre) | no disponible | Modelo base de propósito general | no disponible | Hugging Face (no verificada aquí) |
| Otros agentes de terminal RL | no disponible | no disponible | RL para agentes | no disponible | no disponible |

No se dispone en la información proporcionada de comparativas cuantitativas ni de modelos alternativos concretos con los que contrastar rendimiento. La única comparación natural es frente al modelo base `allenai/tmax-4b`, del que este repositorio es un fine-tune por RL; no se han publicado métricas comparativas.

## Limitaciones y advertencias

- No se declara licencia en la información disponible; no puede asumirse uso comercial sin verificarlo antes en la página del repositorio.
- Los idiomas soportados no están declarados, por lo que no se garantiza un comportamiento correcto fuera del inglés o de los idiomas del modelo base.
- El acceso es restringido (gated): es obligatorio aceptar las condiciones de Hugging Face, lo que puede impedir la descarga automatizada en pipelines de CI/CD.
- El repositorio contiene varios checkpoints (84,1 GB), no un único conjunto de pesos final: debe identificarse qué checkpoint se usa en cada caso.
- Riesgo de alucinación: no se documenta la tasa de alucinación ni se han publicado benchmarks que la cuantifiquen.
- Comportamiento de seguridad: los checkpoints están orientados a seguridad, pero sin métricas publicadas no puede asegurarse que las acciones en terminal sean seguras en producción; se recomienda ejecutarlos en entornos aislados.
- Sesgos conocidos: no se documentan sesgos en la información disponible.
- Longitud de contexto y compatibilidad con cuantizaciones no confirmadas; conviene verificarlas antes de planificar despliegues.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shatu/safecomp-safety-rl-checkpoints
- Modelo base mencionado: [allenai/tmax-4b](https://huggingface.co/allenai/tmax-4b) (referencia a partir del campo `base_model`; no verificada en la búsqueda web)
