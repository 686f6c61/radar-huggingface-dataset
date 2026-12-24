# Qvinfor/BloatTokenizer

## Resumen

BloatTokenizer es un paquete de tres tokenizers byte-level (32K, 42K y 100K de vocabulario) desarrollados por Qvinfor que comparten un mismo motor en C++17. El proyecto resuelve el problema de la tokenizacion multilingue y orientada a codigo, ofreciendo reglas de fusion y vocabularios empaquetados para su uso offline a traves de una extension nativa de Python. La relevancia actual reside en su enfoque de segmentacion basada en bloques de frases y segmentacion de minimo de tokens en las variantes de 42K y 100K, que buscan reducir el numero de tokens necesarios para representar texto manteniendo decodificacion exacta.

No se trata de un modelo de lenguaje sino de un componente de tokenizacion: no genera texto ni tiene pesos entrenables. Su utilidad es servir como pieza base para entrenar o adaptar modelos de lenguaje, especialmente en escenarios multilingues y de codigo donde la eficiencia de compresion del tokenizer impacta directamente en coste y latencia. La version 0.4.0 distribuye 72 wheels precompiladas para Windows, Linux (glibc y musl) y macOS, cubriendo CPython 3.10 a 3.15, incluidas las variantes free-threaded 3.14t y 3.15t.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer byte-level con motor en C++17; BPE en 32K, bloques de frases y segmentacion de minimo de tokens en 42K y 100K |
| Parametros totales | no disponible (no es un modelo de lenguaje) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un tokenizer) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Multilingue (etiqueta declarada); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato nativo de BloatTokenizer; los artefactos en `artifacts/32k`, `artifacts/42k` y `artifacts/100k` no son legibles por `AutoTokenizer` de Transformers |
| Vocabularios | 32.000 (IDs especiales 256-271), 42.000 y 100.000 (IDs especiales 256-289 en ambos) |
| IDs aprendidos | Desde 290 en las variantes 42K y 100K |
| Distribucion | 72 wheels en PyPI (`bloat-tokenizer` 0.4.0) y repositorio Hugging Face |
| Requisito de compilacion | C++17 solo si se instala desde codigo fuente; las wheels no lo requieren |

## Arquitectura y entrenamiento

El proyecto implementa tres tokenizers byte-level que comparten un unico motor escrito en C++17. La variante de 32K utiliza byte pair encoding clasico con 16 IDs especiales (256-271). Las variantes de 42K y 100K emplean un esquema combinado de bloques de frases y segmentacion de minimo de tokens, con 34 IDs especiales compartidos (256-289) y los IDs aprendidos a partir de 290. Esta ultima decision rompe compatibilidad con checkpoints previos: el autor advierte que hay que conservar el tokenizer anterior con checkpoints existentes o bien remapear las embeddings y los pesos de salida y recodificar los datos.

No hay datos de entrenamiento en el sentido habitual de un modelo neuronal: no se reportan tokens de preentrenamiento, composicion de dataset ni etapas de RLHF o DPO, porque el artefacto es determinista y se construye a partir de reglas de fusion y vocabularios. Como innovacion tecnica destacable, el esquema de minimo de tokens de las variantes 42K y 100K busca reducir el numero de tokens por texto frente a BPE estandar, y el paquete incluye un script `benchmark.py` que verifica hashes de artefactos, comprueba decodificacion exacta y mide tiempos de encoding en cinco pasadas de un solo hilo contra dos codificaciones de `tiktoken` 0.13.0. Los marcadores de imagen y audio son marcadores de texto (placeholders), no tokens con semantica multimodal.

## Capacidades

- Encoding y decodificacion exacta de texto byte-level con tres vocabularios intercambiables (32K, 42K, 100K).
- Segmentacion basada en bloques de frases y minimo de tokens en las variantes 42K y 100K.
- Etiquetas especiales integradas: 16 en 32K y 34 compartidas en 42K y 100K, incluidos marcadores de imagen y audio como texto.
- Encoding con adicion de EOS por defecto y decodificacion con omision de tokens especiales por defecto.
- Ejecucion offline: el paquete de Python incluye vocabularios y reglas de fusion.
- Compatibilidad con CPython 3.10, 3.11, 3.12, 3.13, 3.14 y 3.15, ademas de las builds free-threaded 3.14t y 3.15t.
- Alias de importacion heredado `from curriculum_tokenizer import CurriculumTokenizer`.
- CLI incluida: `bloat-tokenizer count --size 100k --input README.md`.
- No soporta tool calling, razonamiento, agentes ni generacion de texto: no es un modelo de lenguaje.

## Casos de uso

- Preentrenamiento de modelos multilingues: usar la variante 100K para reducir el numero de tokens por documento en corpus con muchos idiomas, lo que rebaja el coste de entrenamiento y de inferencia al acortar las secuencias.
- Entrenamiento de modelos de codigo: la etiqueta `code` y el esquema de bloques de frases encajan con repositorios fuente; la variante 32K BPE sirve como linea base cuando se prioriza simplicidad del vocabulario.
- Migracion controlada entre tokenizers: comparar 42K y 100K con el script de benchmark incluido para decidir si el ahorro de tokens justifica remapear embeddings y pesos de salida.
- Despliegue en entornos sin compilador: las 72 wheels de PyPI permiten instalar en contenedores Alpine (musl), Linux glibc, Windows x86/x64/ARM64 y macOS Intel o Apple Silicon sin C++17 en la maquina objetivo.
- Servicios de alta concurrencia en Python: las builds free-threaded 3.14t y 3.15t permiten usar el tokenizer en hilos concurrentes sin el GIL, util en servidores de inferencia que tokenizan en paralelo.
- Reproduccion de resultados: el script `benchmark.py` con `--runs 0` genera conteos de tokens y hashes verificables para auditorias internas de un pipeline de tokenizacion.
- Tokenizacion offline en entornos aislados: el paquete incluye vocabularios y reglas de fusion, por lo que no necesita descargas en tiempo de ejecucion.

