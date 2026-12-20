# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r1

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r1` es un checkpoint de ajuste fino (LoRA) sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario sanggusti como parte de un estudio de ajuste de preferencias nativo denominado `s01c_language_medium`. El modelo está especializado en razonamiento matemático en indonesio (`id`), entrenado con el dataset `sanggusti/gsm8k-id-rft` (807 filas) mediante la técnica RFT-SFT con LoRA y semilla 11.

Se trata de un artefacto de investigación orientado a lenguas de bajos recursos: el autor lo etiqueta explícitamente como `research` y `low-resource`, y la model card advierte de que su alcance está definido por los informes del estudio. Con 3B parámetros heredados del modelo base y una ventana de contexto de 128K tokens (según las especificaciones de Llama 3.2 3B Instruct), resulta relevante para experimentos de ajuste eficiente de parámetros en tareas matemáticas multilingües, así como para comparar métodos de preference tuning en escenarios de datos escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.2, decoder-only) |
| Parametros totales | 3B (modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens (según modelo base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; cuantizaciones posteriores no documentadas) |
| Idiomas soportados | Indonesio (`id`) para la tarea entrenada; hereda el multilingüismo del modelo base |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con LoRA del checkpoint `meta-llama/Llama-3.2-3B-Instruct`, que emplea una arquitectura transformer decoder-only con atención por grupos (GQA) y RoPE, con 3B parámetros. El entrenamiento se realizó con la técnica RFT-SFT (rejection fine-tuning seguido de supervised fine-tuning) sobre el dataset `sanggusti/gsm8k-id-rft` (revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`, 807 filas, cobertura 0.807).

Los hiperparámetros documentados son: `batch_size` 4, `learning_rate` 2e-4, `lora_r` 16, `lora_alpha` 32, `lora_dropout` 0.05, módulos entrenables `all-linear` con `target_modules` en `[gate_proj, q_proj, o_proj, k_proj, v_proj, down_proj, up_proj]`, 3 épocas, scheduler coseno con `warmup_ratio` 0.03, `max_grad_norm` 1.0, `weight_decay` 0.0 y `train_on_inputs` activado. No se documenta el número de tokens de entrenamiento ni composición detallada del dataset más allá del recuento de filas.

## Capacidades

- Generación de texto y razonamiento matemático en indonesio, evaluado específicamente sobre el benchmark `sanggusti/gsm8k-id`.
- Soporte de conversaciones multi-turno (heredado de Llama 3.2 3B Instruct).
- Capacidad multilingüe general heredada del modelo base, aunque el ajuste se centra en `id`.
- Tool calling y function calling: no documentado en la model card; el modelo base Llama 3.2 3B Instruct sí lo soporta.
- Razonamiento multi-paso: el entrenamiento RFT-SFT está orientado a cadenas de razonamiento numérico.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Resolución de problemas aritméticos en indonesio: el modelo puede responder preguntas de tipo GSM8K en `id` con precisión reportada del 67,93 % (intervalo Wilson 95 % [0,654, 0,704], n=1319), adecuado para prototipos de tutores matemáticos en ese idioma.
- Investigación en preference tuning de bajos recursos: sirve como checkpoint de referencia para comparar RFT-SFT frente a otros métodos en el estudio `s01c_language_medium`, con configuración reproducible documentada.
- Generación de datos sintéticos en indonesio: puede emplearse para producir soluciones paso a paso que alimenten pipelines de destilación o aumentación de datasets matemáticos.
- Evaluación de LoRA en modelos pequeños: al ser un adaptador LoRA sobre 3B, permite estudiar el efecto de hiperparámetros (r=16, alpha=32) en tareas numéricas con datasets de menos de 1000 filas.
- Fine-tuning posterior en dominios específicos: el checkpoint puede servir como punto de partida para ajustes adicionales en tareas educativas en indonesio, aprovechando la licencia MIT.
- Despliegue en entornos con recursos limitados: al ser un modelo de 3B con safetensors, puede ejecutarse en GPUs consumer para demos de razonamiento matemático en indonesio.

## Benchmarks y rendimiento

| Eval | Condición | Accuracy | n | Base | Delta |
|---|---|---|---|---|---|
| id | native, contrast base | 0.6793 [0.654, 0.704] | 1319 | ? | ? |

Scorer `numeric_match_locale`, temperatura de decodificación 0.0, máximo 2048 tokens, intervalos Wilson 95 %. No hay referencia del modelo base disponible en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia, un modelo de 3B en FP16 requiere aproximadamente 6-7 GB de VRAM, y en cuantización de 4 bits alrededor de 2-3 GB.
- GPU recomendadas: no documentadas por el autor; por tamaño, cabría en RTX 3090/4090 y GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con 8 GB o más en FP16 y en GPUs de 4-6 GB con cuantización, aunque no está verificado en la model card.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama o vLLM no están documentados explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r1 | 3B (base) | 128K (base) | 67,93 % en gsm8k-id | MIT | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128K | No disponible en la información | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints del estudio s01c_language_medium | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope", por lo que no está validado para producción.
- Sesgos conocidos: no documentados; hereda los sesgos del modelo base Llama 3.2 3B Instruct.
- Riesgo de alucinación: presente como en cualquier modelo de 3B; el ajuste en matemáticas no elimina errores en otros dominios.
- Limitaciones de contexto o idioma: el ajuste se centra en indonesio; el rendimiento en otros idiomas no está evaluado.
- Restricciones de licencia: el checkpoint se publica con licencia MIT, pero el modelo base Llama 3.2 tiene su propia licencia comunitaria que puede imponer condiciones adicionales al uso comercial.
- Caveats para producción: no hay referencia del modelo base en la evaluación (columna Base = "?"), el recuento de parámetros no está verificado y no se documentan cuantizaciones ni latencias.
- El tamaño del repo (6,5 GB) sugiere pesos en precisión alta; verificar el formato exacto antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r1
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
