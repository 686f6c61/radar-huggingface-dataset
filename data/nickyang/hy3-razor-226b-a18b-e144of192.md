# Nickyang/Hy3-Razor-226B-A18B-E144of192

## Resumen

Hy3-Razor-226B-A18B-E144of192 es una variante podada del modelo Mixture-of-Experts Hy3 de Tencent, publicada por el usuario Nickyang (Mingyang Song) como material de demostración del método RAZOR, una técnica de poda de expertos sin entrenamiento. El modelo conserva 144 de los 192 expertos enrutados originales en cada una de sus 80 capas MoE, lo que reduce el total de parámetros de 295B a 226B manteniendo intactos los ~21B parámetros activos por token y el top-k de 8 expertos.

La relevancia de este checkpoint es metodológica: no se aplicó ningún ajuste fino ni entrenamiento de recuperación, y los pesos retenidos son exactamente los del modelo base. RAZOR selecciona qué expertos eliminar midiendo si la computación restante puede sustituir la función del experto eliminado (residual de consenso), en lugar de basarse en la frecuencia de activación. Esto permite reducir el coste de almacenamiento y memoria sin alterar la arquitectura de atención, los expertos compartidos, el embedding ni la LM head.

El modelo se distribuye bajo licencia Apache-2.0, en bfloat16, con pesos en safetensors y un repositorio de 452,6 GB. Está pensado para investigadores que quieran evaluar el impacto de la poda de expertos sobre la calidad de generación, no como un modelo de producción listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hy_v3), 80 capas decodificadoras MoE |
| Parametros totales | 226.292.850.176 (~226B) |
| Parametros activos | ~21B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |
| Expertos enrutados por capa | 144 de 192 (original: 192) |
| Top-k de expertos activos | 8 (sin cambios) |
| Modelo base | tencent/Hy3 |
| Tamano del repositorio | 452,6 GB |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 80 capas decodificadoras, cada una con un pool de 192 expertos enrutados del que se conservan 144 tras la poda. La selección top-8 por token no cambia, por lo que los parámetros activos por token se mantienen en ~21B. La poda afecta exclusivamente al pool de expertos enrutados: atención, expertos compartidos, embedding y LM head quedan intactos, de modo que la reducción de FLOPs por token es proporcional a la fracción de cómputo de expertos eliminada, no al total de parámetros.

No hubo entrenamiento adicional: RAZOR es un método training-free. La selección de expertos se basa en el residual de consenso $r_j = f_j - c$ respecto a la mezcla enrutada $c$, y el cambio local de salida al eliminar el experto $i$ se calcula como $\delta_i = \lambda \lVert w_i r_i - w_r r_r \rVert_2 / (1 - w_i + w_r)$, donde $w_r$ es el pseudo-peso del experto promovido. Las puntuaciones se agregan por raíz cuadrada media condicional sobre los tokens de calibración enrutados a cada experto, y se retienen los de mayor puntuación por capa. La calibración usó 32.768 filas de tokens del corpus RazorCal (2.048 muestras multdominio). No se dispone de información sobre el dataset de preentrenamiento original de Hy3 ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento general, heredadas del modelo base Hy3.
- Soporte de plantilla de chat mediante `apply_chat_template` con roles de sistema, usuario y asistente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.
- Capacidad de verificación de la poda: el checkpoint incluye `kept_expert_indices.json` y es compatible con `razor verify` para auditar el conjunto de expertos retenidos.

## Casos de uso

