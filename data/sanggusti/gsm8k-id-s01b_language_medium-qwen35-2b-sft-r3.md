# sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r3

## Resumen

El modelo `sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r3` es un checkpoint de ajuste fino mediante LoRA sobre la base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de "ajuste de preferencias nativo" (native-preference-tuning) centrado en lenguas indonesias de bajos recursos. El entrenamiento emplea el método RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) con la semilla 33 y un conjunto de datos de 807 filas procedente de `sanggusti/gsm8k-id-rft`. El objetivo declarado es mejorar el razonamiento aritmético en indonesio (`id`) sin degradar el rendimiento en inglés.

El modelo se distribuye en formato `safetensors` bajo la librería `transformers` y la arquitectura `qwen3_5_text`, con un tamaño de repositorio de 3,9 GB. La model card reporta mejoras de entre +1,36 y +5,61 puntos de precisión en las evaluaciones sobre indonesio y lenguas pivote (javanés, minangkabau y sundanés), manteniendo prácticamente constante el rendimiento en inglés (+0,23 puntos). Se trata de un artefacto de investigación con licencia MIT, orientado a experimentación académica más que a despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (recuento sin verificar; no inferir de pesos ni VRAM) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (`id`) como idioma objetivo; evaluación adicional en inglés (`en`), javanés (`jv`), minangkabau (`min`) y sundanés (`su`) |
| Licencia | MIT (según la model card) |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, una base de la familia Qwen3.5 con arquitectura `qwen3_5_text`. Sobre ella se aplica un ajuste fino con LoRA (rango `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) sobre todos los módulos lineales (`all-linear`), incluyendo proyecciones de atención y MLP, así como módulos específicos de la arquitectura (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`). El entrenamiento se realizó durante 3 épocas con `batch_size=4`, tasa de aprendizaje `2e-4`, planificador coseno con 0,5 ciclos, `warmup_ratio=0.03`, `weight_decay=0.0` y `max_grad_norm=1.0`. Se entrenó sobre las entradas (`train_on_inputs=True`).

El conjunto de datos de entrenamiento es `sanggusti/gsm8k-id-rft` (revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`), con 807 filas y una cobertura de 0,807. El método declarado es RFT-SFT (Rejection Fine-Tuning seguido de SFT), una variante de ajuste por preferencias que filtra o selecciona trayectorias de razonamiento antes del ajuste supervisado. No se aportan datos sobre el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicó RLHF o DPO adicional.

## Capacidades

- Generación de texto en indonesio y, presumiblemente, en inglés, heredadas de la base Qwen3.5-2B.
- Razonamiento aritmético y resolución de problemas matemáticos de tipo GSM8K, con mejoras medidas en indonesio (+2,20 puntos) y en lenguas pivote (+1,36 a +5,61 puntos).
- Capacidad multilingüe parcial: se evalúa en javanés, minangkabau y sundanés, aunque el entrenamiento solo se realizó en indonesio.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).
- No se documenta soporte de contexto largo ni de decodificación especulativa.

## Casos de uso

- Investigación en ajuste de preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 33, configuración `s01b_language_medium`) dentro del estudio del autor, útil para medir el efecto de RFT-SFT sobre el rendimiento matemático en indonesio.
- Evaluación de transferencia entre lenguas austronesias: al reportar métricas en javanés, minangkabau y sundanés, permite estudiar cuánto generaliza el ajuste en indonesio hacia lenguas relacionadas sin datos de entrenamiento propios.
- Análisis de olvido catastrófico: la evaluación en inglés (`en`, +0,23 puntos) sirve como control para verificar que el ajuste en indonesio no degrada significativamente el rendimiento en la lengua original de la base.
- Reproducción de experimentos de razonamiento aritmético: el dataset `gsm8k-id-rft` y los hiperparámetros documentados permiten replicar el pipeline RFT-SFT en un entorno de investigación con GPU de gama media.
- Generación de respuestas matemáticas en indonesio para prototipos educativos: el modelo puede emplearse en demostraciones de tutores aritméticos en indonesio, siempre que se asuma su naturaleza de artefacto de investigación.
- Estudio de calibración de intervalos de confianza: las métricas con intervalos de Wilson al 95% permiten usar el checkpoint como caso de estudio metodológico en evaluación estadística de modelos pequeños.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale`, temperatura de decodificación 0,0 y máximo de 2048 tokens. Intervalos de confianza de Wilson al 95%. La referencia base es `Qwen/Qwen3.5-2B` evaluado en el mismo split.

| Evaluación | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7930 [0,770; 0,814] | 1319 | 0,7908 | +0,23 |
| id | Nativo (entrenamiento y evaluación en indonesio) | 0,6839 [0,658; 0,708] | 1319 | 0,6619 | +2,20 |
| id (pro1) | Nativo sobre la reinstanciación pro1 | 0,6444 [0,618; 0,670] | 1319 | 0,6096 | +3,49 |
| jv | Pivote indonesio (entrenado en id) | 0,2911 [0,267; 0,316] | 1319 | 0,2350 | +5,61 |
| min | Pivote indonesio (entrenado en id) | 0,2911 [0,267; 0,316] | 1319 | 0,2775 | +1,36 |
| su | Pivote indonesio (entrenado en id) | 0,2926 [0,269; 0,318] | 1319 | 0,2441 | +4,85 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 3,9 GB, pero el recuento de parámetros no está verificado y no debe inferirse VRAM a partir de él.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card indica la librería `transformers`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-id-s01b_language_medium-qwen35-2b-sft-r3 | No disponible | No disponible | 0,6839 (id nativo) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0,6619 (id nativo) | No disponible | Hugging Face |
| Otros checkpoints del mismo estudio (`s01b_language_medium`, distintas semillas) | No disponible | No disponible | No disponible | MIT (según la model card) | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de otros autores de la misma categoría (ajuste de razonamiento matemático en lenguas indonesias de bajos recursos).

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance; no está pensado para producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación.
- Rendimiento bajo en lenguas pivote: las precisiones en javanés, minangkabau y sundanés rondan el 29 %, lo que limita su uso directo en esas lenguas pese a las mejoras relativas.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: la longitud de contexto no está disponible; el entrenamiento solo cubre indonesio y el modelo no está validado en otras lenguas.
- Restricciones de licencia: la model card declara MIT, pero la información de Hugging Face no confirma la licencia; conviene verificar antes de cualquier uso comercial.
- El recuento de parámetros no está verificado y no debe usarse para estimar requisitos de memoria.
- No se documentan capacidades de tool calling, agentes ni contexto largo, por lo que no es adecuado para pipelines que las requieran.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluación en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación pro1: https://huggingface.co/datasets/sanggusti/gsm8k-id-pro1
