# RenaissanceLabsEU/hemma-prelude-9b-v0.5-rl

## Resumen

Hemma Prelude 9B v0.5-rl es un checkpoint experimental de investigación publicado por RenaissanceLabsEU sobre el modelo base europeo `openeurollm/prelude-base`, un transformer denso de 9.093 millones de parámetros con licencia Apache-2.0. El modelo aplica un post-entrenamiento en dos fases: un SFT ligero con LoRA de solo 150 pasos a learning rate muy bajo (5e-6) y un entrenamiento posterior de 500 pasos con GRPO verificable (RLVR) usando verificadores deterministas del sector público sueco. El objetivo declarado no es producir un modelo de producción, sino una ablación controlada que mida si un ajuste ligero preserva mejor las capacidades lingüísticas nativas del modelo base que un SFT completo de 1.370 pasos.

La relevancia del checkpoint es metodológica: los resultados sobre las 27 tareas del suite EuroEval en sueco muestran una frontera de régimen clara. El ajuste ligero con LoRA más GRPO reduce el olvido catastrófico en gramática (`scala-sv` +8,78), NER (`suc3` +6,09), sentimiento (`swerec` 79,20) y resumen (`swedn` 36,23), y recorta las alucinaciones en `ragtruth-sv` un 37 % (de 4,07 % a 2,56 %). Sin embargo, 150 pasos de LoRA quedan por debajo del umbral de elicitación de chat para un modelo base crudo, lo que hunde las métricas zero-shot de traducción e instrucciones y baja la media de 27 tareas de 44,17 a 36,83.