- Investigación sobre poda de expertos: el modelo sirve como referencia reproducible para medir la degradación de calidad al eliminar el 25% de los expertos enrutados, comparando contra el Hy3 original con el mismo prompt y configuración de decodificación.
- Evaluación de fidelidad predictiva: permite estudiar la divergencia entre la distribución de salida del modelo podado y la del base, útil para validar métricas de retención de benchmarks frente a cambios en diversidad y formato de las respuestas.
- Reproducción de experimentos RAZOR: con el manifiesto `kept_expert_indices.json` y el comando `razor verify` se puede auditar que los pesos retenidos coinciden exactamente con los del base, lo que facilita la replicación de resultados.
- Estudio de eficiencia memoria/cómputo en MoE: al reducir el pool de expertos de 192 a 144 sin tocar el top-k, permite medir el ahorro real de VRAM y ancho de banda de memoria en despliegues con `device_map="auto"` o vLLM.
- Base para experimentos de recuperación: investigadores que quieran aplicar destilación o ajuste fino de recuperación sobre un modelo ya podado pueden partir de este checkpoint en lugar de repetir la poda desde cero.
- Docencia y divulgación sobre MoE: el modelo ilustra de forma concreta cómo se distribuye el cómputo entre expertos enrutados y compartidos, y por qué la poda de expertos no reduce linealmente los parámetros activos.
- Comparación de presupuestos de poda: junto con la variante E96of192 (154B), permite estudiar la curva calidad-tamaño al variar la fracción de expertos eliminados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de retención cuantitativas; solo menciona cualitativamente que la precisión en tareas se preserva en gran medida pero que la diversidad, el formato y el comportamiento de terminación de las respuestas cambian.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: ~452 GB solo para pesos, más overhead de activaciones y caché KV; requiere múltiples GPU de 80 GB (al menos 6-8 A100/H100 de 80 GB) o nodos con memoria unificada.
- GPU recomendadas: H100 80 GB, A100 80 GB, o clústeres multi-GPU con interconexión NVLink para `device_map="auto"`.
- Consumer GPU: no cabe en GPUs de consumo (RTX 4090 24 GB, RTX 3090 24 GB) en bfloat16. No se han publicado cuantizaciones GGUF/AWQ/GPTQ para este checkpoint, por lo que no se puede confirmar su viabilidad en consumer tras cuantización.
- Opciones de despliegue: `transformers` con una build que incluya la implementación nativa `hy_v3`; `device_map="auto"` para reparto multi-GPU. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: no disponibles. El cómputo por token solo se reduce en la fracción de FLOPs de expertos eliminados, no en la proporción 226/295.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos/token | Expertos por capa | Contexto | Licencia |
|---|---|---|---|---|---|
| Hy3-Razor-226B-A18B-E144of192 | 226B | ~21B | 144/192 | no disponible | Apache-2.0 |
| Hy3-Razor-154B-A21B-E96of192 | 154B | ~21B | 96/192 | no disponible | Apache-2.0 |
| tencent/Hy3 (base) | 295B | ~21B | 192/192 | no disponible | Apache-2.0 |

Los tres modelos comparten arquitectura, top-k de 8 expertos activos y ~21B parámetros activos por token; la diferencia es el tamaño del pool de expertos retenidos y, por tanto, el coste de almacenamiento y el cómputo de expertos. No se dispone de datos de rendimiento comparado en benchmarks para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- La poda de expertos es con pérdida: la retención de precisión en benchmarks no garantiza una generación estable. El paper reporta cambios en diversidad, formato y comportamiento de terminación incluso cuando la exactitud en tareas se mantiene.
- El conjunto de expertos retenidos depende de la muestra de calibración; una ejecución independiente reproduce el procedimiento, no este conjunto exacto de expertos.
- El corpus de calibración RazorCal es multdominio pero finito; el comportamiento en dominios alejados de él no está caracterizado por las mediciones publicadas.
- Riesgo de alucinación: no evaluado específicamente para este checkpoint; se hereda el del modelo base, sin datos disponibles.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- Licencia Apache-2.0 permite uso comercial, pero al ser un derivado de Hy3 conviene revisar los términos del modelo base y de los registros de RazorCal (ver `data/LICENSE-DATA`).
- No se han publicado cuantizaciones oficiales; el despliegue en hardware limitado requiere cuantificar por cuenta propia y validar la degradación adicional.
- El checkpoint tiene un uso muy bajo (30 descargas, 1 like) y no ha pasado por validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nickyang/Hy3-Razor-226B-A18B-E144of192
- Variante con 96 expertos: https://huggingface.co/Nickyang/Hy3-RAZOR-154B-A21B-E96of192
- Modelo base Hy3: https://huggingface.co/tencent/Hy3
- Paper RAZOR: https://arxiv.org/abs/2609.30465
- Código RAZOR: https://github.com/nick7nlp/Razor
- Corpus de calibración RazorCal: https://github.com/nick7nlp/Razor/tree/main/data
- Licencia de datos RazorCal: https://github.com/nick7nlp/Razor/blob/main/data/LICENSE-DATA
