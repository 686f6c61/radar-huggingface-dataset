# sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r1

## Resumen

`sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r1` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el autor sanggusti dentro de un estudio de preference tuning nativo (configuración `s01b_language_medium`, semilla 11). El objetivo del modelo es mejorar el razonamiento aritmético en javanés (`jv`), un idioma de bajos recursos, usando como datos de entrenamiento el conjunto `sanggusti/gsm8k-jv-rft` (395 filas, revisión fijada).

El modelo se entrenó con el método RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre adaptadores LoRA, con todos los módulos lineales como objetivo. Su relevancia radica en que documenta un experimento controlado de ajuste en un idioma de bajos recursos con evaluación explícita del olvido catastrófico en inglés: el checkpoint mejora la precisión en javanés (+6,29 puntos sobre la base) a costa de una ligera regresión en inglés (-2,43 puntos).

Se trata de un artefacto de investigación, con licencia MIT y orientado a la reproducibilidad de estudios de preference tuning multilingüe, más que a un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento de parámetros de la tarjeta no está verificado; no se debe inferir del tamaño del repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento; el modelo base Qwen3.5-2B es multilingüe, pero no se detallan los idiomas soportados |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint parte del modelo base Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 con tipo de arquitectura `qwen3_5_text`. Sobre él se aplicó un ajuste fino LoRA con rango 16, alpha 32, dropout 0,05 y todos los módulos lineales como objetivo (`k_proj`, `v_proj`, `q_proj`, `in_proj_z`, `in_proj_qkv`, `out_proj`, `in_proj_b`, `up_proj`, `down_proj`, `in_proj_a`, `o_proj`, `gate_proj`). El entrenamiento usó 3 épocas, batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,0 y `max_grad_norm` 1,0, con `train_on_inputs=True`.

Los datos provienen del conjunto `sanggusti/gsm8k-jv-rft` (revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`), con 395 filas y cobertura de 0,395. El método es RFT-SFT (Rejection Fine-Tuning más Supervised Fine-Tuning), dentro de un estudio de preference tuning nativo con idioma de entrenamiento javanés y semilla 11. No se especifica el número de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento aritmético y resolución de problemas matemáticos de tipo GSM8K, especialmente en javanés.
- Ajuste específico para el idioma javanés (`jv`) en tareas de matemáticas de primaria.
- Capacidades multilingües heredadas del modelo base Qwen3.5-2B (incluido inglés, evaluado como control de olvido).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación en ajuste fino de idiomas de bajos recursos: el checkpoint sirve como referencia reproducible para estudiar cómo el SFT con LoRA sobre un modelo multilingüe afecta al rendimiento en javanés y al olvido en inglés, gracias a sus métricas de evaluación documentadas con intervalos de Wilson.
- Evaluación de olvido catastrófico: útil para comparar la regresión en inglés (-2,43 puntos) frente a la mejora en javanés (+6,29 puntos) en experimentos controlados de preference tuning.
- Enseñanza de matemáticas en javanés: el modelo puede resolver problemas aritméticos de estilo GSM8K en javanés, con una precisión del 29,80 % en la evaluación nativa, adecuado para prototipos educativos de bajo coste.
- Generación de datos sintéticos en javanés: puede usarse para producir soluciones paso a paso en javanés que alimenten pipelines de destilación o aumento de datos en un idioma con pocos recursos.
- Reproducción de experimentos: al estar documentados hiperparámetros, revisión del dataset y semilla, permite replicar el estudio y comparar variantes de la serie `s01b_language_medium`.
- Prototipado de asistentes conversacionales en javanés: el formato conversacional y el tamaño de 2B permiten desplegar demos ligeras en entornos con recursos limitados, aunque con las reservas propias de un artefacto de investigación.
- Análisis comparativo de métodos de ajuste: sirve como punto de comparación frente a otros métodos de preference tuning (DPO, RFT, SFT) sobre el mismo modelo base y dataset.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale` (principal), temperatura de decodificación 0,0 y máximo de 2048 tokens. Los intervalos son de Wilson al 95 %. La referencia base es el modelo base fijado evaluado en el mismo split; delta es la diferencia en puntos de precisión.

| Evaluación | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7665 [0,743; 0,789] | 1319 | 0,7908 | -2,43 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,2980 [0,274; 0,323] | 1319 | 0,2350 | +6,29 | `sanggusti/gsm8k-jv@2b92d78b` |
| jv (pro1) | Nativo en la reinstanciación pro1 | 0,2585 [0,236; 0,283] | 1319 | 0,2085 | +5,00 | `sanggusti/gsm8k-jv-pro1@7c93d442` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada (el tamaño del repo es de 3,9 GB, pero no se debe inferir VRAM a partir de él).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo está etiquetado como `endpoints_compatible` y usa la librería `transformers`; no se detallan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El único punto de referencia documentado es el propio modelo base Qwen/Qwen3.5-2B, frente al cual el checkpoint mejora +6,29 puntos en javanés y empeora -2,43 puntos en inglés.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica que es un "research artifact" y remite a los informes del estudio para conocer su alcance; no está pensado para producción general.
- Precisión baja en la tarea objetivo: 29,80 % en la evaluación nativa en javanés, insuficiente para aplicaciones matemáticas fiables sin supervisión.
- Olvido catastrófico parcial: regresión de -2,43 puntos en inglés respecto al modelo base.
- Riesgo de alucinación: no se han documentado tasas de alucinación; al ser un modelo de 2B ajustado con 395 filas, el riesgo en dominios fuera de GSM8K es alto.
- Cobertura de datos limitada: el dataset de entrenamiento tiene solo 395 filas con cobertura de 0,395, lo que restringe la generalización.
- Idiomas: el ajuste está orientado a javanés; no se garantiza el rendimiento en otros idiomas más allá del comportamiento heredado del modelo base.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe respetarse.
- Sin datos de cuantización, contexto ni requisitos de hardware documentados, lo que dificulta planificar su despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación pro1: https://huggingface.co/datasets/sanggusti/gsm8k-jv-pro1
