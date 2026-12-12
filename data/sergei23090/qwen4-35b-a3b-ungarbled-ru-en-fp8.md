# sergei23090/Qwen4-35B-A3B-Ungarbled-RU-EN-FP8

## Resumen

Qwen4-35B-A3B-Ungarbled-RU-EN-FP8 es una variante corregida del modelo Qwen4-35B-A3B-FP8 de Qwen (Alibaba Cloud), publicada por el usuario sergei23090. No se trata de un fine-tuning ni de un modelo nuevo: es una edicion determinista de pesos que modifica unicamente la matriz de desanclaje (`lm_head.weight`), concretamente 59.122 de sus 248.320 filas, para eliminar la fuga de caracteres CJK (chino y japones) que el modelo base inserta de forma espuria en respuestas en otros idiomas. El resto de pesos es byte a byte identico al checkpoint FP8 original.

El problema que resuelve esta documentado por la comunidad: el Qwen4-35B-A3B base contamina entre un 4 y un 11 por ciento de las respuestas en aleman, entre 24 y 31 de cada 60 respuestas en ruso, y porcentajes similares en griego y tailandes con caracteres hanzi sueltos. La correccion funciona como analogo en espacio de pesos del consejo en tiempo de ejecucion de "restar 100 a los logits de los tokens chinos": se anulan las filas del `lm_head` correspondientes a tokens CJK, de modo que el modelo deja de poder emitirlos.

