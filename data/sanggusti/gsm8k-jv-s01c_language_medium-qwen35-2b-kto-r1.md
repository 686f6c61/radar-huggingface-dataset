# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r1

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r1` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` como artefacto de investigación sobre ajuste de preferencias en lenguas de bajos recursos. El objetivo concreto es mejorar el rendimiento en aritmética de nivel escolar (GSM8K) en jemer (jv), un idioma con muy pocos datos de entrenamiento disponibles.

El modelo se entrena con LoRA (r=16, alpha=32, todos los módulos lineales) sobre un conjunto de 325 pares de preferencias derivados de `sanggusti/gsm8k-jv-rft-pairs`, con 3 épocas, tasa de aprendizaje 5e-6 y longitud máxima de 3072 tokens. La evaluación reportada muestra una mejora de +3,87 puntos porcentuales en exactitud sobre el modelo base en jemer (0,2737 frente a 0,2350) sin degradación apreciable en inglés (-0,08 puntos).

Es relevante porque documenta de forma transparente (hiperparámetros, revisión exacta del dataset, intervalos de confianza de Wilson) un experimento reproducible de ajuste de preferencias para un idioma de bajos recursos, un área donde escasean los artefactos con trazabilidad completa. No obstante, se declara explícitamente como artefacto de investigación, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como spec del modelo; el entrenamiento usó `max_length` de 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Jemer (`jv`) como idioma objetivo de entrenamiento; inglés evaluado como regresión. El modelo base Qwen3.5-2B soporta multilingüismo, pero no se detalla en la ficha |
| Licencia | MIT (según la model card) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 orientado a texto. Sobre él se aplica un ajuste fino con LoRA de rango 16 y alpha 32, con dropout 0,05, sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones específicas de la arquitectura Qwen3.5 como `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`). El método de optimización es KTO (`loss_type: kto`) con beta 0,1, una variante de optimización por preferencias que no requiere pares emparejados.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-jv-rft-pairs` (revisión `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`), con 325 filas y una cobertura declarada de 0,325. El entrenamiento usa batch size 4 (2 por dispositivo con acumulación de gradiente 2), learning rate 5e-6 con scheduler coseno, warmup ratio 0,03, 3 épocas, `max_length` 3072 y `train_on_inputs: True`. No se menciona RLHF adicional, DPO ni decodificación especulativa. El experimento pertenece a una serie denominada `s01c_language_medium` con semilla 11.

## Capacidades

- Generación de texto en jemer e inglés (herencia del modelo base Qwen3.5-2B).
- Razonamiento aritmético de nivel escolar (GSM8K), objetivo principal del ajuste.
- Resolución de problemas matemáticos con cadena de razonamiento, evaluada con `numeric_match_locale` a temperatura 0,0 y hasta 2048 tokens de decodificación.
- Capacidades multilingües del modelo base (no detalladas en la ficha).
- Tool calling, function calling y comportamiento agéntico: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación en ajuste de preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar cómo KTO con LoRA afecta a un idioma con pocos datos, gracias a la trazabilidad completa de hiperparámetros, revisión del dataset y semilla.
- Evaluación comparativa de métodos de alineación: permite contrastar KTO frente a DPO u otros métodos sobre el mismo conjunto de pares en jemer, usando el split `sanggusti/gsm8k-jv@2b92d78b` y el scorer `numeric_match_locale`.
- Reproducción de experimentos académicos: la línea de linaje (`configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md`) facilita replicar el entrenamiento y verificar los resultados con intervalos de Wilson.
- Análisis de regresión multilingüe: el modelo incluye evaluación explícita en inglés (0,7900 de exactitud frente a 0,7908 del base), útil para medir cuánto degrada el ajuste en jemer las capacidades en inglés.
- Prototipado de tutores matemáticos en jemer: aunque el rendimiento absoluto es bajo (27,37 % en GSM8K-jv), puede servir como base para experimentos de prompting o ajuste adicional antes de cualquier uso real.
- Estudio de transferencia de capacidades: comparar el delta de +3,87 puntos en jemer con el -0,08 en inglés ayuda a caracterizar cómo se transfieren las preferencias entre idiomas en modelos pequeños.

## Benchmarks y rendimiento

| Eval | Condición | Exactitud | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7900 [0,767, 0,811] | 1319 | 0,7908 | -0,08 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | KTO nativo | 0,2737 [0,250, 0,298] | 1319 | 0,2350 | +3,87 | `sanggusti/gsm8k-jv@2b92d78b` |

Scorer `numeric_match_locale`, temperatura de decodificación 0,0, máximo 2048 tokens. Intervalos de confianza de Wilson al 95 %. El delta está en puntos de exactitud (checkpoint menos base).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada (el tamaño del repo es de 3,9 GB, pero el recuento de parámetros no está verificado y no se debe inferir de los pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo usa la librería `transformers`; no se documentan recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El único punto de referencia es el modelo base `Qwen/Qwen3.5-2B`, frente al cual el checkpoint mejora +3,87 puntos en GSM8K-jv y pierde 0,08 en GSM8K-en. No hay datos de otros ajustes KTO o DPO comparables en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente como "research artifact" y remite a los informes del estudio para el alcance; no está pensado para producción.
- Rendimiento absoluto bajo en jemer: 27,37 % de exactitud en GSM8K-jv, insuficiente para aplicaciones reales sin trabajo adicional.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información proporcionada; al ser un modelo de 2B ajustado sobre 325 pares, el riesgo en dominios fuera de GSM8K es alto y no está cuantificado.
- Cobertura de datos limitada: solo 325 filas (cobertura 0,325) y 3 épocas, lo que restringe la generalización más allá del split evaluado.
- Idioma: el ajuste se centra en jemer; el resto de idiomas del modelo base no se evalúan.
- Licencia: MIT según la model card, pero la ficha de Hugging Face marca la licencia como "no disponible"; conviene verificar la licencia del modelo base `Qwen/Qwen3.5-2B` antes de uso comercial.
- Restricciones de uso comercial: no detalladas más allá de la licencia MIT declarada.
- Caveat de producción: la evaluación usa temperatura 0,0 y un scorer específico (`numeric_match_locale`); el comportamiento con decodificación estocástica o en tareas abiertas no está caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluación (jv): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
