# wcs2024/smt-sp-safemid-adamw-step27500

## Resumen

`wcs2024/smt-sp-safemid-adamw-step27500` es un checkpoint intermedio de un entrenamiento de mid-training sobre la arquitectura SmolLM2 de 1,7B parámetros, desarrollado por el usuario `wcs2024` a partir de `locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B`. El modelo corresponde al paso 27.500 de 28.610 de un run de mid-training con mezcla de datos que incluye un 33,3% de datos de seguridad (safeweb, moral-education, refuseweb), orientado a investigación sobre el efecto de la fase de mid-training en modelos pequeños.

Es un modelo base sin post-entrenamiento ni ajuste por instrucciones: predice el siguiente token y no funciona como asistente conversacional. Su relevancia es metodológica: se publica como punto de partida para experimentos que reemplacen o modifiquen la parte final del mid-training (pasos 27.500 a 28.610), con la reproducibilidad del orden de secuencias documentada mediante `mid_data_stream.py` y `mid_run_state.json`.

El checkpoint contiene 1.812.039.680 parámetros en `bf16` (exportación de pesos `fp32` de entrenamiento, sin estado del optimizador), ocupa 3,6 GB en el repositorio del Hub y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia SmolLM2 (Llama) |
| Parametros totales | 1.812.039.680 (1,7B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (longitud de secuencia usada en el entrenamiento) |
| Tipos de cuantizacion | no disponibles en el repositorio (pesos exportados en bf16; conversión a GGUF/8-bit/4-bit no documentada) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de 1,7B parámetros con tokenizador de la familia SmolLM2, cargable con `transformers` (`AutoModelForCausalLM`). El run parte de `locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B` y ejecuta 28.610 pasos de optimización; este checkpoint se encuentra tras 27.500 pasos, equivalentes a 57,67B de 60B tokens, con 1.110 pasos pendientes. Cada paso de optimizador consume un lote de 1.024 secuencias de 2.048 tokens.

El optimizador es AdamW con betas (0,9, 0,95), eps 1e-8, weight decay 0,01 en matrices y 0 en el resto de parámetros, recorte de gradiente 1,0, pesos en fp32 con autocast bf16. El learning rate sigue un warmup lineal de 0 a 3,5e-4 durante 500 pasos y después un decaimiento lineal según `lr(t) = 3.5e-4 * (28610 - t) / 28110`, situándose en 1,3821e-05 en el paso 27.500. La pérdida de entrenamiento registrada en ese paso es 1,108.

La mezcla de datos es un 66,7% general (fineweb-edu-dedup, finemath-3plus, finemath-4plus, cosmopedia-v2, dolmino-math, dolmino-flan, dolmino-stackexchange, dolmino-wiki, dolmino-pes2o) y un 33,3% de seguridad (safeweb 16,8%, moral-education 9,8%, refuseweb 6,6%). El orden de las secuencias es una función pura de `(data_seed, mix, global sequence index)` y de los ficheros tokenizados; los datos (12 fuentes, 5.623 ficheros, 251 GB de `.bin` uint16) no están en el repositorio. El checkpoint ha consumido los índices globales por debajo de 28.160.000, por lo que una continuación que siga el run original arranca en el índice 28.160.000. No se documenta RLHF, DPO ni ninguna fase de post-entrenamiento.

## Capacidades

- Predicción de siguiente token (generación de texto por continuación de una secuencia de entrada).
- Capacidades de razonamiento, código o matemáticas: no evaluadas en la información disponible; el modelo incorpora datos de fineweb-edu y dolmino-math/flan/stackexchange en la mezcla, sin resultados publicados que lo confirmen.
- Soporte de tool calling / function calling: no disponible (modelo base sin ajuste de instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo base).
- Capacidades multilingües: no disponibles; los idiomas no se declaran en la ficha.
- Capacidad especial: relación explícita de punto de partida para experimentos de modificación de la última parte del mid-training, con código reproducible de orden de datos (`mid_data_stream.py`) y estado del run (`mid_run_state.json`).

## Casos de uso

- Investigación sobre el efecto de la fase de mid-training: partir de este checkpoint para variar la mezcla de datos, el learning rate o la duración de los últimos 1.110 pasos y comparar contra el run original hasta el paso 28.610.
- Experimentos de ablación de datos de seguridad: sustituir o eliminar las fuentes safeweb, moral-education y refuseweb en los últimos tramos y medir el efecto sobre la pérdida y sobre el comportamiento de continuación tóxico.
- Reproducibilidad del orden de secuencias: usar `mid_data_stream.py` con `data_seed=0` y la mezcla `MIX_SAFE_MID` para verificar el tramo de datos consumido hasta el índice 28.160.000 antes de continuar el entrenamiento.
- Estudio de técnicas de optimización: comparar AdamW frente a otras variantes del optimizador en la cola del run, manteniendo constante el checkpoint de partida y el tramo de datos restante.
- Análisis de curvas de pérdida en modelos de 1,7B: usar la pérdida registrada (1,108 en el paso 27.500) como referencia para validar implementaciones de entrenamiento o cambios en el pipeline de datos.
- Pruebas de inferencia y conversión de formato: validar la carga con `transformers` en bf16 y la conversión a otros formatos antes de aplicar post-entrenamiento, como comprobación técnica del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,6 GB solo de pesos, más overhead de activaciones y atención para contexto de 2.048 tokens; en la práctica entre 4 y 6 GB según implementación y longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, así como en A100, H100 o L4 para trabajos de entrenamiento o lotes grandes.
- Opciones de despliegue: `transformers` (documentado en la model card con `torch_dtype="bfloat16"`); vLLM, llama.cpp, Ollama y TGI son plausibles por la familia Llama/SmolLM2, pero no están documentados en el repositorio.
- Latencia y throughput estimados: no disponibles.
- Nota para continuación de entrenamiento: el estado del optimizador no se incluye en el repositorio, y la continuación desde esta exportación en bf16 arranca con momentos de optimizador nuevos y pesos redondeados, por lo que no reproduce bit a bit el run original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Post-entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wcs2024/smt-sp-safemid-adamw-step27500 | 1,7B | 2.048 tokens | No (checkpoint intermedio) | Apache 2.0 | Hugging Face |
| locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B | 1,7B | no disponible | No (modelo de partida del run) | no disponible | Hugging Face |
| wcs2024/smt-sp-safemid-adamw (paso 28.610) | 1,7B | no disponible | No (fin del run de mid-training) | no disponible | Hugging Face |

Los tres comparten arquitectura SmolLM2 de 1,7B; la diferencia entre este checkpoint y el final del run es de 1.110 pasos de optimizador. No hay datos de rendimiento comparados en la información disponible.

## Limitaciones y advertencias

- Es un modelo base sin post-entrenamiento de seguridad: ante un prompt como completador de texto continuará contenido dañino y no es apto para despliegue ni para uso como asistente.
- Riesgo de alucinación no cuantificado; no hay evaluaciones publicadas.
- Idiomas soportados no declarados en la ficha.
- Contexto limitado a 2.048 tokens en el entrenamiento; no se documenta extensión de contexto.
- No reproduce bit a bit el run original si se continúa desde esta exportación en bf16: conviene comparar contra una continuación simple desde este mismo checkpoint, no solo contra el modelo publicado del paso 28.610.
- Los ficheros de datos de entrenamiento no están en el repositorio; la reproducción del orden de secuencias exige los mismos `.bin` tokenizados (12 fuentes, 5.623 ficheros, 251 GB).
- Licencia Apache 2.0: permite uso comercial según los términos de la licencia, aunque el modelo no está destinado a producción tal como se distribuye.
- No se incluye el estado del optimizador en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/wcs2024/smt-sp-safemid-adamw-step27500
- Modelo final del run: https://huggingface.co/wcs2024/smt-sp-safemid-adamw
- Modelo base del run: https://huggingface.co/locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B
