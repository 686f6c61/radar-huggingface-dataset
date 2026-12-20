# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r6

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r6` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino con preferencias nativas (`s01c_language_medium`) orientado a mejora del razonamiento matematico en indonesio sobre el conjunto de datos `sanggusti/gsm8k-id-rft-pairs`.

El modelo se distribuye como adaptador LoRA (rango 16, alpha 32, modulos lineales completos) entrenado durante 3 epocas con una tasa de aprendizaje de 5e-6 y longitud maxima de 3072 tokens. Su relevancia es acotada: se trata de un artefacto de investigacion con 71 descargas y 0 likes, pensado para validar metodologias de preference tuning en idiomas de bajos recursos, no como un modelo listo para produccion.

La evaluacion publicada muestra mejoras moderadas sobre el modelo base tanto en indonesio (+2,20 puntos de exactitud numerica) como en ingles (+1,67 puntos), lo que sugiere que el ajuste no degrada significativamente el rendimiento en ingles pese a entrenar solo con datos en indonesio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 text, segun tag `qwen3_5_text`) |
| Parametros totales | No disponible (el modelo base es Qwen3.5-2B; el recuento de parametros del adaptador no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 3072 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (`id`); el modelo card declara `language: [id]` |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA aplicado sobre `Qwen/Qwen3.5-2B`. Segun los hiperparametros publicados, el adaptador usa rango 16, alpha 32, dropout 0,05 y entrena todos los modulos lineales (`gate_proj`, `up_proj`, `down_proj`, `q_proj`, `k_proj`, `v_proj`, `o_proj`, `out_proj` y las proyecciones `in_proj_*` del bloque de atencion). El entrenamiento emplea DPO con perdida sigmoide (`beta = 0,1`), batch efectivo de 16 (batch 4 x acumulacion 4), 3 epocas, scheduler coseno con warmup del 3 % y `max_grad_norm = 1,0`.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-id-rft-pairs` (revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`), con 388 filas y cobertura de 0,388. El ajuste se realizo con `train_on_inputs = True` y modo de truncado `keep_end`, lo que preserva el final de las secuencias durante el recorte. La semilla utilizada fue 66. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional en indonesio, con soporte de plantilla de chat (`conversational`).
- Razonamiento matematico de tipo GSM8K: el modelo esta especificamente ajustado para resolver problemas aritmeticos de varios pasos en indonesio.
- Capacidad de respuesta en ingles: la evaluacion de regresion en ingles muestra que conserva (e incluso mejora ligeramente) su rendimiento en tareas matematicas en ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a indonesio e ingles segun la evaluacion publicada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en preference tuning para idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible en estudios sobre DPO sigmoide aplicado a indonesio, con semilla e hiperparametros documentados.
- Evaluacion de tecnicas de ajuste LoRA sobre modelos pequenos: permite medir el efecto de un adaptador de rango 16 sobre un modelo de 2B en tareas de razonamiento matematico.
- Generacion de soluciones paso a paso a problemas aritmeticos en indonesio: util para construir datasets sinteticos de razonamiento matematico en indonesio a partir de problemas GSM8K traducidos.
- Prototipado de tutores matematicos en indonesio: el modelo puede servir como base para experimentos de asistencia educativa en indonesio, siempre con validacion humana dado su caracter de investigacion.
- Benchmark de regresion multilingue: su evaluacion emparejada en ingles e indonesio permite estudiar el olvido catastrofico al ajustar sobre un solo idioma.
- Base para estudios comparativos de funciones de perdida DPO: el checkpoint corresponde a la variante sigmoide, lo que permite compararlo con otras variantes del mismo estudio (lineage documentado en `docs/experiments.md`).

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura de decodificacion 0,0, maximo 2048 tokens e intervalos de confianza Wilson al 95 %. La referencia base es el modelo base evaluado sobre el mismo split.

| Eval | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8074 [0,785; 0,828] | 1319 | 0,7908 | +1,67 |
| id | Checkpoint DPO-sigmoide nativo | 0,6839 [0,658; 0,708] | 1319 | 0,6619 | +2,20 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base es Qwen3.5-2B y el repositorio ocupa 3,9 GB, pero el recuento de parametros no esta verificado y no se debe inferir tamano de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base y de la cuantizacion elegida.
- Opciones de despliegue: la model card indica `transformers` como libreria y `endpoints_compatible`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r6 | No disponible (base Qwen3.5-2B) | 3072 | MIT | Hugging Face, 71 descargas |
| Qwen/Qwen3.5-2B (modelo base) | 2B (segun nombre) | No disponible | No disponible en esta ficha | Hugging Face |
| Otras variantes del estudio s01c_language_medium | No disponible | 3072 | MIT (segun configuracion del estudio) | No disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada para realizar una comparativa cuantitativa.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como `Research artifact` y remite a los informes del estudio para conocer su alcance.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; al ser un modelo de 2B ajustado para aritmetica, no hay garantia de correccion en problemas fuera de la distribucion GSM8K.
- Limitaciones de contexto o idioma: ventana de 3072 tokens durante el entrenamiento; el idioma principal es indonesio, con regresion evaluada en ingles.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el modelo base Qwen3.5-2B puede tener sus propias condiciones que deben verificarse antes de uso productivo.
- Caveats para produccion: cobertura de datos baja (0,388 sobre 388 filas), sin evaluaciones de seguridad, sin datos de latencia ni de despliegue en servidores de inferencia; no apto para produccion sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion en indonesio: `sanggusti/gsm8k-id@4123fdb5`
- Dataset de evaluacion en ingles: `sanggusti/gsm8k-en@7b1298ef`
