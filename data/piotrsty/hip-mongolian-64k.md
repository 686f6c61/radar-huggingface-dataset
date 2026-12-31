# PiotrSty/HIP-mongolian-64k

## Resumen

HIP-mongolian-64k es un tokenizador byte-level BPE con un vocabulario de 64.000 tokens, disenado especificamente para mongol (mn) en cirilico como idioma principal, con un diseno sin perdidas (lossless) para el alfabeto tradicional mongol. Lo desarrolla PiotrSty y se publica en Hugging Face bajo licencia Apache 2.0.

El problema que aborda es la ineficiencia de los tokenizadores generalistas (como o200k, utilizado en GPT-4o/5) sobre mongol: segun los datos de la model card, o200k genera una fertilidad de 2,69 tokens por palabra en mongol frente a 1,35 en ingles, lo que supone una penalizacion de aproximadamente 2x. HIP-mongolian-64k reduce la fertilidad en mongol a 1,44 y la prima mongol/ingles a 1,08x, lo que representa una reduccion del 46 % en tokens emitidos para mongol respecto a o200k.

Es relevante ahora porque el texto mongol es un idioma de bajos recursos en la mayoria de los vocabularios multimodales y multilingues, y un tokenizador especializado con alfabeto completo de 256 bytes asegura la re-codificacion exacta de cualquier secuencia UTF-8, incluido el script tradicional. No se trata de un modelo de lenguaje con pesos: es un artefacto de tokenizacion, por lo que las filas de arquitectura y parametros de la tabla siguiente se refieren a su naturaleza de vocabulario BPE y no a un transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (`use_regex=False`, `initial_alphabet=ByteLevel.alphabet()`) |
| Parametros totales | No aplica (tokenizador, no modelo de lenguaje); vocabulario de 64.000 tokens |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (tokenizador) |
| Tipos de cuantizacion | No disponible (los tokenizadores no se cuantizan) |
| Idiomas soportados | Mongol (mn), ingles (en); cobertura lossless de Unicode completo via alfabeto de 256 bytes |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (artefacto de tokenizador; commit `000d2c4ed677460ebcee3ac9dc41f9ada69b7a3c`) |

Datos adicionales: tamano de vocabulario 64.000; `use_regex=False`; alfabeto inicial completo de `ByteLevel.alphabet()` (256 bytes); DOI `10.57967/hf/12892`; descargas y likes registrados en el momento de la consulta: 0 y 0.

## Arquitectura y entrenamiento

El componente es un tokenizador byte-level BPE con un vocabulario de 64.000 tokens, configurado con `use_regex=False` y con el alfabeto completo de ByteLevel (`initial_alphabet=ByteLevel.alphabet()`). La consecuencia tecnica de esa configuracion es que los 256 bytes posibles quedan representados de forma directa, por lo que cualquier secuencia UTF-8 puede codificarse y decodificarse sin perdida: la model card indica que la verificacion round-trip cubre DEL, U+07FF, U+40000, U+100000, emojis y ZWJ, con 0 bytes perdidos, y que el script tradicional mongol (rango U+1800-U+18AF) tambien hace round-trip sin perdidas.

No se especifica en la informacion disponible el corpus de entrenamiento del tokenizador (volumen de texto, composicion del dataset ni proporciones entre cirilico mongol, script tradicional e ingles), ni si se aplico alguna tecnica de regularizacion o filtrado del corpus. Tampoco se detalla el algoritmo de fusiones posterior al byte-level. El documento de referencia es la model card y el DOI `10.57967/hf/12892`.

## Capacidades

- Tokenizacion byte-level BPE sin perdidas sobre cualquier entrada UTF-8, gracias al alfabeto completo de 256 bytes.
- Compatibilidad con el alfabeto cirilico mongol como idioma principal y con el script tradicional mongol (U+1800-U+18AF) sin perdidas.
- Codificacion de texto en ingles (fertilidad reportada de 1,34 en Wikipedia held-out).
- Reduccion de la fertilidad en mongol a 1,44, frente a 2,69 de o200k en el mismo benchmark.
- Reduccion de la prima de tokens mongol/ingles a 1,08x, frente a 1,99x de o200k.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes, razonamiento, vision ni audio.

## Casos de uso

