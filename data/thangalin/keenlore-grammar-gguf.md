# thangalin/KeenLore-Grammar-GGUF

## Resumen

KeenLore Grammar es un adaptador LoRA publicado en formato GGUF para el modelo Qwen3.6-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales y unos 3.000 millones activos por token. Lo desarrolla el usuario thangalin como componente del corrector ortografico y gramatical del proyecto KeenLore, y su proposito concreto es detectar errores gramaticales en ficcion en ingles, devolviendo cada hallazgo como un objeto JSON con el texto erroneo, una razon breve y la correccion propuesta.

El adaptador no modifica los expertos enrutados del modelo base: entrena las capas de atencion completa, las proyecciones del modulo Gated DeltaNet y el experto compartido, con rango 32 y alpha 32. El resultado es un adaptador de muy poco peso (el repositorio ocupa 0,2 GB) que se aplica sobre una cuantizacion Q4_K_XL del modelo base y que, segun la evaluacion del autor, reproduce los hallazgos de su profesor (el modelo base en bf16) consumiendo un 57% menos de tokens.

Es relevante ahora porque demuestra una estrategia practica de destilacion sobre un MoE ya cuantizado para una tarea de verificacion acotada, con un coste de entrenamiento de 35 minutos en una sola GPU profesional y un despliegue que cabe en 8 GB de VRAM manteniendo los expertos en RAM del sistema. La licencia es Apache-2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32, alpha 32, f32 GGUF) sobre Qwen3.6-35B-A3B, transformer MoE con atencion completa, Gated DeltaNet y experto compartido |
| Parametros totales | 42.332.160 en el adaptador (dato real de safetensors); el modelo base Qwen3.6-35B-A3B tiene 35.000 millones |
| Parametros activos | Aproximadamente 3.000 millones por token en el modelo base (MoE) |
| Longitud de contexto | 16.384 tokens en la configuracion de llama.cpp documentada; el modelo base puede soportar mas, no confirmado en la informacion disponible |
| Tipos de cuantizacion | Adaptador en f32 GGUF; modelo base en Q4_K_XL (UD-Q4_K_XL) |
| Idiomas soportados | Ingles (ortografia canadiense, estadounidense y britanica) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA y modelo base), compatible con llama.cpp |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.6-35B-A3B, un modelo MoE con 35.000 millones de parametros totales y unos 3.000 millones activos por token. Segun la model card, las capas entrenadas son las de atencion completa, las proyecciones del modulo Gated DeltaNet y el experto compartido; los expertos enrutados permanecen intactos. El adaptador es un LoRA de rango 32 y alpha 32 en formato f32 GGUF, pensado para cargarse junto al fichero `Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf` de unsloth mediante la opcion `--lora` de llama.cpp.

El entrenamiento sigue un esquema de destilacion del propio modelo base: el profesor es Qwen3.6-35B-A3B en bf16 ejecutado en vLLM con decodificacion codiciosa y modo de razonamiento desactivado, que corrige un conjunto de pasajes con el mismo prompt de produccion. Un filtro descarta respuestas que no parsean, que se truncan o en las que el profesor no detecta un error plantado. Ademas, el modelo base reescribio 10.885 razones de mas de 15 palabras para dejarlas en una sola frase de 12 palabras o menos. El conjunto final son 12.000 pares de entrenamiento (7.229 con hallazgos) y 200 de validacion, con optimizacion a tasa de aprendizaje 1e-4, calentamiento del 3%, decaimiento lineal, tamano de lote 32 y una epoca (375 pasos), lo que supuso 35 minutos en una RTX PRO 6000 Blackwell. La perdida en el conjunto reservado fue de 0,121.

Las fuentes de los pares son Qwen3.6-35B-A3B Fiction (9.064 pares, Apache-2.0), PG-19 (2.312, Apache-2.0), OpenWebText (488, CC0) y C4_200M (136, CC BY 4.0). De los pares de ficcion y PG-19, 4.992 contienen un error plantado, y la ortografia se reparte en un 60% canadiense, un 25% estadounidense y un 15% britanica. El entrenamiento incorpora ademas una innovacion de despliegue: el uso del cabecera de prediccion multi-token (MTP) del modelo base como mecanismo de decodificacion especulativa (`--spec-type draft-mtp`).

## Capacidades

- Deteccion de errores gramaticales en textos de ficcion en ingles, devolviendo un objeto JSON con los campos `paragraph`, `text`, `reasoning` y `suggestion`.
- Correccion de ortografia en las variantes canadiense, estadounidense y britanica del ingles.
- Procesamiento de pasajes de hasta 2.400 caracteres, con parrafos numerados en el mensaje de usuario.
- Generacion de razones compactas: una sola frase de 12 palabras o menos por hallazgo.
- Modo de razonamiento desactivable (el prompt de produccion exige thinking off, con `--reasoning-budget 0`).
- Integracion con llama.cpp mediante plantilla de chat (`--jinja`) y adaptadores LoRA.
- No se documentan capacidades de tool calling, agentes, vision, audio ni matematicas; el modelo esta especializado en correccion gramatical.

## Casos de uso

