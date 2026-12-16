# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r1

## Resumen

Checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti dentro de un estudio de ajuste de preferencias nativo denominado s01c_language_medium. El entrenamiento se ha realizado en indonesio (codigo de idioma `id`) con LoRA sobre todos los modulos lineales, usando el conjunto de datos sanggusti/gsm8k-id-rft-pairs (388 filas) y semilla 11.

El objetivo del checkpoint es mejorar el razonamiento aritmetico en indonesio (tarea GSM8K traducida) sin degradar el rendimiento en ingles. Segun la evaluacion del autor, el modelo alcanza 0,6876 de exactitud en indonesio (frente a 0,6619 del modelo base, +2,58 puntos) y 0,7991 en ingles (frente a 0,7908 del base, +0,83 puntos), medido con el scorer `numeric_match_locale` a temperatura 0,0.

Se trata de un artefacto de investigacion de bajo perfil (68 descargas, 0 likes) orientado a estudiar tecnicas de preference tuning en lenguas de bajos recursos. El repositorio ocupa 3,9 GB y se distribuye en formato safetensors para la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; el nombre del checkpoint indica base Qwen/Qwen3.5-2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso `max_length` de 3072 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | Indonesio (`id`) segun la model card; capacidad multilingue heredada del base no detallada |
| Licencia | MIT (segun frontmatter de la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B y se ajusta mediante DPO (Direct Preference Optimization) con perdida sigmoide. El entrenamiento emplea LoRA con rango 16, alpha 32, dropout 0,05 y modulos objetivo que cubren todas las proyecciones lineales del transformer (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones internas `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`). El hiperparametro beta de DPO es 0,1.

Los datos de entrenamiento provienen de sanggusti/gsm8k-id-rft-pairs (revision 8452b953), con 388 filas y cobertura 0,388. Se entrenaron 3 epocas con batch efectivo de 16 (batch_size 4, gradient_accumulation_steps 4, per_device_batch_size 1), learning rate 5e-06, scheduler coseno con warmup del 3 %, `max_grad_norm` 1,0, weight_decay 0,0 y `train_on_inputs` activado. La truncacion usa `keep_end` con longitud maxima de 3072 tokens.

## Capacidades

- Generacion de texto y razonamiento aritmetico en indonesio, orientado a problemas de tipo GSM8K.
- Razonamiento matematico de varios pasos (herencia del base Qwen3.5-2B).
- Capacidad multilingue parcial: el ajuste se centra en indonesio, con evaluacion de regresion en ingles.
- No se documenta soporte de tool calling, function calling ni modo thinking en la informacion disponible.
- No se documenta soporte de vision, audio ni agentes multi-paso.
- No se documentan capacidades de generacion de codigo especificas del checkpoint.

## Casos de uso

- Evaluacion de tecnicas de preference tuning en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion en estudios sobre DPO sigmoide aplicado a indonesio, con metricas de exactitud y deltas frente al base ya publicadas.
- Razonamiento aritmetico en indonesio: resolucion de problemas verbales de matematicas (estilo GSM8K) en entornos educativos o de investigacion, aprovechando la mejora de +2,58 puntos sobre el base.
- Linea base para experimentos de ajuste: util como referencia reproducible (semilla 11, hiperparametros documentados) en comparaciones de metodos de alineacion.
- Analisis de regresion multilingue: permite medir si el ajuste en indonesio degrada el rendimiento en ingles, con datos de evaluacion publicados para ambos idiomas.
- Prototipado de pipelines de evaluacion: el scorer `numeric_match_locale` y los conjuntos de evaluacion fijados por revision permiten reproducir la comparativa checkpoint frente a base.
- Investigacion sobre LoRA en modelos de 2B: los modulos objetivo y la configuracion LoRA documentados sirven de plantilla para replicar el ajuste en otros idiomas o dominios.

## Benchmarks y rendimiento

Evaluacion del autor con el scorer `numeric_match_locale`, temperatura de decodificacion 0,0, maximo de 2048 tokens e intervalos de confianza Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split; delta en puntos de exactitud.

| Evaluacion | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,7991 [0,777; 0,820] | 1319 | 0,7908 | +0,83 | sanggusti/gsm8k-en@7b1298ef |
| id | Checkpoint DPO-sigmoide nativo | 0,6876 [0,662; 0,712] | 1319 | 0,6619 | +2,58 | sanggusti/gsm8k-id@4123fdb5 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el recuento de parametros no esta confirmado y el autor advierte de no inferir tamano de pesos ni VRAM a partir de el. El nombre del checkpoint apunta a un base de 2B, pero no se ofrece cifra oficial.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: libreria transformers (unica indicada en la model card); no se publican variantes GGUF, ni configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r1 | No disponible (base 2B) | No disponible | 0,6876 (id), 0,7991 (en) | MIT | Hugging Face (68 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre) | No disponible | 0,6619 (id), 0,7908 (en) | No disponible en esta ficha | Hugging Face |
| Otros checkpoints del estudio s01c_language_medium | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance.
- Sesgos conocidos: no documentados; al estar ajustado sobre un conjunto pequeno (388 filas) de GSM8K en indonesio, el sesgo de dominio es probable pero no se cuantifica.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la evaluacion se limita a coincidencia numerica exacta.
- Limitaciones de contexto e idioma: el ajuste se centra en indonesio con regresion en ingles; el comportamiento en otros idiomas no esta medido.
- Restricciones de licencia: la model card declara MIT, pero la ficha de Hugging Face no muestra licencia; conviene verificar antes de uso comercial.
- Caveat de produccion: no hay datos de cuantizacion, latencia, throughput ni despliegue en servidores de inferencia; el checkpoint no esta pensado para produccion.
- El recuento de parametros no esta verificado y no debe usarse para estimar VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Conjunto de evaluacion en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Conjunto de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
