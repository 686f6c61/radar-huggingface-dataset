# Tonic/halo-ws-f-materialized-v2

## Resumen

halo-ws-f-materialized-v2 es un modelo de lenguaje derivado de Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario Tonic en Hugging Face. No se trata de un modelo entrenado de forma convencional, sino de un artefacto experimental producido para la White Circle Halo Competition (pista ft-hf, corte del 10 de diciembre de 2026): partiendo de los pesos del modelo base Qwen3-4B-Instruct-2507, se sustituyeron 24 bloques de pesos muestreados (256 valores float32 cada uno, con carga cuantizada a 4 bits) que fueron emitidos por otro modelo ("F bit-writer") y posteriormente decodificados de vuelta a pesos mediante un script de materialización ejecutado en una RTX 4090.

El resto de los pesos del modelo son los del Qwen3-4B-Instruct-2507 original, sin tocar. El objetivo del experimento es evaluar si un modelo puede reconstruir bits de pesos de otro modelo y si esa reconstrucción degrada o no el rendimiento funcional. Los resultados reportados por el autor muestran que la perplejidad del modelo materializado (1,1057) es prácticamente idéntica a la del modelo base (1,1059), y que la precisión en MMLU QA (examen halo, n=300) es de 0,4230 frente a 0,4130 del ancestro.

Se trata, por tanto, de un modelo de 4.022 millones de parámetros (4B), arquitectura transformer densa (heredera de Qwen3), con licencia Apache 2.0 y formato safetensors. Su relevancia es fundamentalmente de investigación: sirve como evidencia empírica en el campo del weight-space communication y la compresión/reconstrucción de pesos entre modelos, más que como un modelo de propósito general para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | Pesos en safetensors (float32/bf16 segun el modelo base); los 24 bloques materializados se decodificaron desde cargas cuantizadas a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado en el sentido habitual. Se construye a partir de los pesos de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4B parámetros. Sobre esa base se seleccionaron 24 bloques de pesos (256 valores float32 cada uno) que fueron emitidos por el modelo "F bit-writer" como cargas cuantizadas a 4 bits, y luego decodificados y reinsertados en los pesos mediante el script `competition/daytona_materialize.py materialize` (ejecutado en una Daytona RTX 4090, con las filas fuente en `ab_f_final_emitted.jsonl` del repositorio `Tonic/halo-ws-f-ab`). Todos los demás pesos permanecen intactos respecto al modelo base.

La innovación técnica es el propio pipeline de materialización: reconstruir bits de pesos a partir de una representación emitida por otro modelo y verificar que el resultado es funcionalmente equivalente. Las métricas reportadas incluyen `n_blocks: 24`, `mean_rel_err: Infinity`, `max_rel_err: Infinity`, `pass_5pct: 0.0` (es decir, la comparación bit a bit de los bloques no pasa el umbral del 5% de error relativo), pero la perplejidad y la generación de sanity check sí son correctas (`sanity_generation_ok: true`). Esto sugiere que la reconstrucción no es exacta a nivel de bits, pero sí funcional a nivel de comportamiento del modelo.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y respuesta a preguntas (evaluado en MMLU QA con el examen halo, n=300).
- Generación de código y matemáticas: capacidades propias del modelo base Qwen3, aunque no se han publicado resultados específicos para este derivado.
- Soporte de tool calling / function calling: heredado del modelo base, no verificado de forma independiente en esta ficha.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo "thinking": el modelo base Qwen3-4B-Instruct-2507 incorpora etiquetas think; este derivado no documenta cambios al respecto.
- Capacidad especial: modelo de investigación en weight-space communication; no está pensado como modelo de producción.

## Casos de uso

