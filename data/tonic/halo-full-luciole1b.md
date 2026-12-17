# Tonic/halo-full-luciole1b

## Resumen

`Tonic/halo-full-luciole1b` es un checkpoint de 1.319.309.312 parametros derivado de `OpenLLM-France/Luciole-1B-Instruct-1.1`, publicado por el usuario Tonic en el marco de la competicion Halo (pista `ft-hf`, espacio de pesos). Su particularidad no es arquitectonica sino metodologica: los 1.282 bloques de pesos del modelo fueron emitidos token a token por un adaptador LoRA escritor de pesos (`Tonic/halo-ws-f-sft-luciole1b`) en modo "stats prompt", a lo largo de 192 shards reanudables, y despues ensamblados en un checkpoint autonomo. Es, segun la model card, el primer modelo materializado integramente de forma no determinista.

La relevancia es experimental: demuestra que un adaptador pequeno puede regenerar el 100 % de los pesos de un modelo de 1B en aproximadamente 12 horas sobre pods de 8x RTX 4090 (coste estimado de 60-90 USD), en lugar de entrenar desde cero. El modelo conserva la forma del ancestro (24 capas x 2048 de dimension oculta, fichero de pesos de 2,639 GB) y la model card reporta mejoras frente al original en perplejidad (1,2224 frente a 1,4418, ratio 0,848) y en MMLU val QA con n=300 y 0-shot (0,183 frente a 0,120).

Se distribuye en formato `safetensors` bajo licencia Apache 2.0, con 154 descargas y 0 likes en el momento de la consulta. No es un modelo pensado para produccion generalista, sino un artefacto de investigacion sobre generacion de pesos y destilacion en espacio de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia de Luciole-1B-Instruct-1.1): 24 capas x 2048 de dimension oculta |
| Parametros totales | 1.319.309.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible en metadatos del Hub; el modelo base es de OpenLLM-France y esta orientado a frances |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 2,6 GB; fichero de pesos de 2,639 GB) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `OpenLLM-France/Luciole-1B-Instruct-1.1`: un transformer decoder-only de 24 capas y 2048 de dimension oculta, con 1.319.309.312 parametros. No se ha modificado la forma del modelo; la model card indica que el tamano del fichero de pesos es identico al del ancestro (2,639 GB).

El proceso de creacion no es un entrenamiento clasico. Se entrenaron dos adaptadores LoRA sobre el modelo base con Halo SFT sobre trayectorias generadas: **W** (kernel-writer), que emite kernels CUDA para primitivas de GPU a partir de pares (prompt, kernel de referencia + benchmark), y **F** (weight-bit-writer), que recibe coordenadas de bloque y estadisticas y emite los bits crudos de un bloque de pesos. En modo stats-prompt la tasa de parseo es cercana al 100 %. Los 1.282 bloques de pesos se generaron en 192 shards reanudables (24 packs x 8 motores sobre pods de 8x RTX 4090), con 4.129.320 emisiones contando reintentos, a unas 62 bloques/s por shard y subida cada 400 bloques con reanudacion por `block_id`. El dataset asociado es `Tonic/halo-full-luciole1b` (6,1 GB). El coste total de materializacion se estima en 60-90 USD a ~0,30 USD/GPU/h.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base instruct (tag `conversational`).
- Razonamiento y respuesta a preguntas de cultura general: la model card reporta MMLU val QA 0-shot con n=300.
- Capacidad de escritura de kernels CUDA por parte del adaptador W asociado (no del checkpoint en si): pass@1 de 1,000 y speedup medio de 3,21x en 24 casos y 6 semillas sobre un benchmark held-out, frente a pass@1 de 0,375 y 0,99x del modelo base.
- Generacion de bits de pesos por parte del adaptador F asociado, con materializacion completa de checkpoints.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles en los metadatos; el modelo base es de origen frances.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion sobre generacion de pesos: reproducir el experimento completo a partir de los shards publicos en `Tonic/halo-full-luciole1b` y comparar la perplejidad y el MMLU del checkpoint materializado frente al ancestro, usando el harness de `daytona_eval_h2h.py`.
- Creacion de variantes de modelo con coste reducido: cargar el adaptador F con `peft` sobre el modelo base y materializar variantes propias mediante el Space EuskalQuant, con un coste estimado de decenas de dolares en GPUs de consumo en lugar de millones por entrenamiento desde cero.
- Estudio de destilacion en espacio de pesos: analizar por que el checkpoint materializado mejora la perplejidad un 15,2 % respecto al ancestro (ratio 0,848) y anade +0,063 en MMLU, y si ese efecto se replica en otros modelos base.
- Generacion de kernels CUDA para primitivas de GPU: usar el adaptador W para producir kernels de softmax, atencion, GELU, layernorm, matmul tiled y reduccion, con validacion en benchmark held-out; el caso softmax_rows alcanza 5,73x de speedup con pass@1 de 1,00.
- Experimentos de conversacion en frances: el checkpoint puede cargarse con `transformers` (`AutoModelForCausalLM` y `AutoTokenizer` con `device_map="auto"`) para probar el comportamiento instruct heredado de Luciole-1B, aunque sin garantias de calidad en produccion.
- Evaluacion de robustez de pipelines de materializacion: comprobar la reanudacion por `block_id`, la tasa de parseo en modo stats-prompt y la integridad de los 1.282 bloques frente a los ficheros del ancestro.
- Docencia y divulgacion sobre espacio de pesos: el Space `Tonic/halo-weightspace` incluye un explicador desplazable y un video conceptual de 18 segundos que puede usarse como material de apoyo.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparados cara a cara con el ancestro `OpenLLM-France/Luciole-1B-Instruct-1.1` bajo el mismo harness:

