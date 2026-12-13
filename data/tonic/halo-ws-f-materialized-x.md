# Tonic/halo-ws-f-materialized-x

## Resumen

halo-ws-f-materialized-x es un artefacto experimental publicado por Tonic en Hugging Face. No se trata de un modelo entrenado de forma convencional, sino de una reconstrucción del modelo Qwen/Qwen3-4B-Instruct-2507 en la que 24 bloques de pesos muestreados (256 valores float32 cada uno, cuantizados a 4 bits) fueron emitidos por un modelo generador de bits denominado "F bit-writer" y posteriormente decodificados e insertados de nuevo en la matriz de pesos del modelo base. El resto de los pesos permanece intacto respecto al modelo original de Qwen.

El artefacto se produjo en el marco de la White Circle Halo Competition (pista ft-hf, modelo de referencia Qwen3-4B-Instruct-2507, fecha de corte 10 de diciembre de 2026), con @Josephrp como lider de equipo. La relevancia es acotada: sirve como demostración de un experimento de "weight-space" (manipulación y reconstrucción de pesos), no como un modelo de propósito general listo para producción. La model card reporta que la perplejidad del modelo materializado (1,1057) es prácticamente idéntica a la del base (1,1059) en la evaluación interna, y que la generación de sanity check funciona.

Arquitectónicamente hereda por completo la estructura de Qwen3-4B-Instruct-2507 (transformer denso de aproximadamente 4.022 millones de parámetros, 4-bit de cuantización en el payload emitido, licencia Apache 2.0). El modelo se distribuye en formato safetensors mediante la librería transformers y es compatible con text-generation-inference y endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Payload de 24 bloques emitidos en 4 bits; pesos del repositorio en safetensors (precision original del base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado desde cero ni sometido a un fine-tuning convencional. Se parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de unos 4.022 millones de parámetros, y se sustituyen 24 bloques de pesos muestreados (256 valores float32 cada uno) por los valores reconstruidos a partir de los payloads de 4 bits emitidos por el modelo "F bit-writer". El proceso de materialización se ejecutó con `competition/daytona_materialize.py materialize` sobre una RTX 4090 en Daytona, tomando como fuente las filas de `ab_f_final_emitted.jsonl` del repositorio `Tonic/halo-ws-f-ab`. La variante empleada es "with_scale" y el resto de pesos son los del modelo base sin tocar.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO, ya que el artefacto no entrena: reconstruye. La innovación técnica es precisamente el pipeline de emisión y decodificación de bits en el espacio de pesos (weight-space), con una métrica de error relativo reportada como infinita (`mean_rel_err: Infinity`, `max_rel_err: Infinity`, `pass_5pct: 0.0`), lo que sugiere que la reconstrucción no cumple el umbral de tolerancia del 5 % en los bloques muestreados pese a que la perplejidad global se mantiene estable.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y matemáticas básicas, según las capacidades del base (no verificadas de forma independiente en este artefacto).
- Generación de código, igualmente heredada del base.
- Soporte de tool calling / function calling: presumiblemente heredado del base, aunque no se documenta explícitamente en la model card.
- Capacidades multilingües: no documentadas en la información disponible.
- Sanity generation check superado según la model card (`sanity_generation_ok: true`).
- No se documentan modos especiales (thinking, visión, audio) en la información proporcionada.

## Casos de uso

- Investigación sobre manipulación en el espacio de pesos: el artefacto permite reproducir el pipeline de emisión y materialización de bloques de pesos descrito en la model card y comparar la perplejidad resultante frente al modelo base.
- Reproducción de experimentos de la White Circle Halo Competition: sirve como referencia para la pista ft-hf y para validar el script `competition.ws_ab` y las métricas de head-to-head.
- Estudio de robustez ante perturbaciones de pesos: al sustituir solo 24 bloques muestreados, permite analizar cómo afectan perturbaciones localizadas a la perplejidad global y a la accuracy en QA.
- Evaluación comparativa de técnicas de cuantización: el payload de 4 bits y la variante "with_scale" permiten estudiar el impacto de la cuantización en la reconstrucción de pesos.
- Docencia y divulgación: como ejemplo práctico de que una alteración acotada de pesos puede dejar la perplejidad prácticamente invariante (1,1057 frente a 1,1059).
- No se recomienda su uso en producción para atención al cliente, generación de código en CI/CD ni pipelines de agentes, dado que es un artefacto de competición y no un modelo validado para esas tareas.

## Benchmarks y rendimiento

| Benchmark | halo-ws-f-materialized-x | Qwen3-4B-Instruct-2507 (ancestro) |
|---|---|---|
| Perplejidad (head-to-head) | 1,1081 | 1,1079 (ratio 1,0001) |
| MMLU QA (halo exam_qa, n=300) | 0,4230 | 0,4130 (Δ 0,0100) |
| Perplejidad interna (ppl_materialized) | 1,1057313897303065 | 1,1058688181888656 (ppl_base) |
| mean_rel_err (bloques) | Infinity | No aplica |
| max_rel_err (bloques) | Infinity | No aplica |
| pass_5pct | 0,0 | No aplica |

No se han publicado resultados de benchmarks estándar (MMLU completo, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 8 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 4 bits, en torno a 2-3 GB para pesos.
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia en precisión completa; RTX 3090/4090 o superiores para cuantización 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con holgura y en GPUs de 8-12 GB si se cuantiza a 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints compatibles; llama.cpp/Ollama no están documentados para este artefacto concreto.
- Latencia y throughput: no disponibles en la información proporcionada. La materialización se ejecutó en una RTX 4090 en Daytona, pero no se reportan tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| halo-ws-f-materialized-x | 4.022 M | No disponible | Apache 2.0 | Hugging Face (Tonic) | Artefacto de competición, pesos parcialmente reconstruidos |
| Qwen/Qwen3-4B-Instruct-2507 | 4.022 M | No disponible | Apache 2.0 | Hugging Face (Qwen) | Modelo base original, entrenado de forma convencional |
| Tonic/halo-ws-f-ab | No disponible | No disponible | No disponible | Hugging Face (Tonic) | Repositorio fuente con las filas emitidas |

No se dispone de datos de benchmarks estándar para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un artefacto de competición, no un modelo validado para producción; su uso comercial no está respaldado por evaluaciones independientes.
- La métrica de error relativo en los bloques reconstruidos es infinita (`mean_rel_err: Infinity`, `max_rel_err: Infinity`, `pass_5pct: 0.0`), lo que indica que la reconstrucción no cumple el umbral de tolerancia del 5 % en los bloques muestreados.
- Aunque la perplejidad global se mantiene estable (1,1057 frente a 1,1059) y el MMLU QA mejora ligeramente (0,4230 frente a 0,4130), estos resultados proceden de evaluaciones internas de la competición y no de benchmarks estándar.
- Riesgo de alucinación y sesgos: no documentados específicamente para este artefacto; se heredan los del modelo base.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo materializado.
- No debe confundirse con un fine-tuning: solo 24 bloques de pesos han sido sustituidos; el resto es el modelo base sin modificar.

## Enlaces

- [Hugging Face: Tonic/halo-ws-f-materialized-x](https://huggingface.co/Tonic/halo-ws-f-materialized-x)
- [Modelo base: Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)
- [Repositorio fuente: Tonic/halo-ws-f-ab](https://huggingface.co/Tonic/halo-ws-f-ab)
- [Demo: Tonic/halo-demo-v1](https://huggingface.co/Tonic/halo-demo-v1)
