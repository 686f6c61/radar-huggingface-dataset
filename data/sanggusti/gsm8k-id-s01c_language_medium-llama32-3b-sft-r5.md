# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r5

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r5` es un checkpoint de ajuste fino (LoRA) derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" (configuración `s01c_language_medium`, semilla 55). El modelo se entrena con el método RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre el dataset `sanggusti/gsm8k-id-rft`, una adaptación al indonesio del benchmark GSM8K de problemas matemáticos de primaria.

El objetivo es evaluar cómo el ajuste fino con preferencias en un idioma de bajos recursos (`id`, indonesio) afecta al rendimiento en razonamiento aritmético multilingüe. El checkpoint reporta una precisión de 0,6687 (intervalo de Wilson al 95 %: [0,643, 0,694]) sobre 1319 ejemplos de `sanggusti/gsm8k-id`, medido con el scorer `numeric_match_locale` a temperatura 0,0.

Se trata de un artefacto de investigación de 3B parámetros, con licencia MIT declarada en la model card (aunque el campo de licencia de la ficha de HF aparece como no disponible), y cuyo interés principal es metodológico: documenta hiperparámetros, datos y evaluación de forma reproducible para estudiar el ajuste por preferencias en indonesio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3B (modelo base `meta-llama/Llama-3.2-3B-Instruct`); adaptador LoRA con r=16 y alpha=32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizacion GGUF/AWQ no documentada) |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; el modelo base soporta multilingue (8 idiomas oficiales de Llama 3.2) |
| Licencia | MIT segun la model card; el campo de licencia de la ficha de HF figura como no disponible. El modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene licencia Llama 3.2 Community License |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3B parámetros con atención causal estándar. Sobre él se aplica un ajuste fino con LoRA (r=16, alpha=32, dropout=0,05, `target_modules` en todas las proyecciones lineales: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento usa `batch_size`=4, `learning_rate`=2e-4, scheduler coseno con `warmup_ratio`=0,03, `weight_decay`=0,0, `max_grad_norm`=1,0, 3 épocas y `train_on_inputs=True`.

Los datos provienen de `sanggusti/gsm8k-id-rft` (revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`), con 807 filas y cobertura 0,807. El método RFT-SFT combina generación de rechazo (rejection sampling de soluciones correctas) con ajuste supervisado posterior, una variante de preference tuning sin pares explícitos de preferencia. No se documenta el número total de tokens de entrenamiento ni la composición detallada del dataset más allá del recuento de filas.

## Capacidades

- Generación de texto en indonesio y multilingüe (heredadas del modelo base).
- Razonamiento aritmético y resolución de problemas matemáticos de primaria (GSM8K), evaluado con `numeric_match_locale`.
- Razonamiento paso a paso (chain-of-thought) inducido por el formato de RFT.
- Capacidad de seguir instrucciones (el base es `-Instruct`).
- Soporte de tool calling y function calling: no documentado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente; limitado por el tamaño de 3B.
- Capacidades multilingües: indonesio como idioma de entrenamiento; el base cubre 8 idiomas oficiales de Llama 3.2.
- Modo thinking, visión o audio: no disponibles (modelo solo texto).

## Casos de uso

- Evaluación de métodos de preference tuning en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 55, configuración `s01c_language_medium`) frente a otros checkpoints de la misma serie para medir el efecto del idioma de entrenamiento.
- Investigación sobre razonamiento matemático multilingüe: permite analizar cómo el ajuste con datos en indonesio afecta a la precisión en GSM8K-id (0,6687) y comparar con el base.
- Generación de soluciones de problemas aritméticos en indonesio: útil para prototipos de tutores de matemáticas orientados a estudiantes indonesios, con la cautela de que el modelo es un artefacto de investigación.
- Benchmarking de pipelines de evaluación locales: el scorer `numeric_match_locale` a temperatura 0,0 y max_tokens 2048 permite reproducir la evaluación en entornos controlados.
- Base para ajustes posteriores (SFT/DPO) en indonesio: al tener licencia MIT declarada y ser un LoRA sobre Llama 3.2-3B, puede servir como punto de partida para experimentos de dominio.
- Experimentos de destilación o comparación de semillas: la serie `s01c_language_medium` incluye múltiples semillas, útil para estudiar varianza del entrenamiento.
- Despliegue en entornos con recursos limitados para pruebas internas: 3B parámetros permiten inferencia en GPU de consumo con cuantización, aunque no se documentan recetas concretas.

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| id | native, contrast base | 0,6687 [0,643, 0,694] | 1319 | ? | ? | `sanggusti/gsm8k-id@4123fdb5` |

El scorer utilizado es `numeric_match_locale` (primario), con temperatura de decodificación 0,0 y `max_tokens`=2048. Los intervalos son Wilson al 95 %. La referencia base y el delta aparecen como `?` en la model card, por lo que no se dispone de comparación numérica con el modelo base en la información proporcionada. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no documentada en la información proporcionada. Como referencia orientativa para un modelo de 3B en bf16 se suelen requerir unos 6-7 GB de VRAM solo para pesos; con cuantización a 4 bits, del orden de 2-3 GB. Estas cifras son estimaciones generales, no datos del autor.
- GPU recomendadas: no especificadas. Por tamaño, cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090 en bf16, y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: previsiblemente sí (3B parámetros), aunque el autor no publica requisitos.
- Opciones de despliegue: el repo usa la librería `transformers` y formato safetensors. No se documentan recetas para vLLM, llama.cpp, Ollama o TGI, aunque al ser un modelo Llama 3.2 son compatibles en principio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Llama-3.2-3B + LoRA RFT-SFT) | 3B | No disponible | GSM8K-id: 0,6687 (n=1319) | MIT segun model card | Hugging Face, 99 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | 128K tokens (segun documentacion oficial de Llama 3.2) | No evaluado en la informacion proporcionada | Llama 3.2 Community License | Hugging Face, ampliamente disponible |
| Otros checkpoints de la serie `s01c_language_medium` | 3B | No disponible | No disponible en la informacion proporcionada | MIT segun model card | Hugging Face (mismo autor) |

La comparación con el base no puede cuantificarse porque la model card deja el valor base y el delta como `?`. No se dispone de datos de otros modelos comparables de 3B ajustados en indonesio en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope", por lo que no está pensado para producción sin validación adicional.
- Riesgo de alucinación: como todo modelo de 3B ajustado con SFT, puede generar soluciones plausibles pero incorrectas en problemas matemáticos; la precisión reportada es 0,6687, es decir, aproximadamente un tercio de los problemas evaluados no se resuelven correctamente.
- Sesgos conocidos: no documentados por el autor; hereda los sesgos del modelo base Llama 3.2-3B-Instruct.
- Limitaciones de idioma: el ajuste se realizó solo en indonesio (`id`); el rendimiento en otros idiomas no se ha evaluado.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de la ficha de HF aparece como no disponible. Además, el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License, cuyos términos deben respetarse al redistribuir o usar comercialmente el derivado.
- Longitud de contexto no documentada en la información proporcionada; conviene verificar la configuración del base antes de usarlo en tareas de contexto largo.
- No se documentan recetas de cuantización ni de despliegue, lo que dificulta reproducir el rendimiento en producción.
- El recuento de parámetros de la ficha de HF no está verificado; el tamaño de 3B se infiere del nombre del modelo base, no de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r5
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-id
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
