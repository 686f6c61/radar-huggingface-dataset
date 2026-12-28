# xpressionist/lesto-gemma-4-26b-a4b-text-4bit

## Resumen
Lesto 26B-A4B 4-bit es una cuantizacion de 4 bits en formato MLX del modelo `google/gemma-4-26B-A4B-it`, realizada por el desarrollador independiente xpressionist. El checkpoint pesa 14,2 GB y esta pensado para Lesto, un motor de inferencia para Gemma 4 sobre Mac con Apple Silicon. No guarda relacion ni respaldo de Google; Gemma es una marca registrada de Google LLC.

El modelo base es un Gemma 4 de tipo MoE (26B de parametros totales con 4B activos segun la nomenclatura A4B), en su variante instruct y de texto. El valor del checkpoint esta en dos decisiones tecnicas: el redondeo de las proyecciones de atencion y de las matrices densas mediante el metodo oQe (clipping ponderado por importancia y reajuste por minimos cuadrados) con datos de calibracion que cubren chat, codigo, razonamiento, tool calls y varios idiomas; y una cabeza de salida restringida a 162.489 de los 262.144 tokens del vocabulario, formados por letras latinas comunes mas tokens especiales y de byte-fallback, que acelera la decodificacion y reduce el consumo de memoria por token.

