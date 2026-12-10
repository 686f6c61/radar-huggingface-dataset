# wepiqx/MiMo-V2.6-Distill-Qwen-9B-GGUF-MERNIK

## Resumen

MiMo-V2.6-Distill-Qwen-9B-GGUF-MERNIK es una coleccion de cuantizaciones GGUF del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicado por el usuario wepiqx bajo el motor de cuantizacion MERNIK. El modelo base es un destilado de Qwen3.5-9B realizado por Xiaomi mediante SFT orientado a tareas agenticas (77.000 millones de tokens de SFT, de los cuales un 27% son visuales). El repositorio no contiene pesos originales en safetensors, sino seis builds GGUF con asignacion de precision no uniforme por capas, mas referencias a cuantizaciones stock.

La relevancia de esta ficha esta en el metodo: frente a las cuantizaciones planas (Q4_K_M, Q6_K), MERNIK reparte el presupuesto de bits por capas segun una cola de importancia, manteniendo atencion de frontera en alta precision y las normas fuera de presupuesto en F32. El resultado medido es que un build de 5,0 GB iguala en HumanEval a un Q6_K stock de 7,2 GB (70,12% frente a 71,95%, diferencia dentro del ruido de muestreo) y lo supera en perplejidad (8,74 frente a 9,14).

El modelo base tiene 8.953.803.264 parametros (unos 9B), licencia Apache 2.0, idioma declarado ingles y esta pensado para cargas agenticas (SWE, terminal, herramientas) con capacidad visual heredada de Qwen3.5. El repo pesa 27,0 GB en total y acumula 2.408 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-9B, destilado por Xiaomi); cuantizacion GGUF con asignacion por capas MERNIK |
| Parametros totales | 8.953.803.264 (unos 9B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de uso arranca con `-c 8192` |
| Tipos de cuantizacion | GGUF con mezcla de precisiones por capa (Q4-Q8, con normas en F32); builds de 4,4 GB, 5,0 GB y 6,5 GB |
| Idiomas soportados | en (ingles, declarado) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); plantilla jinja propia incluida |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de unos 9B parametros derivado de Qwen3.5-9B. Xiaomi lo entrena mediante SFT destilado con 77.000 millones de tokens, de los cuales aproximadamente el 27% son visuales, lo que le confiere vision de fusion temprana nativa heredada de Qwen3.5. El foco del entrenamiento es agentico: SWE, terminal y uso de herramientas, segun indica la model card del modelo base.

Sobre esa base, MERNIK aplica una cuantizacion con tres estrategias de asignacion de bits: SMAPE (efecto barbell: capas irrelevantes al suelo Q4, capas criticas a Q8, casi nada en el medio), MSE (relleno del rango medio Q5/Q6, sin capas a Q8) y SMSE (mezcla geometrica de ambas, con un centro grueso Q5/Q6 y un sub-4 reducido). La matriz de importancia se calibra con el propio imatrix de MiMo y datos qwen38, sin mezclar lentes externas. Las normas quedan en F32 por una ley 1D y la atencion de frontera se mantiene en alta precision. Los builds se nombran `MiMo-V2.6-Distill-Qwen-9B-MERNIK-<tamano>[-SUFIJO].gguf`; los dos primeros se publicaron como `*-BALANCE.gguf` con la misma formula.

## Capacidades

- Generacion de texto y razonamiento general en ingles.
- Generacion de codigo, medida con HumanEval en el harness del autor (hasta 75,00% pass@1 en el build de 6,5 GB).
- Capacidades agenticas: SWE, terminal y uso de herramientas, segun el modelo base.
- Vision: fusion temprana nativa de Qwen3.5, reforzada con el 27% de SFT visual.
- Soporte de plantilla jinja propia (basada en macros), compatible con `--jinja` en llama.cpp.
- Uso conversacional multi-turno.
- No se documenta tool calling explicito ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue en GPU de consumo: el build de 5,0 GB (MERNIK-5100-SMAPE) cabe en tarjetas de 8 GB y ofrece un pass@1 en HumanEval del 70,12%, adecuado para asistentes de codigo locales.
- Generacion de codigo en entornos con VRAM limitada: el build de 6,5 GB (MERNIK-6500-MSE) alcanza 75,00% en HumanEval con 0,7 GB menos que un Q6_K stock, util para pipelines de autocompletado o revision en CI.
- Tareas agenticas de terminal y SWE: el modelo base esta entrenado para flujos de herramientas y edicion de repositorios; los builds de 5,0-6,5 GB preservan esa capacidad segun el criterio de preservacion del autor.
- Procesamiento de capturas y diagramas: la fusion visual temprana permite tareas de descripcion de imagenes o extraccion de informacion de pantallas en flujos de automatizacion.
- Experimentacion en investigacion de cuantizacion: los tres builds y las referencias stock permiten reproducir la comparativa de perplejidad y HumanEval con el mismo harness.
- Servicio local con llama-server: el comando documentado (`llama-server -m ... -ngl 99 -c 8192 --jinja`) permite levantar un endpoint compatible con clientes OpenAI en una sola maquina.
- Prototipado rapido en portatiles con GPU modesta: el build de 4,4 GB SMSE (54,88% en HumanEval) sirve para pruebas de concepto donde el tamano prima sobre la precision.

