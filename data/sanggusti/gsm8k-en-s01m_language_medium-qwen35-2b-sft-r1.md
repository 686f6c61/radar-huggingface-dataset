# sanggusti/gsm8k-en-s01m_language_medium-qwen35-2b-sft-r1

## Resumen

`gsm8k-en-s01m_language_medium-qwen35-2b-sft-r1` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti dentro de un estudio de ajuste por preferencias nativo (serie `s01m_language_medium`). El entrenamiento emplea la técnica RFT-SFT (SFT con datos de rechazo/filtrado tipo rejection sampling fine-tuning) sobre el dataset `sanggusti/gsm8k-en-rft`, compuesto por 914 filas derivadas de GSM8K en inglés. El resultado es un adaptador LoRA fusionado o empaquetado como checkpoint de transformers con pesos en safetensors.

El modelo está orientado a investigación: la model card lo etiqueta explícitamente como `research`, `lora`, `sft` y `low-resource`, y declara que el checkpoint está sin evaluar (no hay resultados de benchmarks en los logs del estudio). Su relevancia es metodológica, no de rendimiento: documenta una configuración reproducible de ajuste fino con hiperparámetros concretos (LoRA r=16, alpha=32, 3 épocas, lr=2e-4, cosine con warmup del 3 %) sobre un modelo de 2B, útil para quienes estudian recetas de SFT/RFT en modelos pequeños.

