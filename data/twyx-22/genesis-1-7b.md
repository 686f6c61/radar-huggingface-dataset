# Twyx-22/Genesis-1.7B

## Resumen

Genesis-1.7B es un ajuste fino (LoRA) del modelo Qwen3-1.7B de Alibaba, publicado por Twyx-22 (Matthieu Simon) bajo el paraguas de un proyecto de investigación independiente denominado "Experimental Intelligence". El modelo está especializado en ingeniería de machine learning: diseño de configuraciones de entrenamiento, diagnóstico de fallos (overfitting, NaN, OOM, errores de máscara), ingeniería de datasets, planificación de despliegue y evaluación rigurosa de experimentos.

La propuesta diferencial es conductual más que de escala: Genesis-1.7B está entrenado para distinguir explícitamente entre hipótesis, observación, correlación, prueba, decisión y resultado medido, y para no fabricar benchmarks ni métricas. El ajuste se realizó con LoRA (r=32, 34,8 M de parámetros entrenados, un 1,99 % del total) sobre una GPU de consumo AMD Radeon RX 7900 XT en unos 5 minutos de entrenamiento efectivo.

Es relevante ahora porque demuestra que un fine-tuning pequeño, reproducible y con evaluación propia puede especializar un modelo de 1,7 B en una tarea técnica concreta sin degradar el rendimiento general, y porque publica sus limitaciones y su benchmark interno de forma transparente. El modelo es experimental y de bajo uso (9 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con RoPE y GQA |
| Parametros totales | ~1.755.440.128 (1,7 B); 34.865.152 entrenados con LoRA (1,99 %) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; la longitud máxima de secuencia usada en entrenamiento es 1024 tokens |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M y Q8_0 en repositorio GGUF separado; pesos base en bfloat16 |
| Idiomas soportados | Inglés (técnico) y francés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio derivado |
| Modelo base | Qwen/Qwen3-1.7B |
| Metodo de ajuste | SFT con LoRA (PEFT), máscara de pérdida solo en el asistente |
| Hiperparametros | LoRA r=32, alfa=64, dropout=0,05; LR 1e-4 coseno con 30 pasos de warmup; batch efectivo 16; 2,5 épocas; semilla 22 |
| Hardware de entrenamiento | AMD Radeon RX 7900 XT (20 GB, gfx1100), ROCm 10.2, PyTorch 2.16 / HIP 7.17 |
| Tiempo de entrenamiento | ~5 minutos (120 pasos de optimizador) |
| Perdida final | ~1,00 entrenamiento; ~0,05 validación (split SFT retenido) |
| Tamano del repo | 3,5 GB |

## Arquitectura y entrenamiento

Genesis-1.7B es un transformer decoder-only denso basado en Qwen3, con atención de consultas agrupadas (GQA) y embeddings rotatorios (RoPE). No introduce cambios arquitectónicos sobre el modelo base: la especialización proviene íntegramente del ajuste supervisado con LoRA, que congela los pesos originales y entrena adaptadores de rango 32 en las capas de atención y proyección.

El entrenamiento se hizo en bfloat16 con gradient checkpointing, máscara de pérdida solo sobre los turnos del asistente, 2,5 épocas sobre un dataset propio de 844 ejemplos únicos (~151.000 tokens supervisados) equilibrado entre diagnóstico, reconocimiento de información faltante, infraestructura de GPU, evaluación, diseño de entrenamiento, despliegue, arquitectura, ingeniería de datasets, registros experimentales reales, código y contenido en francés. El dataset se filtró con deduplicación exacta y aproximada, validación de esquema y eliminación de secretos y PII. Según la model card, el contenido es de autoría original más experimentos locales reales (un arnés de entrenamiento de transformers diminutos que induce fallos genuinos y registra métricas observadas), sin salidas masivas de modelos de terceros.

No se documenta RLHF ni DPO. La innovación destacable no es técnica de inferencia sino metodológica: el modelo se entrena para razonar sobre ciclos experimentales completos y verificables, y para señalar información ausente en lugar de inventarla.

## Capacidades

- Generación de texto técnico en inglés y francés, con registro de documentación de ingeniería.
- Operación en nueve modos declarados: design, data, train, diagnose, optimize, evaluate, deploy, research y review.
- Diagnóstico de fallos de entrenamiento: sobreajuste, NaN, OOM, errores de enmascarado o etiquetas e inestabilidad.
- Generación de configuraciones de entrenamiento realistas para un presupuesto de hardware dado (YAML válido según los validadores del benchmark).
- Diseño y limpieza de datasets: deduplicación, control de contaminación y validación de esquema.
- Reconocimiento explícito de información faltante: es la sub-habilidad donde más mejora respecto al base (+0,400 en GenesisBench).
- Salida estructurada (JSON con claves requeridas) y código que compila, ambos con puntuación alta en el benchmark propio (0,900 y ~0,856).
- Capacidad conversacional multi-turno.
- Capacidad de razonamiento con etiquetas think heredada de Qwen3 (la model card no detalla su comportamiento tras el ajuste).
- No se documentan tool calling, function calling, capacidades de agente autónomo, visión ni audio.

## Casos de uso

- Diagnóstico de entrenamientos fallidos: ante una traza de error o una curva de pérdida anómala, el modelo propone hipótesis ordenadas por probabilidad y pide las métricas que faltan antes de concluir, evitando diagnósticos inventados.
- Generación de configuraciones de entrenamiento: dado un presupuesto de VRAM y un tamaño de modelo, produce un YAML de hiperparámetros coherente (batch, acumulación de gradiente, precisión, checkpointing), útil como punto de partida revisable por un ingeniero.
- Revisión de pipelines de datos: el modelo puede auditar un plan de limpieza y señalar riesgos de fuga de datos, duplicados aproximados o contaminación entre splits.
- Asistente de documentación de experimentos: convierte notas dispersas en fichas estructuradas que separan hipótesis, observaciones y resultados medidos, aprovechando su entrenamiento específico en esa distinción.
- Planificación de despliegue en hardware modesto: recomienda formato de cuantización (Q4_K_M, Q5_K_M, Q8_0) y runtime (llama.cpp, Ollama) según el modelo y la GPU disponible.
- Evaluación crítica de resultados: al recibir una tabla de métricas, el modelo señala tamaños de muestra pequeños, métricas heurísticas o afirmaciones no respaldadas, útil como revisor previo a publicar un informe.
- Soporte técnico en francés o inglés para equipos de ML: conversaciones multi-turno sobre configuración de ROCm, CUDA, PyTorch o PEFT, dentro de la ventana de contexto del modelo base.

## Benchmarks y rendimiento

La model card publica GenesisBench, un benchmark propio de 41 ítems en 10 categorías, con validadores deterministas (validez de JSON, claves requeridas, validez de YAML, compilación de código) más cobertura de elementos críticos y anclas de corrección. Decodificación greedy. El conjunto está retenido fuera del entrenamiento.

| Categoria | Base (Qwen3-1.7B) | Genesis-1.7B | Delta |
|---|---|---|---|
| Media global | 0,594 | 0,639 | +0,046 |
| missing_information | 0,233 | 0,633 | +0,400 |
| training_design | 0,525 | 0,654 | +0,129 |
| deployment | 0,543 | 0,621 | +0,078 |
| diagnostics | 0,579 | 0,610 | +0,031 |
| gpu_infra | 0,550 | 0,571 | +0,021 |
| architecture | 0,536 | 0,557 | +0,021 |
| evaluation | 0,612 | 0,612 | 0,000 |
| structured_output | 0,900 | 0,900 | 0,000 |
| coding | 0,860 | 0,856 | −0,004 |
| dataset_engineering | 0,655 | 0,596 | −0,059 |

El propio autor advierte de que 41 ítems es una muestra pequeña, que la puntuación es heurística y que un benchmark especializado no establece superioridad general. No hay resultados publicados en benchmarks externos estándar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 3,5-4 GB de pesos más overhead de activaciones y caché KV; con contexto de 1024 tokens cabe holgadamente en 8 GB.
- VRAM estimada en GGUF Q4_K_M: aproximadamente 1,1-1,3 GB de pesos, apto para GPU de 4 GB o incluso CPU.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4090); en datacenter, A100, H100 o L40S quedan sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en la práctica totalidad de modelos con 6 GB o más; también en Apple Silicon vía Metal.
- Opciones de despliegue: transformers (formato original), vLLM y TGI (el repo está marcado como endpoints_compatible y text-generation-inference), llama.cpp y Ollama mediante el repositorio GGUF derivado.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento completo requirió 120 pasos de optimizador en ~5 minutos sobre una RX 7900 XT, dato que no permite inferir latencia de servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Genesis-1.7B | ~1,7 B (LoRA sobre Qwen3-1.7B) | No disponible (entrenado a 1024) | Ingeniería de ML y razonamiento experimental | Apache-2.0 | Hugging Face, 9 descargas |
| Qwen/Qwen3-1.7B | ~1,7 B | El del modelo base (no detallado aquí) | Propósito general, multilingüe | Apache-2.0 | Hugging Face, ampliamente usado |
| Modelos de 1-3 B de propósito general (p. ej. familias Llama o Gemma de ese rango) | 1-3 B | Variable | Propósito general | Licencias diversas | Amplia |

