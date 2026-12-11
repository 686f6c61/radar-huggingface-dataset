# shtyker/Qwen4-35B-A3B-Russian-Fix-LoRA-PEFT

## Resumen

Qwen4-35B-A3B-Russian-Fix-LoRA-PEFT es un adaptador LoRA de rango 1 (490 KB en bf16) publicado por el usuario shtyker que corrige la fuga multilingue en las respuestas en ruso del modelo base Qwen/Qwen4-35B-A3B. El problema que aborda es concreto: el modelo base, al generar texto en ruso, intercala caracteres CJK sueltos, mezclas de alfabetos (por ejemplo, splices entre cirilico y latin) y palabras en ingles aleatorias dentro de frases rusas. El adaptador actua unicamente sobre la capa de salida (`lm_head` / `output.weight`), de modo que el codigo, las formulas y las respuestas limpias en ingles no se ven alteradas.

Este repositorio no entrena nada nuevo: es una conversion de formato 1:1 del adaptador original de 0xHgageface (publicado en GGUF para llama.cpp) a PEFT/safetensors estandar, para poder usarlo con transformers, vLLM y sglang. La conversion castea los tensores de f16 a bf16 y los reempaqueta sin rederivar reglas de mascara. El adaptador deriva del detector `eu_cyrl` (rango 8) de LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.1, con una mascara de tokens especifica de ruso aplicada encima.

Su relevancia es practica: permite desplegar el modelo base Qwen4-35B-A3B (arquitectura MoE, 35B totales y 3B activos) en produccion con salida en ruso limpia sin necesidad de reentrenar ni cambiar de checkpoint, simplemente cargando un adaptador de menos de 0,5 MB. Es una pieza de infraestructura linguistica, no un modelo autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre capa de salida `lm_head` del modelo base Qwen4-35B-A3B (MoE) |
| Parametros totales | 490 KB en bf16 (adaptador); modelo base: 35B (no confirmado en la informacion disponible) |
| Parametros activos | No disponible (modelo base MoE, ~3B segun nomenclatura A3B, no confirmado) |
| Longitud de contexto | No disponible (depende del modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | bf16 (adaptador); el modelo base admite las cuantizaciones que soporte Qwen4-35B-A3B |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT); el original de 0xHgageface esta en GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 1 con `lora_alpha=1`, `target_modules=["lm_head"]` y `fan_in_fan_out=false`. Consta de dos tensores: `lora_A` de forma [1, 2048] (vector detector) y `lora_B` de forma [248320, 1] (penalizaciones por token sobre el vocabulario completo). No modifica las capas internas del transformer; solo reescala los logits de salida para suprimir tokens no rusos cuando el contexto es ruso.

La derivacion es verificable y esta documentada: `lora_A` coincide con el rango 8 del adaptador LPFchan v3.1 con similitud coseno 1.000000, y `lora_B` equivale al minimo entre las penalizaciones del rango 8 de v3.1 y las reglas de mascara rusa, sobre todo el vocabulario (orden confirmado con mas de 50.000 coincidencias exactas). La desviacion numerica maxima tras el casteo a bf16 es de 1,2e-2 absoluta, atribuible solo al redondeo. No hay entrenamiento con RLHF ni DPO: es una construccion de mascara de tokens sobre un detector existente.

## Capacidades

- Correccion de fuga multilingue en ruso: elimina caracteres CJK sueltos, mezclas de alfabetos y palabras en ingles dentro de texto ruso.
- Preservacion de codigo, formulas y salida limpia en ingles (controles intactos segun la model card).
- Compatible con decodificacion especulativa: la cabeza draft MTP consume los pesos base y el adaptador solo desplaza la distribucion verificada del objetivo.
- Despliegue en transformers/peft, vLLM (con `--enable-lora`) y sglang (con `--lora-paths`).
- Seleccion por peticion en sglang mediante `lora_path`.
- No aporta capacidades nuevas de razonamiento, vision, tool calling ni agentes: hereda las del modelo base Qwen4-35B-A3B, no documentadas en esta informacion.

