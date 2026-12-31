# yyuanuw/PEAR-LIBERO-objrel-L48-Fall-s1235-epoch1

## Resumen

PEAR-LIBERO-objrel-L48-Fall-s1235-epoch1 es un checkpoint de investigación (exportado a Hugging Face) del run `objrelfailall_s1235`, en su `epoch1`, publicado por el usuario `yyuanuw`. Se trata de una política PEAR ajustada (fine-tuning) sobre LIBERO, entrenada con pérdidas de predicción de observación y rejection sampling, orientada a tareas de manipulación robótica del benchmark LIBERO y evaluable con el harness PEAR en LIBERO-Plus/PRO (configuración `ext3500_p3k`).

El repositorio contiene únicamente pesos (sin estado del optimizador) en formato safetensors, con un total de 27.356.728.560 parámetros y un tamaño de repositorio de 54,7 GB. El tag `qwen3_5` sugiere que la arquitectura base pertenece a la familia Qwen3.5, aunque no se detalla en la model card.

Es relevante como artefacto reproducible de investigación en robótica y aprendizaje por refuerzo sobre políticas de visión-lenguaje-acción, no como modelo listo para producción: cuenta con 0 descargas, 0 likes, sin licencia declarada y sin especificaciones de idioma o pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; tag `qwen3_5` (familia Qwen3.5) y tag de librería `safetensors` |
| Parametros totales | 27.356.728.560 (≈27,36 mil millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (solo pesos, sin estado del optimizador) |

## Arquitectura y entrenamiento

El checkpoint corresponde a una política PEAR para LIBERO, ajustada con pérdidas de predicción de observación y rejection sampling. El nombre del run (`objrelfailall_s1235`) y del checkpoint (`L48-Fall-s1235-epoch1`) indican una configuración de 48 capas con semilla 1235 y evaluación en el primer epoch, aunque estos detalles no se confirman en la model card.

El tag `qwen3_5` apunta a una base de la familia Qwen3.5, coherente con el tamaño de 27,36 mil millones de parámetros. No se documentan el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas adicionales más allá del esquema PEAR de pérdidas de predicción de observación y rejection sampling. El entrenamiento se orienta a tareas del benchmark LIBERO y a su evaluación en LIBERO-Plus/PRO con la configuración `ext3500_p3k` y bajo esfuerzo de razonamiento.

## Capacidades

- Política robótica de visión-lenguaje-acción orientada a tareas de manipulación del benchmark LIBERO.
- Entrenamiento con pérdidas de predicción de observación y rejection sampling (esquema PEAR).
- Evaluación prevista con el harness PEAR en LIBERO-Plus/PRO (`ext3500_p3k`), a bajo esfuerzo de razonamiento.
- Exportación únicamente de pesos en safetensors para carga en el harness de evaluación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio): la tarea es robótica y la base se asocia a Qwen3.5, pero no se detalla el soporte multimodal en la model card.

## Casos de uso

- Reproducción de experimentos PEAR en LIBERO: cargar los pesos en el harness PEAR y evaluar en LIBERO-Plus/PRO con `ext3500_p3k` para comparar el efecto del fine-tuning frente al modelo base.
- Investigación en políticas de manipulación robótica: usar el checkpoint como punto de partida para estudiar cómo las pérdidas de predicción de observación y el rejection sampling afectan el rendimiento en tareas de LIBERO.
- Ablaciones de semilla y epoch: el run `s1235` y el sufijo `epoch1` permiten comparar frente a otros checkpoints y epochs del mismo esquema.
- Estudios de escalado de capas: el identificador `L48` sugiere una configuración de 48 capas que puede compararse con variantes de distinta profundidad.
- Análisis de fallos en tareas específicas: el sufijo `Fall` y la nomenclatura `objrelfailall` indican un entrenamiento centrado en fallos de relación entre objetos, útil para estudiar modos de fallo en robótica.
- Base para fine-tuning posterior: los pesos safetensors pueden servir como inicialización para nuevos ajustes en entornos LIBERO con datos propios, siempre que se aclare la licencia antes de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa: no disponible en la model card; con 27,36 mil millones de parámetros, la inferencia en bf16 requiere del orden de 55 GB de pesos más memoria de activaciones y KV cache, por lo que no cabe en GPU de consumo sin cuantizar.
- Cuantización: no se especifican tipos de cuantización en la información disponible; para reducir huella sería necesario generar cuantizaciones propias (por ejemplo, GGUF o AWQ) no publicadas en el repo.
- GPU recomendadas: no disponible; el tamaño de pesos sugiere GPUs de centro de datos con 80 GB o multi-GPU, pero no se confirma en la model card.
- GPU de consumo: no disponible; el repo de 54,7 GB y los 27,36 mil millones de parámetros impiden ejecución en GPU de consumo en precisión completa sin cuantización y offloading.
- Opciones de despliegue: el harness PEAR es la vía indicada por el autor; vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-objrel-L48-Fall-s1235-epoch1 | 27,36 mil millones | No disponible | Política robótica LIBERO (PEAR) | No disponible | Checkpoint de investigación en HF, 0 descargas |
| Modelo base Qwen3.5 (familia indicada por tag) | No disponible en esta ficha | No disponible | Lenguaje general | No disponible en esta ficha | No disponible en esta ficha |
| Otras políticas LIBERO | No disponible | No disponible | Manipulación LIBERO | No disponible | No disponible |

No hay datos suficientes en la información proporcionada para una comparación numérica con alternativas concretas.

## Limitaciones y advertencias

- Checkpoint de investigación con `epoch1`: no hay evidencia de convergencia ni de rendimiento final.
- Sin licencia declarada: no se puede asumir uso comercial ni redistribución; consultar al autor antes de cualquier uso más allá de la investigación.
- Solo contiene pesos, sin estado del optimizador, por lo que no permite reanudar el entrenamiento tal cual.
- Nombre con sufijo `Fall` y `objrelfailall`: sugiere entrenamiento focalizado en fallos, lo que puede implicar sesgos hacia ciertos modos de error en tareas de LIBERO.
- Idiomas soportados no disponibles; no se garantiza comportamiento multilingüe.
- Longitud de contexto no disponible; no se puede planificar memoria de KV cache ni tareas de horizonte largo sin consultar la configuración del harness.
- Riesgo de alucinación y sesgos: no evaluado en la información proporcionada.
- Sin resultados de benchmarks publicados: el rendimiento real en LIBERO-Plus/PRO debe verificarse ejecutando la evaluación con el harness PEAR.
- Repositorio recién creado (0 descargas, 0 likes): baja validación comunitaria y sin revisión externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-Fall-s1235-epoch1
- Harness PEAR: no se proporciona enlace en la información disponible.
- Paper de PEAR: no disponible.
- Paper de LIBERO / LIBERO-Plus / LIBERO-PRO: no disponible en la información proporcionada.
- Repositorio de código: no disponible.
