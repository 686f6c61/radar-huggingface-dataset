# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r6

## Resumen

`gsm8k-id-s01c_language_medium-llama32-3b-sft-r6` es un checkpoint de ajuste fino con LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de *native preference tuning* (configuración de serie `s01c_language_medium`). El objetivo concreto es mejorar el razonamiento matemático en indonesio sobre el conjunto de datos GSM8K traducido y adaptado (`sanggusti/gsm8k-id-rft`), mediante un método etiquetado como RFT-SFT (rejection fine-tuning seguido de supervisión supervisada con LoRA).

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.000 millones de parámetros, ventana de contexto de 128.000 tokens (según la especificación del modelo base de Meta) y licencia MIT declarada en la model card. Su relevancia es acotada pero clara: es un artefacto de investigación reproducible que documenta hiperparámetros, revisión exacta del dataset y métricas de evaluación con intervalos de confianza de Wilson, lo que facilita auditar el efecto del ajuste en un idioma de bajos recursos como el indonesio.

No es un modelo de propósito general ni un lanzamiento comercial: se trata de una semilla concreta (seed 66) dentro de una matriz experimental más amplia, con 144 descargas y sin likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), adaptador LoRA sobre el modelo base |
| Parametros totales | 3B (modelo base `meta-llama/Llama-3.2-3B-Instruct`); el recuento no está verificado por la plataforma |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; no se indica explícitamente en la model card) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones publicadas) |
| Idiomas soportados | `id` (indonesio) según la model card; el campo de idiomas de la ficha de HF aparece como no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

Otros datos relevantes del repositorio: tamaño del repo 6,5 GB, pipeline `text-generation`, compatible con `text-generation-inference` y endpoints, creado el 2026-12-10 y actualizado el 2026-12-21.

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atención por grupos (GQA) y RoPE, y le aplica un ajuste fino mediante LoRA con rango 16, alpha 32 y dropout 0,05 sobre todos los módulos lineales (`k_proj`, `o_proj`, `gate_proj`, `down_proj`, `up_proj`, `q_proj`, `v_proj`). El entrenamiento usa `train_on_inputs=True`, 3 épocas, batch size 4, learning rate 2e-4 con scheduler coseno (0,5 ciclos), warmup ratio 0,03, `max_grad_norm` 1,0 y `weight_decay` 0,0.

