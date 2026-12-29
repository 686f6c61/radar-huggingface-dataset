# psychometrics-ai/seedling-326m-a124m-moe-seed2026-training

## Resumen

Seedling-326m-a124m-moe-seed2026-training es el repositorio de estado de entrenamiento (checkpoint reanudable) del modelo seedling-326m-a124m-moe-seed2026, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 326 millones de parámetros totales y 124 millones de parámetros activos, desarrollado por psychometrics-ai. No es un modelo listo para inferencia: contiene los archivos necesarios para continuar el entrenamiento desde el paso 76.293, incluyendo pesos, estado del optimizador AdamW, posición del data loader y estado del generador aleatorio.

El modelo se enmarca en una serie de modelos educativos y de investigación sobre psicometría de LLM (Seedling), con arquitectura transformer MoE entrenada sobre un flujo de datos FineWeb-Mix de 40.000 millones de tokens. Su relevancia radica en la reproducibilidad: el repositorio publica configuración, métricas por paso, evaluaciones de validación cada 250 pasos y resúmenes de atención, lo que permite auditar y reproducir el proceso de entrenamiento completo.

Para usar el modelo en inferencia debe cargarse el repositorio principal seedling-326m-a124m-moe-seed2026, no este repositorio de training state.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 326M |
| Parametros activos | 124M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`latest.pt`, cargado con `torch.load(path, weights_only=False)`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con 326 millones de parámetros totales de los cuales 124 millones están activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño total. El entrenamiento se realizó sobre un flujo de tokens construido con `tokenization.py --source fineweb-mix --tokens 40e9`, es decir, 40.000 millones de tokens de FineWeb-Mix con versiones de dataset fijadas (pinned) para garantizar la reproducibilidad del flujo.

El checkpoint publicado corresponde al paso 76.293 e incluye el estado completo del optimizador AdamW, la posición del data loader y el estado RNG, lo que permite reanudar el entrenamiento exactamente donde se detuvo. El repositorio incluye además `run/run.json` con la configuración y semillas de la ejecución (init-seed 2026, data-seed/train-seed/sample-seed 1974), `run/metrics.jsonl` con pérdida, learning rate, norma del gradiente y throughput por paso, `run/evals.jsonl` con pérdida de validación cada 250 pasos, resúmenes de atención cada 250 pasos y verificaciones de conversión de cada checkpoint. No se dispone de información sobre técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de texto en inglés (pipeline text-generation).
- Modelo base de tamaño pequeño (124M parámetros activos), orientado a investigación y experimentación más que a tareas complejas de producción.
- Entrenamiento reanudable: el repositorio permite continuar el entrenamiento con el estado completo del optimizador y del data loader.
- Trazabilidad completa del entrenamiento: métricas por paso, evaluaciones de validación y resúmenes de atención.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación sobre arquitecturas MoE: el modelo permite estudiar el comportamiento de un MoE pequeño (326M totales, 124M activos) con métricas detalladas por paso, útil para analizar el enrutamiento y la eficiencia de parámetros.
- Reproducción de experimentos de entrenamiento: gracias a las semillas documentadas y al flujo de datos con versiones fijadas, se puede replicar el entrenamiento completo desde cero o desde el checkpoint.
- Continuación de entrenamientos truncados: el estado completo de AdamW y del data loader permite reanudar el entrenamiento sin pérdida de progreso, útil en entornos con límites de tiempo de cómputo.
- Auditoría de procesos de entrenamiento: los archivos `metrics.jsonl`, `evals.jsonl` y los resúmenes de atención permiten analizar estabilidad, overfitting y dinámica de atención a lo largo del entrenamiento.
- Docencia y formación en LLM: la serie Seedling está orientada a psicometría de LLM y aprendizaje de modelos, por lo que este checkpoint sirve como material didáctico para entender el ciclo de vida del entrenamiento.
- Experimentos de escalado y comparación de semillas: al compartir el manifiesto de datos con otros modelos Seedling (como seedling-124m-gpt2-training), permite comparar arquitecturas MoE frente a densas bajo el mismo flujo de datos.
- Base para fine-tuning posterior: una vez cargado el modelo principal, puede usarse como punto de partida para ajuste en tareas específicas en inglés, dado su tamaño reducido y licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por tamaño, un modelo de 326M parámetros en FP16 requiere aproximadamente 0,65 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 4 bits rondaría los 0,2 GB, aunque estos valores son estimaciones generales y no datos publicados del modelo.
- GPU recomendadas: no disponible. Por tamaño, el modelo cabe holgadamente en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.).
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM, aunque no se han publicado requisitos oficiales.
- Opciones de despliegue: el repositorio usa PyTorch y la librería transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El repositorio de training state no es directamente desplegable; debe usarse el repositorio del modelo principal.
- Latencia y throughput estimados: no disponible. El archivo `metrics.jsonl` incluye throughput de entrenamiento por paso, pero no se han publicado cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| seedling-326m-a124m-moe-seed2026 | 326M totales / 124M activos (MoE) | no disponible | MIT | Hugging Face (repositorio de modelo y de training state) |
| seedling-124m-gpt2 | 124M (denso, GPT-2) | no disponible | no disponible | Hugging Face (repositorio de training state) |
| Alternativas MoE pequenas de codigo abierto | no disponible | no disponible | no disponible | no disponible |

La comparación más directa disponible es con seedling-124m-gpt2, de la misma serie y con el mismo manifiesto de datos, lo que permite comparar un MoE de 326M/124M activos frente a un denso de 124M bajo condiciones de entrenamiento equivalentes. No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Este repositorio es un estado de entrenamiento, no un modelo listo para inferencia; para usar el modelo debe cargarse el repositorio seedling-326m-a124m-moe-seed2026.
- El modelo solo soporta inglés; no hay capacidades multilingües documentadas.
- No se han publicado benchmarks, por lo que no hay evidencia pública de su calidad en tareas estándar.
- Al ser un modelo base de 124M parámetros activos, es previsible una capacidad limitada de razonamiento y conocimiento factual, aunque no hay datos publicados que lo cuantifiquen.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos base pequeños suelen presentar este riesgo de forma notable.
- Sesgos conocidos: no documentados; el entrenamiento sobre FineWeb-Mix hereda los sesgos del corpus web.
- Licencia MIT: permite uso comercial sin restricciones significativas, siempre que se conserve el aviso de copyright.
- El archivo `latest.pt` requiere `torch.load(path, weights_only=False)`, lo que implica ejecutar código pickle; debe cargarse solo desde fuentes confiables.
- El tamaño del repositorio (4,0 GB) se debe al estado del optimizador AdamW, no a los pesos del modelo.

## Enlaces

- Repositorio de training state: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-seed2026-training
- Repositorio del modelo principal: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-seed2026
- Repositorio de datos compartido (seedling-124m-gpt2-training): https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Código del modelo: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/moe/seedling-326m-a124m-moe-seed2026