- Correccion de manuscritos de ficcion: el modelo lee pasajes de hasta 2.400 caracteres con parrafos numerados y devuelve los errores en JSON, lo que permite integrarlo en el flujo editorial del proyecto KeenLore para revisar novelas y relatos antes de publicacion.
- Pipeline de autopublicacion: al devolver JSON estructurado, los hallazgos pueden aplicarse automaticamente al texto original y generar un informe de cambios para el autor, con la ventaja de que todas las respuestas parsean segun la evaluacion del autor (93 de 93 legibles).
- Revision ortografica con variante regional: el adaptador distingue ortografia canadiense, estadounidense y britanica, util para editoriales que publican la misma obra en distintos mercados sin reescribir el texto.
- Servicio de proofreading con GPU de consumo: con 8 GB de VRAM y los expertos en RAM del sistema (`--cpu-moe`), se puede desplegar un servidor llama.cpp en una estacion de trabajo modesto para revisar lotes de documentos.
- Procesamiento por lotes de bajo coste: el modelo consume un 57% menos tokens que el base para el mismo numero de hallazgos, lo que reduce el coste por documento en revisiones masivas de corpus.
- Deteccion de errores plantados en control de calidad: los pares de entrenamiento incluyen errores sembrados, lo que hace al adaptador util para validar herramientas de correccion y para pruebas de regresion en sistemas editoriales.
- Integracion en editores de texto: la salida JSON con numero de parrafo, texto erroneo y sugerencia permite resaltar errores en un editor web o de escritorio mediante una llamada al servidor local.

## Benchmarks y rendimiento

Evaluacion de acuerdo con el profesor, sobre 93 pasajes reservados en los que el profesor realizo 116 hallazgos:

| Modelo | Detectados | Identicos | Extra | Legibles | Tokens |
|---|---:|---:|---:|---:|---:|
| Base (sin adaptador) | 103 | 70 | 17 | 90 | 12.907 |
| KeenLore Grammar | 103 | 67 | 9 | 93 | 5.505 |

Evaluacion con ERRANT (F0.5 basado en spans) sobre muestras de conjuntos publicos:

| Conjunto | Items | P | R | F0.5 | F0.5 base | Tiempo | Tiempo base |
|---|---:|---:|---:|---:|---:|---:|---:|
| GMEG test | 400 | 0,773 | 0,389 | 0,645 | 0,613 | 14:14 | 27:42 |
| ErAConD | 401 | 0,604 | 0,318 | 0,512 | 0,493 | 23:11 | 44:38 |
| C4_200M | 400 | 0,490 | 0,161 | 0,348 | 0,343 | 18:29 | 50:50 |
| BEA-2019 dev | 420 | 0,458 | 0,253 | 0,394 | 0,353 | 14:14 | 32:40 |

## Requisitos de hardware

- VRAM estimada: 8 GB de GPU segun la model card, manteniendo los expertos en RAM del sistema con `--cpu-moe`.
- GPU recomendadas: cualquier GPU con 8 GB o mas para las capas no expertas; el entrenamiento se realizo en una RTX PRO 6000 Blackwell.
- Cabe en GPU de consumo: si, con 8 GB de VRAM y suficiente RAM del sistema para alojar los expertos del modelo base cuantizado en Q4_K_XL.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--lora`, `-c 16384`, `-fa on`, `--jinja`, `--cpu-moe`, `--reasoning-budget 0` y decodificacion especulativa `--spec-type draft-mtp`. Probado con el commit `5bacb7c` de llama.cpp.
- Latencia y throughput: en la evaluacion ERRANT, los tiempos por conjunto de 400-420 items van de 14 a 23 minutos, frente a 27 a 50 minutos del modelo base, lo que supone aproximadamente la mitad de tiempo de inferencia.
- Recomendacion operativa: mantener la cache de prompt activada (`"cache_prompt": true`) y usar lotes de 4.096 tokens para obtener resultados deterministas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeenLore Grammar | Adaptador de 42,3 M sobre MoE de 35 B (3 B activos) | 16.384 tokens en la configuracion documentada | Correccion gramatical en ingles con salida JSON | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.6-35B-A3B (base) | 35 B totales, 3 B activos | No disponible en la informacion proporcionada | Modelo generalista MoE | No disponible en la informacion proporcionada | GGUF en unsloth |
| KeenLore Grammar 4 | No disponible | No disponible | Adaptador para Qwen4-35B-A3B | No disponible | GGUF en Hugging Face |

No se dispone de datos de otros correctores gramaticales comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en ingles; no soporta otros idiomas segun la model card.
- Disenado para ficcion: su rendimiento en texto tecnico, juridico o cientifico no esta evaluado.
- Requiere el prompt exacto de KeenLore (mensaje de sistema con reglas y linea de idioma, mensaje de usuario con parrafos numerados de hasta 2.400 caracteres); fuera de ese formato la calidad puede degradarse.
- Exige thinking off y muestreo con temperatura 0, top-p 0,8, top-k 20 y min-p 0; otros parametros de muestreo no estan validados.
- La precision es limitada: el mejor F0.5 alcanzado es 0,645 en GMEG test y el recall baja a 0,161 en C4_200M, por lo que se pierden errores reales.
- Genera hallazgos extra (9 en la evaluacion de acuerdo con el profesor), aunque menos que el modelo base (17).
- Depende de una version concreta de llama.cpp (commit `5bacb7c`); cambios en la implementacion de LoRA, MoE en CPU o decodificacion especulativa pueden alterar el comportamiento.
- El adaptador no modifica los expertos enrutados, por lo que su efecto esta acotado a las capas entrenadas.
- Riesgo de alucinacion en las razones y sugerencias: el modelo puede proponer correcciones plausibles pero incorrectas, por lo que conviene revision humana en produccion.
- Licencia Apache-2.0 permite uso comercial, pero las condiciones de la licencia del modelo base deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/thangalin/KeenLore-Grammar-GGUF
- Adaptador para Qwen4-35B-A3B: https://huggingface.co/thangalin/KeenLore-Grammar-4-GGUF
- Modelo base en GGUF: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-MTP-GGUF
- Paper de C4_200M (Stahlberg y Kumar, BEA 2021): no disponible como enlace directo en la informacion proporcionada
- Repositorio de llama.cpp: no disponible como enlace directo en la informacion proporcionada
