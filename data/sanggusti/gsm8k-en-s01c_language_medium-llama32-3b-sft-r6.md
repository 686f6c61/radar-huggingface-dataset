# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r6

## Resumen

`sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r6` es un checkpoint de ajuste fino (SFT con LoRA) derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de investigación sobre ajuste por preferencias nativo (serie `s01c_language_medium`). El modelo se entrena sobre el conjunto de datos `sanggusti/gsm8k-en-rft` (914 filas) con el objetivo de mejorar el rendimiento en tareas de razonamiento aritmético del tipo GSM8K en inglés.

Se trata de un artefacto de investigación con 127 descargas y sin likes en el momento de la consulta, orientado a evaluar la transferencia de capacidades de razonamiento matemático desde el inglés hacia idiomas de bajos recursos (indonesio, javanés, minangkabau y sundanés). No es un modelo de propósito general ni un lanzamiento de producción: su relevancia radica en documentar el efecto del ajuste fino supervisado con LoRA sobre un modelo base de 3B parámetros y su comportamiento cross-lingüe.

El modelo hereda la arquitectura y el tamaño del base Llama 3.2 3B Instruct (transformer denso de 3B parámetros), con pesos en formato safetensors y licencia MIT declarada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.2 3B Instruct) |
| Parametros totales | 3B (heredados del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (etiqueta `language: [en]`); evaluado tambien en id, jv, min y su |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se ajusta mediante SFT con LoRA (RFT-SFT). La configuración de LoRA emplea rango 16, alpha 32, dropout 0.05 y módulos lineales completos (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento usa batch size 4, learning rate 2e-4, scheduler coseno con 0.5 ciclos, warmup ratio 0.03, 3 épocas, `max_grad_norm` 1.0 y `train_on_inputs` activado. La semilla es 66.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-en-rft` (revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`), con 914 filas y cobertura 0.914. No se documenta el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron etapas adicionales de RLHF o DPO más allá del RFT-SFT descrito. La innovación metodológica del estudio es el uso de ajuste por preferencias nativo combinado con SFT y LoRA para evaluar la transferencia cross-lingüe del razonamiento aritmético.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base instruct.
- Razonamiento aritmético y resolución de problemas matemáticos de tipo GSM8K, objetivo principal del ajuste.
- Evaluación cross-lingüe en indonesio (id), javanés (jv), minangkabau (min) y sundanés (su), aunque con rendimiento limitado.
- Soporte de conversación multi-turno (etiqueta `conversational`).
- Compatible con `text-generation-inference` y endpoints compatibles.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Investigación sobre transferencia cross-lingüe: el modelo sirve como checkpoint de referencia para medir cómo el ajuste fino en inglés afecta al rendimiento en idiomas de bajos recursos (indonesio, javanés, minangkabau, sundanés), comparando las métricas reportadas en la model card.
- Evaluación de metodologías de ajuste por preferencias: útil para reproducir y contrastar la serie `s01c_language_medium` frente a otros métodos de SFT/LoRA y otras semillas.
- Benchmark de razonamiento aritmético en inglés: con una precisión de 0.7536 en GSM8K-en, puede emplearse como línea base en experimentos de razonamiento matemático con modelos de 3B.
- Estudio de degradación multilingüe: las métricas en id (0.6035), jv (0.2396), min (0.2426) y su (0.2418) permiten analizar el gap de rendimiento entre inglés y lenguas locales.
- Docencia y experimentación académica: por su tamaño (3B) y licencia MIT, es adecuado para laboratorios que necesitan un checkpoint pequeño para estudiar efectos de LoRA y RFT.
- Integración en pipelines de evaluación automatizada: al ser compatible con transformers y TGI, puede desplegarse en entornos de evaluación con decodificación determinista (temperatura 0.0, máx. 2048 tokens) para reproducir los resultados publicados.

## Benchmarks y rendimiento

Los resultados reportados en la model card usan el scorer `numeric_match_locale` con temperatura 0.0 y máximo 2048 tokens; los intervalos son Wilson al 95%. No hay referencia del modelo base disponible en la matriz de evaluación.

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | native, contrast base | 0.7536 [0.730, 0.776] | 1319 | ? | ? |
| id | English anchor, contrast base | 0.6035 [0.577, 0.630] | 1319 | ? | ? |
| jv | English anchor, contrast base | 0.2396 [0.217, 0.263] | 1319 | ? | ? |
| min | English anchor, contrast base | 0.2426 [0.220, 0.266] | 1319 | ? | ? |
| su | English anchor, contrast base | 0.2418 [0.220, 0.266] | 1319 | ? | ? |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 6.5 GB, lo que sugiere pesos en precisión completa o mixta, pero no se confirma el formato exacto ni la cuantización.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; al tratarse de un modelo de 3B, en principio podría caber en GPU de consumo con cuantización, pero no hay datos publicados.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (sanggusti, Llama 3.2 3B SFT LoRA) | 3B | No disponible | 0.7536 | MIT | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3B | No disponible en esta ficha | No disponible | Llama 3.2 Community License | Hugging Face |
| Alternativas de 3B con ajuste matemático | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos suficientes para establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para conocer su alcance.
- Riesgo de alucinación: no se documenta evaluación de alucinación; al ser un ajuste sobre GSM8K, el comportamiento fuera de dominio matemático no está caracterizado.
- Rendimiento multilingüe bajo: las precisiones en javanés (0.2396), minangkabau (0.2426) y sundanés (0.2418) son muy inferiores a las de inglés (0.7536) e indonesio (0.6035), lo que limita su uso en esos idiomas.
- Longitud de contexto: no disponible en la información proporcionada; no debe asumirse la del modelo base sin verificación.
- Restricciones de licencia: la model card declara MIT, pero el modelo base Llama 3.2 tiene su propia licencia comunitaria; el uso comercial debe revisarse contra ambas.
- Sin datos de cuantización ni de requisitos de hardware publicados, lo que dificulta planificar despliegues en producción.
- Recuento de parámetros no verificado según la información de Hugging Face; no deben inferirse tamaños de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r6
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación (id): https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación (jv): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