| Metrica | Materializado | Ancestro | Delta |
|---|---|---|---|
| Perplejidad | 1,2224 | 1,4418 | ratio 0,848 (-15,2 %) |
| MMLU val QA (n=300, 0-shot) | 0,183 | 0,120 | +0,063 |
| Bloques generados | 1.282 escritos (4,13 M emitidos con reintentos) | n/a (pesos entrenados) | 100 % del modelo |
| Tamano del fichero de pesos | 2,639 GB | 2,639 GB | identico |

Rendimiento del adaptador W en generacion de kernels (benchmark held-out, compilado y cronometrado en GPU, 24 casos y 6 semillas):

| Familia de kernel | W: pass@1 / speedup | Modelo base: pass@1 / speedup |
|---|---|---|
| softmax_rows | 1,00 / 5,73x | 0,00 / 6,10x (falla correccion) |
| attention_head | 1,00 / 1,31x | 1,00 / 0,99x |
| gelu_activation | 1,00 / 1,00x | 0,00 / 0,43x (falla correccion) |
| layernorm | 1,00 / 1,00x | 1,00 / 1,00x |
| matmul_tiled | 1,00 / 1,00x | 1,00 / 1,00x |
| sum_reduce_2d | 1,00 / 0,99x | 1,00 / 1,00x |
| Global (24 casos, 6 semillas) | 1,000 / 3,21x medio | 0,375 / 0,99x medio |

