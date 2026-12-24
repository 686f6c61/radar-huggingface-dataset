# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r7

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-kto-r7` es un checkpoint de ajuste fino por preferencias (KTO) publicado por el usuario sanggusti, construido sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio reproducible de ajuste por preferencias nativo (`s01c_language_medium`) orientado a idiomas de bajos recursos, en concreto indonesio (`id`), con semilla 77 y licencia MIT.

El modelo no se distribuye como un entrenamiento desde cero, sino como un adaptador LoRA (r=16, alpha=32, todos los módulos lineales) entrenado con 388 filas del conjunto `sanggusti/gsm8k-id-rft-pairs` durante 3 épocas, con una ventana máxima de 3072 tokens. Su interés radica en que ofrece una receta de preferencia reproducible (hiperparámetros completos y linaje documentado) para mejorar el razonamiento aritmético en indonesio sobre un modelo de 2B, manteniendo el rendimiento en inglés.

Los resultados publicados muestran ganancias muy pequeñas: +0,08 puntos de precisión en indonesio (0,6626 frente a 0,6619 del base) y +0,23 puntos en inglés (0,7930 frente a 0,7908), con intervalos de confianza solapados. Se trata, por tanto, de un artefacto de investigación más que de un modelo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer definido por el modelo base `Qwen/Qwen3.5-2B` (tipo `qwen3_5_text`); sobre él se aplica un adaptador LoRA |
| Parámetros totales | No disponible (el recuento publicado no está verificado y no debe inferirse del tamaño del repo) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible como límite del modelo; el entrenamiento se realizó con `max_length` 3072 |
| Tipos de cuantización | No disponible (el repo contiene pesos `safetensors`; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; evaluación de regresión en inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (librería `transformers`, pipeline `text-generation`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del base Qwen/Qwen3.5-2B (arquitectura `qwen3_5_text`, transformer) mediante un adaptador LoRA de rango 16 y alpha 32 con dropout 0,05 sobre todos los módulos lineales, incluidos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los módulos de estado del base (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `in_proj_c` no listado, `out_proj`). El entrenamiento emplea KTO (Kahneman-Tversky Optimization) con `beta` 0,1, `train_on_inputs` activado, 3 épocas, `batch_size` 4 (per-device 2 con acumulación de gradientes 2), `learning_rate` 5e-06, `lr_scheduler` coseno con 0,5 ciclos, `warmup_ratio` 0,03, `max_grad_norm` 1,0 y `max_length` 3072.

Los datos provienen del dataset `sanggusti/gsm8k-id-rft-pairs` (revisión `8452b953798faa5f9a3fcbc00afdb335d270a1b3`), con 388 filas y una cobertura declarada de 0,388. No se informa del número total de tokens procesados ni de si hubo etapas adicionales de RLHF o DPO más allá del KTO aplicado sobre pares de preferencias.

## Capacidades

- Generación de texto conversacional en indonesio, heredada del base y afinada mediante preferencias.
- Razonamiento aritmético de problemas tipo GSM8K, objetivo principal del ajuste.
- Evaluación de regresión en inglés, con métrica `numeric_match_locale` y decodificación greedy (temperatura 0,0, máximo 2048 tokens).
- Soporte de `tool calling` / `function calling`: no disponible en la información publicada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el límite de entrenamiento es de 3072 tokens.
- Capacidades multilingües: indonesio como idioma principal de entrenamiento; inglés evaluado como regresión.
- Capacidades especiales (modo pensamiento, visión, audio): no disponibles.

## Casos de uso

- Ajuste de precisión numérica en indonesio para asistentes educativos: el checkpoint sirve como referencia de una receta KTO reproducible sobre un base de 2B para mejorar la resolución de problemas aritméticos en indonesio, con métrica y dataset públicos para replicar el experimento.
- Comparación de métodos de preferencia en investigación: el linaje documentado (config `s01c_language_medium.yaml`, semilla 77, hiperparámetros completos) permite contrastar KTO frente a otras variantes del estudio manteniendo el mismo dataset y base.
- Evaluación de regresión multilingüe: el par de métricas (indonesio e inglés) permite medir si el ajuste en un idioma de bajos recursos degrada el rendimiento en inglés; aquí el delta es positivo (+0,23) aunque dentro del intervalo de confianza.
- Generación de datos sintéticos de preferencias para idiomas de bajos recursos: el adaptador puede usarse para muestrear respuestas en indonesio y validar pipelines de etiquetado antes de escalar a modelos mayores.
- Prototipado en entornos con recursos limitados: al ser un adaptador LoRA sobre un base de 2B, el despliegue requiere menos memoria que un ajuste completo y permite iterar rápidamente en una GPU de consumo.
- Docencia y reproducción de experimentos: el repositorio incluye revisiones fijadas de dataset, semilla y configuración, lo que facilita la verificación de resultados en cursos de aprendizaje por refuerzo con preferencias.

## Benchmarks y rendimiento

Los únicos datos disponibles son las evaluaciones del propio estudio con el scorer `numeric_match_locale` (temperatura 0,0, máximo 2048 tokens), intervalos de Wilson al 95 %:

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7930 [0,770; 0,814] | 1319 | 0,7908 | +0,23 |
| id | Checkpoint KTO nativo | 0,6626 [0,637; 0,688] | 1319 | 0,6619 | +0,08 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Al ser un adaptador LoRA sobre un base de 2B, la memoria vendrá determinada por el base y la precisión de carga; no debe inferirse del tamaño de 3,9 GB del repo.
- GPU recomendadas: no disponibles en la información publicada.
- Cabe en GPU de consumo: no confirmado; dependerá del base Qwen3.5-2B y de la cuantización elegida, no especificada.
- Opciones de despliegue: `transformers` (pipeline `text-generation`) es el único formato confirmado; no se publican pesos GGUF para llama.cpp ni configuraciones para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Precisión GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este checkpoint (KTO r7) | Qwen/Qwen3.5-2B | no disponible (adaptador LoRA) | 3072 en entrenamiento | 0,6626 | MIT | Hugging Face |
| Base Qwen/Qwen3.5-2B | — | no disponible | no disponible | 0,6619 | MIT (según el repo) | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | Qwen/Qwen3.5-2B | adaptadores LoRA equivalentes | 3072 en entrenamiento | no disponible | MIT | Hugging Face |

No se dispone de datos comparativos con modelos de la misma categoría fuera de la serie del estudio.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para acotar su alcance.
- Mejoras marginales: los deltas (+0,08 en indonesio y +0,23 en inglés) quedan dentro de los intervalos de confianza de Wilson, por lo que la mejora no es estadísticamente concluyente.
- Sesgos conocidos: no documentados; al heredar el base, pueden persistir los sesgos del modelo original, no evaluados en el estudio.
- Riesgo de alucinación: no evaluado; la métrica usada es `numeric_match_locale` sobre GSM8K, que no mide fidelidad factual.
- Limitaciones de idioma y contexto: solo se entrena en indonesio y se evalúa en inglés; el límite de contexto de entrenamiento es 3072 tokens, sin especificar el del base.
- Dataset pequeño: 388 filas de entrenamiento con cobertura 0,388, lo que reduce la generalización esperada.
- Restricciones de licencia: MIT permite uso comercial, pero se recomienda revisar la licencia del base Qwen/Qwen3.5-2B antes de producción.
- Cualquier uso en producción debería ir precedido de una evaluación propia, dado que el checkpoint no se ha validado en tareas ajenas a GSM8K-id/en.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r7
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Conjunto de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Conjunto de evaluación en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
