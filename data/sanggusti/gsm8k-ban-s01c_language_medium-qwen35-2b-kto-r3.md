# sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r3

## Resumen

`sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r3` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` como parte de un estudio de preferencias nativas en lenguas de bajos recursos. El objetivo concreto es mejorar el rendimiento en aritmética de nivel escolar (GSM8K) en balinés (`ban`), un idioma con muy poca representación en corpus de entrenamiento.

El ajuste se realiza mediante LoRA (r=16, alpha=32, todos los módulos lineales) sobre 364 pares de preferencia del dataset `sanggusti/gsm8k-ban-rft-pairs`, con 3 épocas y una longitud máxima de 3072 tokens. El resultado es un artefacto de investigación que mejora la precisión en balinés en +3,79 puntos porcentuales respecto al modelo base, a costa de una regresión de -3,56 puntos en inglés.

Es relevante ahora porque documenta de forma reproducible el compromiso entre especialización lingüística y olvido catastrófico en modelos pequeños (2B), un problema clave para quien quiera adaptar modelos multilingües a idiomas de bajos recursos sin degradar el rendimiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, módulo `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la longitud máxima de entrenamiento fue 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Balinés (`ban`) como idioma objetivo; el modelo base es multilingüe |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 con módulos de proyección y atención propios (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`, `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El ajuste se aplica como adaptador LoRA (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) sobre todos los módulos lineales, con `train_on_inputs=True`.

El entrenamiento usa KTO (`loss_type=kto`) con `beta=0.1`, learning rate de 5e-6, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, batch efectivo de 4 (`per_device_batch_size=2`, `gradient_accumulation_steps=2`), 3 épocas, semilla 33 y `max_length=3072`. Los datos provienen de `sanggusti/gsm8k-ban-rft-pairs` (revisión `c8727510c990e33585e938b9f9c8461d2ec12a66`), con 364 filas y cobertura 0.364. No se documenta el número total de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de texto conversacional en balinés, orientada a problemas aritméticos de tipo GSM8K.
- Razonamiento numérico de nivel escolar en balinés (precisión de 0,2206 en el split de evaluación).
- Capacidad multilingüe heredada del modelo base Qwen3.5-2B, con rendimiento en inglés de 0,7551 en GSM8K.
- Ajuste por preferencias (KTO) para alinear respuestas hacia las preferencias del dataset de pares.
- Soporte de tool calling, agentes y visión: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de investigación sobre preferencias nativas en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 33, configuración `s01c_language_medium`) frente a otros métodos y configuraciones del mismo estudio.
- Medición del olvido catastrófico: permite cuantificar la regresión en inglés (-3,56 puntos) al especializar un modelo de 2B en balinés, útil para diseñar estrategias de mitigación (mezcla de datos, regularización, LoRA con menor rango).
- Experimentos de ajuste con LoRA y KTO: la configuración publicada (r=16, alpha=32, beta=0.1, lr=5e-6) sirve como receta de referencia para replicar el pipeline en otros idiomas de bajos recursos.
- Generación de respuestas aritméticas en balinés para conjuntos de evaluación internos: el modelo puede usarse para producir candidatos que luego se filtran con un scorer numérico (`numeric_match_locale`).
- Estudio de compromiso entre especialización y retención: útil para investigadores que comparan checkpoints de la misma serie (`s01c_language_medium`) y distintas semillas.
- Base para ajustes posteriores: al ser un adaptador LoRA sobre Qwen3.5-2B con licencia MIT, puede servir como punto de partida para experimentos adicionales en balinés o en idiomas indonesios relacionados.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| ban | Checkpoint KTO nativo | 0,2206 [0,199, 0,244] | 1319 | 0,1827 | +3,79 |
| en | Regresión en inglés, checkpoint KTO | 0,7551 [0,731, 0,778] | 1319 | 0,7908 | -3,56 |

Scorer `numeric_match_locale`, temperatura de decodificación 0,0, máximo 2048 tokens. Intervalos de confianza Wilson al 95 %. Datos de evaluación: `sanggusti/gsm8k-ban@cfd6043c` y `sanggusti/gsm8k-en@675872dd`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parámetros no está verificado y no se infiere del tamaño del repo de 3,9 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: compatible con `transformers` y con endpoints (tag `endpoints_compatible`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ban | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r3` | No disponible | No disponible | 0,2206 en GSM8K-ban | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | 0,1827 en GSM8K-ban | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | MIT (según este checkpoint) | No disponible |

La única comparación con datos es frente al modelo base, que obtiene 0,1827 en balinés y 0,7908 en inglés. No se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor lo etiqueta como `research` y remite a los informes del estudio para el alcance; no está pensado para producción.
- Regresión en inglés: el ajuste degrada el rendimiento en GSM8K en inglés en -3,56 puntos (de 0,7908 a 0,7551), lo que indica olvido catastrófico parcial.
- Precisión absoluta baja en balinés: 0,2206 sobre 1319 ejemplos, con intervalo de confianza [0,199, 0,244].
- Dataset de entrenamiento pequeño: 364 filas con cobertura 0,364, lo que limita la generalización.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no documentado, pero relevante en tareas aritméticas con modelos de 2B.
- Restricciones de licencia: MIT permite uso comercial, pero el estado de investigación y la regresión en inglés desaconsejan su uso fuera de entornos experimentales.
- Idiomas: solo se ha evaluado balinés e inglés; el comportamiento en otros idiomas no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-ban-rft-pairs
- Dataset de evaluación (balinés): https://huggingface.co/datasets/sanggusti/gsm8k-ban
- Dataset de evaluación (inglés): https://huggingface.co/datasets/sanggusti/gsm8k-en