Fuentes citadas en la model card: `h2h_full-luciole1b*.json` y `ab-eval-w-fast.json` en los datasets `Tonic/halo-demo-v1` y `Tonic/halo-kernel-mt-data`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 1.319.309.312 parametros, en FP16/BF16 el peso ocupa unos 2,64 GB, por lo que se necesitan aproximadamente 3-4 GB de VRAM contando activaciones y cache KV; en cuantizaciones de 8 bits o 4 bits el requisito baja, pero no se publican ficheros cuantizados.
- GPU recomendadas: el proceso de materializacion se ejecuto en pods de 8x RTX 4090; para inferencia el modelo cabe en GPUs de consumo como RTX 4090, RTX 3090 o RTX 4080.
- Cabe en GPU de consumo: si, con holgura en tarjetas de 8 GB o mas en precision completa y en tarjetas de 4-6 GB si se cuantiza.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM.from_pretrained(..., device_map="auto")` y `AutoTokenizer`; los adaptadores LoRA se cargan con `peft` sobre el modelo base. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible para inferencia del checkpoint. Para la generacion de pesos se reportan unas 62 bloques/s por shard y un total de ~12 h para los 1.282 bloques con 192 shards.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonic/halo-full-luciole1b | 1.319.309.312 | no disponible | PPL 1,2224; MMLU 0,183 (n=300, 0-shot) | apache-2.0 | Hugging Face, 154 descargas |
| OpenLLM-France/Luciole-1B-Instruct-1.1 (ancestro) | ~1,3 B | no disponible | PPL 1,4418; MMLU 0,120 (n=300, 0-shot) | no disponible en la informacion | Hugging Face |
| Tonic/halo-ws-f-sft-luciole1b (adaptador F) | LoRA sobre Luciole-1B | no disponible | genera bloques de pesos; no es un modelo autonomo | no disponible en la informacion | Hugging Face |
| Qwen3-4B (mencionado como base de otro experimento) | ~4 B | no disponible | delta MMLU +0,040 con W+F | no disponible en la informacion | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (modelos de ~1B orientados a frances o a generacion de kernels CUDA); los unicos puntos de comparacion publicados son el ancestro directo y el resultado agregado del experimento sobre Qwen3-4B.

## Limitaciones y advertencias

- Es un artefacto de investigacion, no un modelo validado para produccion: la model card no documenta evaluaciones de seguridad, sesgos ni robustez conversacional.
- Calidad absoluta baja: MMLU val QA 0-shot de 0,183 sobre n=300, muy por debajo de modelos instruct de su tamano; la mejora frente al ancestro (+0,063) no implica un rendimiento util en tareas reales.
- Riesgo de alucinacion: no se han publicado mediciones de factualidad ni de tasas de alucinacion; el modelo base es instruct y puede generar contenido plausible pero incorrecto.
- Longitud de contexto no documentada: se desconoce la ventana efectiva y si la materializacion de pesos preserva el comportamiento en contextos largos.
- Idiomas no declarados en los metadatos del Hub; el modelo base es de origen frances, por lo que el soporte de castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia y condiciones del modelo base `OpenLLM-France/Luciole-1B-Instruct-1.1` no se detallan en la informacion disponible y deben verificarse antes de un uso comercial.
- Proceso no determinista: los pesos se generaron token a token; la reproducibilidad exacta depende de los shards publicos y del harness, no de una semilla unica.
- Las cifras de perplejidad y MMLU provienen del propio autor y del harness del proyecto Halo; no hay replicacion independiente documentada.
- El adaptador W, que produce los kernels CUDA, es un componente separado y no forma parte de este checkpoint; no debe asumirse que el modelo materializado escriba kernels por si mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-full-luciole1b
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-1B-Instruct-1.1
- Adaptador F: https://huggingface.co/Tonic/halo-ws-f-sft-luciole1b
- Dataset del modelo: https://huggingface.co/datasets/Tonic/halo-full-luciole1b
- Dataset de evaluacion: https://huggingface.co/datasets/Tonic/halo-demo-v1
- Dataset de kernels: https://huggingface.co/datasets/Tonic/halo-kernel-mt-data
- Space EuskalQuant: https://huggingface.co/spaces/Tonic/euskalquant
- Space explicador: https://huggingface.co/spaces/Tonic/halo-weightspace
- Coleccion EuskalQuant: https://huggingface.co/collections/Tonic/euskalquant-halo-weight-space-assets
- Codigo del proyecto: https://github.com/Josephrp/halo-1/tree/submission
- Explicacion narrativa: https://github.com/Josephrp/halo-1/tree/submission/EXPLAINER.md
- Grafico de perplejidad: https://huggingface.co/datasets/Tonic/halo-demo-v1/resolve/main/charts/ppl_comparison.png
- Grafico de delta MMLU: https://huggingface.co/datasets/Tonic/halo-demo-v1/resolve/main/charts/mmlu_delta.png