- Investigación en compresión y reconstrucción de pesos: el modelo sirve como evidencia de que es posible emitir y decodificar bloques de pesos de un LLM sin degradar la perplejidad de forma significativa, lo que resulta útil para estudiar límites de compresión extrema y comunicación entre modelos.
- Evaluación de pipelines de materialización: permite reproducir el experimento completo (script `daytona_materialize.py`, ficheros `ab_f_final_emitted.jsonl`) y comparar la perplejidad y MMLU del modelo materializado frente al ancestro.
- Benchmarking de robustez a perturbaciones de pesos: al sustituir solo 24 bloques, se puede medir cuánto tolera el modelo base la alteración localizada de pesos, útil para estudiar sensibilidad por capas.
- Reproducibilidad de competiciones: sirve como artefacto de referencia para la White Circle Halo Competition (pista ft-hf), permitiendo a otros equipos comparar sus resultados con una línea base documentada.
- Estudio de cuantización 4-bit en pesos: los bloques materializados provienen de cargas cuantizadas a 4 bits, lo que permite analizar el impacto de la cuantización en la fidelidad funcional del modelo.
- Docencia y divulgación: ejemplo práctico de cómo se materializan pesos a partir de representaciones emitidas, útil en cursos sobre entrenamiento y manipulación de LLM.

## Benchmarks y rendimiento

| Benchmark | Modelo materializado | Ancestro (Qwen3-4B-Instruct-2507) | Diferencia |
|---|---|---|---|
| Perplejidad (ppl head-to-head) | 1,1081 | 1,1079 | ratio 1,0001 |
| Perplejidad (ppl_base vs ppl_materialized) | 1,1057313897303065 | 1,1058688181888656 | ligeramente inferior en el materializado |
| MMLU QA (halo exam_qa, n=300) | 0,4230 | 0,4130 | +0,0100 |
| mean_rel_err (bloques) | Infinity | no aplica | no supera umbral |
| max_rel_err (bloques) | Infinity | no aplica | no supera umbral |
| pass_5pct | 0,0 | no aplica | no supera umbral del 5% |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en bf16/fp16 (4B parámetros × 2 bytes), y alrededor de 2,5-3 GB en cuantización 4-bit (GGUF Q4).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 (24 GB) para experimentación, que es la GPU usada en la materialización según la model card.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en bf16, y en GPUs con 8-12 GB si se usa cuantización 4-bit.
- Opciones de despliegue: transformers (librería indicada en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp u Ollama no están documentados explícitamente para este artefacto, aunque al ser un transformer denso estándar deberían ser compatibles previa conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tonic/halo-ws-f-materialized-v2 | 4B | no disponible | Apache 2.0 | Hugging Face (1.133 descargas) | Artefacto de investigación, pesos parcialmente materializados |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible | Apache 2.0 | Hugging Face | Modelo base, entrenado de forma convencional |
| Otros derivados de Qwen3-4B | 4B | variable | variable | Hugging Face | No se dispone de datos comparativos específicos en la información proporcionada |

No se dispone de información sobre modelos comparables de la misma categoría (weight-space communication) en la búsqueda web realizada.

## Limitaciones y advertencias

- No es un modelo entrenado: es un artefacto experimental con 24 bloques de pesos sustituidos; su comportamiento puede diferir del modelo base en dominios no evaluados.
- La comparación bit a bit de los bloques materializados falla el umbral del 5% (pass_5pct = 0,0; mean_rel_err y max_rel_err = Infinity), por lo que la fidelidad de pesos no está garantizada.
- Los benchmarks publicados son limitados: solo perplejidad y MMLU QA (n=300); no hay datos de HumanEval, GSM8K, seguridad ni sesgos.
- Riesgo de alucinación: heredado del modelo base Qwen3-4B-Instruct-2507, no evaluado de forma independiente en este derivado.
- Idiomas soportados: no documentados; se desconoce si la materialización afecta al rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un artefacto de investigación no se recomienda su uso en producción sin una evaluación adicional.
- La fecha de creación (2026-12-10) y los datos de la competición son posteriores al conocimiento general; verificar la vigencia de los enlaces y resultados.
- No se han publicado datos de sesgos conocidos ni de comportamiento en dominios sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-ws-f-materialized-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de resultados de la competición: https://huggingface.co/Tonic/halo-ws-f-ab
- Demo de resultados en vivo: https://huggingface.co/Tonic/halo-demo-v1
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo (los resultados corresponden a "tonic water", Tonic App y Tonic Radio, sin relación con este artefacto).
