# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r8

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r8` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de investigacion sobre ajuste por preferencias en entornos de bajos recursos linguisticos. El modelo se entrena con el idioma de destino `id` (indonesio) sobre el conjunto de datos `sanggusti/gsm8k-id-rft-pairs` (388 filas) y tiene como objetivo mejorar la precision en razonamiento aritmetico en indonesio sin degradar el rendimiento en ingles.

El checkpoint emplea LoRA con rango 16 sobre todos los modulos lineales (`all-linear`), con `lora_alpha` 32, `lora_dropout` 0.05, tasa de aprendizaje 5e-6, 3 epocas y longitud maxima de 3072 tokens. El autor reporta una mejora de +2.05 puntos de precision en el split indonesio de GSM8K (0.6619 a 0.6823) y de +1.59 puntos en el split ingles (0.7908 a 0.8067) respecto al modelo base fijado.

Es relevante porque documenta un flujo reproducible de ajuste por preferencias para un modelo de ~2B parametros en un idioma de bajos recursos, con intervalos de confianza de Wilson al 95% y evaluacion de regresion en ingles. No obstante, se trata de un artefacto de investigacion con alcance limitado y sin datos de despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | no disponible (el recuento no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (`id`) segun la model card; evaluacion de regresion en ingles |
| Licencia | MIT (segun frontmatter de la model card); el campo de licencia de la ficha de HF figura como no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y se ajusta mediante DPO con perdida sigmoid (`loss_types: ['sigmoid']`), con `beta` 0.1, `batch_size` 4, `gradient_accumulation_steps` 4 y `per_device_batch_size` 1. El ajuste se realiza con LoRA de rango 16 y `lora_alpha` 32 sobre todos los modulos lineales, incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los modulos de proyeccion de entrada (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`). Se entrenan 3 epocas con scheduler coseno (`scheduler_num_cycles` 0.5), `warmup_ratio` 0.03, `weight_decay` 0.0, `max_grad_norm` 1.0 y `truncation_mode` `keep_end`. El entrenamiento usa `train_on_inputs: True`.

Los datos provienen de `sanggusti/gsm8k-id-rft-pairs` en la revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`, con 388 filas y cobertura 0.388. La evaluacion usa el scorer `numeric_match_locale` con temperatura de decodificacion 0.0 y un maximo de 2048 tokens generados. El autor no describe innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el interes metodologico reside en la reproducibilidad del pipeline (pines de revision de datasets, exportaciones de evaluacion y ledger de experimentos).

## Capacidades

- Generacion de texto y razonamiento aritmetico orientado a problemas de tipo GSM8K.
- Resolucion de problemas matematicos de varios pasos en indonesio, con evaluacion especifica en ese idioma.
- Capacidad multilingue limitada: el ajuste se centra en `id`, con evaluacion de regresion en ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el modelo base Qwen3.5 podria tenerla, pero no se documenta en esta ficha.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Vision o audio: no disponible.

## Casos de uso

- Evaluacion comparativa de tecnicas de DPO en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion frente al modelo base y a otras configuraciones de la serie `s01c_language_medium`, con metricas y intervalos de confianza ya calculados.
- Investigacion sobre regresion multilingue: permite medir si el ajuste en indonesio degrada o mejora el rendimiento en ingles (el autor reporta +1.59 puntos en el split ingles), util para estudiar transferencia entre idiomas.
- Generacion de respuestas aritmeticas en indonesio: util en entornos educativos o de tutoria donde se plantean problemas de matematicas elementales en ese idioma.
- Punto de partida para ajustes adicionales: al ser un adaptador LoRA sobre Qwen3.5-2B con hiperparametros documentados, puede reutilizarse como base para experimentos de DPO con otros datasets o idiomas.
- Validacion de pipelines de evaluacion: el scorer `numeric_match_locale` y las exportaciones de evaluacion permiten reproducir el flujo de medida en otros checkpoints.
- Analisis de robustez de modelos pequenos: con ~2B parametros, es adecuado para estudiar el comportamiento de modelos compactos bajo ajuste por preferencias en tareas de razonamiento.
- Prototipado de asistentes de matematicas en indonesio: aunque no es un modelo de produccion, puede usarse en demos internas para evaluar calidad antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048, intervalos de Wilson al 95%, n = 1319):

| Evaluacion | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0.8067 [0.784, 0.827] | 1319 | 0.7908 | +1.59 |
| id | Checkpoint DPO-sigmoid nativo | 0.6823 [0.657, 0.707] | 1319 | 0.6619 | +2.05 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros no esta confirmado y no se infiere del tamano del repo (3.9 GB). Como referencia cualitativa, un modelo de la familia Qwen3.5-2B suele requerir del orden de 4-6 GB en precision 16 bits, pero este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma verificada.
- Opciones de despliegue: la libreria declarada es `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r8` | no disponible (base Qwen3.5-2B) | no disponible (entrenamiento a 3072) | GSM8K-id 0.6823; GSM8K-en 0.8067 | MIT (segun model card) | Hugging Face, 57 descargas |
| `Qwen/Qwen3.5-2B` (base) | no disponible | no disponible | GSM8K-id 0.6619; GSM8K-en 0.7908 | no disponible | Hugging Face |
| Otras configuraciones de la serie `s01c_language_medium` | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoria (modelos de ~2B ajustados con DPO para indonesio).

## Limitaciones y advertencias

- Artefacto de investigacion: el autor indica explicitamente que es un "research artifact" y remite a los informes del estudio para conocer su alcance; no esta pensado para produccion.
- Alcance de datos reducido: el entrenamiento usa 388 filas con cobertura 0.388, lo que limita la generalizacion.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; en tareas aritmeticas el scorer `numeric_match_locale` solo mide coincidencia numerica.
- Sesgos conocidos: no disponible.
- Limitaciones de idioma: el ajuste se centra en indonesio; el rendimiento en otros idiomas distintos del ingles no esta documentado.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene verificar antes de un uso comercial.
- Parametros no verificados: el recuento de parametros no esta confirmado y no debe inferirse del tamano del repositorio (3.9 GB).
- Sin datos de cuantizacion ni de despliegue: no se documentan formatos GGUF ni integraciones con servidores de inferencia.
- Fecha de creacion inusual (2026-12-10) en los metadatos de la ficha; puede tratarse de un error de registro.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion (indonesio): https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion (ingles): https://huggingface.co/datasets/sanggusti/gsm8k-en
