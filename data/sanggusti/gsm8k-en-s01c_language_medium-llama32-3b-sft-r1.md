# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r1

## Resumen

`sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r1` es un checkpoint de ajuste fino derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario sanggusti como parte de un estudio de investigación sobre ajuste de preferencias nativo (identificado como `s01c_language_medium`). El modelo se ha entrenado con la técnica RFT-SFT (Rejection Fine-Tuning combinado con Supervised Fine-Tuning) mediante adaptadores LoRA, usando como conjunto de datos `sanggusti/gsm8k-en-rft` (914 filas) y la semilla 11.

El objetivo declarado es mejorar el rendimiento en razonamiento aritmético de tipo GSM8K en inglés, y el autor evalúa además el efecto de transferencia cruzada a otros idiomas (indonesio, javanés, minangkabau y sundanés) como anclaje de contraste. Por tanto, se trata de un artefacto de investigación académica más que de un modelo listo para producción.

La relevancia práctica radica en su carácter de checkpoint experimental reproducible: documenta hiperparámetros completos de LoRA, revisión exacta del dataset y resultados de evaluación con intervalos de confianza de Wilson, lo que permite analizar la transferencia lingüística de un ajuste en inglés hacia lenguas de bajos recursos de Indonesia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2, según modelo base `meta-llama/Llama-3.2-3B-Instruct`) |
| Parámetros totales | no disponible (el modelo base tiene 3B, pero el recuento del checkpoint no está verificado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128K, pero no se confirma en la ficha) |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantizaciones estándar de Llama 3.2) |
| Idiomas soportados | inglés (declarado en la model card); evaluación cruzada en indonesio, javanés, minangkabau y sundanés |
| Licencia | MIT (según el campo `license` de la model card) |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 6,5 GB |
| Librería | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2 con 3.000 millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado con LoRA (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, módulos lineales `gate_proj`, `down_proj`, `v_proj`, `q_proj`, `up_proj`, `o_proj`, `k_proj`), con `train_on_inputs=True` y `batch_size=4`. El entrenamiento duró 3 épocas con tasa de aprendizaje 2e-4, scheduler coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `weight_decay=0.0` y `max_grad_norm=1.0`.

El conjunto de datos es `sanggusti/gsm8k-en-rft` en la revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`, con 914 filas (cobertura 0,914). El método se denomina "RFT-SFT (LoRA)", lo que sugiere una fase de rejection sampling fine-tuning seguida de SFT supervisado, aunque la ficha no detalla la proporción ni el proceso exacto de generación de rechazos. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación adicionales.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento aritmético de problemas de palabras tipo GSM8K, foco principal del ajuste.
- Capacidad de seguir instrucciones conversacionales (heredada del Instruct base).
- Evaluación de transferencia lingüística a indonesio, javanés, minangkabau y sundanés, aunque el rendimiento en esas lenguas es bajo (ver benchmarks).
- Soporte de tool calling / function calling: no documentado en la ficha; el modelo base Llama 3.2 3B Instruct lo soporta, pero no se confirma que el ajuste lo preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente; el modelo base tiene capacidad limitada por su tamaño.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre transferencia lingüística: el checkpoint sirve para reproducir el experimento `s01c_language_medium` y analizar cómo un ajuste en inglés afecta al rendimiento en lenguas de bajos recursos de Indonesia, usando los splits de evaluación documentados.
- Evaluación de técnicas de ajuste de preferencias: útil como punto de comparación frente a otros checkpoints de la misma serie (RFT-SFT frente a DPO, RLHF u otras variantes) para medir el impacto de cada método en GSM8K.
- Reproducibilidad de experimentos: los hiperparámetros, revisión del dataset y semilla están documentados, lo que permite replicar el entrenamiento y validar resultados con intervalos de confianza de Wilson.
- Generación de soluciones aritméticas en inglés (entorno controlado): con una precisión del 75,82 % en el split de evaluación en inglés, puede usarse como baseline para tareas de matemáticas de primaria en un pipeline de evaluación interna.
- Estudio de degradación multilingüe: los resultados en indonesio (60,20 %), javanés (24,56 %), minangkabau (26,00 %) y sundanés (25,47 %) lo convierten en un caso de estudio sobre el olvido catastrófico en lenguas de bajos recursos.
- Benchmarking de cuantización: al ser un modelo de 3B en safetensors, puede cuantizarse a GGUF y usarse para medir el efecto de la cuantización en tareas aritméticas, aunque no es su propósito declarado.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale` (métrica primaria), temperatura de decodificación 0,0 y máximo de 2048 tokens. Los intervalos son de Wilson al 95 %. La referencia base aparece como "?" en la ficha, por lo que no se puede calcular el delta.

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | nativo, contraste base | 0,7582 [0,734; 0,780] | 1319 | ? | ? |
| id | anclaje inglés, contraste base | 0,6020 [0,575; 0,628] | 1319 | ? | ? |
| jv | anclaje inglés, contraste base | 0,2456 [0,223; 0,270] | 1319 | ? | ? |
| min | anclaje inglés, contraste base | 0,2600 [0,237; 0,284] | 1319 | ? | ? |
| su | anclaje inglés, contraste base | 0,2547 [0,232; 0,279] | 1319 | ? | ? |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio (6,5 GB) sugiere pesos en precisión bf16/fp16 (un modelo de 3B en bf16 ocupa aproximadamente 6 GB), pero no se confirma la precisión de almacenamiento.
- GPU recomendadas: no especificadas. Por el tamaño del modelo base (3B), cabría en GPUs consumer de gama alta (RTX 3090, RTX 4090) y en GPUs de datacenter (A100, H100) con holgura, pero esta estimación no está verificada en la ficha.
- Cabe en GPU consumer: probablemente sí en GPUs con 8-12 GB de VRAM o más, según cuantización; no confirmado.
- Opciones de despliegue: `transformers` (librería declarada). Compatible en principio con vLLM, llama.cpp, Ollama y TGI al ser un checkpoint Llama 3.2, pero no se documenta soporte explícito en la ficha.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K (en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r1`) | 3B (base) | no disponible | 0,7582 | MIT | Hugging Face |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | 128K (según documentación oficial de Meta) | no disponible en la ficha | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | 3B (base) | no disponible | no disponible | MIT (según la ficha) | Hugging Face |

No se dispone de datos comparativos adicionales en la información proporcionada. La comparación con el modelo base no puede cuantificarse porque la columna "Base" de la tabla de evaluación aparece como "?".

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara "Research artifact; see the study reports for scope", por lo que no está pensado para uso en producción.
- Sesgos conocidos: no documentados, pero hereda los sesgos del modelo base Llama 3.2 3B Instruct.
- Riesgo de alucinación: no evaluado en la ficha; en tareas aritméticas el modelo acierta aproximadamente el 75,8 % en inglés, lo que implica un 24,2 % de fallos en ese split.
- Rendimiento multilingüe bajo: en javanés, minangkabau y sundanés la precisión cae por debajo del 27 %, lo que lo hace inadecuado para esas lenguas.
- Restricciones de licencia: la ficha declara MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License, cuyos términos pueden prevalecer sobre el uso comercial y la redistribución. Conviene verificar la compatibilidad antes de uso comercial.
- Contexto e idioma: el ajuste se realizó únicamente en inglés; el contexto máximo no está confirmado en la ficha.
- Caveat de producción: no hay datos de latencia, throughput ni evaluación de robustez; el checkpoint no debe desplegarse sin una validación adicional.
- El recuento de parámetros del checkpoint no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación (id): https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación (jv): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