## Benchmarks y rendimiento

Resultados del harness del autor (HumanEval pass@1, temperatura 1.0, top_p 0.95, top_k 20, max 2048):

| Build | Tamano | PPL (ctx 1024) | HE pass@1 | HE+ |
|---|---|---|---|---|
| MERNIK-5100-SMAPE | 5,0 GB | 8,7435 | 70,12% (115/164) | 66,5% |
| MERNIK-5100-SMSE | 5,0 GB | 8,7389 | 71,34% (117/164) | 65,9 (diferencia declarada ruido) |
| MERNIK-5100-SRMSE | 5,0 GB | 8,7389 | 70,12% / 66,46% | ~64 (archivo identico a SMSE-5100 por md5) |
| MERNIK-4500-SMAPE | 4,4 GB | 10,5343 | 29,88% (49/164) | 26,2 |
| MERNIK-4500-SMSE | 4,4 GB | 9,4092 | 54,88% (90/164) | 53,0 |
| MERNIK-6500-MSE | 6,5 GB | 8,7655 | 75,00% (123/164) | 68,9 |
| MERNIK-6500-SMSE | 6,5 GB | 8,7275 | 72,56% (119/164) | 67,1 |
| Q6_K stock (referencia) | 7,2 GB | 9,1362 | 71,95% (118/164) | 66,5% |
| Q4_K_M stock (referencia) | 5,63 GB | 8,6671 | 70,73% (116/164) | 66,5% |
| Q3_K_M stock (referencia) | 4,62 GB | 13,4014 | 18,29% (30/164) | 17,7% (29/164) |

Duelos de referencia con el mismo harness: OxCoder-SMAPE-5100 88,41% y NeoHorse-SMAPE-5100 82,93%. El autor advierte que HumanEval se usa como sonda de preservacion, no como ranking, y que el instrumento no resuelve diferencias por debajo de unas 13 tareas con n=164.

## Requisitos de hardware

- VRAM estimada: unos 5,0-5,5 GB para el build de 5,0 GB con contexto moderado; unos 6,5-7,0 GB para el de 6,5 GB; unos 4,4-5,0 GB para el de 4,4 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090; A100 y H100 para servicio concurrente.
- Cabe en GPU de consumo: si, desde 8 GB de VRAM con los builds de 4,4-5,0 GB; el de 6,5 GB requiere 8-12 GB.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama y cualquier runtime compatible con GGUF; el autor documenta `llama-server --jinja`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HE pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MERNIK-5100-SMAPE (este) | ~9B | no disponible | 70,12% | Apache 2.0 | GGUF en HF |
| Q6_K stock del mismo base | ~9B | no disponible | 71,95% | Apache 2.0 | GGUF reproducible |
| Q4_K_M stock del mismo base | ~9B | no disponible | 70,73% | Apache 2.0 | GGUF reproducible |
| OxCoder-SMAPE-5100 (referencia del autor) | no disponible | no disponible | 88,41% | no disponible | no disponible |
| NeoHorse-SMAPE-5100 (referencia del autor) | no disponible | no disponible | 82,93% | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: solo se declara ingles; el rendimiento en castellano no esta medido.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Alucinacion: no hay datos especificos; como todo modelo generativo, puede producir codigo o afirmaciones incorrectas, especialmente en builds de 4,4 GB con SMAPE (29,88% en HumanEval).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento.
- Las diferencias de HumanEval por debajo de unas 13 tareas con n=164 se declaran ruido por el propio autor; no deben interpretarse como mejoras reales.
- El build SMSE-5100 y el SRMSE-5100 son archivos identicos (coincidencia md5); la variacion de puntuacion entre ejecuciones es dispersion de muestreo.
- La cuantizacion sub-4 bits degrada gravemente el rendimiento: el build de 4,4 GB SMAPE cae al 29,88% y el Q3_K_M stock al 18,29%.
- El contexto maximo no se especifica en la model card; el ejemplo de uso fija 8192 tokens.
- El repositorio es una cuantizacion de terceros, no una publicacion oficial de Xiaomi; la calidad depende del motor MERNIK y de la calibracion del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wepiqx/MiMo-V2.6-Distill-Qwen-9B-GGUF-MERNIK
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Metodo MERNIK y registros: https://github.com/wepiqx/MERNIK
- Patrocinio del autor: https://github.com/sponsors/wepiqx
