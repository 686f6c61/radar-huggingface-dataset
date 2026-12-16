# sanggusti/medpool-en-s01m_language_medium-qwen35-2b-sft-r1

## Resumen

`medpool-en-s01m_language_medium-qwen35-2b-sft-r1` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` dentro de un estudio de ajuste por preferencias nativo (identificado en la model card como serie `s01m_language_medium`). El entrenamiento emplea el método RFT-SFT (Rejection Fine-Tuning combinado con Supervised Fine-Tuning) en inglés, con semilla 11, sobre el dataset `sanggusti/medpool-en-rft`.

El modelo se enmarca en una línea de investigación orientada a recursos lingüísticos de bajos recursos y lenguas de Indonesia (según los tags de la model card), aunque el idioma de entrenamiento declarado es el inglés. Se distribuye en formato safetensors con la librería `transformers` y un tamaño de repositorio de 3,9 GB.

Su relevancia es limitada y de carácter experimental: la propia model card declara que el checkpoint no ha sido evaluado ("unevaluated", sin exportaciones de sweep), por lo que debe considerarse un artefacto de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B; el tag de librería es `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (`language: [en]` en la model card); los tags mencionan lenguas de Indonesia como línea de investigación |
| Licencia | MIT (según la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte del modelo base `Qwen/Qwen3.5-2B` y se ajusta mediante LoRA con módulos lineales completos (`all-linear`). Los módulos objetivo declarados incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a` e `in_proj_b`, lo que sugiere que el modelo base incorpora mecanismos de atención lineal o híbridos además de las proyecciones estándar de un transformer. La configuración LoRA usa rango 16, alpha 32 y dropout 0,05.

El entrenamiento se realizó durante 3 épocas con tamaño de batch 4, tasa de aprendizaje 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, `max_grad_norm` 1,0 y `weight_decay` 0,0, con `train_on_inputs` activado. El dataset de entrenamiento es `sanggusti/medpool-en-rft` (revisión no fijada; número de filas y cobertura no disponibles). No se documenta el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen3.5-2B.
- Ajuste por preferencias mediante RFT-SFT, orientado a alinear respuestas con preferencias del dataset de entrenamiento.
- Capacidades de razonamiento, código y matemáticas: no verificadas en este checkpoint (sin evaluación publicada).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: el entrenamiento declarado es solo en inglés; los tags mencionan lenguas de Indonesia pero sin evidencia de evaluación.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre ajuste por preferencias: el checkpoint sirve como punto de comparación dentro de la serie `s01m_language_medium` para estudiar el efecto de RFT-SFT con LoRA sobre un modelo base de 2B en inglés.
- Reproducción de experimentos: al documentarse hiperparámetros completos y la semilla (11), permite replicar el entrenamiento y analizar la variabilidad entre semillas.
- Exploración de adaptación a lenguas de bajos recursos: los tags de la model card apuntan a una línea de trabajo sobre lenguas de Indonesia, por lo que el checkpoint puede usarse como base para experimentos de transferencia.
- Prototipado de asistentes conversacionales en inglés de bajo coste: al derivar de un modelo de 2B, es viable en hardware modesto para pruebas de concepto, siempre que se valide su calidad antes de uso real.
- Evaluación comparativa de métodos de ajuste: útil como baseline frente a otros métodos (SFT puro, DPO, RFT) en estudios controlados.
- Generación de texto genérica en inglés para tareas internas no críticas, con la advertencia de que no hay benchmarks que respalden su rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el checkpoint está sin evaluar ("No evals of this checkpoint found in `logs/` (unevaluated)").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamaño del repositorio es de 3,9 GB en safetensors, lo que da una referencia aproximada del espacio en disco de los pesos, pero el recuento de parámetros no está verificado y no se infiere VRAM a partir de él.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no verificada; al derivar de un modelo de 2B, es plausible que quepa en GPU de consumo de gama media-alta, pero no hay confirmación.
- Opciones de despliegue: la librería declarada es `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medpool-en-s01m_language_medium-qwen35-2b-sft-r1 | No disponible (base 2B) | No disponible | Sin evaluar | MIT | Hugging Face (229 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre) | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Alternativas de 2B ajustadas con LoRA | No disponible | No disponible | No disponible | Variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Checkpoint sin evaluar: la model card declara que no se ejecutaron evaluaciones, por lo que no hay evidencia de su calidad.
- Sesgos conocidos: no documentados; al entrenarse solo en inglés, es probable que el rendimiento en otros idiomas sea deficiente.
- Riesgo de alucinación: no cuantificado; los modelos de 2B tienden a alucinar más que modelos mayores, pero no hay datos específicos de este checkpoint.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y el entrenamiento se limita al inglés.
- Restricciones de licencia: la model card declara MIT, pero conviene verificar la licencia del modelo base `Qwen/Qwen3.5-2B` antes de uso comercial, ya que puede imponer condiciones adicionales.
- Caveat para producción: es un artefacto de investigación con 229 descargas y 0 likes; no se recomienda su uso en producción sin una evaluación propia exhaustiva.
- Datos incompletos: el dataset de entrenamiento tiene revisión no fijada y número de filas desconocido, lo que dificulta la reproducibilidad exacta.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/medpool-en-s01m_language_medium-qwen35-2b-sft-r1
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/medpool-en-rft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