Es relevante porque demuestra una cuantizacion 4-bit mas fiel que la estandar (`mlx-community` 4-bit) medida como divergencia KL, y porque documenta con detalle los efectos secundarios de restringir la cabeza de salida por idioma y por alfabeto, algo poco habitual en este ecosistema.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 MoE (arquitectura del modelo base `google/gemma-4-26B-A4B-it`) |
| Parametros totales | 26B (segun la nomenclatura del modelo base) |
| Parametros activos | 4B (segun la nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afine con grupo de 64 para proyecciones de atencion y matrices densas; casi todo el resto a 4 bits; routers y tensores marcados en 8 bits permanecen a 8 bits; 162.489 de 262.144 tokens en la cabeza de salida |
| Idiomas soportados | no disponible en la model card; la cabeza Latini permite 27 idiomas verificados sin degradacion (italiano, frances, espanol, portugues, catalan, rumano, aleman, neerlandes, sueco, danes, noruego, finlandes, polaco, checo, eslovaco, esloveno, croata, hungaro, estonio, leton, lituano, maltes, irlandes, gales, islandes, albanes, turco) y danado vietnamita; otros alfabetos requieren desactivar la cabeza |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, libreria mlx |
| Tamano del repositorio | 28,4 GB |
| Metodo de cuantizacion | oQe de oMLX (clipping ponderado por importancia + refit por minimos cuadrados) con `oqe_calibration_data.json` de oMLX 0.7.3rc1 |

## Arquitectura y entrenamiento
El checkpoint deriva directamente del modelo base y no documenta un entrenamiento propio: se trata de una cuantizacion post-entrenamiento. La arquitectura del Gemma 4 26B-A4B es MoE segun la nomenclatura del propio identificador, con 26B de parametros totales y 4B activos por token. Sobre esa base, el trabajo del autor se concentra en dos intervenciones: el redondeo de las 115 proyecciones de atencion y de las 90 matrices de capas densas mediante oQe (importancia ponderada por clipping y refit por minimos cuadrados, calibrado con un conjunto que incluye chat, codigo, razonamiento, tool calls y varios idiomas), y la construccion de una cabeza de salida restringida a letras latinas comunes mas tokens especiales y de byte-fallback (162.489 de 262.144 entradas).

El archivo adicional de la cabeza no elimina entradas de la tabla: la tabla completa se conserva y se sigue usando para leer la entrada. Las capas marcadas como 8 bits en la configuracion (routers y otros tensores) no se cuantizan a 4 bits. El formato es affine estandar de MLX con tamano de grupo 64, de modo que otros motores MLX compatibles con Gemma 4 pueden cargar los pesos, aunque solo Lesto emplea la lista de tokens de la cabeza.

## Capacidades
- Generacion de texto y conversacion multirronda, con el hecho de que el modelo base es una variante instruct.
- Tool calling y function calling, mencionados como contenido de los datos de calibracion y no necesariamente del modelo cuantizado.
- Razonamiento y generacion de codigo, tambien citados en los datos de calibracion.
- Decodificacion especulativa mediante un drafter estandar de Lesto, que produce respuestas identicas byte a byte a la decodificacion plana.
- Salida restringida a 27 idiomas latinos verificados con la cabeza activa, con vietnamita danado y otros alfabetos (ruso, chino, arabe, griego, emoji) degradados cuando la cabeza esta activa.
- No se documentan capacidades de vision, audio ni modos de razonamiento especificos en la model card.

## Casos de uso
- Generacion de texto en Mac con Apple Silicon: el formato MLX y el checkpoint de 14,2 GB estan disenados para Lesto sobre chips M-series; con un M4 Pro de 64 GB se miden 93,4 tokens/s a 1k de prompt y 82,1 tokens/s a 16k, lo que permite uso interactivo local sin GPU dedicada.
- Servicio de chat en idiomas latinos europeos: la cabeza restringida mantiene respuestas identicas a la cabeza completa en 27 idiomas, incluidos espanol, italiano, frances, aleman, polaco o turco, lo que hace viable un asistente conversacional en produccion local para ese conjunto linguistico.
- Asistentes con tool calling: el modelo base es instruct y se calibro con llamadas a herramientas; puede integrarse en agentes que encadenan llamadas dentro de una conversacion, siempre que el contexto lo permita y la cabeza no degrade el nombre de herramientas con caracteres fuera del conjunto latino.
- Razonamiento y generacion de codigo asistida en portatiles: la cuantizacion 4-bit con oQe reduce la memoria frente a pesos BF16 y permite ejecutar un 26B-A4B en un equipo de 32-64 GB, a costa de la perdida de fidelidad respecto al modelo original.
- Resumen y redaccion de documentos largos: las mediciones cubren prompts de hasta 16k tokens con latencia de primer texto de 18,01 s en M4 Pro, suficiente para tareas de lectura de documentos de longitud moderada.
- Prototipado con decodificacion especulativa: con el drafter estandar, Lesto alcanza 122,9 tokens/s a 1k y 99,5 tokens/s a 16k en la misma maquina, lo que es adecuado para demos y pruebas de interfaz.
- Evaluacion comparativa de cuantizaciones: el checkpoint sirve como referencia de una cuantizacion 4-bit de mayor fidelidad que `mlx-community` 4-bit (KL de 0,140 frente a 0,308 en 200 prompts), util en estudios de calidad de pesos cuantizados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Faltan tambien datos de benchmarl de calidad de cuantizacion como los siguientes:

| Checkpoint | KL al modelo fuente (top 10 tokens, 200 prompts) |
|---|---:|
| `mlx-community` 4-bit | 0,308 |
| Este checkpoint | 0,140 |
| `mlx-community` 8-bit | 0,023 |

Todo medido con Lesto, en fechas distintas: las dos filas de `mlx-community` el 2026-11-06 con la version 0.15.1; este checkpoint el 2026-12-24 con la version 0.31.0 y la cabeza latina activa. La version anterior del checkpoint daba 0,171 en ambas fechas. Este checkpoint queda por debajo del 4-bit estandar en 157 de los 200 prompts (diferencia media de 0,169, intervalo del 95 % entre 0,106 y 0,239).

Rendimiento en Lesto 0.33.0, un usuario por vez, decodificacion greedy, M4 Pro con 20 nucleos GPU y 64 GB, macOS 26.7.2, 70 conversaciones de tres turnos en ingles e italiano:

| Configuracion | tok/s (1k / 8k / 16k) | Primer texto en s (1k / 8k / 16k) |
|---|---:|---:|
| Este checkpoint, plano | 93,4 / 86,7 / 82,1 | 1,09 / 9,22 / 18,01 |
| Este checkpoint + drafter estandar | 122,9 / 111,6 / 99,5 | 1,09 / 9,25 / 18,04 |
| `mlx-community` 4-bit, plano | 87,7 / 81,9 / 77,9 | 1,10 / 9,25 / 17,99 |
| `mlx-community` 4-bit + drafter | 115,3 / 103,2 / 91,1 | 1,10 / 9,31 / 18,01 |

La mediana de decodificacion se toma sobre turnos con al menos 64 tokens de respuesta; el primer texto se mide en el primer turno, y en turnos posteriores llega entre 0,23 y 0,36 s. Las 210 respuestas con drafter son identicas byte a byte a las de decodificacion plana.

## Requisitos de hardware
- VRAM equivalente frame del checkpoint: 14,2 GB de pesos en 4-bit, mas KV cache y overhead dependiente de la longitud de contexto; en Apple Silicon la memoria unificada se comparte con la CPU.
- GPU recomendada para este formato: cualquier Mac con Apple Silicon compatible con MLX y memoria suficiente; los datos se midieron en un M4 Pro con 20 nucleos GPU y 64 GB.
- No se documenta soporte para GPU NVIDIA, CUDA, vLLM ni llama.cpp en la informacion disponible; el formato es MLX affine.
- Opcion de despliegue documentada: Lesto 0.33.0 o superior; otros motores MLX compatibles con Gemma 4 pueden cargar los pesos, pero no usan la cabeza latina.
- Decodificacion observada: 93,4 tokens/s (plano) y 122,9 tokens/s (con drafter) a 1k de prompt; 82,1 y 99,5 tokens/s a 16k. Primer token en 1,09 s a 1k y 18,01 s a 16k.
- No se han medido cargas con varios usuarios simultaneos.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento frente al fuente (KL) | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint | 26B totales, 4B activos | no disponible | 0,140 | apache-2.0 | MLX safetensors, 14,2 GB, 120 descargas |
| `mlx-community` 4-bit de Gemma 4 26B-A4B | 26B totales, 4B activos | no disponible | 0,308 | no disponible | MLX, disponible en Hugging Face |
| `mlx-community` 8-bit de Gemma 4 26B-A4B | 26B totales, 4B activos | no disponible | 0,023 | no disponible | MLX, disponible en Hugging Face |
| `google/gemma-4-26B-A4B-it` | 26B totales, 4B activos | no disponible | referencia | apache-2.0 | pesos originales en Hugging Face |

La comparativa se limita al mismo modelo base en distintas precisiones; no hay datos en la informacion disponible sobre modelos comparables de otros autores con la misma tarea y tamano.

## Limitaciones y advertencias
- Es una cuantizacion 4-bit con perdida: las respuestas no son identicas palabra por palabra a las del modelo fuente, aunque la KL medida sea 0,140 frente a 0,308 del 4-bit estandar.
- La cabeza de salida restringida omite 99.655 tokens del vocabulario, incluidos los caracteres de alfabetos no latinos; con ella activa, respuestas en ruso, chino, arabe o griego salen transliteradas al latin, y los emoji pueden mutar a palabras u otros emoji.
- Tambien faltan letras latinas concretas: vocales vietnamitas con dos marcas, la schwa azerbaiyana y letras con punto para transliterar nombres del sanscrito, arabe y hebreo (ṣ, ṃ, Ḥ); con la cabeza activa, un nombre que requiera una de esas letras puede salir mal escrito incluso en respuestas en ingles o italiano.
- El vietnamita se degrada con la cabeza activa; hay que desactivarla con `LESTO_LATIN_HEAD_OFF=1`, y Lesto la trae activa por defecto con este checkpoint.
- La ganancia de velocidad observada proviene de la cabeza latina y solo se aplica en Lesto: en otros motores no hay mejora de rendimiento segun los datos del autor, y la medicion de KL y la evaluacion de calidad se hicieron exclusivamente con Lesto.
- La model card declara el proyecto como obra independiente de una persona, sin afiliacion ni respaldo de Google; Gemma es marca de Google LLC.
- No hay datos de comportamiento con varios usuarios concurrentes ni de sesgos; la longitud de contexto maxima del modelo base no aparece en la informacion disponible.
- La busqueda web no ha proporcionado informacion adicional sobre el modelo base ni sobre sesgos, alucinaciones o usos prohibidos mas alla de lo que figura en la model card.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/xpressionist/lesto-gemma-4-26b-a4b-text-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Motor Lesto: https://github.com/fedeandri/lesto
- Documentacion de benchmarks de Lesto: https://github.com/fedeandri/lesto/blob/main/docs/benchmark.md
