# SIrKrank/Adrien_Tokenizer_48K

## Resumen

Adrien AI Tokenizer v1 es un tokenizador de tipo byte-level BPE con un vocabulario de 48.000 tokens, desarrollado por el autor independiente Krank-Void (SIrKrank) y publicado en Hugging Face bajo licencia CC BY 4.0. No se trata de un modelo de lenguaje, sino del componente de tokenizacion que acompana a una futura familia de modelos pequenos con enfoque "Arabic-first": el tokenizador esta disenado para que el arabe fusha ocupe el menor numero de tokens posible, con soporte secundario de arabe egipcio, ingles y codigo.

El problema que aborda es concreto: los tokenizadores de los grandes modelos multilingues genericos (por ejemplo, el de Qwen2.5-7B, con 151.665 tokens) fragmentan el arabe en muchas piezas, lo que encarece el entrenamiento y la inferencia en esa lengua y reduce el contexto efectivo. Segun las mediciones del autor, Adrien 48K usa aproximadamente un 46% menos de tokens en textos arabes combinados, con una media de 3,85 caracteres por token frente a 2,06 del tokenizador de Qwen.

La relevancia actual del proyecto radica en su vocabulario reducido: al tener 48.000 tokens frente a 151.665, la matriz de embeddings resulta unas 3,2 veces mas pequena, lo que reduce parametros y coste computacional en modelos pequenos. Es un componente de infraestructura, no un modelo entrenado, y su utilidad depende de que se use junto a un modelo que se entrene desde cero con este vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (sin tokens desconocidos) |
| Parametros totales | no disponible (no es un modelo de lenguaje) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (depende del modelo que lo use) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | arabe (fusha y egipcio), ingles y codigo |
| Licencia | CC BY 4.0 (uso comercial permitido con atribucion) |
| Formato de pesos | tokenizer.json, tokenizer_config.json, special_tokens_map.json |

Datos adicionales del tokenizador: vocabulario de 48.000 tokens, 15 tokens especiales, 77 de 77 comprobaciones de round-trip, token desconocido y tokens especiales superadas.

## Arquitectura y entrenamiento

