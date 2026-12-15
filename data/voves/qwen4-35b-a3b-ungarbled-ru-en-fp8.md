# voves/Qwen4-35B-A3B-Ungarbled-RU-EN-FP8

## Resumen

Qwen4-35B-A3B-Ungarbled-RU-EN-FP8 es una variante modificada del modelo Qwen4-35B-A3B-FP8 de Alibaba Cloud, publicada por el usuario voves en Hugging Face. No se trata de un reentrenamiento ni de un fine-tuning: es una edicion determinista de pesos que modifica unicamente la matriz de desembebido (`lm_head.weight`, 59.122 filas de 248.320) para eliminar la fuga de caracteres CJK (chino, japones) en respuestas generadas en ruso e ingles. El modelo base documenta un problema comunitario por el cual entre el 4 % y el 11 % de las respuestas en aleman, el 24-31/60 en ruso y el 20-32 % en griego contenian caracteres Han insertados de forma espuria.

La arquitectura es un transformer MoE (mezcla de expertos) con 56.823.261.843 parametros totales segun los metadatos del Hub, cuantizado en FP8, con soporte multimodal image-text-to-text y licencia Apache 2.0. El repositorio ocupa 60,2 GB y esta orientado a despliegues locales centrados en ruso e ingles donde la aparicion de caracteres chinos en las respuestas resulta inaceptable. La modificacion reduce las respuestas contaminadas con CJK de 230 a 3 (una reduccion del 99,95 % en caracteres) sin degradacion medible en los benchmarks evaluados.

Su relevancia actual reside en que ofrece una solucion practica y verificada a un defecto de generacion del modelo base que persiste con decodificacion greedy, temperaturas bajas, system prompts y cualquier configuracion de muestreo, y que no se corrige con ajustes de inferencia convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (checkpoint base y derivado) |
| Idiomas soportados | Ruso (ru), ingles (en); generacion en chino y japones deshabilitada por diseno; coreano (Hangul) sin modificar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal (pipeline `image-text-to-text`) con 56.823 millones de parametros totales y cuantizacion FP8. No se ha realizado ningun entrenamiento adicional: la modificacion consiste en una edicion determinista de pesos sobre la matriz de desembebido del modelo base Qwen/Qwen4-35B-A3B-FP8. Concretamente, se han modificado 59.122 filas de 248.320 de `lm_head.weight` mediante escalado de filas, lo que equivale en el espacio de pesos a la recomendacion en tiempo de ejecucion de restar 100 a los logits de los tokens chinos. Todos los demas pesos son identicos byte a byte al checkpoint FP8 original, segun verificacion del autor.

El unico archivo no de pesos que difiere del repositorio original es `generation_config.json`, que incluye un preset de muestreo mas frio (`temperature=0.7`, `top_p=0.8`, `top_k=20`) en lugar del preset original (`temperature=1.0`, `top_p=0.95`). La arquitectura, las configuraciones del modelo, el tokenizador y la cuantizacion no se han modificado.

## Capacidades

- Generacion de texto y razonamiento en ruso e ingles.
- Capacidades multimodales image-text-to-text (entrada de imagen y texto).
- Generacion de codigo (evaluada con HumanEval) y matematicas (GSM8K, MATH-500, MGSM-RU).
- Razonamiento de opcion multiple (MMLU-Pro, ruMMLU-pro).
- Eliminacion de la fuga de caracteres CJK en respuestas en ruso e ingles: reduccion del 99,95 % en caracteres CJK y de 230 a 3 respuestas contaminadas en un conjunto de regresion de aproximadamente 25.000 pares.
- Generacion en coreano (Hangul) intacta.
- Generacion en chino y japones deshabilitada por diseno.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues adicionales fuera de ru/en: no disponible.

## Casos de uso

- Atencion al cliente automatizada en ruso: el modelo gestiona conversaciones multi-turno sin riesgo de insertar caracteres chinos en las respuestas, un defecto que en el modelo base afectaba al 24-31 % de las respuestas rusas y que resultaria inaceptable en comunicaciones con clientes.
- Generacion de documentacion tecnica en ruso e ingles: la reduccion de 12.713 a 7 caracteres CJK en un conjunto de ~25.000 pares garantiza salidas limpias en manuales, articulos y documentacion de producto, donde una palabra china intercalada rompe la profesionalidad del texto.
- Traduccion y localizacion RU/EN: el modelo base insertaba palabras chinas en traducciones; esta variante elimina ese defecto, lo que permite usarlo en pipelines de localizacion sin postprocesado de limpieza.
- Evaluacion academica y benchmarking en ruso: en ruMMLU-pro, 222 respuestas del modelo original estaban contaminadas con CJK (12.683 caracteres), lo que penalizaba su precision; la variante corrige ese sesgo y mejora la puntuacion de 47,60 a 48,42.
- Asistentes de codigo en entornos rusohablantes: con HumanEval en 83,54 y sin degradacion respecto al original (81,71), el modelo es adecuado para autocompletado y generacion de codigo en equipos que trabajan en ruso, evitando identificadores o comentarios con caracteres chinos.
- Despliegue local en FP8 con vLLM, SGLang o transformers: al mantener arquitectura, configuracion y tokenizador identicos al original, basta con apuntar `model_id` a este repositorio para sustituir el modelo base en despliegues existentes.
- Procesamiento de imagenes con texto en ruso e ingles: el pipeline image-text-to-text permite tareas de descripcion o extraccion de informacion de imagenes en entornos RU/EN sin contaminacion CJK.

## Benchmarks y rendimiento