El autor recomienda explícitamente usar `naiss-se/hemma-prelude-9b-v0.4` para producción y tratar este v0.5-rl como material de reproducibilidad y análisis de ablaciones. Está orientado a sueco e inglés, con formato de pesos safetensors y un repositorio de 18,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, segun tag `qwen3`) |
| Parametros totales | 9.093.567.488 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente BF16) |
| Idiomas soportados | Sueco (sv), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openeurollm/prelude-base`, un transformer denso de 9B parámetros etiquetado como base soberana europea. Sobre esa base se aplica un pipeline de post-entrenamiento en dos etapas. La etapa 1 es un SFT ligero de elicitación de formato chat: 150 pasos con adaptadores LoRA de rango 16 y alpha 32, learning rate 5e-6 en BF16, ejecutado en 12 minutos y 43 segundos sobre una única H200. La etapa 2 es un GRPO verificable unificado de 500 pasos, también con LoRA r=16/alpha=32, learning rate 3e-6 y coeficiente beta de 0,04, usando verificadores deterministas del sector público sueco (`naiss-se/svenska-rl`) más una cascada de jueces conformales; la ejecución tardó 5 horas y 28 minutos en una H200 y terminó con `train_loss=0.0348`.

La innovación técnica reside en el uso de recompensas verificables (RLVR) sobre tareas de dominio público sueco en lugar de preferencias humanas, y en la comparación controlada contra el pipeline completo de v0.4 (SFT de parámetros completos de 1.370 pasos, seguido de DPO y GRPO). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni detalles de atención o decodificación.

## Capacidades

- Generación de texto conversacional en sueco e inglés, con formato de chat elicitado mediante SFT ligero.
- Razonamiento y respuesta a instrucciones: cobertura parcial; las métricas zero-shot de instrucciones (`multi-ifeval-sv` 49,26 %) indican una elicitación de chat incompleta.
- Análisis de sentimiento en sueco (`swerec` 79,20 en few-shot).
- Corrección gramatical y lingüística sueca (`scala-sv` 28,41 en few-shot).
- Reconocimiento de entidades nombradas en sueco (`suc3` 65,38 en few-shot).
- Resumen de textos en sueco (`swedn` 36,23 en few-shot).
- Traducción inglés-sueco en modo few-shot (`wmt24pp-en-sv` 57,54; `flores-en-sv` 64,14), con degradación severa en zero-shot.
- Respuesta a preguntas con contexto (`multi-wiki-qa-sv` 46,07 en few-shot).
- Reducción de alucinación medida con `ragtruth-sv` (2,56 % de tasa, un 37 % menos que v0.4).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Investigación en post-entrenamiento de modelos base europeos: sirve como referencia reproducible de ablación para comparar SFT completo frente a LoRA ligero más GRPO sobre la misma base, con telemetría de ejecución publicada.
- Análisis de olvido catastrófico: útil para estudiar empíricamente cómo el ajuste ligero preserva gramática, NER y sentimiento frente a pipelines de SFT agresivos, usando las 27 tareas de EuroEval como marco de evaluación.
- Evaluación de RLVR en dominios públicos: el uso de verificadores deterministas del sector público sueco permite replicar experimentos de recompensas verificables en tareas administrativas y lingüísticas.
- Clasificación y extracción de información en sueco: con las métricas few-shot de `swerec`, `suc3` y `scala-sv`, puede emplearse en prototipos de análisis de sentimiento, extracción de entidades y revisión gramatical en textos suecos.
- Resumen de documentos en sueco: el rendimiento en `swedn` (36,23) lo hace apto para experimentos de sumarización de textos administrativos, siempre con validación humana.
- Traducción asistida inglés-sueco en modo few-shot: útil en pipelines internos de traducción donde se puedan proporcionar ejemplos en el prompt, no como traductor zero-shot.
- Estudio de mitigación de alucinaciones: la mejora del 37 % en `ragtruth-sv` lo convierte en banco de pruebas para técnicas de reducción de alucinación en modelos pequeños.
- No se recomienda para atención al cliente en producción ni para generación de código, dado que no se documentan capacidades de código ni una elicitación de chat robusta.

## Benchmarks y rendimiento

Resultados del suite EuroEval sueco (27 tareas) comparando v0.5-rl con v0.4. Modo `fs` = few-shot, `0s` = zero-shot.

| Tarea EuroEval SV | Modo | v0.4 (SFT completo + DPO + GRPO) | v0.5-rl (LoRA + GRPO) | Delta |
|---|---|---|---|---|
| `swerec` (sentimiento) | fs | 77,64 | 79,20 | +1,56 |
| `scala-sv` (gramática) | fs | 19,63 | 28,41 | +8,78 |
| `suc3` (NER) | fs | 59,29 | 65,38 | +6,09 |
| `swedn` (resumen) | fs | 34,28 | 36,23 | +1,95 |
| `wmt24pp-en-sv` (traducción) | fs | 56,85 | 57,54 | +0,69 |
| `flores-en-sv` (traducción) | fs | 64,11 | 64,14 | +0,03 |
| `ragtruth-sv` (alucinación, menor es mejor) | 0s | 4,07 % | 2,56 % | -1,51 pp |
| `multi-wiki-qa-sv` (QA) | fs | 77,07 | 46,07 | -31,00 |
| `multi-ifeval-sv` (instrucciones) | 0s | 65,29 | 49,26 | -16,03 |
| `skolprov` (exámenes suecos) | 0s | 50,67 | 42,99 | -7,68 |
| `wmt24pp-en-sv` (traducción) | 0s | 54,90 | 25,75 | -29,15 |
| `flores-en-sv` (traducción) | 0s | 63,61 | 23,47 | -40,14 |
| Media 27 tareas EuroEval SV | todas | 44,17 | 36,83 | -7,34 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.093 millones de parámetros, en BF16 se requieren aproximadamente 18,2 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits rondaría 9-10 GB y en 4 bits unos 5-6 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H200; para inferencia en BF16 son adecuadas A100 40/80 GB, H100 y H200. En consumer GPU, una RTX 4090 (24 GB) puede alojar los pesos en BF16 con margen ajustado, y en cuantización de 8 o 4 bits cabe en RTX 3090, RTX 4080 y superiores.
- Opciones de despliegue: al publicarse en safetensors, es compatible con vLLM, TGI y transformers; para cuantización y ejecución en consumer se requeriría conversión a GGUF para llama.cpp u Ollama, no incluida en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media EuroEval SV (27 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `RenaissanceLabsEU/hemma-prelude-9b-v0.5-rl` | 9,09B denso | no disponible | 36,83 | Apache-2.0 | Hugging Face |
| `naiss-se/hemma-prelude-9b-v0.4` | 9B denso (misma base) | no disponible | 44,17 | Apache-2.0 (presumible) | Hugging Face |
| `openeurollm/prelude-base` | 9B denso | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa directa con modelos de otros laboratorios (por ejemplo, Qwen3 8B o Llama 3.1 8B) no está disponible en la información proporcionada, y no se han publicado resultados de benchmarks cruzados con esas familias.

## Limitaciones y advertencias

- Checkpoint experimental de investigación: el propio autor recomienda no usarlo en producción y dirigir los despliegues a `naiss-se/hemma-prelude-9b-v0.4`.
- Elicitación de chat incompleta: 150 pasos de LoRA a learning rate 5e-6 quedan por debajo del umbral necesario para que un modelo base crudo siga instrucciones de forma fiable; `multi-ifeval-sv` cae a 49,26 % y la traducción zero-shot se desploma (`flores-en-sv` 23,47).
- Degradación severa en zero-shot: las métricas sin ejemplos en el prompt son sustancialmente peores que en v0.4, lo que desaconseja su uso en escenarios sin few-shot.
- Alucinación: aunque `ragtruth-sv` mejora un 37 %, la tasa del 2,56 % sigue implicando riesgo de respuestas no fundamentadas, especialmente en QA con contexto.
- Sesgos: no se documentan análisis de sesgo en la información disponible; el entrenamiento se limita a verificadores del sector público sueco, lo que puede introducir sesgos de dominio.
- Cobertura lingüística restringida a sueco e inglés; no se garantiza calidad en otras lenguas.
- Longitud de contexto no documentada: no debe asumirse una ventana larga sin verificación previa.
- Sin soporte documentado de tool calling, código, visión o audio.
- Licencia Apache-2.0 permite uso comercial, pero el estado experimental y las métricas de producción desaconsejan hacerlo sin una evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RenaissanceLabsEU/hemma-prelude-9b-v0.5-rl
- Modelo base: https://huggingface.co/openeurollm/prelude-base
- Checkpoint recomendado para producción: https://huggingface.co/naiss-se/hemma-prelude-9b-v0.4
- Nota técnica y paper NeurIPS: https://learn.renaissancelabs.eu/notes/prelude-swedish-post-training/
- Telemetría de ejecuciones: https://learn.renaissancelabs.eu/runs/
- Stack de IA sueca NAISS: https://huggingface.co/naiss-se