- Preentrenamiento de modelos de lenguaje en mongol: usar el tokenizador reduce el numero de tokens necesarios para un mismo corpus en cursiva mongol en torno al 46 % respecto a o200k, lo que se traduce en menos pasos de entrenamiento o mayor cobertura de datos para el mismo presupuesto de tokens.
- Sistemas RAG sobre documentos oficiales mongoles: al codificar circulares, actas y normativa en cirilico mongol con menos tokens, se amplia el numero de documentos indexados dentro de un mismo limite de ventana del modelo generador.
- Motores de busqueda y recuperacion lexica: el vocabulario de 64.000 tokens y el soporte lossless permiten construir indices de bigramas o de tokens sin destrozar el texto original al recuperar los documentos.
- Procesamiento de documentos historicos en script tradicional mongol: el round-trip sin perdidas en el rango U+1800-U+18AF hace viable un pipeline de OCR + tokenizacion + recuperacion sin corrupcion de caracteres.
- Inferencia aplicada en produccion para sistemas bilingues mn/en: la prima de tokens de 1,08x evita reservar ventanas desproporcionadas a la parte en mongol respecto a la parte en ingles, lo que abarata el coste por peticion en APIs de generacion con mezcla de idiomas.
- Analisis comparativo de vocabularios: el benchmark de fertilidad sobre Wikipedia held-out (1,44 mn frente a 2,69 de o200k) sirve como linea base para evaluar futuros tokenizadores multilingues o construidos desde cero.
- Traduccion automatica mn-en: menos tokens por palabra en el lado mongol reduce la longitud de la secuencia fuente y, con ello, la carga de atencion del modelo traductor.

## Benchmarks y rendimiento

Resultados de fertilidad reportados en la model card, sobre Wikipedia held-out:

| Tokenizador | Fertilidad mongol | Fertilidad ingles | Prima mn/en |
|---|---|---|---|
| HIP-mongolian-64k | 1,44 | 1,34 | 1,08x |
| o200k (GPT-4o/5) | 2,69 | 1,35 | 1,99x |

La reduccion de tokens en mongol frente a o200k se cifra en el 46 %. No se han publicado en la informacion disponible otros benchmarks (FERT de otros idiomas, compresion, evaluacion sobre corpus distintos de Wikipedia). No hay datos de rendimiento en tareas de modelado de lenguaje propiamente dichas.

## Requisitos de hardware

- VRAM: no aplica como modelo de inferencia; el tokenizador es un artefacto ligero que se carga en CPU.
- GPU recomendadas: ninguna; la tokenizacion se ejecuta en CPU en el proceso que aloje al modelo generador que use este vocabulario.
- Cabe en cualquier consumer GPU, y en cualquier CPU, al no requerir pesos ni cuantizacion.
- Opciones de despliegue: se integra como tokenizador de modelos basados en la libreria `tokenizers`/`transformers` y puede sustituir al tokenizador por defecto en pipelines compatibles con BPE byte-level; no se especifican instrucciones concretas de integracion en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas objetivo | Fert. mongol | Fert. ingles | Prima mn/en | Licencia |
|---|---|---|---|---|---|---|
| HIP-mongolian-64k | 64.000 | mn, en | 1,44 | 1,34 | 1,08x | Apache 2.0 |
| o200k (GPT-4o/5) | 200.000 | multilingue | 2,69 | 1,35 | 1,99x | Propietaria, no disponible en abierto |
| Otros tokenizadores abiertos para mongol | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos en la informacion disponible que permitan comparar con otros tokenizadores especializados en mongol (por ejemplo, tokenizadores de proyectos como Fabryka AI/Slayer, mencionados en los agradecimientos pero sin cifras publicadas en la ficha).

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, embeddings de tarea ni respuestas; solo codifica y decodifica.
- Los benchmarks se limitan a un unico dominio (Wikipedia held-out) y a dos idiomas; no se ha reportado la fertilidad en otros generos textuales (redes sociales, codigo, dominios tecnicos) ni frente a otros vocabularios abiertos.
- No se documenta el corpus ni el procedimiento de entrenamiento del tokenizador, por lo que no puede evaluarse la cobertura efectiva de vocabulario tecnico o terminologia especializada en mongol.
- La compatibilidad con el script tradicional es a nivel de round-trip lossless, no necesariamente de eficiencia de compresion: no se reportan cifras de fertilidad para el alfabeto U+1800-U+18AF.
- Distribucion sin uso real: el fichero registra 0 descargas y 0 likes en el momento de la consulta, aunque fue creado el 16 de diciembre de 2026 y actualizado el 30 de diciembre de 2026.
- Licencia Apache 2.0: uso comercial y redistribucion permitidos, pero exige conservar el fichero `NOTICE` y la atribucion indicada en la model card.
- No hay garantia de compatibilidad directa con modelos entrenados con otros vocabularios: sustituir el tokenizador en un modelo preentrenado invalida la matriz de embeddings.
- No se ha especificado el formato de guardado (`tokenizer.json`, `tokenizer.model`, etc.) en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-mongolian-64k
- DOI: https://doi.org/10.57967/hf/12892
- Fabryka AI (agradecimientos, proyecto Slayer y benchmarks de tokenizadores): https://fabryka.ai/
