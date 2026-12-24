# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r7

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-sft-r7` es un checkpoint de ajuste fino (LoRA) desarrollado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Se trata de un artefacto de investigación que aplica RFT-SFT (rejection sampling fine-tuning combinado con supervisión fina) para mejorar el razonamiento matemático en indonesio y lenguas relacionadas de Indonesia de bajos recursos (ban, bjn, jv, min y su), tomando como fuente el dataset `sanggusti/gsm8k-id-rft` (807 filas).

El modelo se enmarca en un estudio más amplio de "native-preference-tuning" con la configuración `s01c_language_medium` y semilla 77. Su relevancia radica en demostrar que un ajuste ligero con LoRA sobre un modelo de 2B parámetros puede producir mejoras medibles (+2,12 puntos en indonesio nativo; hasta +6,90 en sundanés) sin degradar el rendimiento en inglés, lo que lo convierte en una referencia útil para investigaciones sobre transferencia entre lenguas de bajos recursos y su conservación de capacidades.

Al ser un adaptador/checkpoint derivado, hereda la arquitectura de Qwen3.5-2B y la licencia MIT, pero su orientación es estrictamente académica y experimental, no de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda de Qwen/Qwen3.5-2B; tipo `qwen3_5_text`) |
| Parametros totales | No disponible de forma verificada (repo de 3,9 GB con LoRA sobre base 2B) |
| Parametros activos | No disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (pesos safetensors; cuantización no especificada) |
| Idiomas soportados | Indonés (`id`); evaluado también en ban, bjn, jv, min, su e inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`, pipeline `text-generation`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y aplica un ajuste LoRA con rango 16, alpha 32 y dropout 0,05 sobre todos los módulos lineales, incluidos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los módulos específicos de la arquitectura `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`. El entrenamiento se realizó durante 3 épocas con batch size 4, learning rate 2e-4, scheduler coseno (0,5 ciclos), warmup ratio 0,03 y weight decay 0,0, con `train_on_inputs=True`.