Datos de la model card del autor (decodificacion greedy, pares emparejados, endpoints OpenAI-compatibles, intervalos de confianza Wilson al 95 % y McNemar exacto):

| Benchmark | Idioma | n (de dataset) | Stock | Ungarbled | Delta (pp) | McNemar p | Veredicto |
|---|---|---:|---:|---:|---:|---:|---|
| HumanEval | EN | 164/164 | 81,71 | 83,54 | +1,83 | 0,55 | no significativo |
| GSM8K | EN | 1319/1319 | 96,82 | 96,51 | -0,30 | 0,60 | no significativo |
| MATH-500 | EN | 500/500 | 78,40 | 81,80 | +3,40 | 0,019 | favorece a Ungarbled (probable varianza de decodificacion) |
| MMLU-Pro | EN | 9102/12032 | 48,01 | 48,34 | +0,33 | 0,41 | no significativo |
| ruMMLU-pro | RU | 11512/11986 | 47,60 | 48,42 | +0,82 | 0,038 | favorece a Ungarbled (efecto real de la correccion) |
| MGSM-RU | RU | 250/250 | 94,00 | 94,80 | +0,80 | 0,63 | no significativo |

Contador de CJK en el conjunto de regresion (respuestas greedy, 6 benchmarks, ~25.000 pares):

| Metrica | Stock | Ungarbled |
|---|---:|---:|
| Respuestas con al menos 1 caracter CJK | 230 | 3 |
| Total de caracteres CJK en todas las respuestas | 12.713 | 7 |

Reduccion de -99,95 % en caracteres. Sonda de dominio (30 prompts rusos de estilo oficinesco, mismos prompts en ambos modelos):

| Muestreo | Stock | Ungarbled |
|---|---:|---:|
| Preset por defecto (T=1.0, top_p=0.95, pp=0) | 5/30 (16,7 %) | 0/30 (0,0 %) |
| Preset frio (T=0.7, top_p=0.8, pp=0) | 4/30 (13,3 %) | 0/30 (0,0 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 60,2 GB en FP8; se necesita al menos esa cantidad de memoria en GPU para cargar el checkpoint completo, mas overhead de activaciones y contexto.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano en FP8 (60,2 GB) se requiere hardware con al menos 80 GB de VRAM (A100 80 GB, H100, H200) o configuraciones multi-GPU.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; con 60,2 GB en FP8 no cabe en una RTX 4090 (24 GB) ni en GPUs consumer de 48 GB sin cuantizacion adicional.
- Opciones de despliegue: vLLM, SGLang y transformers, siguiendo las recetas oficiales de Qwen/Qwen4-35B-A3B-FP8 y apuntando `model_id` a este repositorio. SGLang aplica la configuracion de muestreo incluida.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Rendimiento clave | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ungarbled-RU-EN-FP8 (este) | 56.823.261.843 | no disponible | Apache 2.0 | ruMMLU-pro 48,42; HumanEval 83,54; 3 respuestas con CJK de ~25.000 | Hugging Face, 82 descargas, 3 likes |
| Qwen/Qwen4-35B-A3B-FP8 (modelo base) | no disponible | no disponible | Apache 2.0 | ruMMLU-pro 47,60; HumanEval 81,71; 230 respuestas con CJK de ~25.000 | Hugging Face, modelo oficial |
| Qwen3.6-35B-A3B | no disponible | no disponible | no disponible | no disponible (la model card indica que no presenta la fuga CJK) | no disponible |

El modelo base Qwen4-35B-A3B-FP8 es la referencia directa: esta variante mantiene todos los pesos excepto 59.122 filas de `lm_head.weight` y mejora la limpieza linguistica sin degradar los benchmarks. Qwen3.6-35B-A3B se menciona en la model card como un modelo que no exhibe el comportamiento de fuga CJK, pero no se aportan datos comparativos adicionales.

## Limitaciones y advertencias

- Micro-hueco de byte-fallback: 3 respuestas de 11.512 (0,026 % en ruMMLU-pro) conservan caracteres Han raros (杽, 蘧, 裊...) fuera del vocabulario comun que se descomponen en tokens byte-fallback y no coinciden con la expresion regular CJK; aparecen como citas de terminos raros de preguntas sobre cultura china. Todas las fugas comunes estan cubiertas.
- Generacion en chino y japones deshabilitada por diseno; el coreano (Hangul) permanece intacto y generable.
- La correccion CJK no elimina la fuga de palabras latinas en texto ruso (por ejemplo, "Какsleep"), un problema separado documentado de Qwen4; el preset frio (T=0.7, top_p=0.8, pp=0) la suprime casi por completo (0-2/30), mientras que el preset original no (26,7 %).
- `presence_penalty=1.5` (preset de la model card de Qwen4) amplifica las fugas, confirmado de forma independiente por Cold-Serve Labs.
- Este repositorio no es el modelo original: es una edicion de pesos posterior al entrenamiento sobre Qwen/Qwen4-35B-A3B-FP8; todos los derechos del modelo pertenecen a Qwen (Alibaba Cloud) y a los creadores del modelo original.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, permite uso comercial; no se especifican restricciones adicionales en la informacion disponible.
- Para produccion: la unica diferencia no de pesos respecto al original es `generation_config.json`, que incluye el preset frio; conviene revisar que el runtime respete esa configuracion.

## Enlaces

- Hugging Face: https://huggingface.co/voves/Qwen4-35B-A3B-Ungarbled-RU-EN-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Issue comunitario sobre la fuga CJK: https://github.com/QwenLM/Qwen4/issues/15
