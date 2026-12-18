# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r1

## Resumen

Checkpoint de ajuste fino por preferencias desarrollado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Se trata de un adaptador LoRA entrenado con el metodo DiscOpop (una combinacion de DPO con perdida SFT sobre la respuesta elegida) dentro de un estudio de ajuste fino por preferencias nativo en lenguas de bajos recursos, en concreto indonesio (`id`). El modelo esta orientado a tareas de razonamiento aritmetico en indonesio, ya que el conjunto de datos de entrenamiento es `sanggusti/gsm8k-id-rft-pairs`, una version en indonesio de GSM8K con pares de preferencia generados por rejection fine-tuning.

El modelo tiene un caracter marcadamente experimental: es un artefacto de investigacion con 77 descargas, sin likes, y cuya model card remite explicitamente a los informes del estudio para conocer su alcance. La relevancia radica en que documenta una receta reproducible (hiperparametros completos, revisiones de dataset fijadas, evaluacion con intervalos de Wilson) para adaptar modelos pequenos de 2B a razonamiento matematico en indonesio mediante tecnicas de preferencia, un area con pocos recursos publicos.

Arquitectura y tamano derivan del modelo base Qwen/Qwen3.5-2B, del que no se dispone de especificaciones detalladas en la informacion proporcionada. El repo ocupa 3.9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (modelo base Qwen/Qwen3.5-2B); detalles de arquitectura no disponibles |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (`id`); el modelo base puede tener cobertura adicional no documentada |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA de Qwen/Qwen3.5-2B con rango `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo `all-linear`, aplicados sobre `o_proj`, `q_proj`, `gate_proj`, `in_proj_qkv`, `in_proj_b`, `in_proj_a`, `in_proj_z`, `out_proj`, `v_proj`, `k_proj`, `up_proj` y `down_proj`. La presencia de modulos `in_proj_*` sugiere componentes de atencion lineal o hibrida en el modelo base, aunque la informacion disponible no detalla la arquitectura interna.

El metodo de entrenamiento es DiscOpop, una combinacion de DPO (`beta=0.1`, `discopop_tau=0.05`) con perdida SFT sobre la respuesta elegida, ambas con peso 1.0. Se entreno durante 3 epocas con `learning_rate=5e-06`, `batch_size=4`, `gradient_accumulation_steps=4`, `per_device_batch_size=1`, `max_length=3072`, `truncation_mode=keep_end`, `train_on_inputs=True`, scheduler coseno con `warmup_ratio=0.03` y `scheduler_num_cycles=0.5`, `max_grad_norm=1.0` y `weight_decay=0.0`. La semilla fue 11 y la configuracion del estudio `s01c_language_medium`.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-id-rft-pairs` (revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`), con 388 filas y cobertura 0.388. No se menciona RLHF adicional ni datos de vision o audio.

## Capacidades

- Generacion de texto conversacional en indonesio, orientada a problemas aritmeticos de tipo GSM8K.
- Razonamiento matematico de nivel escolar en indonesio, con evaluacion mediante `numeric_match_locale`.
- Capacidad de seguir cadenas de razonamiento (el dataset de entrenamiento se genero por rejection fine-tuning, que suele implicar trazas de razonamiento).
- Herencia de las capacidades del modelo base Qwen/Qwen3.5-2B, no documentadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo se documenta indonesio; se evalua regresion en ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Evaluacion de tecnicas de preferencia en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible para investigar DPO y variantes como DiscOpop en indonesio, con hiperparametros y revisiones de datos fijadas.
- Investigacion de regresion multilingue: al incluir evaluacion en ingles (`gsm8k-en`) e indonesio (`gsm8k-id`) con el mismo split de 1319 ejemplos, permite medir cuanto se degrada o mejora el rendimiento en ingles al adaptar a indonesio.
- Generacion de soluciones aritmeticas en indonesio para datasets educativos: el modelo puede producir respuestas numericas a problemas de GSM8K traducidos, util para construir bancos de problemas resueltos.
- Linea base para ajustes posteriores: al ser un adaptador LoRA sobre Qwen3.5-2B, puede servir como inicializacion para experimentos de SFT o DPO adicionales en indonesio.
- Analisis de calibracion y robustez: la evaluacion con intervalos de Wilson al 95% y decodificacion a temperatura 0.0 permite estudiar la estabilidad de las respuestas numericas del modelo.
- Prototipado de asistentes matematicos en indonesio: con un modelo de 2B y ventana de entrenamiento de 3072 tokens, es viable desplegarlo en entornos de laboratorio para probar flujos de resolucion de problemas paso a paso.

## Benchmarks y rendimiento

| Evaluacion | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0.7908 [0.768, 0.812] | 1319 | 0.7908 | +0.00 |
| id | Checkpoint DiscOpop nativo | 0.6641 [0.638, 0.689] | 1319 | 0.6619 | +0.23 |

Scorer `numeric_match_locale`, temperatura de decodificacion 0.0, max tokens 2048, intervalos de Wilson al 95%. Datos de evaluacion: `sanggusti/gsm8k-en@7b1298ef` y `sanggusti/gsm8k-id@4123fdb5`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repo ocupa 3.9 GB, pero el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos a partir de el.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: transformers (libreria declarada); compatible con endpoints (`endpoints_compatible` en los tags). No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. El unico punto de referencia documentado es el propio modelo base Qwen/Qwen3.5-2B, frente al cual el checkpoint mejora +0.23 puntos en indonesio y no cambia en ingles.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card indica explicitamente que es un "research artifact" y remite a los informes del estudio para conocer su alcance.
- Cobertura de datos limitada: el dataset de entrenamiento tiene 388 filas con cobertura 0.388, lo que restringe la generalizacion.
- Mejora marginal: el delta en indonesio es de +0.23 puntos porcentuales, dentro del margen de los intervalos de confianza; no debe asumirse una mejora sustancial.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; en tareas aritmeticas con modelos de 2B es esperable.
- Limitaciones de contexto e idioma: solo se documenta indonesio; el contexto maximo de entrenamiento fue de 3072 tokens y no se especifica la ventana efectiva del modelo base.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B puede tener condiciones propias que deben revisarse.
- Sin evaluacion de tool calling, agentes ni capacidades multimodales; no asumir su funcionamiento en produccion.
- Creado y actualizado en diciembre de 2026; sin senales de mantenimiento posterior.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