El repo ocupa 7,7 GB, lo que sugiere que incluye pesos en precisión alta del modelo base además del adaptador, aunque el tamaño exacto de los parámetros no está verificado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5_text`), pesos en safetensors; no se detalla si es densa o MoE |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; el nombre del repo indica base de 2B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (`language: [en]` en la model card); la metadata de Hugging Face marca "no disponibles" |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un modelo de la familia Qwen3.5 de aproximadamente 2 mil millones de parámetros según el identificador. Sobre él se aplicó un ajuste fino con LoRA de rango 16 (`lora_r: 16`), `lora_alpha: 32`, `lora_dropout: 0.05` y módulos objetivo que cubren las proyecciones lineales habituales de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`) más proyecciones específicas de la arquitectura (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`), lo que indica que el bloque base incluye componentes de atención con proyecciones internas propias. Se entrenó con `train_on_inputs: True`, 3 épocas, batch size 4, learning rate 2e-4, scheduler coseno con `scheduler_num_cycles: 0.5`, warmup del 3 % y `weight_decay: 0.0`.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-en-rft` (revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`), con 914 filas y cobertura 0,914. La técnica declarada es RFT-SFT, es decir, SFT sobre trayectorias generadas y filtradas por recompensa (rejection sampling fine-tuning) en lugar de SFT puro sobre las soluciones originales de GSM8K. No se menciona RLHF, DPO ni decodificación especulativa. La model card no describe la composición completa del dataset ni el número total de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés, orientada a resolución de problemas matemáticos de tipo GSM8K (aritmética de varios pasos en lenguaje natural).
- Razonamiento paso a paso implícito en el formato de las soluciones de GSM8K; no se documenta un modo de pensamiento explícito ni etiquetas think.
- Ajuste fino sobre el modelo base Qwen3.5-2B, por lo que hereda las capacidades generales de generación de texto del base, aunque el ajuste se centra en el dominio matemático de GSM8K.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso general: no documentado; el multi-paso se limita al dominio de problemas aritméticos de GSM8K.
- Capacidades multilingües: la model card declara únicamente inglés; los tags incluyen `indonesian-languages` y `low-resource`, pero no hay evidencia de evaluación en indonesio ni de otros idiomas.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Investigación reproducible de recetas SFT/RFT: el checkpoint sirve como punto de partida documentado (hiperparámetros, dataset y revisión fijados) para replicar o comparar experimentos de ajuste fino con LoRA sobre modelos de 2B en tareas matemáticas.
- Evaluación de RFT frente a SFT estándar: permite comparar, con el mismo base Qwen3.5-2B y el mismo dataset GSM8K-en, si el filtrado por recompensa mejora la exactitud en problemas aritméticos de varios pasos.
- Generación de soluciones matemáticas en inglés para conjuntos tipo GSM8K: el modelo puede producir cadenas de razonamiento y respuesta final para problemas de primaria/secundaria, útil como generador de datos sintéticos o como baseline en pipelines de evaluación.
- Estudio de adaptadores LoRA en modelos pequeños: al estar entrenado con LoRA sobre módulos de atención y MLP, sirve para analizar el impacto del rango, los módulos objetivo y el número de épocas en un modelo de 2B.
- Base para ajustes posteriores en dominios de baja recursos: los tags `low-resource` e `indonesian-languages` sugieren que el estudio explora transferencia a idiomas con pocos datos; el checkpoint puede usarse como inicialización para experimentos de adaptación a indonesio.
- Docencia y formación en ajuste fino: por su tamaño (base 2B) y licencia MIT, es adecuado para demostraciones prácticas de SFT con LoRA en entornos académicos o de laboratorio con GPUs de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el checkpoint está sin evaluar ("No evals of this checkpoint found in `logs/` (unevaluated)") y que las celdas de la matriz de evaluación se planificaron pero nunca se ejecutaron.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repo (7,7 GB) sugiere pesos en precisión alta del modelo base de 2B más el adaptador, pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir de él.
- GPU recomendadas: no disponible; por el tamaño nominal de 2B del modelo base, cabría esperar ejecución en GPUs consumer de gama media-alta, pero no hay datos confirmados.
- Cabe en GPU consumer: no confirmado en la información disponible.
- Opciones de despliegue: compatible con `transformers` (pipeline `text-generation`) y con endpoints compatibles (`endpoints_compatible` en los tags). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-en-s01m_language_medium-qwen35-2b-sft-r1 (este) | Base 2B (no verificado) | No disponible | Sin evaluar | MIT | Hugging Face, 472 descargas |
| Qwen/Qwen3.5-2B (base) | 2B (según identificador) | No disponible | No disponible | No disponible en la información | Hugging Face |
| Alternativas de 2B ajustadas en GSM8K | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Checkpoint sin evaluar: no hay resultados de benchmarks en los logs del estudio; no se puede afirmar que mejore al modelo base en GSM8K ni en ninguna otra tarea.
- Dominio muy restringido: el ajuste se realizó sobre 914 filas de GSM8K en inglés; el riesgo de degradación en tareas generales (código, conversación abierta, otros idiomas) es alto y no está medido.
- Riesgo de alucinación: como todo modelo de 2B ajustado en un dominio estrecho, puede producir cadenas de razonamiento plausibles pero incorrectas; no hay evaluación de calibración ni de tasa de error.
- Limitaciones de idioma: la model card declara solo inglés; los tags `indonesian-languages` y `low-resource` no van acompañados de evaluación que respalde capacidades en indonesio.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse antes de uso comercial; la información disponible no detalla la licencia del base.
- Caveat de producción: el repo ocupa 7,7 GB y no se publican variantes cuantizadas (GGUF, AWQ, GPTQ), lo que dificulta el despliegue en entornos con VRAM limitada; además, al ser un artefacto de investigación, no hay garantías de estabilidad ni soporte.
- Trazabilidad: el checkpoint está vinculado a una revisión concreta del dataset (`5c8d0bac...`) y a una configuración de serie (`s01m_language_medium.yaml`), lo que es positivo para reproducibilidad pero implica que los resultados no son directamente comparables con otros ajustes sin replicar exactamente la receta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01m_language_medium-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Repositorio del estudio y ledger de experimentos: no disponible como enlace directo en la información proporcionada (la model card referencia `configs/series/s01m_language_medium.yaml`, `data/dataset_revisions.json` y `docs/experiments.md`).
