# sanggusti/dev-gsm8k-su-rft-s01a-qwen35-2b-sft-r1

## Resumen

`dev-gsm8k-su-rft-s01a-qwen35-2b-sft-r1` es un checkpoint experimental de ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti dentro de un estudio de ajuste por preferencias nativo (denominado `s01a_language_medium`). El objetivo declarado es el entrenamiento en idioma sundanés (`su`) sobre la tarea GSM8K, un conjunto de problemas matemáticos de primaria, aplicando una combinación de RFT (Rejection Fine-Tuning) y SFT con adaptadores LoRA.

El modelo está etiquetado como investigación y como checkpoint de desarrollo (pilot/smoke run), con 78 descargas y sin likes en el momento de la consulta. Su relevancia es acotada: sirve como evidencia preliminar de un pipeline de ajuste multilingüe de bajo recurso, no como un modelo listo para producción.

La información disponible es escasa: la model card no registra los datos de entrenamiento ni los hiperparámetros más allá de la configuración del adaptador LoRA, y no hay referencia del modelo base en las evaluaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-2B, tipo `qwen3_5_text`) |
| Parámetros totales | no disponible (recuento sin verificar; no se infiere del tamaño del repo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | sundanés (`su`) como idioma de entrenamiento declarado; resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B y se entrena con adaptadores LoRA de rango 16, alpha 32 y dropout 0,05, aplicados sobre módulos de atención y MLP: `gate_proj`, `k_proj`, `in_proj_a`, `out_proj`, `v_proj`, `q_proj`, `up_proj`, `in_proj_qkv`, `down_proj`, `in_proj_b`, `in_proj_z` y `o_proj`. La presencia de `in_proj_qkv`, `in_proj_z` y similares sugiere que el modelo base incorpora componentes de atención lineal o híbrida, aunque la arquitectura exacta no está documentada en la model card.

El método de entrenamiento es RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) con LoRA, dentro de un estudio de ajuste por preferencias nativo. Los datos de entrenamiento no están registrados en el repositorio para esta ejecución. Tampoco se documentan hiperparámetros adicionales como tasa de aprendizaje, número de pasos, tamaño de lote o número de tokens de entrenamiento. La model card indica explícitamente que se trata de un checkpoint de desarrollo (pilot/smoke run).

## Capacidades

- Generación de texto en formato conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Resolución de problemas matemáticos de primaria del estilo GSM8K, con evaluación mediante `numeric_match_locale`.
- Ajuste específico para el idioma sundanés (`su`), aunque el modelo base también muestra capacidad en inglés según las evaluaciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: declarado únicamente el sundanés; el resto no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en ajuste multilingüe de bajo recurso: el checkpoint sirve como punto de partida reproducible para estudiar cómo el RFT-SFT con LoRA afecta al rendimiento en sundanés frente a inglés, dado que la model card reporta métricas separadas por idioma.
- Evaluación comparativa de pipelines de ajuste por preferencias: al estar etiquetado como `preference-tuning` y `research`, puede usarse como referencia en experimentos que comparen RFT-SFT con DPO u otros métodos sobre el mismo modelo base.
- Generación de respuestas matemáticas en sundanés para prototipos educativos: con una precisión del 25,02 % en el conjunto de evaluación en `su`, es adecuado para validar la viabilidad de un asistente matemático en ese idioma, no para despliegue real.
- Análisis de brecha lingüística: la diferencia entre la precisión en `en` (75,82 %) y en `su` (25,02 %) lo convierte en un caso de estudio útil para cuantificar el coste de transferir capacidades matemáticas a un idioma de bajo recurso.
- Integración en pipelines de transformers para fine-tuning continuado: al ser un adaptador LoRA sobre Qwen/Qwen3.5-2B, puede cargarse con la librería transformers y servir de base para nuevos ciclos de ajuste.
- Benchmarking de decodificación y métricas locales: la model card menciona el scorer `numeric_match_locale` y advierte que la decodificación no está registrada, por lo que el checkpoint puede usarse para reproducir y completar esa evaluación.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son evaluaciones de desarrollo (dev eval, fuera de la matriz del estudio) con el scorer `numeric_match_locale` e intervalos de confianza de Wilson al 95 %. No hay referencia del modelo base disponible.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| su | dev eval (fuera de la matriz) | 0,2502 [0,228; 0,274] | 1319 | ? | ? | `sanggusti/gsm8k-su@f1708e79` |
| en | dev eval (fuera de la matriz) | 0,7582 [0,734; 0,780] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 3,9 GB, pero la model card advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería declarada es transformers; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. El modelo base declarado es Qwen/Qwen3.5-2B, pero la model card no incluye métricas de referencia del base ni de alternativas de la misma categoría (ajuste LoRA en sundanés sobre GSM8K).

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dev-gsm8k-su-rft-s01a-qwen35-2b-sft-r1 | no disponible | no disponible | su: 0,2502; en: 0,7582 (dev eval) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de ajuste LoRA en sundanés | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): la model card lo declara explícitamente y advierte que los hiperparámetros más allá de la configuración del adaptador no están registrados.
- Datos de entrenamiento no registrados en el repositorio para esta ejecución, lo que impide auditar la composición del dataset.
- Precisión baja en el idioma objetivo: 25,02 % en `su` frente a 75,82 % en `en`, con una brecha de más de 50 puntos porcentuales.
- Ausencia de referencia del modelo base en las evaluaciones (`Base: ?`, `Delta: ?`), por lo que no puede determinarse si el ajuste mejora o degrada el rendimiento respecto al base.
- Decodificación no registrada, lo que limita la reproducibilidad de las métricas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, aunque el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- Caveat para producción: el modelo no está pensado para despliegue; su uso previsto es investigación y experimentación.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-su-rft-s01a-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluación en sundanés: `sanggusti/gsm8k-su@f1708e79`
- Dataset de evaluación en inglés: `sanggusti/gsm8k-en@7b1298ef`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