La comparación directa con alternativas especializadas en ingeniería de ML no está disponible: no se han identificado en la información proporcionada modelos de tamaño comparable con el mismo enfoque. Frente a su propio modelo base, Genesis-1.7B mejora en las sub-habilidades objetivo (+0,400 en información faltante, +0,129 en diseño de entrenamiento) con una regresión leve en ingeniería de datasets (−0,059).

## Limitaciones y advertencias

- Muestra de evaluación muy pequeña: 41 ítems, con 2-5 ítems por categoría; las diferencias por categoría tienen incertidumbre amplia.
- La puntuación de GenesisBench es heurística (cobertura de elementos y anclas), no una verificación de corrección completa.
- El objetivo declarado de +10 puntos en la media global no se alcanzó (+4,6 puntos); el autor lo posiciona como versión experimental o preview.
- Riesgo de alucinación en datos técnicos: aunque el modelo está entrenado para no fabricar mediciones, sigue siendo un modelo de 1,7 B y sus afirmaciones críticas deben verificarse.
- Contexto efectivo limitado: el ajuste se hizo con longitud máxima de 1024 tokens, por lo que el rendimiento más allá de esa ventana no está garantizado.
- Solo inglés técnico y francés; no hay soporte declarado de español.
- Sesgos conocidos: no documentados en la model card.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y los datos derivados deben cumplir también Apache-2.0; no se detallan restricciones adicionales.
- Fuera de alcance declarado: decisiones autónomas de alto riesgo y uso como autoridad de conocimiento general.
- Repositorio con muy baja adopción (9 descargas, 0 likes) y creado en diciembre de 2026; no hay evidencia de mantenimiento continuado.
- El repositorio GGUF es un artefacto separado; la model card solo detalla la recomendación de Q4_K_M, sin métricas de degradación por cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Twyx-22/Genesis-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset card referenciada en la model card: DATASET_CARD.md (dentro del repositorio del modelo)
- Informes de evaluación referenciados: reports/BASELINE.json y reports/EVALUATION.json (dentro del repositorio del modelo)
- Repositorio GGUF: no se proporciona URL en la información disponible
- Paper, blog o demo: no disponibles en la información proporcionada