## Casos de uso

- Atencion al cliente en ruso: cargar el adaptador sobre Qwen4-35B-A3B en vLLM para que las respuestas generadas no contengan caracteres CJK ni palabras en ingles intercaladas, mejorando la calidad percibida sin cambiar de modelo base.
- Generacion de contenido editorial en ruso: usar el adaptador en un pipeline de transformers para producir articulos o resumenes donde la mezcla de alfabetos resulta inaceptable en publicacion.
- Traduccion y localizacion EN→RU: aplicar la correccion en la etapa de generacion final para reducir la tasa de palabras en latin no deseadas en el texto traducido.
- Asistentes conversacionales multilingues con selector por peticion: en sglang, activar el adaptador `rufix` solo en peticiones en ruso y dejar el resto con el modelo base, optimizando recursos.
- Evaluacion de calidad linguistica: usar el adaptador como referencia para medir la tasa de fuga multilingue del modelo base frente a la version corregida (la model card reporta ~24 → 1 palabras latinas sueltas en 20 generaciones de prueba).
- Despliegue en produccion con decodificacion especulativa: mantener la cabeza draft MTP del modelo base y aplicar el adaptador solo al objetivo verificado, conservando la aceleracion por especulacion.
- Migracion desde llama.cpp: reutilizar la correccion original en GGUF dentro de stacks basados en transformers o vLLM gracias a esta conversion a PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es cualitativa: reduccion de la tasa de palabras latinas sueltas en respuestas rusas de ~24 a 1 en 20 generaciones de prueba, con controles de codigo, formulas e ingles intactos, en un unico entorno.

## Requisitos de hardware

- El adaptador en si ocupa 490 KB en bf16; el requisito real lo marca el modelo base Qwen4-35B-A3B.
- VRAM estimada para el modelo base: no disponible en la informacion proporcionada (depende de cuantizacion y del reparto MoE; un MoE de 35B totales con 3B activos suele requerir decenas de GB en bf16, pero no hay cifra confirmada).
- GPU recomendadas: no disponible; el modelo base, por tamano, apunta a A100/H100 o GPUs consumer de gama alta con cuantizacion, sin dato confirmado.
- Despliegue: transformers + peft, vLLM (`--enable-lora --max-lora-rank 1 --lora-modules rufix=...`) y sglang (`--lora-paths rufix=...`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Este adaptador (Russian-Fix PEFT) | LoRA r=1, 490 KB | Depende del base | ru, en | Apache-2.0 | safetensors (PEFT) |
| 0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA | LoRA r=1 (equivalente) | Depende del base | ru, en | Apache-2.0 | GGUF (llama.cpp) |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.1 | LoRA r=37 | Depende del base | 37 idiomas | Apache-2.0 | PEFT |

La diferencia clave frente al original de 0xHgageface es el formato (PEFT frente a GGUF), y frente al de LPFchan es el alcance (ruso especifico frente a 37 idiomas) y el rango (1 frente a 37). No se recomienda apilar ambos adaptadores.

## Limitaciones y advertencias

- Cubre exclusivamente ruso; para otros idiomas debe usarse el adaptador padre Multilingual-Fix-LoRA.
- No se recomienda apilar con el adaptador padre: la mascara rusa se construyo con un `min()` contra las penalizaciones del padre para evitar doble supresion; sumar ambos deltas aplicaria ambas penalizaciones a la vez.
- Las reglas de mascara se ajustaron originalmente contra un checkpoint Qwen4 abliterado/descensurado; el comportamiento en el modelo base estandar es un unico dato de entorno, no una garantia.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; heredados del modelo base.
- La correccion actua solo sobre la capa de salida, por lo que no corrige problemas de contenido (hechos, sesgos) sino de forma linguistica.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B (Apache-2.0 segun la model card).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shtyker/Qwen4-35B-A3B-Russian-Fix-LoRA-PEFT
- Adaptador original en GGUF: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- Adaptador padre multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