La relevancia es practica: permite desplegar el modelo en entornos de produccion centrados en ruso e ingles sin caracteres chinos intrusos, manteniendo la arquitectura MoE, el contexto y las capacidades del original. El modelo base declara 56.823.261.843 parametros totales segun safetensors, con un nombre comercial de 35B-A3B (35.000 millones totales, 3.000 millones activos). El repositorio ocupa 60,2 GB y esta bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (tag `qwen4_moe`); detalles internos del bloque no disponibles en la informacion proporcionada |
| Parametros totales | 56.823.261.843 (safetensors); nombre comercial 35B-A3B |
| Parametros activos | 3.000 millones (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (checkpoint nativo); otras cuantizaciones no disponibles en este repositorio |
| Idiomas soportados | Ruso (ru), ingles (en); generacion en chino y japones deshabilitada por diseno; coreano intacto |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B base, un transformer con mezcla de expertos (MoE) segun la etiqueta `qwen4_moe`, con 56.823 millones de parametros totales y aproximadamente 3.000 millones activos por token. El checkpoint esta cuantizado en FP8. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La unica modificacion respecto al original es la edicion de la matriz de desanclaje: se anulan (o escalan a cero) las filas de `lm_head.weight` correspondientes a tokens CJK, lo que impide al modelo emitir caracteres hanzi o kana. El autor verifica que el resto de pesos es byte a byte identico al checkpoint FP8 de Qwen. No se realizo ningun entrenamiento ni ajuste fino; es una edicion determinista de pesos. El tokenizador, la configuracion y la cuantizacion permanecen sin cambios.

## Capacidades

- Generacion de texto y razonamiento en ruso e ingles, con calidad equivalente al modelo base en las pruebas realizadas.
- Generacion de codigo (HumanEval) y resolucion de problemas matematicos (GSM8K, MATH-500, MGSM-RU).
- Procesamiento de imagen y texto: la etiqueta de pipeline es `image-text-to-text`, por lo que el modelo acepta entradas multimodales imagen-texto, aunque no se detallan las capacidades de vision en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ru y en en la practica; generacion CJK deshabilitada por diseno; coreano (hangul) intacto y generable.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en ruso: el modelo puede gestionar conversaciones multi-turno sin insertar caracteres chinos en las respuestas, lo que evita respuestas ininteligibles o poco profesionales en produccion. La prueba de dominio con 30 prompts de oficina muestra 0 de 30 respuestas contaminadas frente a 5 de 30 del modelo base.
- Generacion de documentacion tecnica en ruso e ingles: util para redactar manuales, articulos y guias donde cualquier caracter CJK suelto rompe la presentacion y puede confundir al lector.
- Traduccion y localizacion RU-EN: el modelo mantiene el rendimiento del base en tareas de razonamiento multilingue (MGSM-RU: 94,8 por ciento frente a 94,0 del base) y elimina la contaminacion, lo que lo hace apto para pipelines de traduccion automatizada.
- Asistentes de codigo en entornos rusoparlantes: HumanEval en ingles se mantiene (83,54 por ciento frente a 81,71 del base), de modo que sirve para generacion y revision de codigo sin fugas de caracteres en los comentarios o la salida.
- Evaluacion academica y benchmarks en ruso: ruMMLU-pro mejora ligeramente (48,42 frente a 47,60 por ciento, p=0,038) precisamente porque las respuestas contaminadas del base resultaban inutilizables; util para experimentos que requieran respuestas limpias.
- Despliegue local en entornos con requisitos estrictos de idioma: al ser una edicion de pesos sin cambios de arquitectura, se puede sustituir el checkpoint base en despliegues vLLM, SGLang o transformers apuntando `model_id` al repositorio, sin reconfigurar nada.
- Generacion de contenido editorial en ruso: articulos, correos y resumenes donde la presencia de hanzi sueltos es inaceptable y donde el preset frio (T=0,7, top_p=0,8, pp=0) reduce ademas la fuga de palabras latinas.

## Benchmarks y rendimiento

Resultados comparativos entre el modelo base (stock) y esta variante (Ungarbled), decodificacion greedy, items emparejados, intervalos de confianza Wilson al 95 por ciento y test exacto de McNemar:

| Benchmark | Idioma | n | Stock | Ungarbled | Delta (pp) | p (McNemar) | Veredicto |
|---|---|---:|---:|---:|---:|---:|---|
| HumanEval | EN | 164/164 | 81,71 | 83,54 | +1,83 | 0,55 | no significativo |
| GSM8K | EN | 1319/1319 | 96,82 | 96,51 | -0,30 | 0,60 | no significativo |
| MATH-500 | EN | 500/500 | 78,40 | 81,80 | +3,40 | 0,019 | favorable (probable ruido de instancia) |
| MMLU-Pro | EN | 9102/12032 | 48,01 | 48,34 | +0,33 | 0,41 | no significativo |
| ruMMLU-pro | RU | 11512/11986 | 47,60 | 48,42 | +0,82 | 0,038 | favorable (efecto real del parche) |
| MGSM-RU | RU | 250/250 | 94,00 | 94,80 | +0,80 | 0,63 | no significativo |

Metrica de fuga CJK (respuestas greedy en los 6 benchmarks, aproximadamente 25.000 pares):

| Metrica | Stock | Ungarbled |
|---|---:|---:|
| Respuestas con al menos un caracter CJK | 230 | 3 |
| Total de caracteres CJK en todas las respuestas | 12.713 | 7 |

Reduccion del 99,95 por ciento por caracteres. Prueba de dominio con 30 prompts de oficina en ruso: 5 de 30 respuestas contaminadas con el preset por defecto (16,7 por ciento) frente a 0 de 30; 4 de 30 con preset frio (13,3 por ciento) frente a 0 de 30. El autor concluye que no hay degradacion en ningun benchmark: todos los deltas estan dentro de mas o menos 0,33 pp salvo dos cambios significativos, ambos a favor de la variante parcheada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 60,2 GB en FP8; se requiere aproximadamente esa cantidad mas overhead de activaciones y cache KV. No se dispone de cifras exactas de VRAM pico en la informacion proporcionada.
- GPU recomendadas: para FP8 nativo, GPU con soporte FP8 como H100, H200 o A100 (con conversiones); para consumer, una RTX 4090 (24 GB) no puede alojar el modelo completo en FP8 y requeriria cuantizaciones adicionales no incluidas en este repositorio.
- Cabe en consumer GPU: no en su forma actual FP8; serian necesarias cuantizaciones de 4 bits o inferiores no disponibles en este repositorio.
- Opciones de despliegue: vLLM, SGLang y transformers, siguiendo las recetas oficiales de Qwen/Qwen4-35B-A3B-FP8 y apuntando `model_id` a este repositorio. La arquitectura, configuracion, tokenizador y cuantizacion son identicas al original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ungarbled-RU-EN-FP8 (este) | 56.823 M | 3.000 M | no disponible | Apache 2.0 | Base con parche CJK; ru/en |
| Qwen/Qwen4-35B-A3B-FP8 | 56.823 M (mismo checkpoint) | 3.000 M | no disponible | Apache 2.0 | Modelo base original; fuga CJK documentada |
| Qwen3.6-35B-A3B | no disponible | no disponible | no disponible | no disponible | Segun la model card, no presenta la fuga CJK |

No se dispone de datos de benchmarks de Qwen3.6-35B-A3B ni de otros modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa se limita a los resultados stock frente a Ungarbled de la seccion anterior.

## Limitaciones y advertencias

- Microhueco de byte-fallback: 3 respuestas de 11.512 (0,026 por ciento de ruMMLU-pro) conservan caracteres raros fuera del vocabulario comun (杽, 蘧, 裊) que se descomponen en tokens de byte-fallback y no coinciden con la expresion regular CJK, por lo que su fila de `lm_head` no se anulo. Aparecen como citas de terminos raros tomados directamente de la pregunta.
- Generacion en chino y japones deshabilitada por diseno; el coreano (hangul) permanece intacto.
- El parche no corrige la fuga de palabras latinas en texto ruso (por ejemplo, "Какsleep"), un problema separado del Qwen4 base. El preset frio (T=0,7, top_p=0,8, pp=0) la suprime casi por completo (0-2 de 30), pero el preset por defecto de la model card no (26,7 por ciento).
- `presence_penalty=1.5`, el valor recomendado en la model card de Qwen4, amplifica las fugas, segun mediciones independientes de Cold-Serve Labs citadas por el autor.
- Este repositorio no es el modelo original: es una edicion de pesos sobre Qwen/Qwen4-35B-A3B-FP8. Los derechos pertenecen a Qwen (Alibaba Cloud). El autor no es el desarrollador del modelo base.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada; se heredan los del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base de Qwen.
- Al ser una edicion de pesos sin validacion extensiva fuera de los benchmarks citados, conviene realizar una evaluacion propia antes de desplegar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergei23090/Qwen4-35B-A3B-Ungarbled-RU-EN-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Issue de la comunidad sobre la fuga CJK: https://github.com/QwenLM/Qwen4/issues/15