El tokenizador emplea el algoritmo byte-level BPE, lo que garantiza que cualquier secuencia de bytes pueda representarse sin tokens de desconocido. El corpus de entrenamiento ronda 1 GiB de texto con una mezcla del 50% arabe (512 MiB, procedente de 9 fuentes: libros, Wikipedia, texto web, conversaciones y datos de razonamiento), 35% ingles (358,4 MiB, 4 fuentes: texto web educativo, astronomia y corpus generales) y 15% codigo (153,6 MiB, 12 fuentes que cubren Python, JavaScript, TypeScript, C, C++, C#, Java, SQL, HTML, CSS, PowerShell y GDScript). Solo se extrajeron los campos de texto y codigo; en los datos de razonamiento se conservan pregunta, razonamiento y respuesta.

La innovacion principal no esta en el algoritmo, sino en la composicion del vocabulario y en la prioridad linguistica: el arabe fusha se trata como lengua de primera clase. La eficiencia medida sobre el corpus de entrenamiento es de 3,634 caracteres por token en arabe (6,531 bytes por token), 3,765 en ingles y 2,959 en codigo. El autor mantiene como palabras completas en un unico token el 96,7% del vocabulario comun fusha, el 100% del ingles, el 100% de las palabras clave de codigo y el 42,5% del arabe egipcio.

## Capacidades

- Tokenizacion byte-level sin tokens de desconocido: cualquier entrada, incluidos emojis y digitos, se representa siempre.
- Eficiencia alta en arabe fusha: 4,46 caracteres por token en las muestras integradas y 3,85 en la comparativa agregada.
- Soporte de arabe con diacriticos: 3,57 caracteres por token, con ventaja del 67,5% en numero de tokens frente a Qwen2.5-7B en la muestra medida.
- Cobertura de arabe egipcio coloquial, aunque con menor eficiencia que el fusha (2,88 caracteres por token).
- Soporte de ingles (3,67 caracteres por token) y de codigo en 12 lenguajes (3,17 caracteres por token).
- Manejo de texto mixto arabe-ingles (3,07 caracteres por token).
- Incluye script de evaluacion reproducible (`tokenizer_eval.py`) para medir la eficiencia sobre corpus propios.
- No ofrece generacion de texto, razonamiento, tool calling ni capacidades de agente: es exclusivamente un componente de tokenizacion.

## Casos de uso

- Entrenamiento de modelos pequenos Arabic-first: al reducir el numero de tokens necesarios para representar texto arabe, disminuye el coste de computo por epoch y se aprovecha mejor una ventana de contexto fija; es el escenario para el que fue disenado.
- Reduccion del tamano de la matriz de embeddings: con 48.000 tokens frente a 151.665, la capa de embeddings es aproximadamente 3,2 veces menor, lo que libera parametros para capas del transformer en modelos de menos de mil millones de parametros.
- Procesamiento de corpus arabes con diacriticos: textos religiosos, poesia o material linguistico anotado se fragmentan mucho menos que con tokenizadores multilingues genericos, lo que abarata el preentrenamiento sobre ese tipo de datos.
- Modelos de codigo con soporte arabe: al mantener el 100% de las palabras clave de codigo como token unico en 12 lenguajes, permite construir asistentes de programacion que alternan instrucciones en arabe y bloques de codigo sin penalizacion excesiva.
- Investigacion sobre tokenizacion multilingue: el repositorio incluye el script de evaluacion y los metadatos de entrenamiento, lo que permite reproducir las mediciones y comparar vocabularios en experimentos academicos.
- Sistemas de bajo consumo en arabe: en despliegues con presupuesto de memoria ajustado, un vocabulario pequeno reduce el peso de la capa de embeddings y acelera la decodificacion en terminos de tokens por caracter.
- Preprocesamiento de pipelines de datos arabes: la tokenizacion eficiente reduce el almacenamiento de datasets tokenizados y el coste de las fases de filtrado y deduplicacion.

## Benchmarks y rendimiento

El autor publica una comparativa de eficiencia de tokenizacion frente al tokenizador de Qwen2.5-7B, medida con la misma libreria `tokenizers` sobre textos identicos el 1 de diciembre de 2026. Menos tokens es mejor.

| Texto | Caracteres | Adrien 48K | Qwen2.5-7B | Resultado |
|---|---|---|---|---|
| Arabe (fusha) | 512 | 114 | 186 | Adrien 38,7% menos tokens |
| Arabe (egipcio) | 377 | 119 | 157 | Adrien 24,2% menos |
| Arabe con diacriticos | 296 | 75 | 231 | Adrien 67,5% menos |
| Mixto arabe-ingles | 261 | 89 | 101 | Adrien 11,9% menos |
| Numeros y fechas | 189 | 97 | 110 | Adrien 11,8% menos |
| Ingles | 428 | 79 | 70 | Qwen 12,9% menos |
| Codigo | 333 | 99 | 85 | Qwen 16,5% menos |

Agregado de textos arabes:

| Metrica | Adrien 48K | Qwen2.5-7B |
|---|---|---|
| Tokens totales | 308 | 574 |
| Caracteres por token | 3,85 | 2,06 |
| Tokens por palabra | 1,70 | 3,17 |

Evaluacion sobre muestras integradas (caracteres por token, mayor es mejor): fusha 4,46; fusha con diacriticos 3,57; arabe egipcio 2,88; ingles 3,67; codigo 3,17; mixto 3,07; casos limite como emojis y digitos 1,70. El propio autor advierte que la muestra es pequena (7 pasajes) y que los porcentajes variaran con el texto.

## Requisitos de hardware

- VRAM para inferencia: no aplica directamente; el tokenizador es un componente ligero que se ejecuta en CPU y ocupa unos pocos megabytes en memoria.
- GPU recomendadas: ninguna en concreto; el coste real de hardware depende del modelo de lenguaje que se entrene o despliegue con este vocabulario.
- GPU de consumo: el tokenizador funciona en cualquier maquina, incluidas Raspberry Pi y portatiles sin GPU.
- Opciones de despliegue: cualquier framework que cargue `tokenizer.json` mediante la libreria `tokenizers` de Hugging Face; es compatible con los pipelines habituales (transformers, vLLM, llama.cpp y TGI) siempre que el modelo asociado se haya entrenado con este vocabulario.
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad de tokenizacion.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas principales | Licencia | Disponibilidad |
|---|---|---|---|---|
| Adrien 48K | 48.000 | Arabe (fusha y egipcio), ingles, codigo | CC BY 4.0 | Hugging Face |
| Qwen2.5-7B tokenizer | 151.665 | Multilingue amplio, ingles y codigo fuertes | Apache 2.0 (segun el modelo Qwen2.5) | Hugging Face |
| Tokenizadores de Llama 3 | 128.256 | Multilingue, dominio del ingles | Licencia comunitaria Llama 3 | Hugging Face |

La comparativa se limita a eficiencia de tokenizacion: Adrien 48K gana en arabe (hasta un 67,5% menos tokens con diacriticos) y pierde en ingles (12,9%) y codigo (16,5%) frente a Qwen2.5-7B. No se dispone de comparaciones con tokenizadores especializados en arabe de otros proyectos, por lo que esa parte queda como no disponible.

## Limitaciones y advertencias

- El arabe egipcio es mas debil que el fusha (ratio 0,65): palabras como إزاي, عايز, دلوقتي y علشان se fragmentan en varias piezas.
- El arabe con diacriticos se fragmenta mas de lo deseable, con aproximadamente un 12% de tokens huerfanos de diacritico.
- Los emojis y los digitos arabe-indicos caen a bytes crudos, y los digitos se separan uno a uno.
- Un doble salto de linea se representa como dos tokens, no como uno.
- Es un tokenizador, no un modelo: no genera texto ni razona; su calidad solo se materializa si se entrena un modelo con este vocabulario.
- La evaluacion se basa en 7 pasajes y el propio autor la califica de orientativa; las cifras pueden no reproducirse en otros corpus.
- La licencia CC BY 4.0 permite uso comercial, pero exige atribucion al autor (Krank-Void) y enlace al repositorio.
- Proyecto con 0 descargas y 1 like en el momento de la consulta: no hay validacion externa ni adopcion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SIrKrank/Adrien_Tokenizer_48K
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Libreria `tokenizers` de Hugging Face (requerida por el script de evaluacion): https://github.com/huggingface/tokenizers
- Tokenizador de Qwen2.5-7B usado en la comparativa: https://huggingface.co/Qwen/Qwen2.5-7B
