# PiotrSty/slayer-tokenizer-superbpe-32k

## Resumen

Slayer Tokenizer — SuperBPE-32k (Hipek) es un tokenizador byte-level basado en SuperBPE, desarrollado por PiotrSty, que forma parte de una familia de tokenizadores con vocabularios de 32k, 64k, 128k y 256k. El componente publicado corresponde a la variante de 32k, con un vocabulario de 32 732 tokens y soporte para polaco e inglés. No es un modelo de lenguaje completo, sino el componente de tokenización que se usaría como pieza previa a un modelo transformer o como base para entrenar uno desde cero.

Su relevancia radica en dos propiedades concretas: la preservación lossless del texto original (round-trip del 100 %, incluyendo saltos de línea, formas NFD y caracteres NUL) y unas tasas de fertilidad bajas (1,47 en polaco y 1,19 en inglés) medidas sobre un conjunto held-out de 1341 muestras en polaco y 635 en inglés. La receta combina una primera etapa de BPE byte-level sin normalización con una segunda etapa SuperBPE (maxlen=32, max_sym=8), entrenada sobre un corpus mixto de polaco (0,40), inglés (0,35), código (0,15) y JSON de agente (0,10).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level SuperBPE (BPE en dos etapas) |
| Parametros totales | No disponible (no es un modelo de parametros; vocabulario de 32 732 tokens) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Polaco (pl), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (artefactos de tokenizador: vocabulario y merges) |

## Arquitectura y entrenamiento

El tokenizador sigue una receta de dos etapas. La etapa 1 aplica BPE byte-level sin normalizacion previa, con un patron regex cl100k-r2l y el conjunto completo de 256 tokens de byte, lo que garantiza que cualquier secuencia de bytes pueda representarse sin perdida. La etapa 2 aplica SuperBPE con maxlen=32 y max_sym=8, una variante que permite fusiones de mayor longitud que el BPE clasico y reduce el numero de tokens por palabra en lenguas morfologicamente ricas como el polaco.

El corpus de entrenamiento se compone de un 40 % de polaco, un 35 % de ingles, un 15 % de codigo y un 10 % de JSON de agente. Esta mezcla explica que el tokenizador este optimizado tanto para texto natural en ambos idiomas como para cargas estructuradas tipicas de pipelines de agentes y tool calling. La propiedad lossless se verifica con un round-trip del 100 % sobre textos que incluyen saltos de linea, formas Unicode NFD y caracteres NUL.

## Capacidades

- Tokenizacion byte-level lossless: round-trip del 100 % sobre cualquier texto, incluidos saltos de linea, NFD y NUL.
- Fertilidad medida de 1,47 en polaco y 1,19 en ingles sobre el conjunto held-out.
- Vocabulario de 32 732 tokens, adecuado para modelos compactos o para reducir el coste de la capa de embeddings.
- Soporte bilingue polaco-ingles con mezcla de codigo y JSON de agente en el entrenamiento.
- Compatibilidad con el pipeline declarado `token-classification` en Hugging Face.
- No incluye capacidades de generacion, razonamiento, vision ni tool calling por si mismo: es un componente de tokenizacion.

## Casos de uso

- Entrenamiento de modelos de lenguaje en polaco e ingles: el tokenizador reduce el numero de tokens por palabra en polaco (fertilidad 1,47) frente a tokenizadores genericos, lo que abarata el entrenamiento y la inferencia en ese idioma.
- Pipelines de agentes con salida JSON: el 10 % del corpus de entrenamiento es JSON de agente, por lo que las estructuras de tool calling se tokenizan de forma mas compacta y predecible.
- Procesamiento de codigo en entornos bilingues: el 15 % del corpus es codigo, lo que mejora la tokenizacion de identificadores y simbolos en proyectos con comentarios en polaco o ingles.
- Tokenizacion de texto con requisitos de fidelidad: el round-trip del 100 % lo hace apto para tareas donde no se puede perder informacion (saltos de linea, NFD, NUL), como indexacion o comparacion exacta de documentos.
- Modelos compactos con presupuesto de vocabulario limitado: la variante de 32k reduce el tamano de la matriz de embeddings frente a las variantes de 64k, 128k y 256k de la misma familia.
- Evaluacion comparativa de tokenizadores: sirve como referencia para medir fertilidad y lossless en corpus polaco-ingles frente a otros tokenizadores byte-level.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fertilidad PL | 1,47 |
| Fertilidad EN | 1,19 |
| Round-trip | 100 % (lossless), incluyendo saltos de linea, NFD y NUL |
| Vocabulario | 32 732 |

Medido sobre un conjunto held-out de 1341 muestras en polaco y 635 en ingles. No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el artefacto es un tokenizador y no un modelo generativo.

## Requisitos de hardware

- VRAM para inferencia: no aplica como modelo generativo; el tokenizador es una pieza de software que se ejecuta en CPU.
- GPU recomendadas: no aplica; el coste computacional del tokenizador es despreciable frente a la inferencia de un modelo.
- Cabe en cualquier consumer GPU o incluso en CPU: el vocabulario de 32 732 tokens ocupa unos pocos cientos de kilobytes en disco.
- Opciones de despliegue: bibliotecas de tokenizacion compatibles con el formato publicado (tokenizers de Hugging Face, entre otras); no se especifica en la informacion disponible un formato concreto de pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Lossless | Licencia |
|---|---|---|---|---|
| Slayer Tokenizer SuperBPE-32k | 32 732 | pl, en | Si (round-trip 100 %) | Apache-2.0 |
| Slayer Tokenizer SuperBPE-64k | No disponible | pl, en | No disponible | Apache-2.0 (misma familia) |
| Slayer Tokenizer SuperBPE-128k | No disponible | pl, en | No disponible | Apache-2.0 (misma familia) |
| Slayer Tokenizer SuperBPE-256k | No disponible | pl, en | No disponible | Apache-2.0 (misma familia) |

La informacion disponible solo detalla la variante de 32k; los datos concretos de las variantes de 64k, 128k y 256k no estan publicados en la model card proporcionada. No se dispone de comparativas con tokenizadores de otros autores en la informacion disponible.

## Limitaciones y advertencias

- Cobertura linguistica limitada a polaco e ingles; el rendimiento en otros idiomas no esta medido en la informacion disponible.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling por si mismo; solo tokeniza.
- Las metricas de fertilidad se han medido sobre un conjunto held-out concreto (1341 PL + 635 EN); el comportamiento en dominios muy alejados del corpus de entrenamiento (40 % PL, 35 % EN, 15 % codigo, 10 % JSON) no esta documentado.
- El pipeline declarado en Hugging Face es `token-classification`, lo que puede inducir a confusion si se espera un modelo de clasificacion de tokens entrenado.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las obligaciones de aviso de licencia en productos derivados.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de uso en produccion ni de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/slayer-tokenizer-superbpe-32k
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