## Benchmarks y rendimiento

La model card referencia graficas de conteo de tokens y velocidad de encoding para 42K y 100K, y una grafica de compresion multilingue, con datos crudos en `benchmarks/results.json` y comparativa en `benchmarks/comparison.md` contra dos codificaciones de `tiktoken` 0.13.0. Sin embargo, las cifras concretas no aparecen en la informacion proporcionada.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

Advertencia de reproducibilidad: el script de benchmark realiza cinco pasadas de encoding en un solo hilo y requiere acceso a internet en la primera ejecucion para las dos codificaciones de tiktoken, salvo que esten en cache. Las dos muestras congeladas residen en el repositorio, fuera de la distribucion de Python.

## Requisitos de hardware

- VRAM: no aplica; es un tokenizer en C++17, no un modelo neuronal.
- CPU: sin requisitos minimos documentados; el benchmark mide encoding en un solo hilo.
- GPU: no disponible; no se reporta aceleracion por GPU.
- Memoria: no disponible; el tamano del repositorio en Hugging Face es de 0.0 GB.
- Plataformas soportadas con wheel precompilada: Windows x86 (32 bits), x64 y ARM64; Linux glibc x86-64 (glibc 2.27+) y ARM64 (glibc 2.26+); Linux musl x86-64 y ARM64 (musl 1.2+); macOS Apple Silicon (macOS 11+) y macOS Intel (macOS 10.9+ en Python 3.10-3.11, 10.13+ en 3.12-3.13, 10.15+ en 3.14-3.15).
- Opciones de despliegue: paquete `bloat-tokenizer` de PyPI, instalacion desde checkout con compilador C++17, y uso del cargador nativo `BloatTokenizer.from_pretrained("artifacts/42k")` sobre un clon del repositorio.
- Latencia y throughput: no disponibles como cifras; la model card publica graficas (`Images/BT42K.svg`, `Images/BT100K.svg`) y resultados crudos que no se detallan aqui.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | Esquema | Licencia | Distribucion |
|---|---|---|---|---|
| BloatTokenizer 32K | 32.000 | BPE byte-level, 16 IDs especiales | Apache 2.0 | PyPI con 72 wheels; repositorio Hugging Face |
| BloatTokenizer 42K | 42.000 | Bloques de frases y minimo de tokens, 34 IDs especiales | Apache 2.0 | PyPI con 72 wheels; repositorio Hugging Face |
| BloatTokenizer 100K | 100.000 | Bloques de frases y minimo de tokens, 34 IDs especiales | Apache 2.0 | PyPI con 72 wheels; repositorio Hugging Face |
| Codificaciones de tiktoken 0.13.0 | no disponible | BPE | no disponible | Referencia usada en el propio benchmark del autor |

La comparativa con otros tokenizers multilingues o de codigo populares concretos (por ejemplo, los usados por familias de modelos abiertos) no esta disponible en la informacion proporcionada; el autor solo compara contra las dos codificaciones de tiktoken empleadas en su script.

## Limitaciones y advertencias

- No es un modelo de lenguaje: carece de pesos, de contexto y de capacidad generativa. Integrarlo solo tiene sentido dentro de un pipeline de entrenamiento o de tokenizacion.
- Los artefactos en `artifacts/32k`, `artifacts/42k` y `artifacts/100k` usan formato nativo y no se pueden cargar con `AutoTokenizer` de Transformers; requieren `bloat_tokenizer`.
- Incompatibilidad entre versiones: las variantes 42K y 100K comparten 34 IDs especiales con los IDs aprendidos a partir de 290, lo que las hace incompatibles con checkpoints entrenados con la version anterior del tokenizer salvo que se remapeen embeddings y pesos de salida y se recodifiquen los datos.
- Los 34 tokens especiales nuevos no tienen significado hasta que el modelo se entrena con ellos.
- Los marcadores de imagen y audio son texto plano; no implican soporte multimodal real.
- Los parametros concretos de los special tokens por variante solo se detallan en `benchmarks/special-tokens.md`, fuera de la informacion proporcionada.
- Reputacion y adopcion: 0 descargas y 1 like en Hugging Face en el momento de la consulta; el proyecto es reciente (creado el 17 de diciembre de 2026) y no consta validacion por terceros.
- Licencia: Apache 2.0 para el motor y los tokenizers, pero los insumos de benchmark conservan sus propias condiciones y atribucion segun `benchmarks/comparison.md`.
- Sin datos publicos de sesgo, alucinacion, idiomas concretos ni de rendimiento absoluto en esta informacion; las afirmaciones multilingues proceden solo de la etiqueta declarada.
- El benchmark requiere conexion a internet en la primera ejecucion (salvo cache) para las dos codificaciones de tiktoken, lo que afecta a entornos de CI aislados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Qvinfor/BloatTokenizer
- Paquete en PyPI (0.4.0): https://pypi.org/project/bloat-tokenizer/0.4.0/
- Esquema de tokens especiales y comprobaciones de compresion: `benchmarks/special-tokens.md` (en el repositorio)
- Comparativa completa y fuentes de datos: `benchmarks/comparison.md` (en el repositorio)
- Resultados crudos: `benchmarks/results.json` (en el repositorio)
- Script de benchmark: `benchmark.py` (en el repositorio)
- Graficas incluidas: `Images/BT42K.svg`, `Images/BT100K.svg`, `Images/Multilingual.svg`
- Licencia: `LICENSE` (Apache 2.0) en el repositorio