Los datos provienen de `sanggusti/gsm8k-id-rft` en la revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`, con 807 filas y una cobertura declarada de 0,807. El método se etiqueta como RFT-SFT: generación de respuestas candidatas con filtrado por recompensa (rejection fine-tuning) seguida de supervisión sobre las respuestas aceptadas, todo ello en indonesio. No se documenta el número total de tokens de entrenamiento ni la composición completa del dataset más allá del propio GSM8K-ID.

## Capacidades

- Generación de texto conversacional en indonesio, heredada del ajuste instructivo del modelo base.
- Razonamiento matemático de tipo GSM8K (problemas aritméticos de varios pasos) en indonesio, que es el objetivo declarado del ajuste.
- Comprensión y generación en inglés y otros idiomas del modelo base Llama 3.2, aunque el ajuste LoRA puede degradar ligeramente el rendimiento fuera del dominio entrenado.
- Soporte de tool calling y function calling: no documentado en la model card (el modelo base Llama 3.2 Instruct sí lo soporta, pero no se verifica tras el ajuste).
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente; el razonamiento matemático de GSM8K implica cadenas de pasos, pero no hay evaluación de agentes.
- Capacidades multilingües: limitadas al indonesio como idioma objetivo del ajuste; el resto de idiomas no está evaluado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo base Llama 3.2 3B Instruct es solo texto.

## Casos de uso

- Evaluación de métodos de ajuste en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (seed 66, hiperparámetros completos, revisión de dataset fijada) para medir el efecto de RFT-SFT frente a SFT puro o DPO en indonesio.
- Investigación sobre razonamiento matemático multilingüe: permite analizar si el ajuste en GSM8K-ID mejora la precisión aritmética en indonesio sin degradar el inglés, usando el scorer `numeric_match_locale` con temperatura 0,0 y 2048 tokens máximos.
- Tutoría matemática en indonesio para niveles escolares: el modelo puede resolver problemas de aritmética de varios pasos y explicar el procedimiento en indonesio, adecuado para prototipos educativos con presupuesto de cómputo reducido.
- Generación de datasets sintéticos en indonesio: al estar ajustado sobre GSM8K-ID, puede producir variantes de problemas y soluciones paso a paso para ampliar corpus de entrenamiento, siempre con revisión humana.
- Despliegue en entornos con recursos limitados: con 3B parámetros y formato safetensors, es viable en una GPU de consumo (por ejemplo, RTX 4090) para inferencia de un solo usuario o lotes pequeños, útil en laboratorios sin acceso a clústeres.
- Línea base para estudios de alineación con preferencias: el tag `preference-tuning` y la serie `s01c_language_medium` indican que forma parte de una matriz comparativa; sirve como referencia para medir deltas de otros métodos en el mismo dataset.
- Prototipos de asistentes conversacionales en indonesio: aunque no está validado para producción, puede integrarse vía `text-generation-inference` o endpoints compatibles para demos internas.

## Benchmarks y rendimiento

La model card reporta una única evaluación con el scorer `numeric_match_locale` (primary), decodificación con temperatura 0,0 y máximo de 2048 tokens, sobre `sanggusti/gsm8k-id@4123fdb5`:

| Eval | Condicion | Accuracy | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| id | native, contrast base | 0,6657 [0,640, 0,691] | 1319 | ? | ? | `sanggusti/gsm8k-id@4123fdb5` |

Los intervalos son Wilson al 95 %. No hay referencia del modelo base disponible en la matriz de evaluación ("No base reference available (dev evals outside the matrix)"), por lo que no se puede calcular la mejora atribuible al ajuste. No se han publicado resultados de MMLU, HumanEval, GSM8K en inglés ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia orientativa del modelo base de 3B parámetros, en FP16 rondaría los 6-7 GB de pesos más overhead de KV cache; en cuantización de 4 bits podría bajar a unos 2-3 GB, pero estos valores no están verificados en la model card.
- GPU recomendadas: no especificadas por el autor. Por tamaño del modelo base, cabría en GPU de consumo como RTX 4090 (24 GB) o RTX 3090 en FP16, y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: previsiblemente sí (3B parámetros), aunque no hay confirmación explícita ni pruebas de latencia publicadas.
- Opciones de despliegue: `transformers`, `text-generation-inference` (etiqueta `text-generation-inference` en la ficha) y endpoints compatibles. No se documenta compatibilidad con llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

Nota: el tamaño del repositorio es de 6,5 GB, lo que incluye pesos y posibles artefactos de entrenamiento; no se debe inferir de ello el tamaño exacto de los pesos en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r6` | 3B (base Llama 3.2) | 128.000 (heredado del base) | 0,6657 en GSM8K-ID (`numeric_match_locale`) | MIT | Hugging Face, 144 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` | 3B | 128.000 | No evaluado en GSM8K-ID en esta ficha | Llama 3.2 Community License | Hugging Face, ampliamente disponible |
| Otros checkpoints de la serie `s01c_language_medium` | 3B | 128.000 | No disponible | MIT (según la serie) | No listados en la información proporcionada |

No se dispone de datos de benchmarks de los modelos comparables en el mismo conjunto GSM8K-ID, por lo que la comparación de rendimiento no es posible con la información disponible.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "Research artifact; see the study reports for scope", sin garantías de robustez en producción.
- Sin referencia del modelo base: la evaluación no incluye la línea base, por lo que no se puede atribuir la precisión de 0,6657 al ajuste LoRA.
- Cobertura parcial del dataset: 807 filas con cobertura 0,807; el entrenamiento puede estar sesgado hacia el subconjunto cubierto de GSM8K-ID.
- Idioma: ajustado específicamente en indonesio; el rendimiento en otros idiomas no está evaluado y podría degradarse respecto al modelo base.
- Riesgo de alucinación: inherente a modelos de 3B parámetros en tareas matemáticas; las respuestas deben verificarse, especialmente fuera del dominio GSM8K.
- Licencia: MIT declarada en la model card, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License, cuyos términos pueden imponer restricciones adicionales al uso comercial y a la redistribución; conviene revisar la compatibilidad antes de desplegar.
- Capacidades de tool calling y agentes no verificadas tras el ajuste.
- Sin datos de cuantización publicados ni pruebas de latencia; el despliegue en producción requeriría validación propia.
- Un solo seed (66) y una sola configuración de hiperparámetros; no hay evidencia de estabilidad entre semillas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r6
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft (revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`)
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-id (revisión `4123fdb5`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
