# UnimeType/Transliteration-3.4-4B-Safetensors

## Resumen

UnimeType Transliteration 3.4 · 4B (variante BF16 Safetensors) es un modelo de transliteracion para teclados virtuales (IME) entrenado por UnimeType a partir de Qwen/Qwen3.5-4B mediante ajuste fino supervisado de parametros completos y entrenamiento consciente de cuantizacion (QAT) de 6 bits. Resuelve un problema concreto de entrada de texto en dispositivos: permitir escribir en 12 idiomas (chino Pinyin, japones Romaji, hindi Hinglish, arabe Arabizi, transliteracion rusa, greeklish, vietnamita, espanol, frances, portugues, aleman, italiano e ingles en linea) sin cambiar de teclado ni de aplicacion, incluso a mitad de frase.

El modelo tiene 4.205.751.296 parametros (denso, sin mezcla de expertos) y se distribuye en formato safetensors en BF16, con un repositorio de 8,4 GB. Segun la model card, alcanza un 74,0 % de acierto agregado en un banco de 1.941 escenarios y 2.342 variantes, con 0 casos danados, lo que supone +22,6 puntos porcentuales frente a su version 3.0-4B y +14,6 puntos frente al 3.0-9B de mayor tamano.

Su relevancia actual reside en que combina un modelo base de 4B con cuantizacion consciente y rejillas binarias compactas (UMLT v1, 2,76 MiB en total para japones, vietnamita, griego e hindi) generadas en el cliente, lo que lo hace viable en portatiles y dispositivos de consumo, y se ofrece en tres formatos (MLX 6-bit, BF16 Safetensors y GGUF Q4_K_M/Q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tipo qwen3_5_text), sin mezcla de expertos |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (este repositorio); MLX 6-bit y GGUF Q4_K_M / Q8_0 en repositorios hermanos; QAT de 6 bits aplicado en entrenamiento |
| Idiomas soportados | zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it, en (12 idiomas y 13 modos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint nativo en BF16 de Qwen/Qwen3.5-4B y se entrena con ajuste fino supervisado de parametros completos, seguido de un entrenamiento consciente de cuantizacion (QAT) de 6 bits. No se trata de un modelo de mezcla de expertos: los 4,2 mil millones de parametros se activan en cada paso de inferencia. El protocolo de evaluacion citado en la model card es `unimetype-convert-short-v3`, con temperatura 0 y cero tokens de prompt de sistema, y depende de rejillas binarias compactas `UMLT` v1 (2,76 MiB en total para ja, vi, el y hi) que se aportan desde el cliente, no desde el modelo.

Los datos de entrenamiento no se detallan en la informacion disponible: no se indica el numero de tokens, la composicion del conjunto de datos ni si se emplearon tecnicas de alineacion como RLHF o DPO. La model card afirma que la evaluacion se realizo con cero solapamiento entre entrenamiento y evaluacion (`leaks=0`), sobre un conjunto de 1.941 escenarios y 2.342 variantes en 12 idiomas, con metricas por idioma que van desde el 33,6 % en arabe hasta el 90,7 % en espanol y frances. La medicion se hizo en Apple M5 Pro con MLX 6-bit (g=64), por lo que los resultados corresponden a esa configuracion de inferencia y no al BF16 de este repositorio.

## Capacidades

- Transliteracion y conversion de texto para escritura en teclados latinos hacia 12 idiomas y 13 modos: Pinyin chino, Romaji japones (natural y kana), Hinglish hindi, Arabizi arabe, transliteracion rusa, greeklish, vietnamita, espanol, frances, portugues, aleman e italiano.
- Mezcla natural de texto multilingue en una misma frase con fragmentos de ingles, codigo fuente, identificadores `@`, URL y expresiones LaTeX.
- Generacion de texto conversacional, al ser un ajuste fino de un modelo de la familia Qwen y estar etiquetado como `pipeline_tag: text-generation` con la etiqueta `conversational`.
- Uso de indicaciones de rejilla de palabras `UMLT` v1 y del protocolo `unimetype-convert-short-v3` para mejorar la desambiguacion en ja, vi, el y hi, segun la model card.
- Orientacion a inferencia en el dispositivo (`on-device`) y en navegador mediante la version 3.0-0.8B de la misma familia.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling o razonamiento multi-paso con agentes.

## Casos de uso

- Teclado virtual multilingue en macOS, Windows, iOS y Android: el modelo convierte la secuencia latina que el usuario teclea en caracteres del idioma destino, permitiendo cambiar de idioma a mitad de frase sin cambiar de teclado, que es el caso de uso principal declarado por UnimeType.
- Mezcla de idioma e ingles en un mismo mensaje: al soportar texto mixto con ingles, codigo, URL y handles, resulta adecuado para redaccion de mensajes en contextos tecnicos donde el usuario salta entre idiomas dentro de una misma frase.
- Entrada de Pinyin y Romaji en aplicaciones de escritorio sin IME del sistema: la familia cubre chino con Pinyin y japones con Romaji natural y kana, por lo que puede actuar como capa de transliteracion integrada en aplicaciones que no usan el IME nativo.
- Transliteracion de Hinglish, Arabizi y greeklish en mensajeria: cubre registros informales transcritos con alfabeto latino para hindi, arabe y griego, con metricas publicadas de 70,6 %, 33,6 % y 72,8 % respectivamente, lo que sirve como referencia de calidad antes de desplegar.
- Prototipado y demostracion en navegador: existe un Space de Hugging Face (Transliteration Playground) para probar el comportamiento sin descargar pesos, util para validar la calidad en espanol, frances, portugues, aleman e italiano antes de adoptarlo.
- Despliegue local en portatiles sin GPU dedicada: la variante GGUF Q4_K_M (en repositorio hermano) y el consumo estimado por la model card de 2,7 a 3,4 GB con MLX 6-bit lo hacen adecuado para equipos con poca RAM.
- Evaluacion comparativa interna en pipelines de datos: el modelo puede usarse para normalizar texto transliterado antes de alimentar un motor de busqueda o un analizador logico, aunque las tasas por debajo del 75 % en arabe, japones y hindi obligan a supervision humana en esos idiomas.

## Benchmarks y rendimiento

La model card publica la evaluacion `product-v2` (1.941 escenarios, 2.342 variantes) sobre Apple M5 Pro con MLX 6-bit, `temperature = 0` y sin tokens de prompt de sistema. Las cifras comparan la version 3.4-4B objecto de esta ficha con las versiones 3.0-4B y 3.0-9B de la misma familia; no se comparan modelos de otros autores.

| Idioma | Escenarios | 3.0-4B | 3.0-9B | 3.4-4B (esta release) | Ganancia vs 3.0-4B | Ganancia vs 3.0-9B |
|---|---:|---:|---:|---:|---:|---:|
| Espanol | 97 | 79,4 % | 82,5 % | 90,7 % | +11,3 pp | +8,2 pp |
| Frances | 97 | 83,5 % | 89,7 % | 90,7 % | +7,2 pp | +1,0 pp |
| Ruso (+`phonetic`) | 141 | 70,9 % | 73,0 % | 90,1 % | +19,2 pp | +17,1 pp |
| Portugues | 97 | 81,4 % | 85,6 % | 89,7 % | +8,3 pp | +4,1 pp |
| Aleman | 97 | 82,5 % | 88,7 % | 88,7 % | +6,2 pp | 0,0 pp |
| Italiano | 97 | 87,6 % | 84,5 % | 88,7 % | +1,1 pp | +4,2 pp |
| Vietnamita (+`UMLT`) | 141 | 51,1 % | 68,8 % | 85,1 % | +34,0 pp | +16,3 pp |
| Chino (+`seg`/`v4`) | 265 | 67,5 % | 71,7 % | 83,8 % | +16,3 pp | +12,1 pp |
| Griego (+`phon`+`UMLT`) | 114 | 29,8 % | 50,9 % | 72,8 % | +43,0 pp | +21,9 pp |
| Hindi (+`UMLT`) | 265 | 46,0 % | 59,6 % | 70,6 % | +24,6 pp | +11,0 pp |
| Japones (+`kana`+`UMLT`) | 265 | 18,5 % | 29,8 % | 65,3 % | +46,8 pp | +35,5 pp |
| Arabe (+`phon`) | 265 | 15,1 % | 18,9 % | 33,6 % | +18,5 pp | +14,7 pp |
| Total 12 idiomas | 1.941 | 51,4 % | 59,4 % | 74,0 % | +22,6 pp | +14,6 pp |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni para el formato BF16 de este repositorio.

## Requisitos de hardware

- VRAM estimada: el repositorio BF16 ocupa 8,4 GB en disco, por lo que la inferencia en BF16 requiere aproximadamente esa cantidad de memoria de GPU mas el margen para la cache de atencion. La model card indica 2,7-3,4 GB para la variante MLX 6-bit y 5,7-7,3 GB para la version 3.5-zh-9B de la misma familia.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano de pesos, la variante BF16 necesita una GPU con al menos 8-10 GB de memoria, es decir, tarjetas de gama alta de consumo o profesionales; la variante GGUF Q4_K_M reduce el requisito y es la indicada para equipos modestos.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para BF16 y en tarjetas de 4-6 GB con GGUF Q4_K_M, segun el tamano de pesos indicado por UnimeType; no se dispone de mediciones propias para confirmar cifras exactas.
- Opciones de despliegue: transformers (biblioteca declarada en el repositorio), vLLM y PyTorch con safetensors BF16, llama.cpp, LM Studio y Ollama mediante los archivos GGUF del repositorio hermano, y MLX 6-bit en Apple Silicon. El autor publica Modelfiles de Ollama y un toolkit en github.com/UnimeType/transliteration.
- Latencia y throughput: la model card cita 197 ms P50 para el especialista 3.5-zh-4B en MLX 6-bit, no para esta version 3.4-4B. No hay datos de throughput publicados en la informacion disponible.
- Protocolo de evaluacion: los resultados de la tabla anterior se obtuvieron en Apple M5 Pro con MLX 6-bit (g=64) y con las rejillas UMLT generadas en el cliente, por lo que las prestaciones en BF16 o GGUF sobre otras plataformas no estan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento 12 idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 3.4-4B (esta ficha) | 4,2 B | No disponible | 74,0 % (MLX 6-bit) | Apache 2.0 | BF16 safetensors, MLX 6-bit, GGUF Q4_K_M y Q8_0 |
| UnimeType Transliteration 3.0-4B | 4 B (sin dato exacto) | No disponible | 51,4 % | Apache 2.0 | Mismos tres formatos |
| UnimeType Transliteration 3.0-9B | 9 B (sin dato exacto) | No disponible | 59,4 % | Apache 2.0 | Mismos tres formatos |
| UnimeType Transliteration 3.0-2B | 2 B (sin dato exacto) | No disponible | No disponible | Apache 2.0 | Mismos tres formatos |
| UnimeType Transliteration 3.5-zh-4B | 4 B (sin dato exacto) | No disponible | Especialista chino + ingles: 85,0 % en blind stress60, 197 ms P50 | Apache 2.0 | Mismos tres formatos |

No se dispone en la informacion proporcionada de modelos comparables de otros autores para la tarea de transliteracion en teclado virtual, ni de datos de contexto o rendimiento en tareas generales para establecer una comparativa con los Qwen base.

## Limitaciones y advertencias

- Calidad desigual por idioma: en la propia evaluacion del autor, arabe (33,6 %), japones (65,3 %) e hindi (70,6 %) quedan muy por debajo del 90 % de espanol, frances, ruso, portugues, aleman e italiano. En produccion, el arabe requeriria revision humana o un modelo especializado.
- Dependencia de componentes del cliente: las metricas de ja, vi, el y hi se obtuvieron con las rejillas binarias UMLT v1 y el protocolo `unimetype-convert-short-v3`. Sin esas rejillas generadas en el cliente, el rendimiento puede ser inferior al reportado.
- Metricas no aplicables a este repositorio: los resultados publicados corresponden a la variante MLX 6-bit en Apple M5 Pro. No hay mediciones para la variante BF16 safetensors ni para GGUF en otras plataformas.
- Riesgo de alucinacion: al derivar de un modelo de generacion de texto conversacional de 4B, puede producir transliteraciones plausibles pero incorrectas, especialmente en nombres propios, terminos tecnicos y palabras poco frecuentes. No hay datos publicados sobre tasas de alucinacion.
- Idioma y contexto: la longitud de contexto no esta documentada. El soporte se limita a las 13 etiquetas de idioma listadas mas el ingles; no se mencionan otras lenguas ni variantes dialectales.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias. No se pudo verificar la licencia del modelo base Qwen/Qwen3.5-4B en la informacion proporcionada; conviene comprobar si impone condiciones adicionales.
- Caveat de produccion: el modelo esta disenado para la tarea especifica de transliteracion en IME y no como chatbot general. Para maximo acierto en chino e ingles, la model card recomienda sus especialistas 3.5-zh-4B y 3.5-zh-9B.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible. Al tratarse de un ajuste fino sobre un modelo multilingue general, pueden persistir sesgos del modelo base.
- Adopcion temprana: el repositorio se creo el 29 de diciembre de 2026 y registra 100 descargas y 1 me gusta, por lo que existe poca validacion independiente de terceros.

## Enlaces

- Repositorio de este modelo: https://huggingface.co/UnimeType/Transliteration-3.4-4B-Safetensors
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variantes hermanas: https://huggingface.co/UnimeType/Transliteration-3.4-4B (MLX 6-bit), https://huggingface.co/UnimeType/Transliteration-3.4-4B-GGUF (GGUF Q4_K_M y Q8_0)
- Especialistas en chino e ingles: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B, https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B, https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-Safetensors, https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-Safetensors
- Variantes ligeras: https://huggingface.co/UnimeType/Transliteration-3.0-2B, https://huggingface.co/UnimeType/Transliteration-3.0-2B-Safetensors, https://huggingface.co/UnimeType/Transliteration-3.0-0.8B, https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-Safetensors
- Demo en navegador: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Repositorio de codigo y Modelfiles de Ollama: https://github.com/UnimeType/transliteration
- Descarga de la aplicacion UnimeType: https://unimetype.com/download
- No se han encontrado articulos, papers ni demos adicionales en la informacion disponible.
