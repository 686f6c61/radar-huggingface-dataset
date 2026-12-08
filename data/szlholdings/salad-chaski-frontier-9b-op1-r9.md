# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r9

## Resumen

`salad-chaski-frontier-9b-op1-r9` es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-9B. No se trata de un modelo entrenado desde cero, sino de un ajuste fino ligero que se carga sobre los pesos del modelo base mediante la librería `peft`. El repositorio contiene únicamente los pesos del adaptador (0,2 GB), no el modelo completo, por lo que su uso requiere descargar por separado el modelo base de Qwen.

El modelo se presenta como un artefacto histórico dentro de una línea interna de experimentos denominada "salad-chaski-frontier-9b-op1", un programa de la organización orientado a un comportamiento de "abstención consciente" (abstention-aware). Según la model card, esta revisión concreta (r9) ha sido superada por revisiones posteriores de la misma línea, y el modelo operativo en el momento de la auditoría era `SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25`. Por tanto, su interés es principalmente de trazabilidad y procedencia, no de uso en producción.

La relevancia actual es limitada: cero descargas, sin métricas publicadas y marcado explícitamente como superseded. Resulta útil como ejemplo de gestión de linaje de adaptadores dentro de un "estate" de modelos, con verificación de ejecución en CPU y escaneo de secretos documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only (base Qwen3.5-9B) |
| Parametros totales | No disponible (adaptador de 0,2 GB; el modelo base es de 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-9B, no especificada en la información) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales de Qwen) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT, subcarpeta `final/`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B, un transformer decoder-only de 9.000 millones de parámetros. La información proporcionada no detalla la configuración LoRA (rango, alpha, módulos objetivo), el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona que el programa "salad-chaski-frontier-9b-op1" está orientado a la abstención consciente, lo que sugiere un ajuste orientado a que el modelo reconozca cuándo no sabe algo, pero no se aportan detalles del procedimiento.

El artefacto incluye 4 archivos de pesos y 45 archivos en total según la auditoría de 2026-12-06. Se documenta una verificación de ejecución en CPU (load-and-generate) con fecha 2026-12-08, en la que se cargaron adaptador y tokenizador desde este repositorio y se ejecutó una generación. La muestra de salida registrada fue "Thinking Process:\n1. **", lo que indica que el modelo base emplea etiquetas think para su modo de razonamiento.

## Capacidades

- Generación de texto condicionada por el adaptador sobre el modelo base Qwen3.5-9B.
- Razonamiento en modo "thinking" heredado del base (la muestra de generación incluye etiquetas think).
- Comportamiento de abstención consciente, según la descripción del programa del que forma parte.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Trazabilidad de linaje de adaptadores: el repositorio sirve para auditar la evolución de la línea frontier-9b-op1, ya que conserva pesos y recibos de verificación de una revisión concreta (r9) superada por revisiones posteriores.
- Reproducción de experimentos internos: un equipo puede recargar este adaptador sobre Qwen3.5-9B para reproducir exactamente el estado del modelo en la revisión r9 y comparar con r20-shrink25.
- Evaluación de estrategias de abstención: útil para estudiar cómo se comporta un ajuste orientado a la abstención consciente frente al modelo base sin ajustar, en tareas de pregunta-respuesta con riesgo de alucinación.
- Pruebas de integración de PEFT: sirve como caso de prueba de pipelines que cargan adaptadores con `PeftModel.from_pretrained` y subcarpeta `final/`, incluyendo entornos CPU.
- Docencia y formación interna: ejemplo real de model card con auditoría, escaneo de secretos y recibos de ejecución para enseñar buenas prácticas de gobernanza de modelos.
- Referencia para comparación de checkpoints: permite contrastar la calidad de generación entre distintas revisiones de la misma línea sin necesidad de reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,2 GB y se ha verificado su carga y generación en CPU.
- Para inferencia real es necesario cargar el modelo base Qwen3.5-9B, que en bfloat16 requiere del orden de 18 GB de memoria (estimación a partir del tamaño de parámetros; no confirmada en la información).
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño del base, cabría esperar GPUs de 24 GB o más en precisión completa, o GPUs de consumo con cuantización, pero este dato no está confirmado.
- Opciones de despliegue: la model card solo documenta `transformers` + `peft`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| salad-chaski-frontier-9b-op1-r9 | Adaptador sobre base 9B | No disponible | Apache 2.0 | Histórico, superado |
| salad-chaski-frontier-9b-op1-r20-shrink25 | Adaptador sobre base 9B | No disponible | No disponible | Operativo en la línea según la auditoría |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible en la información | No disponible en la información | Modelo base público |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo marcado como histórico y superado: la propia model card indica que ha sido reemplazado por la línea frontier actual; no debería usarse en producción.
- Cero descargas y cero likes en el momento de la consulta; es un artefacto interno sin validación externa.
- No se especifican idiomas soportados, lo que impide garantizar un comportamiento adecuado en castellano u otros idiomas.
- No hay benchmarks ni evaluaciones públicas de calidad, por lo que el riesgo de alucinación no está cuantificado.
- El adaptador no funciona de forma autónoma: requiere descargar Qwen/Qwen3.5-9B y respetar su licencia y condiciones de uso.
- La licencia Apache 2.0 del adaptador no exime de verificar la licencia del modelo base para uso comercial.
- La información sobre el proceso de entrenamiento es mínima, lo que dificulta evaluar sesgos introducidos por el ajuste.
- El nombre del repositorio y la organización no aportan garantías de mantenimiento futuro.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r9
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de recibos y auditoría mencionado: SZLHOLDINGS/wave-logs (referenciado en la model card, sin URL directa en la información proporcionada)
