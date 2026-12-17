# Qvinfor/BloatTokenizer

## Resumen

BloatTokenizer es un conjunto de tres tokenizadores byte-level (32K, 42K y 100K de vocabulario) desarrollados por Qvinfor que comparten un mismo motor en C++17. No es un modelo de lenguaje, sino un componente de tokenizacion disenado para flujos multilingues y de codigo, con soporte de BPE clasico en la variante de 32K y segmentacion por bloques de frase con minimizacion de tokens en las variantes de 42K y 100K.

El paquete de Python (`bloat-tokenizer`) incluye los vocabularios y reglas de merge para uso offline, y se distribuye tambien en PyPI con wheels precompilados para Python 3.10 o superior. La relevancia actual reside en que las variantes 42K y 100K comparten 34 tokens especiales con IDs aprendidos a partir de 290, lo que facilita la compatibilidad entre checkpoints si se remapean embeddings y pesos de salida.

El proyecto se publica bajo licencia Apache 2.0 y no incluye pesos de modelo; su utilidad depende de integrarse en un pipeline de entrenamiento o inferencia con un modelo propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level con motor C++17; BPE (32K) y segmentacion por bloques de frase con minimizacion de tokens (42K y 100K) |
| Parametros totales | No aplica (tokenizador, no modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (tokenizador) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Multilingue (segun tags); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato nativo de BloatTokenizer en `artifacts/32k`, `artifacts/42k` y `artifacts/100k`; no compatible directamente con `AutoTokenizer` de Transformers |

Tabla de variantes:

| Release | Vocabulario | IDs especiales | Codificacion |
|---|---:|---|---|
| BloatTokenizer32K | 32.000 | 256–271 | Byte pair encoding |
| BloatTokenizer42K | 42.000 | 256–289 | Bloques de frase y segmentacion por minimo de tokens |
| BloatTokenizer100K | 100.000 | 256–289 | Bloques de frase y segmentacion por minimo de tokens |

## Arquitectura y entrenamiento

Las tres variantes son tokenizadores byte-level: operan sobre bytes en lugar de caracteres Unicode, lo que garantiza cobertura de cualquier secuencia de entrada sin tokens desconocidos. La variante de 32K emplea BPE estandar con 16 tokens especiales (IDs 256–271). Las variantes de 42K y 100K anaden segmentacion por bloques de frase y un criterio de minimizacion de tokens, con 34 tokens especiales compartidos (IDs 256–289) y IDs aprendidos desde 290.

El motor comun esta escrito en C++17 y se expone mediante una extension nativa empaquetada en wheels de PyPI. La distribucion incluye los vocabularios y reglas de merge para funcionar sin conexion. El repositorio incorpora un script de benchmark que valida hashes de artefactos, comprueba decodificacion exacta y mide cinco pasadas de codificacion mono-hilo, comparando contra dos codificaciones de `tiktoken`. No se detallan en la informacion disponible el corpus de entrenamiento del tokenizador, el numero de tokens procesados ni la composicion del dataset.

## Capacidades

- Codificacion y decodificacion byte-level exacta con preservacion opcional de marcadores especiales literales.
- Tres tamanos de vocabulario (32K, 42K, 100K) para ajustar el equilibrio entre compresion y tamano de embedding.
- Segmentacion por bloques de frase y minimizacion de tokens en las variantes 42K y 100K.
- Soporte declarado para contenido multilingue y codigo (segun tags del repositorio).
- Compatibilidad de IDs especiales entre 42K y 100K (34 tokens compartidos), con IDs aprendidos desde 290.
- Carga desde un checkout de Hugging Face mediante `BloatTokenizer.from_pretrained("artifacts/42k")`.
- Interfaz de linea de comandos (`bloat-tokenizer count --size 100k --input ...`).
- Importacion retrocompatible desde `curriculum_tokenizer.CurriculumTokenizer`.
- Marcadores de imagen y audio como placeholders textuales (no son tokens multimodales reales).

## Casos de uso

- Entrenamiento de modelos de lenguaje desde cero: elegir la variante de 100K para reducir la longitud de secuencia en corpus multilingues y de codigo, o la de 32K si se prioriza un vocabulario compacto y embeddings mas pequenos.
- Preprocesado de corpus de codigo: la variante 42K o 100K con segmentacion por bloques de frase reduce el numero de tokens en fuentes con indentacion y simbolos frecuentes.
- Tokenizacion offline en entornos aislados: el paquete de PyPI incluye vocabularios y reglas de merge, por lo que se puede ejecutar sin acceso a red ni descargas en tiempo de inferencia.
- Migracion entre checkpoints: al compartir 34 tokens especiales entre 42K y 100K, es posible remapear embeddings y pesos de salida para reutilizar un modelo entrenado con una variante en la otra.
- Evaluacion comparativa de compresion: el script `benchmark.py` permite reproducir conteos de tokens y velocidad frente a `tiktoken` sobre muestras congeladas del repositorio.
- Integracion en pipelines de datos con C++: el motor C++17 puede enlazarse en herramientas nativas de preprocesado sin depender de Python en produccion.
- Analisis de longitud de prompts: el subcomando `count` permite medir rapidamente cuantos tokens consume un documento antes de enviarlo a un modelo.

## Benchmarks y rendimiento

La model card referencia graficas y resultados en `Images/BT42K.svg`, `Images/BT100K.svg`, `Images/Multilingual.svg`, `benchmarks/comparison.md` y `benchmarks/results.json`, pero los valores numericos concretos no estan incluidos en la informacion proporcionada. El script de benchmark mide cinco pasadas de codificacion mono-hilo y compara contra dos codificaciones de `tiktoken==0.13.0`.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; es un tokenizador, no un modelo neuronal.
- CPU: cualquier CPU moderna; el cuello de botella es la extension nativa C++17.
- GPU: no requerida ni utilizada.
- Almacenamiento: el repositorio ocupa 0.0 GB segun Hugging Face (artefactos pequenos de vocabulario y reglas de merge).
- Entorno: Python 3.10 o superior; compilador C++17 si no hay wheel precompilado para la plataforma.
- Despliegue: paquete `bloat-tokenizer` en PyPI, instalacion desde checkout (`pip install ./engine`) y carga desde `artifacts/` con `BloatTokenizer.from_pretrained`.
- Compatibilidad: no funciona con `AutoTokenizer` de Transformers; requiere el cargador nativo.
- Latencia y throughput: no disponibles en cifras; el benchmark del repositorio mide velocidad de codificacion mono-hilo.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| BloatTokenizer (32K/42K/100K) | 32.000 / 42.000 / 100.000 | Byte-level BPE y bloques de frase, motor C++17 | Apache 2.0 | PyPI y Hugging Face |
| tiktoken (referencia en el benchmark) | Segun codificacion (p. ej. cl100k, o200k) | BPE byte-level en Rust/Python | MIT (segun proyecto) | PyPI |
| Tokenizer de Llama / SentencePiece | 32.000 tipico | BPE sobre SentencePiece | Licencia del modelo base | Hugging Face |

La comparativa detallada con cifras de compresion y velocidad no esta disponible en la informacion proporcionada; el repositorio incluye resultados en `benchmarks/comparison.md` y `benchmarks/results.json`.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas; solo tokeniza.
- Los marcadores de imagen y audio son placeholders textuales, no tokens multimodales funcionales.
- Los nuevos tokens especiales necesitan entrenamiento del modelo para adquirir significado.
- Cambiar de variante (por ejemplo, de 42K a 100K) exige remapear embeddings y pesos de salida y recodificar los datos; no es intercambiable sin mas.
- No es compatible con `AutoTokenizer` de Transformers; requiere el paquete `bloat-tokenizer` y el cargador nativo.
- La lista concreta de idiomas soportados no esta disponible; solo la etiqueta generica "multilingual".
- El proyecto tiene 0 descargas y 1 like en Hugging Face, lo que indica un nivel de adopcion muy bajo y ausencia de validacion comunitaria.
- La fecha de creacion del repositorio (2026-12-17) es posterior a la fecha habitual de consulta; conviene verificar la vigencia y el mantenimiento del proyecto.
- La licencia Apache 2.0 cubre el motor y los releases del tokenizador, pero las entradas de benchmark conservan sus terminos y atribucion de origen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Qvinfor/BloatTokenizer
- Paquete en PyPI: https://pypi.org/project/bloat-tokenizer/
- Wheels precompilados (0.4.0): https://pypi.org/project/bloat-tokenizer/0.4.0/#files
- Comparativa de benchmarks: `benchmarks/comparison.md` (en el repositorio)
- Resultados en bruto: `benchmarks/results.json` (en el repositorio)
- Tokens especiales compartidos: `benchmarks/special-tokens.md` (en el repositorio)
- Script de benchmark: `benchmark.py` (en el repositorio)
- Graficas: `Images/BT42K.svg`, `Images/BT100K.svg`, `Images/Multilingual.svg` (en el repositorio)