El dataset de entrenamiento es `sanggusti/gsm8k-id-rft` en su revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`, con 807 filas (cobertura 0,807), orientado a problemas matemáticos de tipo GSM8K en indonesio mediante RFT-SFT. La evaluación se realizó con el scorer `numeric_match_locale` a temperatura 0,0 y máximo 2048 tokens, con intervalos de confianza de Wilson al 95% y comparaciones frente al modelo base en el mismo split.

## Capacidades

- Generación de texto conversacional en indonesio, heredada del ajuste sobre Qwen3.5-2B.
- Razonamiento matemático de tipo GSM8K con respuestas numéricas verificables mediante `numeric_match_locale`.
- Transferencia parcial a lenguas regionales de Indonesia (ban, bjn, jv, min, su), aunque con precisión inferior al indonés estándar.
- Conservación del razonamiento matemático en inglés como criterio de no olvido (evaluado en `gsm8k-en`).
- Capacidad conversacional (`conversational` en los tags).
- Compatibilidad con `endpoints_compatible` para despliegue vía API de Hugging Face.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Investigación sobre transferencia de lenguas de bajos recursos: el checkpoint permite reproducir y comparar la mejora de RFT-SFT sobre el base en indonesio y lenguas regionales, con deltas medidos y datos de evaluación públicos.
- Estudio de olvido catastrófico: el split `gsm8k-en` sirve como control para verificar cuánto rendimiento en inglés se pierde o gana al ajustar solo en indonesio (+0,45 puntos en la evaluación reportada).
- Evaluación de técnicas de preferencia y rechazo (RFT): útil como referencia experimental frente a otros métodos de ajuste en dominios matemáticos multilingües.
- Prototipado de asistentes matemáticos educativos en indonesio: con 68,31% de precisión en `gsm8k-id`, es adecuado como baseline para sistemas de tutoría de bajo coste en lenguas locales.
- Experimentos de fusión o comparación de adaptadores LoRA: los hiperparámetros y los módulos objetivo están documentados, lo que facilita reproducibilidad y ablaciones.
- Despliegue de bajo perfil para demostraciones: al derivar de un modelo de 2B, permite inferencia en hardware modesto para pruebas de concepto académicas.
- Línea base para lenguas regionales (javanés, sundanés, minangkabau, banjar, bjn): el modelo sirve de punto de partida medible para futuras investigaciones en esas lenguas con escasez de datos.

## Benchmarks y rendimiento

Evaluaciones reportadas por el autor con `numeric_match_locale` (temperatura 0,0, max 2048 tokens; intervalos Wilson 95%; n = 1319 por celda):

| Evaluacion | Condicion | Precision | Base | Delta (pp) |
|---|---|---|---|---|
| id | Nativo (train y eval en indonesio) | 0,6831 [0,657; 0,708] | 0,6619 | +2,12 |
| id (pro1) | Reinstanciación pro1 | 0,6452 [0,619; 0,671] | 0,6096 | +3,56 |
| en | Regresión en inglés (control de olvido) | 0,7953 [0,773; 0,816] | 0,7908 | +0,45 |
| ban | Pivote indonesio | 0,2153 [0,194; 0,238] | 0,1827 | +3,26 |
| bjn | Pivote indonesio | 0,3851 [0,359; 0,412] | 0,3450 | +4,02 |
| jv | Pivote indonesio | 0,2949 [0,271; 0,320] | 0,2350 | +5,99 |
| min | Pivote indonesio | 0,3116 [0,287; 0,337] | 0,2775 | +3,41 |
| su | Pivote indonesio | 0,3131 [0,289; 0,339] | 0,2441 | +6,90 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- El tamaño del repositorio (3,9 GB) sugiere pesos safetensors del conjunto base + adaptador; no se especifica cuantización.
- VRAM estimada para inferencia en BF16/FP16 no se puede asegurar sin verificar el tamaño real de pesos; para un modelo de 2B típico oscilaría entre 4 y 6 GB, pero el dato no está verificado en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño de base 2B, serían plausibles GPUs de consumo como RTX 3060/4060, pero no confirmado.
- Cabe en GPU de consumo: probablemente sí con cuantización, pero no está documentado.
- Opciones de despliegue: `transformers` (indicado en la librería) y endpoints compatibles de Hugging Face; vLLM, llama.cpp, Ollama o TGI no están mencionados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-id-s01c_language_medium-qwen35-2b-sft-r7 | Base 2B (LoRA) | No disponible | Ajuste RFT-SFT en indonesio | MIT | Hugging Face (94 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Modelo generalista multilingüe | Consultar en su card | Hugging Face |
| Modelos GSM8K indonesios equivalentes | No disponible | No disponible | No disponible | No disponible | No disponible |

Como alternativas de la misma categoría solo se dispone del modelo base, que actúa como referencia directa en todas las evaluaciones. No se han identificado otros checkpoints públicos comparables en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo etiqueta explícitamente como "Research artifact" y remite a los informes del estudio para conocer el alcance.
- Precisión moderada incluso en su lengua objetivo (68,31% en `gsm8k-id`); no apto para despliegues que exijan fiabilidad matemática alta.
- Rendimiento bajo en lenguas regionales (ban 21,53%, jv 29,49%, min 31,16%, su 31,31%), lo que refleja transferencia limitada.
- Riesgo de alucinación y de razonamiento matemático incorrecto inherente a un modelo de 2B ajustado sobre 807 filas.
- No se documentan sesgos específicos, pero hereda los del modelo base Qwen3.5-2B.
- Longitud de contexto no especificada; puede diferir del base si el adaptador no la modifica.
- Licencia MIT: permite uso comercial, pero al derivar del base se deben cumplir también las condiciones de Qwen/Qwen3.5-2B (no verificadas aquí).
- Evaluación limitada a tareas numéricas de GSM8K; no hay datos de rendimiento en otras tareas ni de robustez.
- Sin datos verificados de VRAM, cuantizaciones disponibles ni latencia, lo que dificulta dimensionar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Datasets de evaluación mencionados: `sanggusti/gsm8k-id`, `sanggusti/gsm8k-id-pro1`, `sanggusti/gsm8k-en`, `sanggusti/gsm8k-ban`, `sanggusti/gsm8k-bjn`, `sanggusti/gsm8k-jv`, `sanggusti/gsm8k-min`, `sanggusti/gsm8k-su` (referenciados en la model card).
