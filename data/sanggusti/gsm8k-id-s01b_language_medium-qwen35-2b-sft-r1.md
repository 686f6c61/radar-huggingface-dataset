# sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r1

## Resumen

El modelo `sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r1` es un checkpoint de ajuste fino con LoRA sobre `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti como parte de un estudio de ajuste de preferencias nativo (serie `s01b_language_medium`). El objetivo concreto es mejorar el rendimiento en razonamiento aritmetico en indonesio (`id`) sobre el conjunto de datos GSM8K traducido, manteniendo al mismo tiempo el rendimiento en ingles como prueba de control frente al olvido catastrofico.

El entrenamiento se realizo con la tecnica RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre LoRA, usando el conjunto `sanggusti/gsm8k-id-rft` (807 filas tras el filtrado) durante 3 epocas, con rango LoRA 16 y alpha 32 aplicado a todos los modulos lineales. El checkpoint es un artefacto de investigacion: su interes practico radica en que demuestra que un ajuste fino ligero sobre un modelo base de 2B puede ganar mas de 2 puntos porcentuales en exactitud en indonesio nativo (0,683 frente a 0,662 del base) sin degradar el ingles (0,793 frente a 0,791), a costa de una caida severa en lenguas indigenas relacionadas (javanes, minang, sundanés).

La relevancia actual es doble: por un lado, ilustra una metodologia reproducible de ajuste en idiomas de bajos recursos con cuantificacion del transfer entre lenguas del mismo bloque geografico; por otro, sirve como referencia negativa contra la sobreestimacion de la transferencia positiva entre lenguas hermanas, un punto habitual en la evaluacion de modelos multilingues pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3.5-2B (arquitectura base tipo transformer segun tag `qwen3_5_text`) |
| Parametros totales | No disponible (recuento sin verificar; no se debe inferir del tamano del repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los artefactos publicados son safetensors; no se listan variantes GGUF) |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; ingles y javanés, minang y sundanés evaluados como regresion/pivot |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA entrenado sobre `Qwen/Qwen3.5-2B`, con configuracion de rango 16, alpha 32, dropout 0,05 y `target_modules` cubriendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, asi como modulos lineales especificos `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a` y `out_proj` (nombres caracteristicos de capas de atencion/estado de la arquitectura base Qwen3.5). El ajuste se aplico con `train_on_inputs=True`, scheduler coseno (`scheduler_num_cycles` 0,5), `warmup_ratio` 0,03, `weight_decay` 0,0, `max_grad_norm` 1,0, `lr` 0,0002, batch 4 y 3 epocas; la semilla registrada es 11.

El conjunto de datos es `sanggusti/gsm8k-id-rft` (revision `d5054faddb3ab733e15efc48a6542b4ed86cec1a`), con 807 filas y cobertura 0,807. El metodo es RFT-SFT, es decir, rechazo de muestras antes del ajuste supervisado, sin evidencia de una fase de RL aparte. No se documenta composicion detallada del dataset, tokens totales vistos ni tecnicas adicionales de decodificacion especulativa o atencion lineal; la model card remite a una unica frase de limitaciones ("artefacto de investigacion") y a informes de estudio que no se incluyen en la informacion disponible.

## Capacidades

- Generacion de texto auto-regresiva en indonesio, heredando las capacidades conversacionales del `Qwen/Qwen3.5-2B` base.
- Razonamiento aritmetico multi-paso orientado a problemas de tipo GSM8K, con cadenas de razonamiento producidas en indonesio.
- Capacidad conversacional (tag `conversational`) y de ajuste a formato de instrucciones.
- Evaluacion de respuesta numerica mediante el scorer `numeric_match_locale` a temperatura 0,0 y max 2048 tokens.
- Razonamiento en ingles preservado como efecto colateral del ajuste (test de regresion, no de objetivo).
- Transferencia parcial y asimetrica a lenguas indigenas de Indonesia (javanes, minang, sundanés), en calidad de pivot.
- No se documentan capacidades de tool calling, function calling, uso de agentes, ni modalidades de vision o audio en la model card.

## Casos de uso

- **Investigacion sobre transferencia entre lenguas de bajos recursos**: el modelo permite replicar experiments de RFT-SFT en indonesio y medir el impacto sobre javanes, minang y sundanés, usando los splits publicados (`sanggusti/gsm8k-id`, `sanggusti/gsm8k-jv`, `sanggusti/gsm8k-min`, `sanggusti/gsm8k-su`).
- **Evaluacion de olvido catastrofico**: sirve como base para protocolos de control con el split ingles (`sanggusti/gsm8k-en@675872dd`), donde se observa un cambio de +0,23 puntos frente al base, validando la hipotesis de no-regresion.
- **Prototipado de tutores aritmeticos en indonesio**: el modelo puede usarse en demos de resolucion guiada de problemas de aritmetica basica en indonesio para estudiantes, aunque la exactitud del 68,3 % impone un filtro de revision humana.
- **Ablation de hiperparametros LoRA**: la configuracion publicada (r=16, alpha=32, modulo completo lineal con `in_proj_*`) permite reproducir y comparar variantes con otros checkpoints de la misma serie `s01b_language_medium`.
- **Benchmark de consistencia de formato de respuesta**: la fijacion de temperatura 0,0 y max 2048 tokens con scorer `numeric_match_locale` permite usar el modelo como referencia determinista para tests de pipelines de evaluacion.
- **Analisis de deriva lexica por idioma**: comparando `id` con `id (pro1)` (delta +5,31 frente a +2,12) se puede estudiar la sensibilidad al re-instanciamiento de prompts y a la variabilidad de conjuntos de evaluacion en idiomas de bajos recursos.

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles (control de olvido) | 0,7930 [0,770; 0,814] | 1319 | 0,7908 | +0,23 |
| id | Nativo (entrenamiento y evaluacion coinciden) | 0,6831 [0,657; 0,708] | 1319 | 0,6619 | +2,12 |
| id (pro1) | Nativo en la reinstanciacion pro1 | 0,6626 [0,637; 0,688] | 1319 | 0,6096 | +5,31 |
| jv | Pivot indonesio (entrenado en `id`) | 0,2980 [0,274; 0,323] | 1319 | 0,2350 | +6,29 |
| min | Pivot indonesio (entrenado en `id`) | 0,3093 [0,285; 0,335] | 1319 | 0,2775 | +3,18 |
| su | Pivot indonesio (entrenado en `id`) | 0,3017 [0,278; 0,327] | 1319 | 0,2441 | +5,76 |

Los intervalos son de Wilson al 95 %. El scorer es `numeric_match_locale` a temperatura 0,0 con max 2048 tokens. La referencia base es el modelo base fijado en el mismo split.

## Requisitos de hardware

- VRAM estimada: no determinable con fiabilidad a partir de la informacion disponible, ya que el recuento de parametros figura como "sin verificar" y no se debe inferir del tamano del repositorio (3,9 GB). Lo unico verificable es la arquitectura: adaptador LoRA sobre Qwen3.5-2B.
- Para referencia, un modelo de ~2B en fp16 típicamente requiere del orden de 4-6 GB de VRAM en inferencia; en int8 cae a unos 2-4 GB. Esta cifra es orientativa y no esta confirmada en la ficha del modelo.
- GPU recomendadas: no se especifican en la informacion proporcionada. Como modelo de 2B con adaptador LoRA, el despacho razonable estaria al alcance de GPUs de consumo como RTX 3060 o superiores, pero no hay confirmacion.
- Opciones de despliegue: transformers (libreria declarada), compatible con endpoints (tag `endpoints_compatible`). No se declara soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Este checkout (Qwen3.5-2B + LoRA RFT-SFT id) | Qwen/Qwen3.5-2B (base) | Otros checkpoints serie `s01b_language_medium` |
|---|---|---|---|
| Parametros totales | No disponible | No disponible en la informacion | No disponible |
| Longitud de contexto | No disponible | No disponible | No disponible |
| Exactitud en `id` | 0,6831 | 0,6619 | No disponible |
| Exactitud en `en` | 0,7930 | 0,7908 | No disponible |
| Licencia | MIT | No especificada en esta ficha | No disponible |

Comparativa con modelos similares: no disponible (no se aportan datos de modelos alternativos fuera de la referencia base).

## Limitaciones y advertencias

- **Artefacto de investigacion declarado por el autor**: la propia model card indica "Research artifact; see the study reports for scope". No esta pensado como modelo de produccion.
- **Exactitud insuficiente para uso autonomo en `id`**: 68,31 % en GSM8K en indonesio, con intervalo de Wilson [65,7; 70,8], lo que deja aproximadamente un tercio de los problemas sin resolver.
- **Transferencia debil a lenguas indigenas**: las exactitudes en javanes (29,80 %), minang (30,93 %) y sundanés (30,17 %) estan muy por debajo de la del indonesio, pese a mostrar deltas positivos frente al base. No son aptas para uso directo.
- **Alucinacion**: sin datos de evaluacion de fidelidad en el prompt ni de tasa de alucinacion; se recomienda verificar respuestas numericas en cualquier aplicacion.
- **Sesgos**: no se documentan analisis de sesgo ni de toxicidad.
- **Idioma y contexto**: no se documenta longitud de contexto; solo consta el tag `qwen3_5_text` y un maximo de 2048 tokens en decodificacion de evaluacion.
- **Licencia**: MIT en el adaptador; las condiciones de la licencia del modelo base (`Qwen/Qwen3.5-2B`) deben comprobarse antes de uso comercial.
- **Caveat operativo**: no se documentan requisitos de hardware verificados, ni compatibilidad con motores de inferencia como vLLM o llama.cpp. El tamano del repositorio (3,9 GB) no debe usarse para inferir el tamano de pesos cuantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft (revision `d5054faddb3ab733e15efc48a6542b4ed86cec1a`)
- Dataset de evaluacion `id`: https://huggingface.co/datasets/sanggusti/gsm8k-id (revision `4123fdb5`)
- Dataset de evaluacion `en`: https://huggingface.co/datasets/sanggusti/gsm8k-en (revision `675872dd`)
- Dataset de evaluacion `id (pro1)`: https://huggingface.co/datasets/sanggusti/gsm8k-id-pro1 (revision `a7e7dae6`)
- Dataset de evaluacion `jv`: https://huggingface.co/datasets/sanggusti/gsm8k-jv (revision `2b92d78b`)
- Dataset de evaluacion `min`: https://huggingface.co/datasets/sanggusti/gsm8k-min (revision `d468efb6`)
- Dataset de evaluacion `su`: https://huggingface.co/datasets/sanggusti/gsm8k-su (revision `f1708e79`)
